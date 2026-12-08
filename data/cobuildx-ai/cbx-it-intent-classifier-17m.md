# CobuildX-AI/cbx-it-intent-classifier-17M

## Resumen

cbx-it-intent-classifier-17M es un clasificador de texto encoder-only desarrollado por CobuildX-AI, especializado en detectar la intención de tickets de service desk de TI. Clasifica cada ticket en una de 50 intenciones de TI agrupadas en diez familias (identidad y acceso, software, hardware, red, comunicacion, datos, seguridad, ciclo de vida del empleado y otros), incluyendo categorias de escape como `OUT_OF_SCOPE` e `INSUFFICIENT_INFORMATION`. El modelo se presenta como version v0.1 y esta afinado a partir de Ettin encoder 17m de jhu-clsp.

Con 16.876.082 parametros y una ventana de 1.024 tokens, el modelo prioriza latencia y coste sobre precision bruta: segun la model card, procesa un ticket en aproximadamente 3 ms en CPU, lo que lo hace adecuado para enrutado de tickets a gran volumen en local, sin coste por llamada. Sobre el benchmark propio de 3.000 tickets alcanza un 81,2% de accuracy y 0,808 de macro F1, por debajo del modelo hermano de 68M (88,0%) y de una API comercial zero-shot (90,6%), pero con una latencia dos ordenes de magnitud inferior.

La relevancia actual reside en su perfil de despliegue: licencia Apache-2.0, formato safetensors, compatibilidad con `transformers` y con text-embeddings-inference, y un tamano que cabe holgadamente en cualquier GPU consumer. Es una pieza de infraestructura para automatizar la primera linea de un ITSM, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin encoder 17m) |
| Parametros totales | 16.876.082 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (aproximadamente 750 palabras) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (50 clases) |
| Modelo base | jhu-clsp/ettin-encoder-17m |
| Version | v0.1 (fijable con `revision="v0.1"`) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, heredado de Ettin encoder 17m, con una cabeza de clasificacion sobre 50 clases. La entrada es un unico ticket en texto plano (asunto y/o cuerpo); si supera los 1.024 tokens, se trunca. La salida incluye la intencion predicha, su descripcion de una linea, su familia, una confianza y el top 3 de intenciones.

El entrenamiento se realizo sobre 30.000 tickets sinteticos de service desk de TI generados por CobuildX, 600 por intencion, con variedad de longitudes (una linea, correos cortos, hilos largos con firmas y errores pegados) y estilos (formal, telegrafico, con erratas, ingles no nativo, estilo chat). La model card no documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero de tokens de entrenamiento mas alla del recuento de tickets. El modelo se entreno sin label smoothing, lo que se traduce en confianzas muy altas incluso en predicciones erroneas.

## Capacidades

- Clasificacion de intencion de tickets de TI en 50 clases cerradas, agrupadas en diez familias.
- Deteccion de peticiones fuera de alcance (`OUT_OF_SCOPE`) y de tickets sin peticion clara (`INSUFFICIENT_INFORMATION`).
- Salida con confianza y top 3 de intenciones, util para revision humana o enrutado con umbral.
- Procesamiento de tickets de hasta 1.024 tokens, incluyendo hilos con firmas y errores pegados.
- Inferencia local de bajisima latencia (3 ms por ticket en CPU segun la model card).
- Integracion con `transformers` mediante `pipeline("text-classification")` y con text-embeddings-inference.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Enrutado automatico de tickets en un ITSM: el modelo clasifica cada ticket entrante en una de las 50 intenciones y lo asigna a la cola o al equipo correspondiente, con el top 3 como alternativa cuando la confianza es baja.
- Triaje de primera linea en helpdesk: separar peticiones accionables (`PASSWORD_RESET`, `VPN_ISSUE`, `SOFTWARE_INSTALL`) de tickets fuera de alcance o incompletos, reduciendo el tiempo de primera respuesta.
- Deteccion de tickets de seguridad: identificar `PHISHING_REPORT`, `MALWARE_REPORT` y `SECURITY_INCIDENT_REPORT` para escalarlos de inmediato a un flujo prioritario.
- Automatizacion de solicitudes de acceso e identidad: clasificar `ACCESS_REQUEST`, `MFA_SETUP`, `ACCOUNT_UNLOCK` y similares para disparar flujos de aprobacion o autoservicio.
- Soporte a onboarding y offboarding: reconocer `EMPLOYEE_ONBOARDING` y `EMPLOYEE_OFFBOARDING` para lanzar los checklists de alta y baja de empleado.
- Analitica de volumen de tickets: etiquetar lotes historicos de tickets para construir dashboards de demanda por familia de intencion y priorizar mejoras de autoservicio.
- Prefiltro en pipelines con modelos mayores: usar el clasificador de 17M como primera etapa barata y derivar solo los casos ambiguos al modelo de 68M o a una API externa.

## Benchmarks y rendimiento

Benchmark propio de CobuildX: 3.000 tickets en ingles, 60 por intencion, separados del entrenamiento. Accuracy y macro F1 sobre las 50 intenciones.

| Modelo | Accuracy | Macro F1 | Latencia por ticket |
|---|---|---|---|
| Jev (API de modelo de decision), zero-shot | 90,6% | 0,903 | 289 ms (API) |
| cbx-it-intent-classifier-68M | 88,0% | 0,877 | 14 ms (CPU, local) |
| cbx-it-intent-classifier-17M (este modelo) | 81,2% | 0,808 | 3 ms (CPU, local) |
| GLiClass large v1.0, zero-shot | 56,3% | 0,558 | no medido |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| Accuracy en split sintetico de test (3.000 tickets retenidos de la distribucion de entrenamiento) | 92,0% |
| Macro F1 en split sintetico de test | 0,920 |
| Latencia CPU (8 hilos, Intel Core i7-10700) | 3,38 ms por ticket |
| Latencia GPU (NVIDIA TITAN RTX) | 4,86 ms por ticket |

La model card atribuye la mayor parte de la brecha frente a Jev a pares de intenciones relacionadas: `DEVICE_REPLACEMENT` frente a `HARDWARE_FAILURE`, `ACCOUNT_CREATE` frente a `EMPLOYEE_ONBOARDING`, `EMPLOYEE_OFFBOARDING` frente a `ACCESS_REVOKE`, y `MFA_SETUP`/`SOFTWARE_LICENSE` frente a `IT_INFORMATION_REQUEST`.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision completa (16,9M de parametros en safetensors, repo de 0,1 GB); en fp16 o int8 el consumo es marginal.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se ha medido en NVIDIA TITAN RTX y funciona en CPU. Para lotes grandes, A100 o H100 permiten throughput muy alto, aunque el cuello de botella sera la tokenizacion.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU sin GPU dedicada.
- Opciones de despliegue: `transformers` (pipeline de text-classification), text-embeddings-inference, y el wrapper propio `cbx_intent.IntentClassifier` incluido en el repo. No se documentan variantes GGUF para llama.cpp/Ollama.
- Latencia: 3,38 ms por ticket en CPU de 8 hilos y 4,86 ms en GPU TITAN RTX, segun la model card; el throughput escala con el batching.
- No se publican cifras de throughput agregado (tickets por segundo) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (benchmark CobuildX) | Licencia | Despliegue |
|---|---|---|---|---|---|
| cbx-it-intent-classifier-17M | 16,9M | 1.024 tokens | 81,2% | Apache-2.0 | Local, CPU/GPU |
| cbx-it-intent-classifier-68M | no disponible | no disponible | 88,0% | no disponible | Local, CPU/GPU |
| Jev (TypeSafe System One API) | no disponible (API) | no disponible | 90,6% | propietaria (API) | Nube, coste por llamada |
| GLiClass large v1.0 | no disponible | no disponible | 56,3% | no disponible | Local |

El modelo de 68M de la misma familia es la alternativa natural cuando se prioriza precision sobre latencia; Jev es la opcion de mayor precision pero con coste por llamada y latencia de API. No se dispone de datos de otros clasificadores de intencion de TI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Datos de entrenamiento completamente sinteticos: el texto real de tickets, los nombres de sistemas internos y la jerga de cada empresa pueden diferir; es imprescindible validar sobre tickets propios antes de usarlo en produccion.
- Una sola intencion por ticket: si un ticket contiene dos peticiones, el modelo devuelve la que considera principal; el top 3 ayuda a cubrir este caso, pero no lo resuelve.
- Solapamiento entre intenciones relacionadas: la mayoria de los errores se concentran en pares como `DEVICE_REPLACEMENT`/`HARDWARE_FAILURE` o `ACCOUNT_CREATE`/`EMPLOYEE_ONBOARDING`.
- Calibracion de la confianza: al entrenarse sin label smoothing, la confianza superior suele estar cerca de 1,0 incluso en respuestas incorrectas; cualquier umbral de revision o derivacion debe calibrarse con tickets propios.
- Solo ingles: no se ha entrenado ni evaluado en otros idiomas, incluido el castellano.
- Ventana limitada a 1.024 tokens: los hilos largos se truncan y pueden perder la peticion real si aparece al final.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- Version v0.1: conviene fijar la revision con `revision="v0.1"` para evitar cambios inesperados en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-it-intent-classifier-17M
- Modelo base Ettin encoder 17m: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Version de 68M de la misma familia: https://huggingface.co/CobuildX-AI/cbx-it-intent-classifier-68M
