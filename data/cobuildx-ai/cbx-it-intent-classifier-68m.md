# CobuildX-AI/cbx-it-intent-classifier-68M

## Resumen

cbx-it-intent-classifier-68M es un modelo de clasificación de texto especializado en detectar la intención de tickets de soporte técnico (service desk / ITSM). Lo desarrolla CobuildX-AI como un fine-tune del encoder Ettin de 68,4 millones de parámetros (jhu-clsp/ettin-encoder-68m), una arquitectura ModernBERT. El modelo clasifica cada ticket en una de 50 intenciones de TI agrupadas en diez familias, incluyendo categorías comodín como `OUT_OF_SCOPE` (peticiones no relacionadas con TI) e `INSUFFICIENT_INFORMATION` (tickets sin una petición clara).

El problema que resuelve es el enrutamiento automático de tickets en mesas de ayuda: en lugar de que un operador humano lea y asigne cada incidencia, el modelo predice la intención en unos 14 ms por ticket en CPU. Su relevancia práctica reside en la relación coste/rendimiento: alcanza un 88,0% de accuracy en el benchmark propio del autor con un modelo local de 68M de parámetros, sin coste por llamada y con una latencia aproximadamente 21 veces menor que una alternativa vía API (Jev, 289 ms). Está pensado para inglés y se distribuye con licencia Apache-2.0.

La versión actual es v0.1 y existe una variante más pequeña de 17M parámetros del mismo autor. El modelo trabaja con un máximo de 1.024 tokens de entrada (unas 750 palabras) y devuelve la intención, su descripción, la familia, una confianza y las tres intenciones más probables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin encoder 68m) |
| Parametros totales | 68.432.946 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (unas 750 palabras); el texto más largo se trunca |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto (text-classification) |
| Número de clases | 50 intenciones en 10 familias |
| Tamaño del repositorio | 0,3 GB |
| Librería | transformers |
| Versión | v0.1 (fijable con `revision="v0.1"`) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo ModernBERT (la familia Ettin de JHU CLSP) con 68,4 millones de parámetros, adaptado mediante fine-tuning para clasificación de intenciones en 50 clases. La entrada es texto plano de un ticket (asunto y/o cuerpo) truncado a 1.024 tokens; la salida es una distribución sobre las 50 intenciones, de la que se derivan la etiqueta principal, su descripción, la familia, la confianza y el top 3.

El entrenamiento se realizó exclusivamente sobre datos sintéticos generados por CobuildX: 30.000 tickets de service desk de TI, 600 por intención, con una mezcla deliberada de longitudes (desde una línea hasta hilos largos con firmas y errores pegados) y estilos (formal, telegráfico, con erratas, inglés no nativo, estilo chat). Según la model card, el modelo se entrenó sin label smoothing. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, el uso de RLHF/DPO (no aplicable a un clasificador de este tipo) ni innovaciones técnicas adicionales más allá del propio fine-tuning sobre el encoder Ettin.

## Capacidades

- Clasificación de tickets de soporte de TI en 50 intenciones agrupadas en diez familias (identidad y acceso, software, hardware, red, comunicación, datos e infraestructura, seguridad, ciclo de vida del empleado y otras).
- Detección de casos límite mediante clases dedicadas: `OUT_OF_SCOPE` para peticiones ajenas a TI e `INSUFFICIENT_INFORMATION` para tickets sin petición clara.
- Salida enriquecida: intención predicha, descripción de una línea, familia, nivel de confianza y top 3 de intenciones.
- Enrutamiento de tickets (ticket routing) y triaje automático en mesas de ayuda.
- Procesamiento de texto en inglés con tolerancia a estilos variados (formal, chat, erratas, inglés no nativo).
- Inferencia local de baja latencia (unos 14 ms por ticket en CPU).
- Integración con `transformers` (`pipeline("text-classification")`) y con Text Embeddings Inference (tag `text-embeddings-inference`, `endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento automático de tickets en una mesa de ayuda: el modelo clasifica cada ticket entrante en una de las 50 intenciones y lo deriva al equipo o cola correspondiente (por ejemplo, `VPN_ISSUE` al equipo de red, `PASSWORD_RESET` al de identidad), reduciendo el triaje manual.
- Priorización y triaje en tiempo real: con 14 ms por ticket en CPU, puede clasificar grandes volúmenes de tickets en el momento de su creación sin infraestructura GPU dedicada.
- Detección de tickets fuera de alcance: la clase `OUT_OF_SCOPE` permite filtrar automáticamente peticiones que no son de TI antes de que lleguen a un operador.
- Identificación de tickets incompletos: la clase `INSUFFICIENT_INFORMATION` sirve para activar respuestas automáticas de solicitud de datos al usuario antes de asignar el ticket.
- Análisis y analítica de colas de soporte: clasificar históricos de tickets para medir la distribución de intenciones, detectar picos (por ejemplo, `PHISHING_REPORT` o `SERVICE_OUTAGE`) y dimensionar equipos.
- Etiquetado y enriquecimiento de datos para entrenar o mejorar otros sistemas: usar las predicciones como etiquetas preliminares (con revisión humana) en pipelines de datos de service desk.
- Integración en flujos de automatización de ITSM: como paso previo a la resolución automática de intenciones sencillas (por ejemplo, disparar un flujo de reseteo de contraseña cuando la intención es `PASSWORD_RESET` con alta confianza).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark propio del autor: 3.000 tickets en inglés, 60 por intención, separados del entrenamiento. Accuracy y macro F1 sobre las 50 intenciones.

| Modelo | Accuracy | Macro F1 | Latencia por ticket |
|---|---|---|---|
| Jev (API de modelo de decisión), zero-shot | 90,6% | 0,903 | 289 ms (API) |
| cbx-it-intent-classifier-68M (este modelo) | 88,0% | 0,877 | 14 ms (CPU, local) |
| cbx-it-intent-classifier-17M | 81,2% | 0,808 | 3 ms (CPU, local) |
| GLiClass large v1.0, zero-shot | 56,3% | 0,558 | no medido |

Datos adicionales aportados por el autor:

- Velocidad de este modelo (un ticket a la vez): 13,72 ms en CPU con 8 hilos (Intel Core i7-10700) y 10,74 ms en GPU (NVIDIA TITAN RTX).
- Split de test sintético (3.000 tickets reservados de la distribución de entrenamiento): 95,9% de accuracy y macro F1 de 0,959.
- La mayor parte de la brecha frente a Jev se concentra en pares de intenciones relacionadas: `DEVICE_REPLACEMENT` vs `HARDWARE_FAILURE`, `ACCOUNT_CREATE` vs `EMPLOYEE_ONBOARDING`, `EMPLOYEE_OFFBOARDING` vs `ACCESS_REVOKE`, y `MFA_SETUP` / `SOFTWARE_LICENSE` vs `IT_INFORMATION_REQUEST`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa unos 0,3 GB en safetensors (68,4M de parámetros), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna sirve; el autor reporta 10,74 ms por ticket en una NVIDIA TITAN RTX. Para CPU, 13,72 ms por ticket con 8 hilos (Intel Core i7-10700).
- Cabe en GPU de consumo: sí, sin problema (por ejemplo, RTX 3060, RTX 4090 o inferiores), e incluso en CPU para producción de bajo volumen.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el modelo está etiquetado como compatible), y el wrapper propio `cbx_intent.IntentClassifier`. No se documentan opciones GGUF/llama.cpp ni vLLM en la información disponible.
- Latencia y throughput: 14 ms por ticket en CPU (8 hilos) y 10,74 ms en GPU, medidos de uno en uno. El throughput agregado en batching no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-it-intent-classifier-68M | 68,4M | 1.024 tokens | 88,0% | Apache-2.0 | Hugging Face, local |
| cbx-it-intent-classifier-17M | no disponible (17M aprox. por nombre) | no disponible | 81,2% | no disponible | Hugging Face, local |
| Jev (TypeSafe System One, API) | no disponible (API propietaria) | no disponible | 90,6% | propietaria (API) | API de pago |
| GLiClass large v1.0 (zero-shot) | no disponible | no disponible | 56,3% | no disponible | no disponible |

La comparación se limita a los datos publicados por el autor. Frente a la alternativa vía API (Jev), este modelo pierde 2,6 puntos de accuracy pero gana en latencia (14 ms frente a 289 ms) y elimina el coste por llamada al ejecutarse localmente. Frente a la variante de 17M del mismo autor, gana 6,8 puntos de accuracy a costa de mayor latencia (14 ms frente a 3 ms).

## Limitaciones y advertencias

- Datos de entrenamiento sintéticos: los 30.000 tickets fueron generados; el texto real de tickets, nombres de sistemas internos y jerga de empresa pueden diferir. Es imprescindible validar con tickets propios antes de confiar en el modelo en producción.
- Una intención por ticket: si un ticket contiene dos peticiones, el modelo devuelve una sola intención (la principal según su criterio); el top 3 se ofrece para cubrir este caso.
- Solapamiento entre intenciones relacionadas: la mayoría de los errores se concentran en pares como `DEVICE_REPLACEMENT` vs `HARDWARE_FAILURE` o `ACCOUNT_CREATE` vs `EMPLOYEE_ONBOARDING`.
- Calibración de la confianza: el modelo se entrenó sin label smoothing, por lo que la confianza del top suele acercarse a 1,0 incluso en respuestas incorrectas. No debe usarse como umbral de revisión sin calibrar sobre tickets propios.
- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- Límite de contexto de 1.024 tokens: los tickets más largos se truncan, lo que puede perder información relevante en hilos extensos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (jhu-clsp/ettin-encoder-68m) y conservar los avisos de atribución correspondientes.
- Es un clasificador, no un generador: no redacta respuestas ni razona de forma multi-paso; su función es asignar etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-it-intent-classifier-68M
- Variante de 17M: https://huggingface.co/CobuildX-AI/cbx-it-intent-classifier-17M
- Modelo base (Ettin encoder 68m): https://huggingface.co/jhu-clsp/ettin-encoder-68m
