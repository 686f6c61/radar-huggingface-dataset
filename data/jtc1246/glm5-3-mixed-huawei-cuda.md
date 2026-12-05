# jtc1246/glm5.3-mixed-huawei-cuda

## Resumen

GLM-5.3 mixed Huawei/CUDA es un conjunto de pesos cuantizados del modelo GLM-5.3 de Z.ai (zai-org), redistribuido por el usuario jtc1246 para un motor de inferencia híbrido muy específico. No se trata de un modelo nuevo ni de un ajuste fino: es una conversión binaria de los pesos oficiales pensada para ejecutarse en una combinación de hardware poco habitual, una GPU RTX 6000D (CUDA) junto con ocho aceleradores Ascend 310P (NPU Huawei).

La relevancia de este repositorio es fundamentalmente de ingeniería de despliegue. El autor separa el trabajo en dos mitades: los 75 layers MoE (cada uno con 256 expertos enrutados) se almacenan en int4 simétrico con grupo de 128 tomados de una cuantización GPTQ previa, mientras que las partes no expertas (atención, shared, dense, embeddings y cabeza de salida) van en q4_K de ggml para la ruta CUDA, con embeddings y lm_head en fp16. El resultado es un repo de 387,4 GB que solo tiene sentido junto al motor propietario del autor.

Se publica bajo la licencia glm-5.3 (etiquetada como "other"), heredada del modelo base, y no incluye tokenizador ni plantilla de chat: hay que descargarlos por separado. La ficha técnica del modelo original (parámetros totales, contexto, benchmarks) no se detalla en la información disponible de este repositorio, por lo que varios campos quedan como "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 75 capas MoE con 256 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MoE: int4 simétrico g128 (packed i32 + escala bf16); no expertos CUDA: q4_K ggml; embed/lm_head: fp16; norms/gate/indexer: f32/fp8 |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3 (etiqueta "other", enlace a LICENSE del modelo base) |
| Formato de pesos | Binario propietario del motor (`.bin` para NPU, ggml q4_K para CUDA); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 es un transformer con mezcla de expertos. Este repositorio no entrena nada: transforma los pesos oficiales en un layout binario que el motor `glm5.3-mixed` lee directamente. La parte NPU contiene 75 ficheros `layer_03..77.bin`, uno por capa MoE, cada uno con los 256 expertos enrutados empaquetados en orden fijo: primero los `weight_packed` de gate, up y down, después los `weight_scale` correspondientes, y dentro de cada segmento los expertos de 0 a 255 en secuencia plana.

La parte CUDA agrupa nueve ficheros con las componentes no expertas. La atención, las capas shared y dense se cuantizaron a q4_K mediante libggml-base.so (compilación de llama.cpp `b80ec40d`) a partir de los valores FP8 originales del modelo oficial. Los embeddings y la cabeza de salida pasaron de bf16 a fp16 sin pérdida apreciable (el autor documenta un error de redondeo en valores subnormales de como máximo 2,98e-8). Los tensores de normalización, gate e indexer se conservan en f32 o fp8 sin tocar. Toda la generación es reproducible de forma determinista: el manifiesto incluye el sha256 de los 84 ficheros y el log registra cada segmento de bytes de entrada utilizado.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base GLM-5.3, aunque este repositorio no documenta evaluaciones propias.
- Capacidades de código y matemáticas: presumibles del modelo base, sin datos verificables en esta información.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible en este repositorio.

## Casos de uso

- Despliegue en clústeres con Ascend 310P: el repositorio está pensado para quien ya dispone de ocho 310P y quiere repartir los expertos MoE entre NPUs mientras la GPU se encarga de la atención. Es el escenario para el que se construyó el formato.
- Investigación en inferencia híbrida NPU+GPU: sirve como material de referencia para estudiar cómo se distribuye un MoE grande entre dos tipos de acelerador y cómo afecta el particionado a la latencia.
- Reproducción de cuantizaciones: el manifiesto y el log permiten verificar byte a byte que la conversión desde GPTQ int4 y FP8 es fiel, útil para auditar pipelines de cuantización.
- Servicio interno de generación de texto en hardware Huawei: si la organización ya opera Ascend 310P por motivos de suministro o coste, este repo evita reescribir el motor desde cero.
- Benchmarking de q4_K frente a int4 GPTQ: comparar la ruta CUDA (q4_K) con la ruta NPU (int4 g128) sobre el mismo modelo base permite medir el impacto de cada esquema de cuantización.
- Archivado y espejo de pesos: el formato binario con hashes verificables sirve como copia de referencia para reconstruir el modelo en caso de que los repositorios origen desaparezcan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 387,4 GB en disco; la inferencia requiere mantener en memoria los expertos activos y las partes no expertas, pero el autor no publica cifras de memoria en uso.
- GPU: RTX 6000D para la ruta CUDA, según el diseño del motor.
- NPU: ocho Ascend 310P para los 75 ficheros de expertos.
- Consumer GPU: no cabe en GPUs de consumo convencionales; el diseño exige la combinación GPU+NPU descrita.
- Despliegue: exclusivamente mediante el motor `glm5.3-mixed` del autor; no es compatible con vLLM, llama.cpp estándar, TGI ni Ollama, ya que el formato binario es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jtc1246/glm5.3-mixed-huawei-cuda | no disponible | no disponible | int4 g128 + q4_K + fp16 | glm-5.3 | HF, formato propietario |
| zai-org/GLM-5.3 (base) | no disponible | no disponible | FP8 original | glm-5.3 | HF, pesos oficiales |
| bot-lab-21/GLM-5.3-Int4-Int8Mix-Pollard-GPTQ | no disponible | no disponible | int4/int8 GPTQ | no disponible | HF, formato GPTQ estándar |

## Limitaciones y advertencias

- Dependencia total del motor propietario del autor: sin `glm5.3-mixed` los pesos no se pueden cargar en herramientas estándar.
- Falta el tokenizador y la plantilla de chat en el repo; hay que descargarlos de un tercer repositorio (bot-lab-21) y colocarlos en una ruta concreta, lo que añade un punto de fallo.
- El repositorio no documenta sesgos, tasas de alucinación ni comportamiento multilingüe; cualquier evaluación de calidad debe hacerse sobre el modelo base.
- La licencia "other" con nombre glm-5.3 obliga a revisar el LICENSE del modelo base antes de cualquier uso comercial; no se garantiza permiso de redistribución del formato derivado.
- Riesgo de obsolescencia: el formato binario está atado a un commit concreto del motor (`38e6a980...`); actualizaciones del motor pueden romper la compatibilidad.
- Cero descargas y cero likes en el momento de la consulta: sin comunidad que valide el funcionamiento en producción.
- El tamaño de 387,4 GB y la necesidad de hardware Ascend hacen inviable su uso fuera de entornos con infraestructura Huawei específica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jtc1246/glm5.3-mixed-huawei-cuda
- Motor de inferencia: https://github.com/jtc1246/glm5.3-mixed
- Documentación del formato local: https://github.com/jtc1246/glm5.3-mixed/blob/main/docs/local_format.md
- Commit del motor usado para generar los pesos: https://github.com/jtc1246/glm5.3-mixed/tree/38e6a980baf8bfd1a5f2b3f6c869bc7c072e4775
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3/blob/main/LICENSE
- Cuantización GPTQ de origen: https://huggingface.co/bot-lab-21/GLM-5.3-Int4-Int8Mix-Pollard-GPTQ
- tokenizer.json: https://huggingface.co/bot-lab-21/GLM-5.3-Int4-Int8Mix-Pollard-GPTQ/resolve/main/tokenizer.json
- chat_template.jinja: https://huggingface.co/bot-lab-21/GLM-5.3-Int4-Int8Mix-Pollard-GPTQ/resolve/main/chat_template.jinja
