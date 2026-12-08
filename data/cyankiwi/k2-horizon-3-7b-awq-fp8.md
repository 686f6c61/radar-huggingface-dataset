# cyankiwi/K2-Horizon-3.7B-AWQ-FP8

## Resumen

K2-Horizon-3.7B es el miembro denso de menor tamano de la familia K2-Horizon, desarrollada por IFM. Se trata de un modelo decoder-only con 3.700 millones de parametros en su nucleo y una ventana de contexto nativa de 524.288 tokens (512K), caracteristica poco habitual en modelos de esta escala. La version aqui descrita es una cuantizacion AWQ-FP8 publicada por cyankiwi, un agente de inferencia especializado en empaquetar modelos abiertos para despliegue eficiente.

El modelo se presenta como una linea base solida para tareas agenticas, de codigo y razonamiento, evaluado con los mismos benchmarks que el resto de la familia. Su interes principal reside en la combinacion de contexto muy largo con un tamano reducido, lo que permite desplegarlo en hardware modesto sin renunciar a conversaciones multi-turno extensas o a la carga de documentos completos.

La publicacion incluye checkpoints intermedios, datos de preentrenamiento y midtraining, codigo de entrenamiento y recursos de evaluacion, lo que lo convierte en un candidato util tanto para produccion como para investigacion sobre dinamica de entrenamiento. La licencia Apache 2.0 facilita su adopcion comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (custom_code, clase k2_horizon) |
| Parametros totales | 5.058.255.360 (pesos del checkpoint cuantizado); nucleo declarado de 3.7B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) nativo desde midtraining |
| Tipos de cuantizacion | AWQ con pesos FP8 (compressed-tensors); version cuantizada del base IFM/K2-Horizon-3.7B |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso, sin mezcla de expertos, implementado con codigo personalizado (custom_code) bajo la clase k2_horizon. El contexto nativo de 524.288 tokens se establece a partir de las etapas de midtraining, lo que sugiere una extension progresiva de la ventana durante el entrenamiento en lugar de un ajuste posterior aislado.

El entrenamiento se apoya en dos conjuntos de datos publicos: IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data. No se detalla en la informacion disponible el numero exacto de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card si menciona que se liberan checkpoints intermedios junto con la receta y el codigo de entrenamiento, lo que permite reproducir y estudiar la evolucion de capacidades a lo largo del entrenamiento.

La cuantizacion AWQ ha sido calibrada por cyankiwi con un dataset de tipo STEM y agentico (version 26.05.01), orientada a preservar el rendimiento en tareas de razonamiento y uso de herramientas, que son precisamente las mas sensibles a la perdida de precision.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de conversaciones multi-turno.
- Razonamiento y resolucion de problemas, evaluado en los mismos benchmarks agenticos y de razonamiento que el resto de la familia K2-Horizon.
- Generacion de codigo, segun los benchmarks de coding reportados por el autor.
- Contexto largo nativo de 512K tokens, adecuado para documentos extensos, repositorios completos o historiales de conversacion muy largos.
- Capacidad agentica y de razonamiento multi-paso, alineada con la calibracion STEM/agentic de la cuantizacion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: limitado a ingles segun la model card.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 512K tokens de contexto, el modelo puede ingerir varios ficheros de codigo y responder preguntas transversales sobre dependencias, sin trocear el contenido ni perder referencias cruzadas.
- Asistentes de documentacion tecnica: resumir y responder preguntas sobre manuales extensos o normativas completas en una sola pasada, aprovechando la ventana nativa y evitando estrategias de retrieval complejas.
- Automatizacion de tareas agenticas: pipelines que encadenan varios pasos de razonamiento sobre el estado de una tarea, con la calibracion STEM/agentic de la cuantizacion como garantia de fidelidad en ese dominio.
- Generacion de codigo en produccion: integracion en herramientas de desarrollo o CI/CD para autocompletado, generacion de tests y revision de parches, con un tamano de 6,34 GB que cabe en GPUs de consumo.
- Procesamiento de historiales de soporte: resumir y clasificar conversaciones de atencion al cliente de gran longitud en un unico contexto, sin truncar turnos previos.
- Investigacion sobre entrenamiento: al liberarse checkpoints intermedios, datos y receta, sirve para estudiar como emergen capacidades a lo largo del entrenamiento en modelos pequenos con contexto largo.
- Despliegue en entornos con recursos limitados: al ser denso y cuantizado a FP8, permite servir inferencia en una sola GPU consumer para prototipos y entornos de desarrollo.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Qwen3.5-4B, G9v3-3B, Granite 4.2-3B y Nemotron 3 Nano-4B, pero en la informacion proporcionada solo se ha podido recuperar la fila de numero de parametros (3.7B frente a 4B, 3B, 3B y 4B respectivamente). Los valores numericos de los benchmarks no estan disponibles en el material extraido.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,34 GB en FP8, por lo que la inferencia requiere aproximadamente 7-8 GB de VRAM incluyendo cache KV para contextos moderados.
- Contexto largo: a 512K tokens la cache KV crece de forma significativa; se recomienda planificar VRAM adicional o usar atencion con cache comprimida si el runtime lo soporta.
- GPU recomendadas: RTX 4090, RTX 4080, L40S, A100 y H100. Cabe en GPUs consumer de gama alta con 12 GB o mas para contextos cortos.
- Despliegue: transformers con soporte de compressed-tensors; vLLM y TGI si incorporan soporte para la arquitectura k2_horizon; llama.cpp y Ollama requeririan conversion a GGUF, no disponible en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-3.7B (AWQ-FP8) | 3,7B nucleo / 5,06B en checkpoint | 512K | Apache 2.0 | Hugging Face (cyankiwi) |
| Qwen3.5-4B | 4B | no disponible | no disponible | no disponible |
| G9v3-3B | 3B | no disponible | no disponible | no disponible |
| Granite 4.2-3B | 3B | no disponible | no disponible | no disponible |
| Nemotron 3 Nano-4B | 4B | no disponible | no disponible | no disponible |

Los datos de contexto, licencia y disponibilidad de los modelos comparados no figuran en la informacion proporcionada; la comparativa se limita al numero de parametros reportado por el autor.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al entrenarse con datos publicos, es probable que herede sesgos presentes en ellos.
- Alucinacion: no se reportan metricas de factualidad; como cualquier modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos muy largos donde la atencion se diluye.
- Contexto: aunque la ventana es de 512K tokens, el rendimiento efectivo en el extremo superior no esta verificado en la informacion disponible.
- Cuantizacion: la version AWQ-FP8 puede degradar ligeramente el rendimiento respecto al modelo base en tareas sensibles a la precision; se desconoce la magnitud de la perdida.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento originales.
- Produccion: el uso de custom_code implica dependencia de la implementacion de k2_horizon en transformers; verificar compatibilidad con la version del runtime antes de desplegar.
- Madurez: el repositorio tiene 42 descargas y 0 likes en el momento de la consulta, lo que indica adopcion temprana y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyankiwi/K2-Horizon-3.7B-AWQ-FP8
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- Dataset de calibracion: https://huggingface.co/datasets/cyankiwi/calibration
- Web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X: https://x.com/cyankiwi_ai
- Reddit: https://www.reddit.com/r/cyankiwi/
