# Harsha001/Spark-X2.6-4B-ROCmFPX

## Resumen

Spark-X2.6-4B-ROCmFPX es una cuantizacion del modelo base XHToken/Spark-X2.6-4B, un transformer de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) orientado a generacion de texto conversacional. El trabajo lo publica el usuario Harsha001, no el autor original del modelo, y su aportacion no es el modelo en si sino la conversion de los pesos a dos tipos de cuantizacion propios de ROCmFPX, un fork de llama.cpp centrado en tipos de bajo bit optimizados para AMD (Vulkan y HIP/ROCm).

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de cuantizacion de bajo bit con matriz de importancia (imatrix) medida sobre WikiText-2, con datos de perplejidad y divergencia KL frente al BF16 original. Por otro, advierte de una restriccion critica: estos ficheros GGUF solo cargan en el fork ROCmFPX y no funcionan en llama.cpp estandar, LM Studio ni Ollama. Ademas, el autor ha anunciado que eliminara los ficheros del repositorio en un plazo de una a dos semanas desde el 13 de diciembre de 2026, manteniendo el README como documentacion.

El modelo base esta etiquetado con la arquitectura `spark2_5`, soporta ingles y chino, y se distribuye bajo licencia Apache-2.0. El repositorio ocupa 7,0 GB e incluye dos ficheros: una cuantizacion de 8 bits (4,2 GB) y otra de 4 bits (2,8 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `spark2_5` (segun el identificador de arquitectura del fork ROCmFPX); detalles internos no disponibles |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits, 4,2 GB) y Q4_0_ROCMFP4 (4 bits, 2,8 GB); ambas con imatrix |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (solo compatible con el fork ROCmFPX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-4B mas alla del identificador `spark2_5` que emplea el fork ROCmFPX para cargarlo. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni si incorpora innovaciones como atencion lineal o mezcla de expertos. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si esta documentado con precision es el proceso de cuantizacion, que constituye la aportacion tecnica del repositorio. Se parte de un GGUF en BF16 generado con `convert_hf_to_gguf.py` de llama.cpp upstream (commit `f849095`); el fork ROCmFPX (commit `fb08d7c`) carga ese fichero tal cual porque su propio conversor aun no soporta la arquitectura `spark2_5`. A continuacion se calcula una matriz de importancia a partir de los pesos originales sobre 200 fragmentos del conjunto de entrenamiento de WikiText-2 (no del test), y se ejecuta `llama-quantize --imatrix` del fork, una pasada por cada tipo. La matriz de importancia y la referencia BF16 se calcularon sobre una copia en F32 del fichero BF16 para acelerar el proceso en CPU. Las mediciones de perplejidad y divergencia KL se hicieron en backend CPU.

## Capacidades

- Generacion de texto conversacional: el modelo base esta etiquetado como `conversational` y `text-generation`, con plantilla de chat propia.
- Modo de razonamiento (thinking): la plantilla de chat activa el modo thinking por defecto y puede desactivarse con `--chat-template-kwargs '{"enable_thinking": false}'`.
- Multilinguee limitado: ingles y chino.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con la infraestructura de inferencia de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; el pipeline declarado es exclusivamente de texto.

## Casos de uso

- Despliegue en hardware AMD con ROCm o Vulkan: el modelo esta pensado para ejecutarse en el fork ROCmFPX compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`, lo que lo hace adecuado para equipos con GPU integrada Strix Halo y otras configuraciones AMD donde llama.cpp estandar no aprovecha los tipos de bajo bit.
- Prototipado de asistentes conversacionales en ingles o chino: con 4,1 B de parametros y una cuantizacion de 4 bits de 2,8 GB, cabe en memoria unificada de equipos de gama media y permite iterar rapidamente sobre prompts y plantillas de chat.
- Evaluacion de tecnicas de cuantizacion: los datos de perplejidad, KLD y coincidencia de top-1 frente a BF16 permiten usar el repositorio como referencia para comparar tipos ROCmFPX con tipos estandar de llama.cpp en tareas de investigacion sobre compresion de modelos.
- Inferencia local en entornos con memoria limitada: la variante Q4_0_ROCMFP4 de 2,8 GB es la opcion para equipos donde el fichero de 8 bits (4,2 GB) no entra junto con el contexto y el resto del sistema.
- Servicio de generacion de texto con `llama-server`: el repositorio documenta el arranque con `llama-server -m ... -ngl 999 -fa on --jinja`, lo que permite exponer una API compatible con OpenAI para integraciones internas.
- Experimentacion con razonamiento explicito: al poder alternar el modo thinking mediante parametros de plantilla, sirve para comparar calidad de respuesta con y sin cadena de razonamiento en el mismo modelo.

## Benchmarks y rendimiento

Los unicos datos publicados son las mediciones de cuantizacion sobre WikiText-2 test (100 fragmentos de 512 tokens, backend CPU). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Modelo | PPL | KLD | Same top |
|---|---:|---:|---:|
| BF16 (original) | 23,0696 | 0 | 100% |
| Q8_0_ROCMFPX | 22,6619 | 0,0208 | 93,49% |
| Q4_0_ROCMFP4 | 22,4672 | 0,1267 | 84,72% |
| Q8_0 (estandar, solo comparacion) | 23,2565 | 0,0049 | 97,01% |
| Q4_K_M (estandar, solo comparacion) | 28,5549 | 0,2104 | 80,13% |

Interpretacion segun el autor: una perplejidad ligeramente inferior a la del original no implica mejor calidad; KLD y coincidencia de top-1 miden la fidelidad respecto a BF16. Con ese criterio, Q4_0_ROCMFP4 (KLD 0,1267) se acerca mas al original que Q4_K_M estandar (KLD 0,2104) con un tamano similar, mientras que Q8_0_ROCMFPX (KLD 0,0208) queda mas lejos que Q8_0 estandar (KLD 0,0049). Los cinco ficheros respondieron correctamente a una prueba de chat corta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2 GB para Q8_0_ROCMFPX y 2,8 GB para Q4_0_ROCMFP4, sin contar el contexto ni el overhead del runtime.
- GPU recomendadas: el repositorio esta orientado a AMD, con compilacion HIP para `gfx1151` (Strix Halo) o backend Vulkan. No se documentan requisitos para NVIDIA.
- GPU de consumo: si, la variante de 4 bits cabe en equipos con memoria unificada o GPU de gama media; la de 8 bits requiere algo mas de margen. No se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: exclusivamente el fork ROCmFPX (`llama-server`). No funciona en llama.cpp estandar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles. Las mediciones publicadas se hicieron en CPU y solo cubren calidad, no velocidad.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada. La unica comparacion posible es interna, entre los tipos de cuantizacion del propio repositorio y sus equivalentes estandar de llama.cpp, ya recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | KLD vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B Q8_0_ROCMFPX | 4,1 B | no disponible | 0,0208 | Apache-2.0 | Solo fork ROCmFPX |
| Spark-X2.6-4B Q4_0_ROCMFP4 | 4,1 B | no disponible | 0,1267 | Apache-2.0 | Solo fork ROCmFPX |
| Spark-X2.6-4B Q8_0 estandar | 4,1 B | no disponible | 0,0049 | Apache-2.0 | llama.cpp estandar |
| Spark-X2.6-4B Q4_K_M estandar | 4,1 B | no disponible | 0,2104 | Apache-2.0 | llama.cpp estandar |

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en el fork ROCmFPX. Cualquier intento de usarlos con llama.cpp estandar, LM Studio u Ollama fallara porque esos runtimes no reconocen los tipos ROCMFPX.
- Eliminacion anunciada: el autor indica que los ficheros se borraran en una o dos semanas desde el 13 de diciembre de 2026; el repositorio y el README se mantendran como documentacion. Quien necesite los pesos debe descargarlos antes.
- Fidelidad de la cuantizacion: Q8_0_ROCMFPX queda mas lejos del BF16 original que Q8_0 estandar segun KLD (0,0208 frente a 0,0049) y coincidencia de top-1 (93,49% frente a 97,01%). La ventaja de ROCmFP4 se da en el regimen de 4 bits, no en el de 8.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Datos de evaluacion limitados: las mediciones se hicieron en CPU sobre WikiText-2 y una prueba de chat corta. No hay benchmarks de tareas, ni datos de latencia o throughput, ni evaluacion de sesgos o alucinacion.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada; como en cualquier modelo de 4 B, cabe esperar tasas de error superiores a las de modelos mayores en tareas de razonamiento complejo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el credito del modelo corresponde a XHToken; el repositorio es una cuantizacion de terceros.
- Contexto desconocido: al no publicarse la longitud de contexto, no es posible planificar cargas de trabajo con ventanas largas sin verificacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Spark-X2.6-4B-ROCmFPX
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
