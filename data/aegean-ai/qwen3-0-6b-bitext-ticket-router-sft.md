# aegean-ai/qwen3-0.6b-bitext-ticket-router-sft

## Resumen

aegean-ai/qwen3-0.6b-bitext-ticket-router-sft es un modelo de lenguaje publicado en Hugging Face por el usuario aegean-ai. Por el identificador se deduce que se trata de un ajuste fino supervisado (SFT) del modelo Qwen3 de 0,6 mil millones de parametros, orientado a una tarea de enrutamiento de tickets en entornos bilingues ("bitext"). El sufijo "ticket-router" sugiere que el modelo esta especializado en clasificar o dirigir tickets de soporte (por ejemplo, hacia el departamento o la cola adecuada), y el sufijo "sft" indica que el ajuste se realizo mediante aprendizaje supervisado.

La relevancia de este modelo radica en su tamano reducido (0,6B), que lo hace apto para despliegues de baja latencia y bajo coste en tareas de clasificacion y enrutamiento, donde un modelo grande seria sobredimensionado. Sin embargo, la model card publicada es la plantilla generica de transformers sin rellenar, por lo que no hay informacion oficial sobre datos de entrenamiento, licencia, idiomas ni evaluacion.

La informacion disponible es muy escasa: el repositorio ocupa 0,5 GB y contiene pesos en formato safetensors compatibles con transformers. Cualquier dato no confirmado se indica como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, inferida del identificador; no confirmada en la model card) |
| Parametros totales | 0,6 mil millones (segun el identificador del modelo) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el identificador sugiere uso bilingue, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No hay informacion oficial sobre la arquitectura en la model card, que es la plantilla automatica de Hugging Face sin completar. Por el identificador se infiere que el modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y que se ha sometido a un ajuste fino supervisado (SFT) para una tarea de enrutamiento de tickets en contexto bilingue.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. Tampoco se documentan hiperparametros de entrenamiento ni infraestructura de computo.

## Capacidades

- Generacion de texto y clasificacion: el modelo puede generar respuestas y, por su orientacion, se espera que clasifique tickets en categorias o destinos.
- Enrutamiento de tickets: la denominacion "ticket-router" sugiere la capacidad de asignar tickets de soporte a colas, departamentos o agentes.
- Soporte bilingue: el termino "bitext" en el identificador apunta a un uso con dos idiomas, aunque no se especifica cuales.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano de 0,6B limita las capacidades de razonamiento complejo.
- Capacidades multilingues: no confirmadas; solo se infiere un uso bilingue por el nombre.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo puede clasificar cada ticket entrante y asignarlo a la cola o departamento correspondiente, aprovechando su entrenamiento especifico para esta tarea y su bajo coste de inferencia.
- Triaje en mesas de ayuda bilingues: en organizaciones que atienden en dos idiomas, el modelo puede procesar tickets en ambos y derivarlos al equipo adecuado.
- Preclasificacion en pipelines de atencion al cliente: integrado como primer paso antes de un modelo mayor, reduce el volumen de consultas que llegan a etapas costosas.
- Etiquetado automatico de correos o formularios: puede asignar categorias a mensajes entrantes para su posterior analisis o enrutamiento.
- Filtrado y priorizacion de incidencias: con ajuste adicional, podria usarse para detectar tickets urgentes o de tematica sensible.
- Despliegue en entornos con recursos limitados: su tamano de 0,6B permite ejecutarlo en CPU o en GPUs de gama baja, adecuado para sedes o servicios con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision fp16, aproximadamente 1,2 GB solo para pesos; con overhead de activaciones y cache KV, en torno a 1,5-2 GB. En cuantizacion de 8 bits, alrededor de 0,6-1 GB; en 4 bits, en torno a 0,4-0,8 GB (estimaciones a partir del tamano de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM, llama.cpp u Ollama si se generan conversiones, aunque no se ofrecen pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera una latencia muy baja en GPU y aceptable en CPU, sin datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aegean-ai/qwen3-0.6b-bitext-ticket-router-sft | 0,6B | no disponible | no disponible | Hugging Face |
| Qwen3-0.6B (modelo base) | 0,6B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas especializadas en enrutamiento de tickets | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion, lo que impide valorar su calidad de forma rigurosa.
- Riesgo de alucinacion: como modelo generativo de 0,6B, puede producir clasificaciones erroneas o respuestas inventadas, especialmente fuera de su dominio de entrenamiento.
- Limitaciones de contexto e idioma: se desconocen la ventana de contexto y los idiomas exactos soportados; el uso bilingue es solo una inferencia del nombre.
- Restricciones de licencia: la licencia no esta declarada, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de emplearlo en produccion.
- Madurez: el repositorio tiene cero descargas y cero likes, lo que sugiere poca validacion por parte de la comunidad.
- Especializacion: al ser un ajuste fino para enrutamiento de tickets, su rendimiento en tareas generales sera previsiblemente inferior al del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/qwen3-0.6b-bitext-ticket-router-sft
- Paper citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
