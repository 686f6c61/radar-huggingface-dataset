# blazebsc/whereabouts-crash-detection

## Resumen

Whereabouts Crash Detection es un modelo de clasificacion binaria de senales de acelerometro, no un modelo de lenguaje. Se trata de una red neuronal convolucional unidimensional de muy pequeno tamano (aproximadamente 11.000 parametros, 44 KB de pesos) desarrollada por el usuario blazebsc para la aplicacion Whereabouts. Su funcion es confirmar, a partir de 8 segundos de datos de acelerometro de tres ejes muestreados a 50 Hz, si un vehiculo ha sufrido un accidente real.

El modelo resuelve un problema concreto de seguridad vial: reducir los falsos positivos de un detector de colisiones basado en reglas que ya opera en la aplicacion. Actua como capa de confirmacion y se ejecuta en el propio dispositivo (on-device), sin necesidad de conexion a servidores externos, lo que encaja con el caracter autoalojado (self-hosted) que declara el autor.

La relevancia del modelo esta en su enfoque de entrenamiento: combina 22.603 accidentes reales verificados del conjunto de datos VZCrash con datos de movimiento telefonico de WISDM, grabaciones reales de conduccion con un Samsung S23 y pulsos sinteticos que siguen la especificacion FMVSS 208 para tender un puente entre dominios. El resultado es un clasificador de coste computacional minimo con un umbral de decision calibrado para priorizar la sensibilidad (recall) sobre la precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D (Conv1d → ReLU → MaxPool → Conv1d → ReLU → AdaptiveAvgPool → Linear → ReLU → Linear) |
| Parametros totales | Aproximadamente 11.000 (44 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de (3, 400) float32 a 50 Hz (8 segundos de acelerometro de 3 ejes) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen como binario exportado) |
| Idiomas soportados | No aplica (modelo de senales, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Binario propio cargado desde assets en la aplicacion; no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

La red es una CNN 1D con la siguiente secuencia: Conv1d de 3 a 16 canales con kernel 5 y stride 2, activacion ReLU, MaxPool de 4, Conv1d de 16 a 32 canales con kernel 5 y stride 2, ReLU, AdaptiveAvgPool de 8, capa Linear de 256 a 32, ReLU y capa Linear final de 32 a 2 que produce logits [no-accidente, accidente]. La entrada son 400 muestras temporales de 3 ejes a 50 Hz, es decir, 8 segundos de ventana.

El entrenamiento combina 22.603 accidentes reales verificados del dataset VZCrash (licencia CC BY-NC 4.0), movimiento telefonico real de WISDM, grabaciones reales de conduccion con un Samsung S23 y pulsos sinteticos de colision generados segun el corredor de la especificacion FMVSS 208, usados como puente entre dominios. El autor indica que el entrenamiento completo se ejecuta en una RTX 4070 en menos de un minuto. Los pesos exportados incorporan un punto de operacion fijado: un offset de +1.735 sobre el logit de accidente hace que el argmax del runtime se active con p >= 0.15 en crudo. Con ese umbral el modelo detecta el 100% de 786 accidentes reales retenidos para validacion, con una precision en negativos del 97,1%.

## Capacidades

- Clasificacion binaria de accidente de vehiculo a partir de acelerometro de tres ejes.
- Deteccion con ventana temporal fija de 8 segundos a 50 Hz.
- Funciona como capa de confirmacion sobre un detector basado en reglas ya existente.
- Ejecucion on-device, sin dependencia de red.
- Carga de pesos al inicializar desde assets y soporte de intercambio en caliente (hot-swapping) mediante una actualizacion descargada.
- Calibracion de umbral orientada a recall: prioriza no perder accidentes reales frente a tolerar falsos positivos.
- No soporta tool calling, generacion de texto, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Deteccion de accidentes en aplicaciones de emergencia movil: la app captura 8 segundos de acelerometro a 50 Hz y el modelo confirma si la senal corresponde a una colision real antes de disparar el protocolo de emergencia, reduciendo avisos erroneos del detector basado en reglas.
- Seguridad vial para flotas de reparto y transporte: integrado en la app del conductor, el modelo confirma impactos y permite registrar incidentes con evidencia de senal, ejecutandose en el propio telefono sin enviar datos continuos a la nube.
- Capa de validacion en seguros telematicos: el modelo puede filtrar eventos de aceleracion brusca antes de que se procesen como siniestros, usando su alta sensibilidad para no descartar impactos reales y su precision en negativos (97,1%) para limitar falsos partes.
- Aplicaciones de bienestar y conduccion para usuarios particulares: notificacion con cuenta atras "Estoy bien" descartable cuando el modelo detecta un posible accidente, de modo que el usuario puede cancelar la alerta si fue una falsa alarma.
- Investigacion y prototipado en deteccion de colisiones con IMU: el modelo, de 11.000 parametros y entrenamiento inferior a un minuto en una RTX 4070, sirve como linea base reproducible para experimentar con el dataset VZCrash y con pulsos sinteticos FMVSS 208.
- Integracion en dispositivos de bajo consumo: al ocupar 44 KB y ejecutarse en el telefono, puede embeberse en apps Android o iOS sin infraestructura de inferencia dedicada, con actualizacion remota de pesos mediante hot-swapping.
- Sistemas de telemetria para vehiculos conectados: combinado con reglas de preprocesado, el modelo puede confirmar eventos en el borde (edge) y reducir el ancho de banda necesario para enviar solo las ventanas clasificadas como accidente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Recall sobre accidentes reales retenidos (786 casos) | 100% |
| Precision en negativos (accuracy en clase no-accidente) | 97,1% |
| Umbral de decision efectivo | p >= 0,15 en crudo (offset +1.735 en el logit de accidente) |
| Tiempo de entrenamiento | Menos de 1 minuto en RTX 4070 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo movil: el modelo ocupa 44 KB y tiene unos 11.000 parametros, por lo que se ejecuta en CPU de telefono sin aceleracion dedicada.
- VRAM estimada para inferencia: practicamente despreciable; cabe en cualquier GPU consumer, incluida una RTX 4070 o inferior.
- GPU recomendadas para reentrenamiento: RTX 4070 o superior; el autor reporta menos de un minuto de entrenamiento en esa tarjeta.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: carga directa de los pesos binarios en la aplicacion Whereabouts; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de colisiones con acelerometro ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo de senales, no de lenguaje: no genera texto ni responde a prompts; cualquier uso fuera de la clasificacion de acelerometro no esta soportado.
- Dependencia del montaje del telefono: el entrenamiento usa pulsos sinteticos de montaje FMVSS y datos de un Samsung S23; el rendimiento puede degradarse con otros dispositivos, orientaciones o sujeciones.
- Ventana fija de 8 segundos a 50 Hz: no admite otras frecuencias de muestreo ni longitudes de entrada sin reentrenamiento.
- Umbral calibrado para recall alto: el punto de operacion (p >= 0,15) prioriza detectar todos los accidentes a costa de falsos positivos, que el autor asume como coste aceptable (cuenta atras descartable).
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo que integre el modelo en servicios en red; conviene revisar el cumplimiento antes de un uso comercial propietario.
- Datos de entrenamiento con licencia CC BY-NC 4.0 (VZCrash): la componente no comercial del dataset puede condicionar el uso comercial del modelo derivado; el autor pide citar el dataset junto al modelo.
- Riesgo de alucinacion no aplica, pero si de falsos negativos en condiciones de senal atipicas (caidas del telefono, impactos no vehiculares, conduccion agresiva) no representadas en el entrenamiento.
- No se documentan sesgos demograficos ni geograficos, pero la composicion del dataset (accidentes reales de una fuente concreta) puede introducir sesgo de dominio.
- Repositorio sin descargas ni likes y con pipeline no disponible: madurez y soporte de la comunidad limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blazebsc/whereabouts-crash-detection
- Dataset VZCrash: https://huggingface.co/datasets/vzc-research-chapter/VZCrash
- Repositorio del modelo (train.py y prepare_data.py): incluido en el propio repositorio de Hugging Face del modelo
- Referencia de la especificacion FMVSS 208: no disponible como enlace en la informacion proporcionada
