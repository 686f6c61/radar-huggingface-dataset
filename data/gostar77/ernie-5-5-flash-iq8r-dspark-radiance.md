# gostar77/ernie-5.5-flash-iq8r-dspark-radiance

## Resumen

`gostar77/ernie-5.5-flash-iq8r-dspark-radiance` es una conversión comunitaria de `baidu/ERNIE-5.5-Flash-Preview` a un contenedor nativo de Radiance (`.rad`), una librería de inferencia alternativa. No es un checkpoint de Transformers, ni GGUF, ni safetensors: el autor reempaqueta el modelo en formatos propietarios de cuantización (`IQ8R`, `IQR-V4`, `IQ3R-S`) y añade un drafter de decodificación especulativa denominado DSpark.

El modelo base es un transformer de mezcla de expertos (MoE) de Baidu, con 512 expertos enrutados por capa y pesos oficiales en MXFP4. La conversión mantiene esos expertos MXFP4 byte a byte y recuantiza el tronco (atención, FFN denso de la capa 0, experto compartido, proyecciones latentes y drafter) a `IQ8R`, un formato int8 con escalas por fila y rotación Hadamard aplicada por GPTQ. El resultado son dos contenedores: uno de 166 GB (154,6 GiB) y una variante experimental de 129 GB con expertos en `IQ3R-S`.

Su relevancia es acotada: se trata de una ficha de terceros con 64 descargas y 2 likes, publicada en noviembre de 2026, orientada a usuarios de Radiance que quieran reducir el tamaño del contenedor o mejorar la fidelidad respecto al contenedor FP8 oficial. La model card aporta métricas de calidad (KL frente al maestro BF16) en lugar de benchmarks de tareas, lo que conviene tener presente al evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: ERNIE-5.5-Flash-Preview) con 512 expertos enrutados por capa; formato de pesos Radiance `.rad` |
| Parametros totales | No disponible (la model card no indica el recuento; se infiere que es un MoE de gran escala por los 92.160 planos de expertos y los 154,0 GB solo en expertos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tronco IQ8R (int8, escala u8 por cada 256 de K, escala bf16 por fila, rotación Hadamard cada 128 de K); expertos MXFP4 oficiales (variante principal) o IQR-V4 / IQ3R-S (variantes experimentales); `lm_head`, `comp_proj` de atención y router en H8 (bf16) en la variante IQ3R-S |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance); no es GGUF, ni safetensors, ni checkpoint de Transformers |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE con 512 expertos enrutados en cada capa, almacenados en MXFP4 (92.160 planos, 154,0 GB) y un router en bf16. El tronco incluye atención con proyecciones q/kv/output, ocho grupos `wo_a`, `q_b` de DSA, `kv_a_lat`, `q` del indexador, una puerta de atención, el FFN denso de la capa 0, un experto compartido y proyecciones `latent_in`/`latent_out`, además de `kv_b`, el compresor, las normas y las hiperconexiones. No se detalla el número de capas, la dimensión oculta ni el número de tokens de entrenamiento.

La conversión de este repositorio aplica GPTQ sobre los pesos maestros BF16 de Baidu para recuantizar a IQ8R 846 matrices lineales del tronco, usando las Hessianas de la entrada de cada capa; las del drafter, al no disponer de Hessianas, se redondean al vecino más cercano sobre la misma rejilla. Los expertos MXFP4 se conservan sin modificar. La variante experimental IQ3R-S recuantiza los expertos a un formato trellis u3/u4 de aproximadamente 3,16 bits por peso, con calibración parcial: el 74,6 % de los expertos recibió menos de 8.192 filas y usó la Hessiana agrupada de su capa para `gate_up` y redondeo al vecino más cercano para `down`. El corpus de calibración tiene 337.000 tokens.

La innovación destacable es el drafter DSpark, un mecanismo de decodificación especulativa incluido en el contenedor. Según la model card, con `deterministic: true` y especulación 7 produce los mismos tokens que sin especulación en 8 de 8 prompts dorados, con una tasa de aceptación del 53 % de tokens redactados.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, sin métricas publicadas en esta ficha.
- Generación de código: no se documenta de forma específica en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y chino según los metadatos.
- Decodificación especulativa integrada mediante el drafter DSpark (hasta 7 tokens especulados, 53 % de aceptación).
- Plantilla de chat nativa incluida (`ernie55-chat-template.jinja`).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue en infraestructura con Radiance: el contenedor `.rad` está pensado para el runtime Radiance, de modo que solo es utilizable en entornos que ya soporten este formato; encaja en despliegues que quieran servir ERNIE-5.5-Flash con pesos int8 en lugar de FP8.
- Reducción de huella en memoria: la variante IQ3R-S de 129 GB (119,9 GiB) permite servir el modelo con aproximadamente un 21 % menos de almacenamiento que la variante MXFP4, útil cuando el límite es el espacio en disco o la VRAM agregada.
- Evaluación de cuantizaciones para investigación: el repositorio incluye recetas `rad-convert` y métricas KL frente al maestro BF16, lo que lo convierte en un banco de pruebas para comparar IQ8R, IQR-V4 e IQ3R-S sobre el mismo modelo.
- Aceleración de inferencia con decodificación especulativa: el drafter DSpark incluido permite reducir la latencia de generación en modo determinista sin cambiar la salida, adecuado para servicios de chat con requisitos de reproducibilidad.
- Generación de texto bilingüe inglés-chino: aplicable a asistentes o pipelines de contenido que operen en ambos idiomas, siempre que el resto de requisitos del modelo base se cumplan.
- Referencia para pipelines de cuantización GPTQ sobre MoE: las recetas publicadas (7 KB y 21 KB) documentan el proceso de recuantización del tronco y de los expertos, y sirven como plantilla para otros modelos de la familia ERNIE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas de fidelidad de cuantización frente al maestro BF16, evaluadas en 24 documentos reservados (2.023 posiciones), con KL sobre todo el vocabulario, modo determinista y TP3:

| Contenedor | Expertos | Tamano | Split de expertos | KL medio | Mediana | p99 | Top-1 | Ratio PPL |
|---|---|---|---:|---:|---:|---:|---:|---:|
| FP8 trunk (oficial) | MXFP4 | — | 210,208,94 | 0,0934 | 0,0166 | 1,175 | 92,39 % | 1,000 |
| FP8 trunk (oficial) | MXFP4 | — | 204,204,104 | 0,0919 | 0,0173 | 1,094 | 92,14 % | 0,994 |
| IQ8R trunk (este repo) | MXFP4 | 154,6 GiB | 210,208,94 | 0,0801 | 0,0142 | 0,988 | 92,78 % | 1,012 |
| IQ8R trunk (este repo) | MXFP4 | 154,6 GiB | 204,204,104 | 0,0813 | 0,0142 | 0,982 | 93,18 % | 1,010 |
| IQR-V4 calibrado | u4 trellis, GPTQ | 150,2 GiB | 210,208,94 | 0,0349 | 0,0054 | 0,402 | 94,86 % | 1,001 |
| IQ3R-S calibrado | u3/u4, 3,16 bpw | 121,7 GiB | 210,208,94 | 0,0818 | 0,0134 | 0,981 | 93,13 % | 1,042 |
| IQ3R-S-H8 (este repo) | u3/u4, 3,16 bpw | 119,9 GiB | 192,192,128 | 0,0837 | 0,0126 | 0,927 | 93,03 % | 1,043 |

Según el autor, el tronco IQ8R reduce el KL medio un 13 % respecto al tronco FP8 y mejora la concordancia top-1. El drafter es sin pérdida en este contenedor: 8 de 8 prompts dorados idénticos con especulación 7 frente a especulación 0.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño de los ficheros, la variante principal requiere al menos 166 GB de almacenamiento y, en la práctica, memoria agregada superior a 154,6 GiB para cargar los pesos; la variante IQ3R-S requiere unos 129 GB (119,9 GiB).
- GPU recomendadas: no disponibles en la información proporcionada. El tamaño descarta GPUs de consumo individuales; se necesitan configuraciones multi-GPU de centro de datos (la model card menciona ejecución con TP3, es decir, tensor parallel de 3 vías, lo que sugiere GPUs de 80 GB o superiores).
- Cabe en GPU de consumo: no, salvo con agregación de múltiples GPUs de gran memoria; no se documenta ningún caso.
- Opciones de despliegue: runtime Radiance (formato `.rad`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es GGUF ni safetensors.
- Latencia y throughput: no disponibles. Solo se documenta la tasa de aceptación del drafter (53 % de tokens redactados aceptados con especulación 7).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gostar77/ernie-5.5-flash-iq8r-dspark-radiance | No disponible (MoE, 512 expertos/capa) | No disponible | KL 0,0801 vs BF16; top-1 92,78 % | Apache 2.0 | Radiance `.rad` (166 GB) |
| baidu/ERNIE-5.5-Flash-Preview | No disponible | No disponible | Referencia BF16 del maestro | Apache 2.0 | Hugging Face (modelo base) |
| Contenedor FP8 oficial (`ernie55-native-dspark.rad`) | No disponible | No disponible | KL 0,0934; top-1 92,39 % | Apache 2.0 | Radiance `.rad` |
| Variante IQ3R-S-H8 (mismo repo) | No disponible | No disponible | KL 0,0837; top-1 93,03 % | Apache 2.0 | Radiance `.rad` (129 GB) |

No se dispone de datos de modelos comparables de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: el contenedor `.rad` solo es utilizable con el runtime Radiance; no hay conversión a GGUF ni a safetensors documentada.
- Licencia: Apache 2.0, permite uso comercial, pero conviene verificar las condiciones del modelo base `baidu/ERNIE-5.5-Flash-Preview`.
- Idiomas: solo inglés y chino; el rendimiento en castellano no está documentado.
- Calibración parcial en la variante IQ3R-S: el 74,6 % de los expertos usó una Hessiana agrupada por capa, por lo que la calidad puede mejorar con un corpus mayor.
- Riesgo de alucinación: no evaluado en la información disponible; los benchmarks de tareas brillan por su ausencia.
- Métricas de calidad limitadas: solo KL y concordancia top-1 frente al maestro BF16 en 24 documentos; no hay evaluación de capacidades reales (razonamiento, código, matemáticas).
- Adopción muy baja: 64 descargas y 2 likes; es un artefacto comunitario sin validación externa.
- Requisitos de memoria elevados: 166 GB en la variante principal y 129 GB en la experimental, lo que restringe el despliegue a infraestructura de centro de datos.
- La model card advierte de que IQR-V4 y MXFP4 difieren entre sí con un KL medio de 0,094, mayor que el de cada uno frente a BF16, lo que indica que las cuantizaciones cometen errores distintos y no son intercambiables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gostar77/ernie-5.5-flash-iq8r-dspark-radiance
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
