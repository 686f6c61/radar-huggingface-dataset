# KRxEspork-JiWu/JiWu-SysAgent-1.1-25b-1.4-distilled-flash

## Resumen

JiWu-SysAgent-1.1-25b-1.4-distilled-flash es un modelo de lenguaje publicado por el colectivo KRxEspork-JiWu, derivado del modelo base JiWu-SysAgent-1.1-Ultra-150.5b mediante un proceso de destilación (distillation) que reduce su huella a aproximadamente 25 mil millones de parametros. El modelo esta especializado en chino tradicional y en el contexto de Taiwan, segun los tags de la model card, y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face.

El nombre del modelo sugiere un enfoque hacia tareas de agente de sistema (SysAgent), es decir, orquestacion de herramientas y ejecucion de flujos multi-paso, aunque la informacion publica disponible no detalla el pipeline ni los datos de entrenamiento. La ficha tecnica se ha elaborado a partir exclusivamente de los metadatos del repositorio de Hugging Face, por lo que muchos campos aparecen como "no disponible".

Su relevancia actual reside en la tendencia a destilar modelos grandes (150B) en variantes mas pequenas (25B) que puedan desplegarse en infraestructura mas modesta manteniendo capacidades de razonamiento y agenticas. No obstante, al no haber benchmarks publicados ni descargas registradas, su rendimiento real no puede verificarse de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | ~25B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino, con enfasis en chino tradicional de Taiwan) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna (transformer denso, MoE, hibrido, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El nombre "distilled-flash" y la referencia al modelo base Ultra-150.5b indican que se trata de un proceso de destilacion de conocimiento desde un modelo mayor hacia uno de aproximadamente 25B, pero los detalles del procedimiento no estan documentados en la informacion proporcionada.

Tampoco se especifican innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Cualquier afirmacion al respecto seria especulativa y no debe asumirse en produccion sin validacion directa contra el repositorio.

## Capacidades

- Generacion de texto en chino, presumiblemente con orientacion a chino tradicional y variantes de Taiwan.
- Capacidades de agente de sistema (SysAgent) inferidas del nombre, orientadas a orquestacion de herramientas y flujos multi-paso; no confirmadas en la documentacion.
- Posible soporte de tool calling / function calling, no verificado.
- Capacidades multilingues limitadas al tag oficial `zh`; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Asistencia conversacional en chino tradicional: el modelo puede emplearse para atencion al cliente o asistentes en Taiwan, dado su tag linguistico especifico y su licencia permisiva.
- Automatizacion de tareas de sistema (agentes): si las capacidades de SysAgent se confirman, podria integrarse en pipelines de orquestacion de herramientas y ejecucion de comandos, aunque requiere validacion previa.
- Generacion de contenido en chino tradicional: redaccion de documentacion, correos y materiales localizados para el mercado taiwanes.
- Prototipado de agentes en investigacion: su tamano de ~25B permite experimentacion en infraestructura de gama alta de consumo o servidores de una sola GPU, segun cuantizacion.
- Fine-tuning especifico de dominio: al ser Apache 2.0, puede adaptarse a dominios verticales (legal, sanitario, financiero) en chino tradicional.
- Evaluacion comparativa de destilacion: util como caso de estudio para investigadores que analicen la fidelidad de la destilacion desde un modelo de 150B a uno de 25B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de ~25B, una estimacion orientativa seria de ~50 GB en FP16, ~25 GB en cuantizacion de 8 bits y ~14-16 GB en 4 bits, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no especificadas; por tamano, cabria esperar A100 40/80 GB, H100 o multiples RTX 4090 para FP16.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantizacion de 4 bits, sujeto a verificacion.
- Opciones de despliegue: la libreria declarada es transformers; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JiWu-SysAgent-1.1-25b-1.4-distilled-flash | ~25B | no disponible | Apache 2.0 | Gated en HF |
| Modelo base JiWu-SysAgent-1.1-Ultra-150.5b | ~150.5B | no disponible | no disponible | no disponible |
| Alternativas comparables de ~25B en chino | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria; los datos de rendimiento y contexto del propio modelo no estan publicados.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible verificar calidad, razonamiento ni fidelidad de la destilacion.
- Cero descargas y cero likes en el momento de la consulta, lo que indica nula validacion por parte de la comunidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su evaluacion.
- Cobertura linguistica limitada oficialmente a `zh`; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de documentacion sobre alineacion.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base (150.5B) por si impusieran restricciones adicionales.
- No se documentan sesgos conocidos, pero al estar orientado a un contexto regional concreto (Taiwan) puede reflejar sesgos culturales o politicos de sus datos de entrenamiento.
- No recomendable para produccion sin una evaluacion interna exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-25b-1.4-distilled-flash
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-Ultra-150.5b
