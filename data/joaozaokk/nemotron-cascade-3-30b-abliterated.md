# JoaoZaokk/Nemotron-Cascade-3-30B-Abliterated

## Resumen

Nemotron-Cascade-3-30B-Abliterated es una publicacion no oficial de pesos derivados de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, un modelo de lenguaje de tipo mixtura de expertos (MoE) de aproximadamente 30.000 millones de parametros totales, segun se deduce de la nomenclatura del modelo base. La ficha corresponde a la variante publicada por el usuario JoaoZaokk en Hugging Face, que aplica una modificacion de tipo "abliterated" (supresion de la direccion de rechazo en los pesos) y organiza el resultado en subcarpetas de precision verificada.

El repositorio destaca por su enfoque de ingenieria de cuantizacion: incluye cuatro subcarpetas (`bf16/`, `fp8/`, `nvfp4/` y `mixed/`) con metricas medidas en un mismo conjunto de prompts de evaluacion de cuatro dominios, junto con ficheros `quant_manifest.json` y `quant_report.json` que documentan la asignacion de precision capa por capa. El tamano total del repositorio es de 133,2 GB, lo que refleja que contiene simultaneamente varias representaciones del mismo modelo.

La relevancia actual del artefacto es doble: por un lado, ofrece una comparativa empirica de precision (BF16 frente a FP8, NVFP4 y mixta) con perplejidad, divergencia KL y tasa de coincidencia top-1; por otro, al ser una version "abliterated" y sin licencia declarada en el repositorio, plantea cuestiones importantes de trazabilidad legal y de comportamiento que conviene evaluar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixtura de expertos (MoE), inferida de la nomenclatura `A3B` del modelo base; detalles internos no disponibles |
| Parametros totales | Aproximadamente 30.000 millones (segun la nomenclatura `30B`; cifra exacta no disponible) |
| Parametros activos | Aproximadamente 3.000 millones (segun la nomenclatura `A3B`; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8 (E4M3), NVFP4 (grupo 16), mixta (BF16, FP8_E4M3, INT4 grupo 32, INT8, NVFP4 grupo 16); suelo estricto de 16, 8 y 4 bits sin capas de 3 bits ni ternarias |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tag del repositorio), organizados en subcarpetas `bf16/`, `fp8/`, `nvfp4/` y `mixed/` |

## Arquitectura y entrenamiento

El modelo base del que derivan estos pesos es `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, que por su nomenclatura corresponde a una arquitectura de mezcla de expertos con unos 30.000 millones de parametros totales y unos 3.000 millones activos por token. La model card del repositorio no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; toda esa informacion debe consultarse en la ficha del modelo original de NVIDIA, que no forma parte de la informacion disponible.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion y verificacion: el autor organiza el trabajo en un flujo "evaluar antes, cuantizar, evaluar despues, publicar", y reporta metricas medidas sobre un mismo conjunto de prompts reservados de cuatro dominios. La cuantizacion mixta asigna precision por capa: 216 capas en BF16 y 162 capas distribuidas entre FP8_E4M3, INT4 con grupo 32, INT8 y NVFP4 con grupo 16. Se impone un suelo estricto de 16, 8 y 4 bits, de modo que no existen capas de 3 bits ni ternarias. Cada subcarpeta incluye `quant_manifest.json` y `quant_report.json` para auditar la asignacion.

La modificacion "abliterated" consiste en una intervencion sobre los pesos orientada a eliminar la direccion de rechazo aprendida, de forma que el modelo tiende a no negarse a peticiones. La model card no detalla el metodo exacto, los datos utilizados para calcular la direccion ni el impacto medido sobre capacidades y seguridad.

## Capacidades

- Generacion de texto autoregresiva en el modelo base; el repositorio no documenta capacidades especificas verificadas tras la modificacion abliterated.
- Razonamiento, codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en el repositorio.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision o audio: no disponible.
- Capacidad destacada y verificada: inferencia en cuatro precisiones distintas con metricas de fidelidad respecto a BF16 (perplejidad, KLD y coincidencia top-1).

## Casos de uso

- Evaluacion de cuantizacion en produccion: el repositorio permite comparar directamente BF16, FP8, NVFP4 y mixta sobre el mismo modelo y los mismos prompts, usando perplejidad, KLD y coincidencia top-1 como criterios para elegir la precision que mejor equilibra tamano en disco y fidelidad.
- Despliegue con restricciones de memoria: la subcarpeta `nvfp4/` ocupa 18,79 GB frente a los 63,17 GB de `bf16/`, lo que permite servir el modelo en GPUs con menos VRAM a cambio de una coincidencia top-1 del 81,16 % y un KLD de 0,195644.
- Servicio de inferencia de alta fidelidad: la subcarpeta `fp8/` reduce el tamano a 32,35 GB manteniendo un KLD de 0,029055 y una coincidencia top-1 del 92,14 %, adecuada para entornos con GPUs de 40-80 GB donde se prioriza la calidad.
- Investigacion sobre alineacion y rechazo: la variante abliterated permite estudiar el comportamiento de un MoE de 30B sin la direccion de rechazo, por ejemplo para analizar tasas de cumplimiento de peticiones sensibles en entornos controlados de laboratorio.
- Auditoria de artefactos de cuantizacion: los ficheros `quant_manifest.json` y `quant_report.json` sirven para reproducir y verificar la asignacion de precision capa por capa en pipelines internos de validacion.
- Experimentacion con modelos MoE de gran tamano en un unico nodo: con 18,79 GB en NVFP4, el modelo puede cargarse en una GPU de 24 GB o en dos GPUs de 16 GB, lo que facilita pruebas de concepto sin infraestructura de centro de datos.
- Generacion de texto generalista en entornos no comerciales: al no haber licencia declarada, su uso queda restringido a investigacion y evaluacion interna hasta aclarar los terminos heredados del modelo base.

## Benchmarks y rendimiento

La model card proporciona una comparativa de precision medida sobre el mismo conjunto de prompts reservados de cuatro dominios. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

| Subcarpeta | Precision | Tamano (GB) | PPL | KLD vs BF16 | Coincidencia top-1 (%) | Tokens/s generados | Desglose por capas |
|---|---|---:|---:|---:|---:|---:|---|
| `bf16/` | BF16 (referencia) | 63,17 | 6,8266 | 0,000000 | 100,00 | 54,63 | Todo BF16 |
| `fp8/` | FP8 | 32,35 | 6,8783 | 0,029055 | 92,14 | 55,83 | BF16=216, FP8_E4M3=162 |
| `nvfp4/` | NVFP4 | 18,79 | 7,4617 | 0,195644 | 81,16 | 53,81 | BF16=216, NVFP4_g16=162 |
| `mixed/` | Mixta | 18,86 | 7,8988 | 0,322031 | 74,69 | 54,69 | BF16=216, FP8_E4M3=3, INT4_g32=11, INT8=16, NVFP4_g16=132 |

El rendimiento en tokens por segundo es practicamente identico entre las cuatro variantes (53,81 a 55,83 tok/s), lo que sugiere que la cuantizacion no penaliza el throughput en el entorno de medida del autor. La degradacion de calidad es monotona con la reduccion de bits: FP8 pierde un 7,86 % de coincidencia top-1, NVFP4 un 18,84 % y la mixta un 25,31 %. No se especifica el hardware, el framework de inferencia ni la longitud de los prompts empleados.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 63 GB en BF16, unos 32 GB en FP8, unos 19 GB en NVFP4 y unos 19 GB en mixta, sin contar el espacio de activaciones y la cache KV, que dependen de la longitud de contexto (no disponible).
- GPUs recomendadas: para BF16, H100 de 80 GB o A100 de 80 GB; para FP8, H100, L40S de 48 GB o A100 de 40 GB con margen ajustado; para NVFP4, GPUs con soporte nativo de FP4 como Blackwell (B200, RTX 5090) o, en su defecto, GPUs de 24 GB con kernels compatibles.
- Cabe en GPU de consumo: si, la variante NVFP4 (18,79 GB) y la mixta (18,86 GB) caben en GPUs de 24 GB como la RTX 4090 o la RTX 5090, siempre que el framework de inferencia soporte los formatos NVFP4 e INT8/INT4 empleados.
- Opciones de despliegue: vLLM, TensorRT-LLM y SGLang son las opciones naturales para los formatos FP8 y NVFP4; llama.cpp y Ollama requeririan conversion previa a GGUF y no aprovecharian los formatos nativos del repositorio. Las subcarpetas contienen safetensors, por lo que la carga directa con Transformers es posible si el modelo base es compatible.
- Latencia y throughput estimados: el autor reporta 53,81 a 55,83 tokens por segundo en generacion, sin especificar GPU ni framework. La latencia por token no esta disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base sin abliterar ni de otros MoE de 30B con los que comparar en la informacion proporcionada. La comparativa interna entre precisiones del mismo repositorio se incluye en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Cascade-3-30B-Abliterated (este) | ~30B totales, ~3B activos | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (base) | ~30B totales, ~3B activos | No disponible | No disponible en esta informacion | Hugging Face (referenciado en la model card) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La modificacion abliterated elimina o reduce la direccion de rechazo, por lo que el modelo puede cumplir peticiones daninas o inapropiadas que el modelo base rechazaria. No se reportan evaluaciones de seguridad posteriores a la modificacion.
- No se documenta el impacto de la abliteracion sobre capacidades: no hay datos de MMLU, HumanEval, GSM8K ni de tasas de alucinacion antes y despues.
- La licencia no esta declarada en el repositorio. Al derivar de un modelo de NVIDIA, los terminos aplicables son los del modelo base, que deben verificarse antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (22 de diciembre de 2026), por lo que no existe validacion comunitaria ni reproduccion independiente de las metricas reportadas.
- Las metricas de cuantizacion se midieron sobre un conjunto de prompts de cuatro dominios no descrito en detalle; no son extrapolables a todos los dominios de uso.
- La variante mixta presenta la mayor degradacion (KLD 0,322031, coincidencia top-1 del 74,69 %) con un tamano practicamente identico a NVFP4 (18,86 frente a 18,79 GB), por lo que no ofrece ventaja evidente frente a esta ultima.
- La longitud de contexto y los idiomas soportados no estan disponibles, lo que impide planificar despliegues con requisitos de ventana larga o multilingues.
- El tamano del repositorio (133,2 GB) obliga a descargar las cuatro variantes completas salvo que se use descarga selectiva de subcarpetas.
- La model card no detalla el metodo de abliteracion ni los datos empleados para calcular la direccion eliminada, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JoaoZaokk/Nemotron-Cascade-3-30B-Abliterated
- Modelo base referenciado en la model card: `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (sin URL directa en la informacion proporcionada)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
