# mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit es una conversion comunitaria, realizada por mlx-community, del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B en formato MLX con cuantizacion de 4 bits, pensada para ejecutarse en Apple Silicon. El modelo original es un transformer de tipo mixture-of-experts (MoE) con arquitectura `nemotron_h`, 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica el propio nombre del checkpoint.

La relevancia de esta version radica en que reduce el peso del checkpoint original en BF16 a cuatro shards que suman 17,78 GB, lo que permite ejecutar un modelo MoE de 30B en equipos Mac con memoria unificada, usando MLX-LM como runtime. La cuantizacion es afin de 4 bits con tamano de grupo 64, manteniendo en coma flotante los parametros de enrutamiento, normalizacion, convolucion y estado recurrente.

El modelo base soporta respuestas directas y modo de razonamiento (thinking) mediante la plantilla de chat original, y esta orientado a generacion de texto y conversacion. La licencia del modelo original es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (`nemotron_h`) |
| Parametros totales | 30B (segun nombre del checkpoint; recuento no verificado) |
| Parametros activos | 3B (segun nombre del checkpoint; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (escala y offset en BF16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (formato MLX), 4 shards, 17,78 GB en total |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de tipo mixture-of-experts denominada `nemotron_h` en la implementacion de MLX-LM, con 30B de parametros totales y 3B activos por token. La model card de la conversion no detalla la composicion interna de la arquitectura ni los datos de entrenamiento del modelo original; esa informacion debe consultarse en la model card de NVIDIA. Tampoco se indica si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La innovacion tecnica de esta version concreta es la cuantizacion: se aplico cuantizacion afin de 4 bits con grupo de 64 sobre el checkpoint BF16 original (revision `69f8b67`), almacenando una escala y un offset en BF16 por grupo. Los parametros de enrutamiento (routing), normalizacion, convolucion y estado recurrente se mantienen en su precision original en coma flotante, lo que preserva la estabilidad del enrutamiento MoE y de los mecanismos recurrentes. La conversion se realizo con MLX-LM 0.32.2 y MLX 0.33.0, y el modelo se recargo y probo en ambos modos de chat con la implementacion `nemotron_h` integrada en MLX-LM.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la plantilla de chat del modelo original.
- Modo de razonamiento (thinking) activable o desactivable desde la configuracion de la plantilla de chat (`enable_thinking`).
- Respuestas directas sin razonamiento explicito cuando se desactiva el modo thinking.
- Arquitectura MoE con 3B de parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 30B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en Apple Silicon con MLX-LM y mantener conversaciones multi-turno mediante `mlx_lm.chat`, con un limite de tokens configurable que incluye el razonamiento cuando el modo thinking esta activo.
- Razonamiento con presupuesto de tokens controlado: al poder desactivar el modo thinking, es adecuado para tareas donde se prioriza latencia y respuestas concisas, como clasificacion o extraccion de datos, y para tareas donde se necesita razonamiento extendido con un limite explicito de tokens.
- Prototipado de aplicaciones de IA en desarrollo local: permite probar un modelo de 30B MoE en un portatil Apple sin depender de GPU dedicada ni de servicios en la nube, gracias a los 17,78 GB del checkpoint cuantizado.
- Evaluacion de calidad tras cuantizacion: util para comparar las respuestas del modelo 4-bit frente al checkpoint BF16 original en tareas concretas antes de decidir su uso en produccion, tal como advierte la propia model card.
- Generacion de texto por lotes en pipelines locales: mediante `mlx_lm.generate` con temperatura 0 y limite de tokens, se puede integrar en scripts de procesamiento de texto en entornos Apple Silicon.
- Experimentacion con arquitecturas MoE y modos de razonamiento: investigadores pueden estudiar el comportamiento del enrutamiento y del modo thinking en un MoE de 30B/3B activos sin necesidad de infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la conversion remite a la model card del modelo original de NVIDIA para las evaluaciones upstream.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint cuantizado ocupa 17,78 GB en disco; la inferencia requiere memoria unificada adicional para el contexto y el estado recurrente, por lo que se recomienda al menos 24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada (series M con 24 GB o mas); no esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU consumer: si, en Mac con chip Apple Silicon de gama alta (M-series Pro/Max/Ultra) con memoria unificada suficiente; no aplica a GPU consumer NVIDIA en este formato.
- Opciones de despliegue: MLX-LM 0.32.2 (version probada) sobre MLX 0.33.0, con los comandos `mlx_lm.generate` y `mlx_lm.chat`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit | 30B totales / 3B activos (segun nombre) | no disponible | MLX 4-bit safetensors | OpenMDW 1.1 | Hugging Face (mlx-community) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos (segun nombre) | no disponible | BF16 (safetensors) | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Otras alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente al checkpoint BF16 original de NVIDIA: misma arquitectura y licencia, pero con pesos en precision completa y sin la reduccion a 17,78 GB que ofrece la version MLX 4-bit. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede alterar las predicciones y las respuestas finales; la model card recomienda verificar los resultados en las tareas objetivo antes de confiar en ellos.
- El recuento de parametros (30B totales, 3B activos) procede del nombre del checkpoint y no esta verificado.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia OpenMDW 1.1 impone condiciones especificas para uso comercial; debe revisarse el texto completo en el enlace de la licencia antes de usarlo en produccion.
- Es una conversion comunitaria no oficial de NVIDIA; para usos criticos conviene contrastar con el checkpoint original y su model card.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no es directamente desplegable en ecosistemas CUDA sin reconversion.
- El limite de tokens en modo chat incluye los tokens de razonamiento, por lo que presupuestos bajos pueden truncar la respuesta final si el modo thinking esta activo.

## Enlaces

- Hugging Face (conversion MLX 4-bit): https://huggingface.co/mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revision del checkpoint BF16 usado en la conversion: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
