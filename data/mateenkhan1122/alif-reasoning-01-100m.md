# Mateenkhan1122/alif-reasoning-01-100m

## Resumen

MSSE-100M-Reasoning-1 (también referenciado como ALIF en el código de ejemplo) es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) disperso de aproximadamente 98,55 millones de parámetros totales, de los cuales unos 61 millones se activan por token. Lo desarrolla Abdul Mateen (alias Mateenkhan1122 en Hugging Face) dentro de la familia MSSE (Multi-scale Sparse Expert) y está entrenado desde cero, sin modelo base previo, sobre el dataset propio MSSE-Dataset-Reasoning.

El modelo se publica como base preentrenada, sin etapas de ajuste por instrucciones ni alineación de seguridad. Su relevancia es fundamentalmente experimental: permite estudiar arquitecturas MoE dispersas con atención multi-escala (ventana deslizante local combinada con capas de atención global) a una escala muy reducida, entrenable y ejecutable en hardware de consumo. Cuenta con 12 capas, tamaño oculto de 512, vocabulario de 48.000 tokens y una longitud de secuencia de entrenamiento de 2.048 tokens, con un máximo configurado de 8.192 tokens que no se ha entrenado.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, con un repositorio de 0,2 GB y pesos en safetensors FP16. Su uso previsto es la investigación, la educación y el punto de partida para ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE disperso con atención multi-escala (sliding window local + capas globales), GQA, RMSNorm pre-norm, RoPE (theta 500.000) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | Entrenado a 2.048 tokens; máximo configurado 8.192 (no entrenado más allá de 2.048) |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (FP16) |

Detalle adicional de arquitectura: 12 capas, hidden size 512, 8 cabezas de consulta y 2 cabezas clave-valor (GQA), ventana deslizante local de 4.096 tokens en capas locales y atención global en las capas 3, 7 y 11 (indexadas desde 0). Cada capa tiene 1 experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se usan los top-2 por token. Bloque de experto SwiGLU con tamaño intermedio 512. Embeddings de entrada y salida compartidos (tied). Sin términos de bias en las capas lineales.

Desglose de parámetros: expertos (todas las capas) 66.060.288; embedding de tokens (tied) 24.576.000; atención 7.864.320; routers 36.864; normalización 12.800; total 98.550.272.

## Arquitectura y entrenamiento

La arquitectura combina atención multi-escala con MoE disperso. Las capas locales emplean una ventana deslizante de 4.096 tokens, mientras que las capas 3, 7 y 11 usan atención global; dado que las secuencias de entrenamiento eran de 2.048 tokens, la ventana local nunca llegó a saturarse durante el entrenamiento. El enrutamiento usa una pérdida auxiliar de equilibrio de carga con coeficiente 0,01, lo que introduce un componente de regularización en el entrenamiento además de la pérdida de lenguaje. El vocabulario es de 48.000 tokens, gestionado por el tokenizador MSSE-Tokenizer del mismo autor.

El entrenamiento se realizó con AdamW (betas 0,9 y 0,95), learning rate pico de 6e-4, calentamiento de 200 pasos y decaimiento coseno hasta el 10% del pico, weight decay 0,1, clipping de gradiente 1,0, 131.072 tokens por paso de optimizador y aproximadamente 3.815 pasos planificados, con un objetivo de 500 millones de tokens en precisión mixta (bfloat16 o float16) y semilla de inicialización 1234 compartida en toda la familia. El procesamiento de datos extrae el texto de cada registro, une campos como instrucción y respuesta con saltos de línea, tokeniza cada documento, lo termina con `</s>` y empaqueta en secuencias de longitud fija. La pérdida final reportada es aproximada, en torno a 2-3, según el autor.

## Capacidades

- Generación de texto autoregresiva en inglés con tokens de fin de secuencia `</s>`.
- Modelo base preentrenado: no está ajustado para instrucciones, por lo que la calidad de seguimiento de instrucciones es débil.
- Categoría declarada: razonamiento (reasoning); el entrenamiento se centra en esa categoría y se esperan resultados pobres fuera de ella.
- Ventana de contexto efectiva de 2.048 tokens en inferencia fiable; ventana local de 4.096 tokens y máximo configurado de 8.192 sin entrenamiento.
- No dispone de tool calling, function calling, modo agente, capacidades multimodales (visión/audio) ni modo de pensamiento explícito.
- No hay soporte multilingüe: solo inglés.

## Casos de uso

- Investigación sobre MoE dispersos de escala reducida: el modelo permite experimentar con enrutamiento top-2, expertos compartidos y pérdida auxiliar de equilibrio en una arquitectura de 12 capas ejecutable en una sola GPU, útil para estudiar el comportamiento del router sin el coste de modelos MoE grandes.
- Educación y demostraciones de arquitectura: sirve para ilustrar atención multi-escala (ventana local + capas globales) y GQA con un código propio (`model.py`) fácil de inspeccionar y modificar.
- Punto de partida para ajuste fino supervisado: al ser un base preentrenado con licencia CC-BY-4.0, puede adaptarse a tareas concretas de razonamiento en inglés mediante SFT sobre el dataset o datos propios.
- Generación de texto de dominio muy acotado tras ajuste: con 2.048 tokens de contexto y vocabulario de 48.000, puede emplearse para completar secuencias cortas en tareas de razonamiento lógico elemental tras entrenamiento adicional.
- Experimentos de cuantización y despliegue en hardware modesto: al tener ~98,5 M de parámetros en FP16 (unos 0,2 GB), permite probar pipelines de conversión y medición de latencia en GPU de consumo o CPU.
- Evaluación de calidad de datos: el modelo puede usarse como sonda para comparar el efecto del dataset MSSE-Dataset-Reasoning frente a otros datos de razonamiento en el mismo esqueleto arquitectónico.
- Prototipos de investigación de empaquetado y tokenización: con secuencias empaquetadas de longitud fija y `</s>` como terminador, sirve para validar pipelines de preprocesado y empaquetado propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente una pérdida aproximada de 2 a 3, obtenida del autor, y advierte de que la pérdida por sí sola no indica la utilidad ni la precisión de la salida.

| Metrica | Valor |
|---|---|
| Pérdida de entrenamiento (aprox.) | 2-3 |
| MMLU / HumanEval / GSM8K | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP16 ocupan aproximadamente 0,2 GB (98,55 M parámetros a 2 bytes), más el overhead de activaciones y del enrutamiento MoE; en la práctica, menos de 1 GB para secuencias de hasta 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, así como en CPU.
- Cabe holgadamente en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en hardware integrado.
- Opciones de despliegue: no hay soporte directo de `AutoModelForCausalLM` (usa código propio `model.py`); se ejecuta cargando `safetensors` y `tokenizers` en PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSSE-100M-Reasoning-1 | 98,55 M | ~61 M | 2.048 entrenados (8.192 configurados) | CC-BY-4.0 | Hugging Face |
| MSSE-100M-Urdu-1 a -7 (misma familia) | ~98,55 M | ~61 M | 2.048 | CC-BY-4.0 | Hugging Face |
| Otras alternativas MoE pequeñas | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa disponible es con el resto de la familia MSSE del mismo autor (MSSE-100M-Urdu-1 a MSSE-100M-Urdu-7), entrenados con un objetivo de 625 millones de tokens y orientados a urdu; este modelo se orienta a razonamiento en inglés con un objetivo de 500 millones de tokens. No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos de terceros de tamaño similar.

## Limitaciones y advertencias

- Modelo base pequeño (98,55 M): puede generar texto falso, repetitivo o incoherente.
- No está ajustado por instrucciones; es probable que no siga instrucciones correctamente.
- Puede reflejar sesgos, errores u contenido ofensivo presente en los datos de entrenamiento.
- Entrenado para una sola categoría (razonamiento en inglés); se esperan resultados débiles fuera de ese dominio.
- Solo inglés: no hay capacidades multilingües declaradas.
- Contexto de entrenamiento limitado a 2.048 tokens; aunque el máximo configurado es 8.192, no se entrenó más allá de 2.048, por lo que la calidad decae fuera de ese rango.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar al autor; no añade condiciones adicionales más allá de las del propio licenciamiento.
- El modelo tiene 0 descargas y 0 likes, y la pérdida reportada (~2-3) es aproximada y solo indica el autor; no hay validación independiente de calidad.
- Uso fuera de alcance declarado: decisiones médicas, legales, financieras o de seguridad, y cualquier uso donde una respuesta errónea pueda causar daño.
- Conviene revisar y supervisar la salida con una persona cualificada antes de usarla en producción, y avisar a los usuarios cuando lean texto generado por máquina.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-reasoning-01-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Reasoning: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Reasoning
- Variantes de la familia (MSSE-100M-Urdu): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1 y https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7 (se citan como ejemplos de la familia; la model card lista siete repositorios)
- Paper, blog, repositorio de código y demo: no disponible
