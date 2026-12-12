# Negix/Foveated-HyperPixel-300M-Base

## Resumen

Foveated-HyperPixel 300M (Base) es un modelo de lenguaje japonés de 329,6 millones de parámetros desarrollado por Negix, entrenado desde cero sobre un corpus de 17,83 mil millones de tokens en japonés extraídos de FineWeb-2. Su interés no reside tanto en el rendimiento absoluto como en la arquitectura: abandona el tokenizador BPE convencional en favor de una CNN que codifica las secuencias de bytes UTF-8 como microglifos en 2D, sobre los que opera una Pixel-U-Net con compresión de 4 tokens por parche.

Sobre esa base se combinan tres mecanismos poco habituales en modelos de este tamaño: Mixture-of-Depths (MoD) con enrutamiento disperso del 50% superior durante el preentrenamiento, una cabeza auxiliar JEPA con peso 0,15 en la función de pérdida, y una memoria óptica foveada que reinyecta parches del pasado mediante atención cruzada. El entrenamiento completo se realizó en aproximadamente 4,5 horas sobre una única NVIDIA B200.

Es relevante como objeto de estudio de arquitecturas alternativas al transformer denso estándar y como base para experimentos de ajuste fino en japonés, no como modelo de producción: sus resultados en benchmarks japoneses están por debajo de modelos densos comparables de mayor tamaño, y la licencia Apache-2.0 facilita la experimentación sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pixel-U-Net (g=4) + Mixture-of-Depths + JEPA auxiliar + memoria óptica foveada; codificador CNN de microglifos UTF-8 |
| Parametros totales | 329.565.853 (329,30M) |
| Parametros activos | No aplica como MoE clásico; MoD con enrutamiento disperso Top-50% en preentrenamiento |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el repo no documenta GGUF ni otras variantes) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~660 MB) con `custom_code` y `trust_remote_code` obligatorio |

## Arquitectura y entrenamiento

El modelo sustituye la tokenización subword por una codificación sin pérdida de las secuencias de bytes UTF-8 como microglifos dispuestos en una rejilla 2D, procesados por una CNN. La Pixel-U-Net comprime 4 tokens en un parche: un encoder de 2 capas con dimensión 640, un tronco de 10 capas con dimensión 1536 y 16 cabezas de atención, y un decoder de 2 capas con dimensión 640. Sobre el tronco se aplica Mixture-of-Depths, que en preentrenamiento usa enrutamiento disperso real del Top-50% de parches (el autor reporta 2,27x de aceleración y -55% de VRAM en un benchmark con H100 sobre un modelo de 100M). Se añade una pérdida auxiliar JEPA con `lambda_jepa=0.15` y un módulo de memoria óptica foveada que codifica parches pasados (`past_tiles` → `_encode_coarse_tiles` → zoom Top-K → `mem_cross_attn`), verificado con `leak = 0.000000`.

El preentrenamiento usó 17,83B tokens japoneses del subconjunto `jpn_Jpan` de HuggingFaceFW/fineweb-2, alcanzando un BPB de validación de 0,9822 en unas 4,5 horas sobre una B200. En inferencia, `config.force_full_trunk=True` es el valor por defecto para máxima precisión con prompts cortos; para activar el salto disperso real de parches hay que poner `force_full_trunk=False`, y para invocar la memoria foveada hay que pasar `past_tiles=(B, N_tiles, T_len)`. La generación de referencia usa `use_cache=False`.

## Capacidades

- Generación de texto en japonés a partir de prompts cortos, con decodificación autoregresiva estándar vía `transformers`.
- Codificación sin pérdida de bytes UTF-8 mediante microglifos, lo que en teoría evita los problemas de vocabulario cerrado del BPE.
- Razonamiento de sentido común y conocimiento factual en japonés a nivel de modelo base pequeño (ver benchmarks).
- Memoria de contexto largo mediante el módulo de memoria óptica foveada, activable pasando `past_tiles`.
- Enrutamiento disperso opcional por parches (MoD) para reducir cómputo y VRAM en inferencia.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Multilingüismo: únicamente japonés según la model card.

## Casos de uso

- Investigación de arquitecturas alternativas: el modelo sirve como banco de pruebas reproducible para estudiar Pixel-U-Net, MoD, JEPA auxiliar y memoria foveada frente a transformers densos de tamaño similar, con un coste de entrenamiento de horas en una sola GPU.
- Experimentos de ajuste fino en japonés: al ser un modelo base de 329M con licencia Apache-2.0, se puede afinar para tareas concretas (clasificación, extracción, resumen) sin restricciones comerciales.
- Generación de texto japonés de bajo coste: con ~660 MB en BF16 cabe en GPUs de consumo y permite prototipos de completado de texto o chatbots simples donde la latencia y el coste importan más que la calidad punta.
- Estudio de tokenización libre de vocabulario: útil para comparar la codificación por microglifos frente a BPE en tareas con caracteres raros, emoji o texto mixto, donde el vocabulario subword falla.
- Evaluación de memoria de contexto largo: el módulo foveado permite investigar recuperación de información en secuencias largas pasando `past_tiles` explícitamente.
- Docencia y divulgación: modelo pequeño, entrenamiento documentado y código custom permiten explicar en un curso cómo se monta un LLM desde cero con componentes no estándar.
- Base para modelos derivados: el autor publica variantes SFT (Mini-R1 SFT) y GRPO sobre esta misma base, lo que facilita reproducir pipelines de alineación a pequeña escala.

## Benchmarks y rendimiento

Evaluación con el mismo arnés (prompts idénticos y log-verosimilitud normalizada por bytes UTF-8):

| Modelo | Params | JCommonsenseQA (5 opciones) | JMMLU (4 opciones) | JSQuAD F1 | Wiki BPB ↓ |
|---|---|---|---|---|---|
| Foveated-HyperPixel 300M (Base 17,8B) | 329M | 37,7% | 29,6% | 16,7 | 1,1675 |
| Foveated-HyperPixel 300M (Mini-R1 SFT) | 329M | 38,7% | 25,4% | 15,8 | 1,2664 |
| Foveated-HyperPixel 300M (Mini-R1 GRPO) | 329M | 38,3% | 25,0% | 15,5 | 1,2635 |
| cyberagent/open-calm-medium | 409M | 45,0% | 27,5% | 31,3 | 0,9742 |
| Qwen/Qwen2.5-0.5B | 494M | 32,3% | 28,3% | 36,2 | 1,1372 |
| cyberagent/open-calm-1b | 1.422M | 42,7% | 31,2% | 27,9 | 0,9678 |

Línea base aleatoria: JCommonsenseQA = 20,0%, JMMLU = 25,0%. En Wiki BPB, menor es mejor. El modelo supera a Qwen2.5-0.5B en JCommonsenseQA pero queda por debajo en JMMLU, JSQuAD y BPB, y está claramente por detrás de open-calm-medium y open-calm-1b en casi todas las métricas.

## Requisitos de hardware

- VRAM estimada: ~0,7 GB en BF16 para los pesos; en la práctica, entre 1,5 y 3 GB contando activaciones y caché, dependiendo de la longitud de secuencia.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o más (RTX 3050, RTX 4060, RTX 3060, RTX 4090) y también en CPU para pruebas.
- GPU recomendadas para entrenamiento o ajuste fino: B200 (usada por el autor), A100 40/80 GB o H100; para inferencia basta una GPU modesta.
- Despliegue: la vía documentada es `transformers` con `trust_remote_code=True` y `AutoModelForCausalLM`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y la naturaleza `custom_code` del modelo hace probable que estos motores no lo carguen sin adaptaciones.
- Latencia y throughput: el autor reporta 2,27x de aceleración y -55% de VRAM con MoD disperso en un benchmark de 100M sobre H100, pero no publica cifras de latencia ni tokens por segundo para este modelo de 329M. La generación de referencia usa `use_cache=False`, lo que penaliza el throughput en secuencias largas.

## Comparativa con modelos similares

| Modelo | Params | Contexto | JCommonsenseQA | JMMLU | JSQuAD F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Foveated-HyperPixel 300M Base | 329M | No disponible | 37,7% | 29,6% | 16,7 | Apache-2.0 | Hugging Face, `custom_code` |
| cyberagent/open-calm-medium | 409M | No disponible | 45,0% | 27,5% | 31,3 | Apache-2.0 | Hugging Face, transformers estándar |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 tokens | 32,3% | 28,3% | 36,2 | Apache-2.0 | Hugging Face, ecosistema amplio |
| cyberagent/open-calm-1b | 1.422M | No disponible | 42,7% | 31,2% | 27,9 | Apache-2.0 | Hugging Face, transformers estándar |

Frente a estas alternativas, Foveated-HyperPixel 300M ofrece una arquitectura novedosa y un coste de entrenamiento mínimo, pero pierde en la mayoría de métricas frente a modelos densos estándar de tamaño comparable o superior, y carece del soporte de ecosistema (cuantizaciones, motores de inferencia, contexto documentado) que sí tienen open-calm y Qwen2.5.

## Limitaciones y advertencias

- Rendimiento por debajo de modelos densos comparables: open-calm-medium (409M) lo supera en JCommonsenseQA, JSQuAD y Wiki BPB pese a tener solo 80M más de parámetros.
- Solo japonés: no hay evidencia de capacidades en otros idiomas, y la codificación por microglifos está pensada para UTF-8 japonés.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que impide planificar su uso en tareas de contexto largo sin pruebas empíricas.
- Riesgo de alucinación propio de un modelo base de 329M entrenado con 17,8B tokens: conocimiento factual limitado y propensión a inventar datos en preguntas abiertas.
- Sesgos: no se documenta ninguna evaluación de sesgos, toxicidad ni filtrado del corpus FineWeb-2 más allá de la fuente original.
- `trust_remote_code=True` obligatorio: ejecutar código del autor implica un riesgo de seguridad que conviene auditar antes de desplegar.
- Sin soporte documentado en motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI): la integración en producción requiere trabajo adicional.
- `use_cache=False` en el ejemplo oficial: la generación sin caché KV encarece las respuestas largas.
- El modo MoD disperso no está activo por defecto (`force_full_trunk=True`), de modo que los beneficios de velocidad y VRAM anunciados no se obtienen sin cambiar la configuración y asumir posible pérdida de precisión.
- Licencia Apache-2.0 permite uso comercial, pero al ser un modelo base sin alineación no es apto para exposición directa a usuarios finales sin ajuste y filtros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Negix/Foveated-HyperPixel-300M-Base
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Modelo comparable open-calm-medium: https://huggingface.co/cyberagent/open-calm-medium
- Modelo comparable open-calm-1b: https://huggingface.co/cyberagent/open-calm-1b
- Modelo comparable Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper, blog o repositorio adicional del autor: no disponible en la información proporcionada.
