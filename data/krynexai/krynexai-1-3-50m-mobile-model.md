# KrynexAI/KrynexAI-1.3-50M-Mobile-Model

## Resumen

KrynexAI-1.3-50M-Mobile-Model es un modelo de lenguaje de aproximadamente 50 millones de parámetros desarrollado por KrynexAI, concebido para inferencia en dispositivos con recursos limitados (moviles, CPU y GPUs de gama baja). Deriva mediante ajuste fino del modelo base basically-experimental/Pebble-50M-Chat-beta y emplea una arquitectura hibrida Mamba2/Transformer con un patron de bloques de 3 bloques Mamba2 por cada bloque de atencion, lo que reduce el coste de inferencia frente a un transformer puro a igualdad de tamano.

El modelo esta disenado con un vocabulario custom de BPE a nivel de byte de 16.384 tokens y una ventana de contexto de 16.384 tokens, una relacion contexto/parametros poco habitual en modelos de este tamano. Su relevancia actual radica en que permite ejecutar generacion de texto en entornos de bajo consumo (movil o CPU) sin necesidad de la libreria `mamba-ssm`, usando implementaciones estandar de PyTorch, y con licencia Apache 2.0 para uso comercial.

La informacion publicada sobre el modelo es limitada: la model card detalla arquitectura, datos de entrenamiento y uso basico, pero no incluye resultados de benchmarks ni evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3 bloques Mamba2 : 1 bloque de atencion, repetido; 8 capas totales: 6 Mamba2 y 2 de atencion) |
| Parametros totales | ~49.334.448 segun la model card (61.917.360 segun metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere trust_remote_code) |
| Dimension oculta | 768 |
| Vocabulario | 16.384 tokens (BPE a nivel de byte custom) |
| Modelo base | basically-experimental/Pebble-50M-Chat-beta |
| Tamano del repositorio | 0,2 GB |
| Precision de entrenamiento | Pesos maestros en fp32 con autocast en bf16 |

## Arquitectura y entrenamiento

El modelo combina bloques de espacio de estados discretos Mamba2 con bloques de atencion clasica en una proporcion de 3:1. Con 8 capas en total (6 Mamba2 y 2 de self-attention), la mayor parte del procesamiento secuencial se delega a Mamba2, lo que permite un coste de inferencia lineal en la longitud de secuencia y reduce la memoria necesaria frente a un transformer equivalente con contexto de 16.384 tokens. La dimension oculta es de 768 y el vocabulario, de 16.384 tokens, emplea un BPE a nivel de byte disenado especificamente para este modelo.

El entrenamiento consume aproximadamente 25.000 millones de tokens procedentes de una mezcla ponderada de datasets publicos: FineWeb-Edu (7,5B, 30%), DCLM (5,0B, 20%), Cosmopedia-v2 (3,75B, 15%), FineMath-4+ (3,75B, 15%), FinePhrase (3,0B, 12%) y NPset (2,0B, 8%). El optimizador es Muon para los pesos ocultos 2D y AdamW para embeddings, normalizaciones y escalares. La model card no documenta si hubo fases de RLHF, DPO u otro ajuste por preferencias, ni detalla la composicion exacta tras el ajuste fino sobre Pebble-50M-Chat-beta.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y resolucion de problemas sencillos de matematicas, favorecido por la presencia de FineMath-4+ en el dataset de entrenamiento.
- Generacion de codigo basica en modelos de este tamano, sin garantias documentadas.
- Manejo de contexto de hasta 16.384 tokens, poco comun en la gama de 50M.
- Inferencia sin dependencia de `mamba-ssm`, compatible con PyTorch estandar y con aceleracion en CUDA, AMD GPU, Intel GPU o CPU segun el framework.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado y generacion de texto en moviles o navegadores: el modelo puede integrarse en aplicaciones locales con 0,2 GB de pesos, ejecutandose en CPU o GPU integrada sin conexion a servidores.
- Prototipado rapido de pipelines de NLP en entornos sin GPU: para ensayar prompts, formateos y tokenizadores antes de escalar a modelos mayores, aprovechando su licencia Apache 2.0 y las 76 descargas registradas.
- Sistemas de bajo consumo en el borde (edge computing): clasificacion de texto o generacion de respuestas cortas en dispositivos con 16.384 tokens de contexto para procesar documentos medianos por completo.
- Investigacion academica sobre arquitecturas hibridas Mamba2/Transformer: permite estudiar el comportamiento de bloques SSM frente a atencion a 50M de parametros, con codigo de arquitectura personalizado accesible via `trust_remote_code`.
- Base para ajuste fino especifico de dominio: al ser un modelo base derivado de Pebble-50M-Chat-beta y con licencia permisiva, parte de una base conversacional util para adaptar a tareas cerradas en ingles.
- Pruebas de cuantizacion y despliegue en frameworks ligeros: util para validar conversiones a int8/int4 y medir rendimiento en CPU, aunque la model card no documenta formatos cuantizados soportados.
- Generacion de texto educativo en ingles: el peso del dataset (30% FineWeb-Edu, 15% Cosmopedia-v2) indica un sesgo hacia contenido academico, adecuado para explicaciones y resumenes escolares breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,12 GB en fp16/bf16 por los ~50M parametros (mas memoria para activaciones y cache seq2seq de Mamba2, que crece de forma lineal con el contexto). En fp32 se duplica a ~0,24 GB.
- GPU recomendadas: cualquier GPU moderna; no requiere GPUs de centro de datos, pero puede ejecutarse en A100, H100, RTX 4090 o GPUs integradas. La model card indica compatibilidad con CUDA, AMD GPU, Intel GPU y CPU segun el framework.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en moviles, al ser un modelo "Mobile".
- Opciones de despliegue: transformers con `trust_remote_code=True`; no requiere `mamba-ssm`. No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KrynexAI-1.3-50M-Mobile-Model | ~50M (61,9M segun pesos) | 16.384 | Hibrida Mamba2/Transformer | en | Apache 2.0 | Hugging Face, transformers |
| basically-experimental/Pebble-50M-Chat-beta | 50M | No disponible | No disponible | en | No disponible | Hugging Face (modelo base) |
| SmolLM2-135M | 135M | 8.192 | Transformer | en y otros | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | ~494M | 32.768 | Transformer | multilingue | Apache 2.0 | Hugging Face |

La informacion proporcionada no incluye datos de rendimiento comparativo entre KrynexAI-1.3-50M y los modelos alternativos, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el dataset (FineWeb-Edu, DCLM, Cosmopedia, NPset) puede introducir sesgos academicos y anglosajones.
- Riesgo de alucinacion: alto, como corresponde a un modelo de 50M de parametros con capacidad conversacional limitada; no se recomienda su uso en tareas que exijan exactitud factual.
- Limitaciones de idioma: unicamente ingles; no hay garantias ni soporte para castellano ni otras lenguas.
- Limitaciones de contexto: aunque la ventana es de 16.384 tokens, no hay evaluaciones publicadas de degradacion a largas distancias, y los modelos pequenos suelen perder coherencia mucho antes del limite nominal.
- Licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion con aviso de licencia; sin restricciones adicionales documentadas.
- Para produccion: la model card no documenta cuantizaciones soportadas ni resultados de calidad; ademas, el codigo de arquitectura es personalizado y requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto en produccion y debe revisarse antes de desplegar.
- Datos inconsistentes: la model card declara ~49,33M de parametros mientras que los metadatos del Hub indican 61,92M de pesos completos; conviene verificar el conteo real antes de planificar requisitos de memoria.
- Regeneracion: nomenclatura inconsistente en el ejemplo de la model card (identificadores `your-username/KrynexAI-50M` y `KeynexLabs/KrynexAI-50M-Mobile-Model`), que debe sustituirse por el repositorio real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.3-50M-Mobile-Model
- Modelo base: https://huggingface.co/basically-experimental/Pebble-50M-Chat-beta
- Paper, blog, repositorio y demos: no disponible en la informacion proporcionada.
