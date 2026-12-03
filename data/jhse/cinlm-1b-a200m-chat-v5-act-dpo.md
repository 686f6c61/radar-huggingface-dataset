# jhse/CinLM-1B-A200M-Chat-V5-ACT-DPO

## Resumen

CinLM-1B-A200M-Chat-V5-ACT-DPO es un modelo de lenguaje de pequeno tamano (SLM) desarrollado por el autor independiente jhse, orientado principalmente al portugues de Brasil (PT-BR) con soporte secundario de ingles. Combina tres decisiones de diseno poco habituales en modelos de esta escala: atencion hibrida (ventana deslizante y atencion causal global en proporcion 3:1), una memoria condicional denominada "Engram" basada en tablas hash de n-gramas, y una capa MoE dispersa de grano fino con activacion ReLU al cuadrado (1 experto compartido y 16 enrutados con top-2). El objetivo declarado es maximizar la capacidad por parametro activo y facilitar la auditabilidad mecanistica.

El modelo tiene 1.008.261.488 parametros totales y 203.976.448 activos por token, con una longitud de contexto maxima de 2048 tokens. Su backbone consta de 20 capas con d_model=768, 12 cabezas de atencion y 2 cabezas KV (GQA), RoPE y QK-RMSNorm. La licencia es Apache 2.0.

Es relevante en el contexto actual por su enfoque en eficiencia computacional (relacion aproximadamente 5:1 entre parametros totales y activos) y por su orientacion a la interpretabilidad mecanistica, un area donde la mayoria de los modelos pequenos no ofrece herramientas nativas de auditoria. No obstante, el checkpoint publicado corresponde a la etapa de preentrenamiento (step 2131, 131,4 millones de tokens vistos), lo que limita seriamente su madurez para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion SWA/global 3:1, memoria Engram y MoE disperso ReLU al cuadrado |
| Parametros totales | 1.008.261.488 (1008,26 M) |
| Parametros activos | 203.976.448 (203,98 M) por token |
| Longitud de contexto | 2048 tokens (`max_seq_len=2048`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (PT-BR) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` y `trust_remote_code`) |

## Arquitectura y entrenamiento

El backbone es un transformer de 20 capas con d_model=768, 12 cabezas de atencion y 2 cabezas KV bajo GQA, RoPE y QK-RMSNorm. La atencion es hibrida en proporcion 3:1: tres capas de atencion de ventana deslizante (window=256) por cada capa de atencion causal global. La memoria condicional Engram se inserta en las capas 1 y 7, con 33,58 M de parametros en tablas hash de n-gramas y una compuerta escalar dependiente del contexto (alpha entre 0 y 1). La capa MoE incorpora 1 experto compartido y 16 expertos enrutados con top-2, usando balanceo por sesgo sin funcion auxiliar de perdida (auxiliary-loss-free).

Segun la model card, el checkpoint corresponde a la etapa `pretrain`, step 2131, con 131.371.621 tokens vistos. A pesar del sufijo "Chat-V5-ACT-DPO" en el nombre del repositorio, no se documenta en la informacion disponible el proceso de ajuste conversacional, RLHF ni DPO, ni la composicion exacta del dataset mas alla de las fuentes citadas (Polygl0t/gigaverbo-v2, Polygl0t/gigaverbo-v2-synth y HuggingFaceFW/fineweb-edu). El autor menciona evaluacion mediante Bits-Per-Byte, recall en contexto largo, Direct Logit Attribution y ablaciones causales, con codigo en el repositorio de GitHub.

## Capacidades

- Generacion de texto autoregresiva en portugues de Brasil e ingles.
- Razonamiento y generacion de codigo: no documentado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a PT-BR e ingles.
- Memoria condicional Engram para capturar patrones de n-gramas a nivel de capa.
- Auditabilidad mecanistica nativa: soporte para Direct Logit Attribution y ablaciones causales segun el autor.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el diseno con Engram y MoE disperso permite estudiar la contribucion de componentes especificos mediante Direct Logit Attribution y ablaciones causales, con el codigo de evaluacion publicado en GitHub.
- Prototipado de modelos en portugues de Brasil: util como base para experimentos academicos con un SLM entrenado parcialmente en PT-BR, aunque su estado de preentrenamiento limita la calidad final.
- Experimentacion con arquitecturas hibridas de atencion: sirve como banco de pruebas para comparar atencion SWA/global 3:1 frente a atencion completa en tareas de recall en contexto de hasta 2048 tokens.
- Estudio de MoE de grano fino en hardware modesto: con 204 M de parametros activos, permite analizar el comportamiento del enrutamiento top-2 y el balanceo sin perdida auxiliar en GPUs de consumo.
- Fine-tuning academico para tareas PT-BR concretas: dado que el checkpoint esta en fase de preentrenamiento, un ajuste supervisado posterior seria el punto de partida realista para clasificacion o generacion especifica.
- Benchmarking de eficiencia: comparar el rendimiento por parametro activo frente a modelos densos de tamano similar en tareas de lenguaje en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones internas (Bits-Per-Byte, recall en contexto largo, Direct Logit Attribution, ablaciones causales) pero no incluye cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB para los pesos (el repositorio ocupa 2,0 GB), mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB con contexto completo de 2048 tokens.
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5-0,6 GB. No se documentan ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 6 GB de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada. vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible y requeririan soporte para el codigo personalizado del modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CinLM-1B-A200M-Chat-V5-ACT-DPO | 1008,26 M | 203,98 M | 2048 | Apache 2.0 | Hugging Face (custom code) |
| TinyLlama-1.1B | 1100 M | 1100 M (denso) | 2048 | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-0.5B | 494 M | 494 M (denso) | 32768 | Apache 2.0 | Hugging Face, ecosistema maduro |

La comparacion con TinyLlama y Qwen2.5-0.5B es orientativa: ambos son modelos densos con contextos mayores y ecosistemas de despliegue consolidados, mientras que CinLM apuesta por eficiencia de parametros activos y auditabilidad, pero con un contexto mucho mas corto y un estado de entrenamiento inmaduro.

## Limitaciones y advertencias

- El checkpoint corresponde a la etapa de preentrenamiento (step 2131, 131,4 M de tokens vistos), muy por debajo de lo habitual en modelos publicados; la calidad de generacion sera limitada y no debe asumirse un comportamiento conversacional pulido pese al sufijo "Chat" del nombre.
- Contexto maximo de 2048 tokens, corto frente a los estandares actuales (32K o mas en modelos comparables).
- Cobertura linguistica restringida a portugues de Brasil e ingles; no hay evidencia de rendimiento en castellano.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo del repositorio antes de ejecutarlo en produccion.
- Riesgo de alucinacion elevado por el bajo volumen de tokens de entrenamiento.
- No se documentan sesgos conocidos, pero la composicion del dataset (gigaverbo-v2, fineweb-edu) puede introducir sesgos propios de corpus web.
- Licencia Apache 2.0 permite uso comercial, pero la madurez del modelo no lo hace recomendable para produccion sin fine-tuning adicional y evaluacion propia.
- No hay datos publicados de benchmarks que permitan validar las afirmaciones de capacidad por parametro activo.

## Enlaces

- Hugging Face: https://huggingface.co/jhse/CinLM-1B-A200M-Chat-V5-ACT-DPO
- Codigo y evaluacion (GitHub): https://github.com/Jshebb/CinLM
- Dataset gigaverbo-v2: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset gigaverbo-v2-synth: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2-synth
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
