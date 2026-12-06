# Chungulus/Qwen4-35B-A3B-Uncensored-GPTQ-INT4-G128

## Resumen

Qwen4-35B-A3B-Uncensored-GPTQ-INT4-G128 es una cuantizacion de 4 bits en formato GPTQ (group size 128) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado "uncensored" de la familia Qwen4 con arquitectura MoE (Mixture of Experts). Lo publica el usuario Chungulus en Hugging Face con licencia Apache 2.0 y pipeline declarado image-text-to-text, lo que indica que conserva la torre de vision del modelo original. El objetivo de la publicacion es reducir el peso del checkpoint original para hacer viable su despliegue en GPUs con menos VRAM, manteniendo el comportamiento del modelo padre.

El nombre comercial sugiere 35.000 millones de parametros totales con 3.000 millones activos por token (patron A3B habitual en los MoE de Qwen), pero el inventario real de safetensors del repositorio declara 56.823.261.843 parametros, una discrepancia que conviene tener en cuenta al planificar el despliegue. El repositorio ocupa 64,1 GB, coherente con un checkpoint multimodal cuantizado a 4 bits que incluye torre de vision y pesos en precision mixta para capas sensibles.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantizacion GPTQ con calibracion declarada (128 secuencias de 2.048 tokens de WikiText); por otro, advierte de que el modelo no tiene descargas ni likes en el momento de la consulta y de que su model card es extremadamente escueta, por lo que muchas especificaciones deben marcarse como no disponibles. Para produccion se recomienda validar el checkpoint contra el modelo padre antes de confiar en el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), derivada de Qwen4; detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B-A3B, discrepancia no aclarada por el autor |
| Parametros activos | 3.000 millones segun el nombre del modelo (A3B); no verificado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 con group size 128 (G128); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion GPTQ, libreria gptqmodel) |

## Arquitectura y entrenamiento

El modelo es una conversion GPTQ-INT4-G128 del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, fijado en la revision `5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff`. La cuantizacion se realizo en un entorno Colab con CUDA y se calibro con 128 secuencias de 2.048 tokens extraidas de WikiText, un conjunto de calibracion pequeno y de dominio generico que puede penalizar la fidelidad en tareas de codigo, matematicas o vision respecto a calibraciones mas diversas. El autor declara haber verificado la configuracion del modelo, el inventario de tensores y las sumas de comprobacion de la subida.

La arquitectura subyacente es un transformer con mezcla de expertos y capacidad multimodal (torre de vision mas proyector hacia el modelo de lenguaje), segun el pipeline image-text-to-text y la referencia a un `qwen4_vision_runtime.py`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo padre aplico RLHF, DPO u otras tecnicas de alineacion. El caracter "uncensored" del modelo base implica, por convencion en la comunidad, la eliminacion o reduccion de capas de rechazo, pero no se documenta el metodo concreto.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Qwen4 base.
- Procesamiento de imagenes y texto combinados (image-text-to-text): la torre de vision se carga mediante el runtime incluido `qwen4_vision_runtime.py` con GPTQModel 7.15.
- Razonamiento y respuesta a instrucciones, en la medida en que el modelo padre los soporte; no hay evaluacion publicada de esta cuantizacion.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo original declinaria, segun la intencion declarada del modelo base.
- Soporte de tool calling, function calling y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; el autor no declara lista de idiomas.

## Casos de uso

- Despliegue de un MoE multimodal en GPUs de 48 GB: la cuantizacion INT4 reduce el checkpoint a 64,1 GB en disco, lo que permite cargarlo en una A6000 o L40S con offload parcial, algo inviable con el padre en BF16.
- Prototipado de asistentes vision-lenguaje: el pipeline image-text-to-text permite construir demos de descripcion de imagenes, VQA o extraccion de informacion de documentos usando el runtime incluido y GPTQModel 7.15.
- Investigacion sobre cuantizacion: sirve como caso de estudio de como afecta una calibracion con WikiText a un MoE multimodal, comparando salidas contra el modelo padre en tareas de codigo y vision.
- Generacion de contenido sin filtros en entornos controlados: para equipos que necesitan estudiar el comportamiento de modelos sin capas de rechazo en tareas creativas o de analisis de texto sensible, con las salvaguardas externas que el equipo implemente.
- Experimentacion con arquitecturas MoE: los 3.000 millones de parametros activos (segun el nombre) permiten iterar con coste de computo por token relativamente bajo frente a un denso de 35B.
- Fine-tuning ligero o evaluacion comparativa: al estar en formato safetensors compatible con GPTQModel, puede integrarse en pipelines de evaluacion automatizada junto al modelo padre para medir la degradacion por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 64,1 GB en disco; en inferencia se necesita espacio adicional para cache KV y activaciones. Con 4 bits y group size 128, una estimacion conservadora es de 40-48 GB de VRAM para los pesos, mas la cache KV segun contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU con A6000/L40S. En GPUs de 48 GB puede requerir offload de capas a CPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin offload agresivo a RAM, lo que degradaria mucho la latencia. No se recomienda para uso consumer.
- Opciones de despliegue: GPTQModel 7.15 (requerido por el autor para la torre de vision), y potencialmente vLLM o TGI si soportan el formato GPTQ de este checkpoint; llama.cpp y Ollama no estan confirmados para este formato y arquitectura.
- Latencia y throughput: no disponibles; al ser un MoE con 3B activos, el throughput por token deberia ser superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-Uncensored-GPTQ-INT4-G128 | 56,8B declarados (nombre 35B-A3B) | no disponible | GPTQ INT4 G128 | Apache 2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (padre) | 35B-A3B segun nombre | no disponible | BF16 (presumiblemente) | Apache 2.0 | Hugging Face |
| Modelos Qwen4 oficiales de tamano similar | no disponible | no disponible | varias | Apache 2.0 (segun familia) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Model card extremadamente escueta: no se documentan contexto, idiomas, datos de entrenamiento ni evaluaciones; muchas especificaciones quedan como no disponibles.
- Discrepancia de parametros: el nombre indica 35B-A3B pero safetensors declara 56,8B; conviene verificar el checkpoint antes de planificar VRAM.
- Calibracion limitada: 128 secuencias de WikiText es un conjunto pequeno y de dominio general, lo que puede degradar tareas de codigo, matematicas y vision respecto al padre.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion a 4 bits puede amplificarlo en tareas de razonamiento largo.
- Comportamiento "uncensored": menor rechazo ante contenido sensible, lo que exige salvaguardas externas y revision de cumplimiento antes de cualquier despliegue publico.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a `LICENSE` para los terminos de redistribucion; conviene revisar tambien la licencia del modelo padre.
- Sin comunidad ni validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de que el checkpoint funcione correctamente mas alla de la verificacion de checksums del autor.
- Compatibilidad de runtime: requiere GPTQModel 7.15 y el script `qwen4_vision_runtime.py` incluido; otros runners pueden no cargar la torre de vision correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-GPTQ-INT4-G128
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision fijada del padre: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- Libreria GPTQModel: https://github.com/ModelCloud/GPTQModel
