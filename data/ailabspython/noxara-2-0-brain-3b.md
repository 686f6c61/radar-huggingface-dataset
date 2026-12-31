# AiLabsPython/Noxara-2.0-Brain-3B

## Resumen

Noxara 2.0 Brain 3B es un modelo de lenguaje de 3.085.938.688 parámetros desarrollado por AiLabsPython, inicializado a partir de `Qwen/Qwen2.5-3B-Instruct` y presentado como el componente de razonamiento y generación de código del stack multimodal Noxara 2.0, basado en un transformer con núcleo recurrente (looped transformer). Su propósito principal es la generación de código Three.js y HTML procedural, además de conversación general en inglés e indonesio.

El modelo mantiene paridad numérica exacta con el decodificador Qwen2 original: los 434 tensores se mapean y los 36 niveles presentan una diferencia máxima de logits de 0.000000, por lo que se comporta como el modelo base sin las modificaciones del núcleo recurrente. La extensión de Noxara añade una variante `noxara_brain_3b_loop2` que ejecuta el núcleo de 36 capas dos veces (5.861B parámetros activos por token) mediante actualizaciones progresivas con compuertas `(6.0, -6.0)`.

Su relevancia actual es limitada pero específica: es un experimento reproducible de entrenamiento continuado con QLoRA y prefijos suaves multimodales sobre 30.000 elementos, con una ventana de contexto de 32.768 tokens y licencia Apache-2.0, orientado a la generación de escenas 3D procedimentales sin activos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de 36 capas, GQA (16 cabezas Q / 2 cabezas KV), RMSNorm, SwiGLU, RoPE (theta=1e6); variante looped con núcleo recurrente |
| Parametros totales | 3.085.938.688 (embeddings atados) |
| Parametros activos | 5.861B por token en la variante `noxara_brain_3b_loop2` (el núcleo de 36 capas se ejecuta dos veces) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 nativo, FP16 con paridad exacta, NF4 block-128 solo como backbone congelado para QLoRA |
| Idiomas soportados | Inglés, indonesio y cobertura multilingüe de Qwen2.5 |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 6,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de 36 capas con atención de consultas agrupadas (16 cabezas de consulta y 2 de clave/valor), normalización RMSNorm, activación SwiGLU y codificación posicional rotatoria con theta de 1e6, con un vocabulario de 151.936 tokens basado en BPE de Qwen2. El modelo parte de `Qwen/Qwen2.5-3B-Instruct` y la implementación del núcleo recurrente de Noxara (`noxara/model.py`, `noxara/configs.py`) reproduce sus logits con `max_abs_logit_diff = 0.000000`, verificado capa por capa en los 36 niveles y con una suite de regresión de 14 perfiles con caché KV exacta.

El entrenamiento continuado documentado utiliza QLoRA con prefijos suaves multimodales sobre 30.000 elementos de seis modalidades (3D, 2D, foto, vídeo, audio y código), más entropía cruzada de next-token sobre HTML, con 44,7 millones de parámetros entrenables y checkpoint en `checkpoints/noxara_brain_3b_ft.pt`. El autor menciona además entrenamiento con QLoRA y streaming multimodal sobre 300.000 elementos, pero no se detallan la composición del dataset ni las técnicas de alineación (RLHF, DPO) empleadas.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat de Qwen2.
- Generación de código, con especialización declarada en Three.js y HTML procedural para escenas 3D.
- Razonamiento aritmético y de sentido común propio de la familia Qwen2.5-3B-Instruct.
- Variante looped con 5.861B parámetros activos por token para razonamiento recurrente.
- Capacidades multimodales solo como extensión experimental mediante prefijos suaves (3D, 2D, foto, vídeo y audio), no como entrada nativa.
- Soporte multilingüe (inglés, indonesio y cobertura de Qwen2.5).
- Compatible con text-generation-inference y endpoints.
- No se documentan soporte de tool calling, function calling ni uso como agente.

## Casos de uso

- Generación de escenas 3D procedimentales en Three.js: el modelo puede producir HTML y JavaScript con texturas procedurales por canvas, como demuestran las cinco escenas del showcase (Tierra, Marte, Sol, Lamborghini y Saturno), evitando la dependencia de activos externos `.glb`/`.obj`.
- Prototipado rápido de visualizaciones web: sirve para generar esbozos de escenas interactivas que después se refinan manualmente, gracias a su contexto de 32.768 tokens para código extenso.
- Asistente de código en inglés e indonesio: la cobertura multilingüe de Qwen2.5 permite usarlo en equipos con documentación en ambos idiomas.
- Investigación en transformers recurrentes: las variantes loop2 y los perfiles de 10B/15B/20B de `noxara/configs.py` permiten estudiar el efecto de la recurrencia sobre logits preentrenados con actualizaciones con compuertas.
- Base para fine-tuning multimodal propio: al ser Apache-2.0 y admitir QLoRA con NF4 block-128 como backbone congelado, puede adaptarse a dominios concretos con hardware consumer.
- Conversación general y respuesta a preguntas cortas: el ejemplo de la model card (2 + 2 = 4) ilustra su uso como modelo instructivo ligero en despliegues con FP16 exacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las verificaciones de paridad: 434/434 tensores mapeados, 36/36 capas con diferencia 0.0000, `max_abs_logit_diff = 0.000000` y 14/14 perfiles de la suite de humo con caché KV exacta.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 6,2 GB solo para pesos de 3.085.938.688 parámetros, más caché KV para 32.768 tokens.
- El autor recomienda inferencia en FP16/BF16, no en NF4: la cuantización NF4 block-128 acumula en torno a un 10 % de error por matriz a lo largo de 36 capas (coseno de logits de 0.32).
- Cabe en GPUs consumer de 8-12 GB (RTX 3070, 3080, 4070, 4080) en FP16 con contexto moderado; para el contexto completo de 32.768 tokens conviene una GPU de 24 GB (RTX 4090, A5000).
- Para entrenamiento QLoRA con NF4 como backbone congelado y 44,7M parámetros entrenables son suficientes GPUs de 16-24 GB; no hay datos de entrenamiento en A100/H100.
- Opciones de despliegue: `transformers` estándar, `noxara/smart_generate.py` para el núcleo recurrente, text-generation-inference y endpoints (etiquetas del Hub). No se indica compatibilidad explícita con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- La variante `noxara_brain_3b_loop2` duplica el coste de inferencia al ejecutar el núcleo dos veces (5.861B parámetros activos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Noxara 2.0 Brain 3B | 3,086B (5,861B activos en loop2) | 32.768 | Apache-2.0 | Base Qwen2.5-3B-Instruct con núcleo recurrente y fine-tuning multimodal |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache-2.0 | Modelo base original; NECESITA confirmarse pero sus capacidades son las heredadas |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | Llama 3.2 Community License | Mayor contexto y política de uso restringida para empresas |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Contexto mayor y entrenamiento sintético intensivo |

Las cifras de Qwen2.5-3B-Instruct, Llama 3.2 3B y Phi-3.5-mini proceden de conocimiento general y no de la información proporcionada en esta búsqueda; conviene verificarlas antes de publicar. No hay datos de rendimiento de Noxara que permitan comparar calidad.

## Limitaciones y advertencias

- Los pesos base son el `Qwen2.5-3B-Instruct` preentrenado sin modificar; las mejoras de Noxara se aplican solo a través de la implementación recurrente y del checkpoint QLoRA.
- El modelo de 3B puede esbozar HTML válido de Three.js pero tiende a repetir nombres de variables en generaciones de código largas; el autor aconseja muestreo restringido (`--top-p 0.9 --repetition-penalty 1.05 --ascii-only`) o usar las salidas objetivo del showcase.
- La cuantización NF4 block-128 no es apta para inferencia: acumula en torno a un 10 % de error por matriz y un coseno de logits de 0.32; úsese solo en FP16/BF16 o como backbone congelado de QLoRA.
- Los perfiles looped de 20B, 15B y 10B de `noxara/configs.py` están entrenados sobre corpus sintéticos de escalabilidad y no son modelos frontera preentrenados.
- Riesgo de alucinación y sesgos: comportamientos heredados de Qwen2.5-3B-Instruct, no evaluados específicamente en esta ficha.
- Con 0 descargas y 1 like, el modelo no tiene validación comunitaria; no se han publicado benchmarks ni evaluaciones de seguridad.
- Licencia Apache-2.0 heredada del modelo base, apta para uso comercial, pero el código del núcleo recurrente y los checkpoints de fine-tuning requieren revisar `noxara/README.md` y `noxara/MODEL_CARD.md`.
- Los idiomas soportados no están declarados en los metadatos del Hub; la model card solo cita inglés, indonesio y la cobertura multilingüe de Qwen2.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiLabsPython/Noxara-2.0-Brain-3B
- Showcase 3D interactivo: https://huggingface.co/spaces/AiLabsPython/Noxara-3D-Showcase
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Documentación interna citada en la model card: `noxara/README.md`, `noxara/MODEL_CARD.md`, `noxara/model.py`, `noxara/configs.py`, `noxara/verify_brain_parity.py`, `noxara/smoke_test.py`, `data/noxara_brain_3b_parity.json`, `data/noxara_brain_ft_verify.json`
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
