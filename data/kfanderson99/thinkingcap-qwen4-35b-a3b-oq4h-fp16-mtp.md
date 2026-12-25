# kfanderson99/ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp es una release cuantizada en formato MLX del fine-tune ThinkingCap-Qwen4-35B-A3B, que a su vez deriva del modelo base Qwen/Qwen4-35B-A3B. La publica el usuario kfanderson99 y esta orientada especificamente a equipos Apple Silicon con chips M1 y M2, donde MLX aprovecha la memoria unificada y los kernels propios de la plataforma. El identificador del modelo indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, si bien la model card no detalla la arquitectura interna.

La pieza diferencial es la codificacion oQ4h, un esquema de cuantizacion de aproximadamente 4 bits que mejora la colocacion de pesos frente a cuantizaciones de 4 bits anteriores y, segun el autor, ofrece mayor precision con una huella de memoria similar. Ademas, las cabezas de prediccion multi-token (MTP) se mantienen en FP16 completo para no degradar la decodificacion especulativa por la perdida de las 4 bits. El paquete completo ocupa 35,3 GB en disco.

Su relevancia practica esta en permitir ejecutar un modelo de ese tamano en Macs de 32 GB o superiores con un despliegue listo para MLX y una API compatible con OpenAI mediante `mlx_lm.server`. Existe una variante hermana en oQ3.5h (31,95 GB) para equipos con memoria mas ajustada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE segun el identificador (35B-A3B); detalles arquitectonicos no disponibles |
| Parametros totales | 35.000 millones (según el nombre del modelo) |
| Parametros activos | 3.000 millones (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4h (~4 bits) en pesos del modelo; cabezas MTP en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX cuantizado (no safetensors ni GGUF) |

Tamaño total del repositorio: 35,3 GB.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B y el fine-tune intermedio es bottlecapai/ThinkingCap-Qwen4-35B-A3B. El identificador 35B-A3B apunta a una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, pero la model card no especifica numero de expertos, dimension de embedding, mecanismo de atencion ni datos de entrenamiento del fine-tune.

La contribucion tecnica de esta release es exclusivamente de cuantizacion e infraestructura: aplica el nuevo encoding oQ4h a los pesos manteniendo las cabezas de prediccion multi-token (MTP) en FP16, de modo que la decodificacion draft/verify conserve calidad. El autor indica que la colocacion de pesos de oQ4h mejora la precision respecto a cuantizaciones de 4 bits previas con un consumo de memoria comparable, y que el layout de memoria y los kernels estan ajustados a Apple Silicon M1/M2 bajo MLX. No se documentan datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`.
- Razonamiento y modo "thinking" segun la denominacion ThinkingCap del fine-tune; la model card no describe el mecanismo con detalle.
- Decodificacion especulativa mediante cabezas MTP en FP16, pensada para acelerar la inferencia con verificacion de borradores.
- Ejecucion local en Apple Silicon con MLX y servidor con endpoint compatible con OpenAI.
- Codigo, matematicas, tool calling, capacidades de agente y soporte multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de desarrollo en Mac local: servir el modelo con `mlx_lm.server` y consumirlo desde un IDE o cliente compatible con OpenAI para autocompletado y generacion de codigo sin salida a la nube, aprovechando la cuantizacion oQ4h para caber en 32 GB de memoria unificada.
- Razonamiento y analisis de documentos largos en portatil: con un modelo de 35B-A3B y solo 3B activos por token, la latencia por token queda contenida frente a un denso equivalente, lo que permite resumir y analizar textos largos en un MacBook M1/M2 Max.
- Prototipado de agentes multi-paso: el servidor MLX expone una API compatible con OpenAI, de modo que pipelines existentes de function calling se pueden redirigir al modelo local cambiando la URL base.
- Evaluacion comparativa de cuantizaciones: la existencia de la variante oQ3.5h (31,95 GB) permite medir la perdida de precision de oQ4h frente a oQ3.5h sobre las mismas tareas en el mismo hardware.
- Despliegue de bajo coste en entornos sin GPU NVIDIA: Macs M1/M2 como nodos de inferencia para tareas de texto en intranet, con licencia Apache 2.0 que facilita el uso comercial.
- Generacion de borradores acelerada: las cabezas MTP en FP16 permiten reducir el numero de pasos de decodificacion en tareas de generacion larga, como redaccion de texto o resumenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de perplejidad que comparen oQ4h con FP16 o con oQ3.5h.

## Requisitos de hardware

- Memoria: el repositorio ocupa 35,3 GB en disco; en memoria unificada de un Mac hace falta margen para el modelo y la cache KV, por lo que es recomendable un equipo con 48 GB o mas y exigible al menos 32 GB libres en el mejor de los casos.
- GPU recomendadas: Apple Silicon M1/M2 (Pro, Max o Ultra segun memoria disponible), que son el objetivo declarado de la cuantizacion. En sobremesa con NVIDIA no es el formato nativo: habria que convertirlo o usar los pesos base en otro formato.
- Consumidor: el modelo en oQ4h no cabe en Macs de 16 GB; para esas maquinas el autor apunta a la variante oQ3.5h (31,95 GB), que tambien requiere mas de 16 GB de memoria disponible.
- Despliegue: MLX (`mlx-lm`) con `mlx_lm.generate` o `mlx_lm.server` para una API compatible con OpenAI. No hay artefactos GGUF, por lo que llama.cpp, Ollama y TGI no son rutas directas sin conversion.
- Latencia y throughput: no disponibles; la model card solo afirma que las cabezas MTP en FP16 preservan la calidad de la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp (este) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | MLX, 35,3 GB |
| ThinkingCap-Qwen4-35B-A3B-oQ3.5h-fp16-mtp (oQ3.5h) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | MLX, 31,95 GB |
| ThinkingCap-Qwen4-35B-A3B (bottlecapai, fine-tune sin cuantizar) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La diferencia entre las dos variantes de la familia esta en la precision: oQ4h prioriza accuracy y oQ3.5h prioriza huella de memoria. No hay datos de rendimiento que permitan cuantificar esa diferencia.

## Limitaciones y advertencias

- Dependencia de plataforma: es un formato MLX optimizado para M1/M2; no es portable directamente a llama.cpp, Ollama, vLLM ni TGI sin reconversion.
- Huella de 35,3 GB: no cabe en maquinas de 16 GB de memoria unificada.
- La cuantizacion a ~4 bits introduce perdida de precision frente a FP16; el autor solo la describe cualitativamente.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible; se heredan del modelo base y del fine-tune.
- Idiomas y longitud de contexto: no disponibles; no se puede asumir un contexto concreto para planificacion de produccion.
- Popularidad y soporte comunitario nulos: 0 descargas y 0 likes en el momento de la consulta, publicado por un autor individual, lo que reduce la probabilidad de mantenimiento y de verificacion independiente.
- La model card no incluye evaluaciones de seguridad, uso dual ni limites de aplicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kfanderson99/ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp
- Archivos del repositorio: https://huggingface.co/kfanderson99/ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp/tree/main
- Variante oQ3.5h: https://huggingface.co/kfanderson99/ThinkingCap-Qwen4-35B-A3B-oQ3.5h-fp16-mtp
- Fine-tune intermedio: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- MLX: https://github.com/ml-explore/mlx
