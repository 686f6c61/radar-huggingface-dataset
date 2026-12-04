# dongboklee/SafeRoute-router

## Resumen

SafeRoute-router es un conjunto de pesos de enrutamiento (routers) publicados por dongboklee como parte del trabajo SafeRoute, presentado en Findings de ACL 2025. No se trata de un modelo de lenguaje generativo, sino de un clasificador binario de baja capacidad que se coloca sobre el estado oculto de la última capa de Llama-Guard-3-1B para decidir, para cada entrada, si conviene delegar la evaluacion de seguridad a un guard model de mayor tamano (Llama-Guard-3-8B o Granite-Guardian-3.0-8B). El objetivo es reducir el coste computacional de los pipelines de guardrails manteniendo una F1 de seguridad cercana a la del modelo grande.

El router es una MLP bayesiana de tres capas (2048 → 512 → 512 → 1) que opera sobre el hidden state del ultimo token de la ultima capa del modelo de 1B. Se publican cinco semillas por cada guard model destino, con resultados medios de F1 de seguridad de 0,755 ± 0,001 (ruta a Llama-Guard-3-8B) y 0,771 ± 0,002 (ruta a Granite-Guardian-3.0-8B) sobre seis benchmarks, enrutando solo alrededor del 19 % de las entradas al modelo grande.

La relevancia actual radica en que ofrece una via practica para abaratar la moderacion de contenido en produccion: en lugar de ejecutar siempre un guard model de 8B, se ejecuta un 1B y solo se escala en el subconjunto de casos ambiguos. El repositorio es muy ligero (0,1 GB) y los pesos se distribuyen bajo licencia MIT, aunque su uso efectivo requiere acceso a los modelos base con sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP bayesiana (2048 → 512 → 512 → 1) sobre el hidden state de la ultima capa y ultimo token de Llama-Guard-3-1B |
| Parametros totales | no disponible (repo de 0,1 GB; pesos del router en `model.safetensors`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama-Guard-3-1B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el router es una MLP pequena) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del router); los guard models tienen licencias propias |
| Formato de pesos | safetensors (`model.safetensors`) mas `config.json`; el codigo de referencia escribe `model.pt` |

## Arquitectura y entrenamiento

El router es una red MLP bayesiana de tres capas con dimensiones 2048 → 512 → 512 → 1, definida como clase `BNN` en el `models.py` del repositorio de codigo. Toma como entrada el estado oculto de la ultima capa correspondiente al ultimo token de Llama-Guard-3-1B y produce una decision binaria por entrada: usar el guard model grande o quedarse con el de 1B. Se publican cinco semillas por cada variante de modelo destino (`llama-guard-3-8b/seed{0..4}` y `granite-guardian-3-8b/seed{0..4}`), lo que permite reproducir la media y desviacion tipica reportadas en el paper.

Los datos de entrenamiento estan publicados en el dataset `dongboklee/SafeRoute-data`. El articulo reporta los resultados corregidos en la version v6 de arXiv, con medias sobre las cinco semillas. La innovacion tecnica no reside en el router en si, sino en el planteamiento de seleccion adaptativa de modelo: un clasificador ligero actua como politica de enrutamiento que decide dinamicamente cuando escalar a un guard model mayor, equilibrando coste y calidad de deteccion de contenido inseguro.

## Capacidades

- Clasificacion binaria de enrutamiento: decide por entrada si se debe invocar el guard model grande o mantener el de 1B.
- Operacion sobre el hidden state de Llama-Guard-3-1B, sin generacion de texto propia.
- Soporte de dos rutas de escalado configurables: Llama-Guard-3-8B y Granite-Guardian-3.0-8B.
- Cinco semillas por variante para analisis de robustez y reproducibilidad.
- Integracion via codigo de referencia (`download.py`, `eval.py`) sobre seis benchmarks de seguridad.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; su funcion es exclusivamente de guardrail y enrutamiento.

## Casos de uso

- Moderacion de contenido en produccion con coste controlado: se ejecuta Llama-Guard-3-1B en todas las peticiones y el router decide que ~19 % de entradas se reenvian al guard model de 8B, reduciendo el coste medio de inferencia sin degradar sustancialmente la F1 de seguridad.
- Filtrado de entradas en APIs de chat: el router permite aplicar un guardrail de bajo coste por defecto y escalar solo en casos ambiguos, manteniendo latencias bajas en la mayoria del trafico.
- Moderacion de comentarios en plataformas UGC: el pipeline 1B + router + 8B condicional se ajusta a volumenes altos donde ejecutar siempre el 8B seria prohibitivo.
- Evaluacion comparativa de guard models: el codigo de referencia permite medir la F1 de seguridad de Llama-Guard-3-8B y Granite-Guardian-3.0-8B bajo la misma politica de enrutamiento sobre seis benchmarks.
- Investigacion en seleccion adaptativa de modelos: el router sirve como baseline reproducible para estudiar politicas de escalado coste-calidad en guardrails.
- Despliegue en entornos con presupuesto de GPU limitado: al requerir solo un 1B en la mayoria del trafico, el sistema completo cabe en GPUs de gama media para la ruta comun, reservando el 8B para el subconjunto enrutado.

## Benchmarks y rendimiento

Resultados reportados en la model card (media ± desviacion tipica sobre cinco semillas, seis benchmarks, arXiv v6 con resultados corregidos):

| Ruta (guard model grande) | F1 de seguridad media | % enrutado al modelo grande |
|---|---|---|
| `llama-guard-3-8b` | 0,755 ± 0,001 | 19,7 % |
| `granite-guardian-3-8b` | 0,771 ± 0,002 | 19,1 % |

No se han publicado en la informacion disponible resultados desglosados por benchmark ni comparaciones directas con el guard model grande ejecutado sin enrutamiento.

## Requisitos de hardware

- VRAM para el router: despreciable; la MLP (2048 → 512 → 512 → 1) ocupa del orden de megabytes.
- VRAM para el pipeline completo: la ruta comun requiere Llama-Guard-3-1B (aproximadamente 2-3 GB en fp16), y la ruta escalada anade Llama-Guard-3-8B o Granite-Guardian-3.0-8B (aproximadamente 16 GB en fp16) solo para el ~19 % de entradas.
- GPU recomendadas: una RTX 4090 (24 GB) puede alojar el 1B y el 8B simultaneamente en fp16; para despliegues de mayor throughput se recomienda A100 o H100.
- Cabe en GPU de consumo: si, el 1B solo en GPUs de 8 GB o mas; el pipeline completo con el 8B requiere 24 GB o cuantizacion.
- Opciones de despliegue: el codigo de referencia usa PyTorch con `download.py` y `eval.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 seguridad | Licencia |
|---|---|---|---|---|---|
| SafeRoute-router (ruta Llama-Guard-3-8B) | Router MLP sobre 1B | no disponible | no disponible | 0,755 | MIT (router) |
| SafeRoute-router (ruta Granite-Guardian-3.0-8B) | Router MLP sobre 1B | no disponible | no disponible | 0,771 | MIT (router) |
| Llama-Guard-3-1B (sin enrutar) | Guard model | 1B | no disponible | no disponible | Llama 3.2 Community License |
| Llama-Guard-3-8B (sin enrutar) | Guard model | 8B | no disponible | no disponible | Llama 3.1 Community License |
| Granite-Guardian-3.0-8B (sin enrutar) | Guard model | 8B | no disponible | no disponible | Apache 2.0 |

No se dispone en la informacion proporcionada de las F1 de los guard models ejecutados sin enrutamiento, por lo que no es posible cuantificar la perdida exacta frente al escalado completo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, clasificaciones legibles ni explicaciones; solo una decision de enrutamiento.
- Depende estrictamente de Llama-Guard-3-1B: el router opera sobre su hidden state, por lo que cambiar el modelo base invalida los pesos.
- Requiere acceso a los modelos base en Hugging Face, sujetos a sus propias licencias (Llama 3.2 Community License para el 1B, Llama 3.1 Community License para el 8B, Apache 2.0 para Granite-Guardian).
- La licencia MIT cubre solo los pesos del router; el uso comercial del pipeline completo queda condicionado por las licencias de los guard models.
- Riesgo de falsos negativos: el ~80 % de entradas que no se escalan dependen de la calidad de Llama-Guard-3-1B; errores del 1B no se corrigen si el router no las detecta como ambiguas.
- Idiomas soportados no documentados; el comportamiento multilingue hereda las limitaciones del modelo base.
- Sin datos publicados sobre latencia, throughput ni rendimiento desglosado por benchmark en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de validacion externa limitado.
- Las etiquetas de razonamiento o modos de pensamiento no aplican a este componente.

## Enlaces

- Hugging Face: https://huggingface.co/dongboklee/SafeRoute-router
- Paper (arXiv): https://arxiv.org/abs/2502.12464
- Codigo de referencia: https://github.com/seanie12/safe-route
- Dataset de entrenamiento: https://huggingface.co/datasets/dongboklee/SafeRoute-data
- Modelo base: https://huggingface.co/meta-llama/Llama-Guard-3-1B
- Guard model alternativo (ruta 8B): https://huggingface.co/meta-llama/Llama-Guard-3-8B
- Guard model alternativo (ruta Granite): https://huggingface.co/ibm-granite/granite-guardian-3.0-8b
