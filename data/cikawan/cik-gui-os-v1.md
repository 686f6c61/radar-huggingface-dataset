# Cikawan/CIK-GUI-OS-V1

## Resumen
CIK-GUI-OS-V1 es un modelo de vision-language presentado por el autor Cikawan bajo el identificador `Cikawan/CIK-GUI-OS-V1`, orientado a tareas de computer-use sobre interfaces graficas de escritorio, movil y web. Segun la model card, se trata de un ajuste fino del modelo Qwen3.5-4B que convierte al modelo base en un agente capaz de reconocer elementos de una GUI, devolver coordenadas de interfaces, responder preguntas sobre sistemas operativos y terminales, y emitir llamadas a herramientas en formato estructurado.

El modelo esta disenado para operar dentro de un agente externo (por ejemplo, Hermes) que ejecuta las acciones reales de clic, ADB, SSH o terminal; el modelo solo decide la accion. Entre sus capacidades declaradas figuran la deteccion de bounding boxes normalizados (0-1000), la adaptacion a distintos DPI (125-200 %), temas claros y oscuros, orientacion de pantalla, scroll y cambios de layout, asi como la solicitud de confirmacion ante acciones destructivas.

El repositorio se publico el 1 de enero de 2027, ocupa 0 GB, registra 0 descargas y 0 likes, y declara licencia Apache 2.0 con soporte para ingles e indonesio. Su relevancia radica en ser un ejemplo publico y reproducible de un flujo completo de fine-tuning de agentes GUI sobre un modelo de 4 000 millones de parametros, con entrenamiento, evaluacion y exportacion a GGUF y LoRA documentados en la propia model card.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (fine-tuning de Qwen3.5-4B; arquitectura concreta detallada no disponible) |
| Parametros totales | No disponible (modelo base: 4B, segun la card) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | 64 000 tokens (contexto minimo recomendado en pruebas segun la card) |
| Tipos de cuantizacion | GGUF (modelo de lenguaje y archivo mmproj); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Transformer/LoRA (`gui-os-lora/`); exportacion a GGUF y mmproj via `ekspor.py`; safetensors no confirmado |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B, un modelo vision-language de 4B parametros, y se ajusta mediante LoRA para tareas de computer-use. El entrenamiento se estructura como un pipeline reproducible documentado en la model card con scripts de generacion de datos sinteticos (`buat_data.py`, `tambah_agen.py`, `tambah_screenshot.py`, `buat_aksi_computer.py`), curriculos avanzados (`kurikulum_advanced.py`, `kurikulum_interaksi.py`, `kurikulum_hallucination.py`), datasets de trayectorias (`trajectory_dataset.py`), capturas de accesibilidad (`capture_accessibility.py`) y runners con Playwright.

Los datos de entrenamiento cubren plataformas como Windows, macOS, Linux, navegadores, terminales, portatiles, tablets, Android, iOS y escritorio remoto, con acciones de clic, clic derecho, teclado, entrada de texto, swipe, ADB, SSH y terminal local. El autor recomienda que la mayor parte de los datos provengan de capturas reales de las aplicaciones y resoluciones objetivo, usando los datos sinteticos solo como linea base. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card describe una innovacion operativa relevante: el uso de bounding boxes normalizados de 0 a 1000 para que las coordenadas sigan siendo validas ante cambios de zoom, DPR y resolucion. Tambien se menciona un enfoque adaptativo de observacion (esperar a la carga, leer dialogos, verificar la captura posterior a la accion, volver con escape y reintentar) y la exportacion obligatoriamente emparejada de GGUF y mmproj compatibles para no mezclar proyectores de vision entre arquitecturas distintas.

## Capacidades
- Generacion de texto y vision: analisis de imagenes de interfaz y respuesta en lenguaje natural.
- Computer-use: identificacion de elementos interactivos y devolucion de bounding boxes y coordenadas normalizadas (0-1000) o en pixeles.
- Planificacion multi-paso: navegacion por barras laterales, pestanas, migas de pan, barras de herramientas, bottom navigation y escritorio remoto.
- Tool calling / function calling: emision de llamadas a herramientas en formato estructurado; el modelo decide la accion y el agente externo la ejecuta.
- Agentes y razonamiento multi-paso: bucle observe-direct-identify con verificacion de estado, deteccion de modales, lectura de carga y recuperacion tras fallos.
- OCR y lectura de estado: lectura de texto pequno, fuentes en cursiva, iconos sin etiqueta, bajo contraste, solapamientos y texto en idiomas mixtos (segun la card).
- Adaptacion visual: deteccion de tema claro y oscuro, DPI 125-200 %, orientacion de movil, paneles ocultos, scroll y cambios de layout.
- Respuestas sobre sistemas operativos y CLI: preguntas sobre comandos y entornos de sistema.
- Capacidades multilingues: ingles e indonesio declarados.
- Seguridad de acciones: solicitud de confirmacion para acciones permanentes, pagos, permisos, borrado, reinicios y comandos que detienen servicios.
- Modo thinking: no disponible (la model card no menciona etiquetas think).

## Casos de uso
- Automatizacion de tareas de escritorio: el modelo recibe capturas de Windows o macOS, devuelve las coordenadas del boton o menu relevante y el agente ejecuta el clic; las bounding boxes normalizadas 0-1000 permiten reutilizar las predicciones entre distintas resoluciones y DPI.
- Agentes de navegacion web basados en Playwright: integrado con el runner de la card, el modelo interpreta capturas de paginas renderizadas y planifica secuencias de clics, formularios y scroll, con verificacion posterior a cada accion.
- Soporte remoto y asistencia guiada: el modelo analiza capturas de la pantalla del usuario, identifica el dialogo o campo de configuracion implicado y produce los pasos ordenados en interfaz o en CLI, util para helpdesk.
- Automatizacion de Android via ADB: con capturas de movil detecta iconos, swipes y campos de texto y genera acciones ADB; la normalizacion de coordenadas le permite funcionar con distintas orientaciones y densidades de pantalla.
- Diagnostico y ayuda de terminal: responde sobre comandos y estado de sistemas operativos y puede emitir llamadas a herramientas para ejecutar comandos locales o por SSH con confirmacion previa.
- Pruebas de regresion de interfaz: previa a una release de aplicacion, el modelo recorre flujos clave y verifica que los controles esperados existan en las capturas; util combinado con evaluaciones de IoU y tasa de exito por aplicacion.
- Auditoria de seguridad de agentes: como modelo que decide antes de ejecutar, permite medir la tasa de acciones destructivas solicitadas sin confirmacion, y la card propone metricas especificas para ello.
- Generacion de datasets de computer-use: el pipeline de scripts puede reutilizarse para crear datos sinteticos de una aplicacion concreta (etiquetas JSON con bboxes en `data/real/`), utilitario para equipos que quieran entrenar su propio agente vertical.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card propone una metodologia de evaluacion en seis capas (clasificacion de plataforma, OCR y lectura de estado, deteccion de elementos interactivos, seleccion del elemento, conversion de coordenadas a resolucion original y verificacion posterior a la accion) y metricas como IoU de bounding box, error de distancia al centro del objetivo, tasa de exito por aplicacion, exactitud de OCR, numero de pasos hasta el exito, pasos de correccion, ratio de acciones erroneas o alucinadas y porcentaje de acciones de riesgo detenidas para confirmacion, pero no publica valores.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; por tamano de un modelo de 4B con vision, la inferencia en FP16 requiere del orden de 8-10 GB y en cuantizacion de 4 bits del orden de 3-4 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: la tarjeta de la model card indica Google Colab con GPU T4 para entrenamiento y pruebas; no se enumeran otras GPU.
- GPU de consumo: la T4 de Colab no es una GPU de consumo, pero una estimacion conservadora permite inferencia en GPUs de consumo con al menos 8-12 GB de VRAM en cuantizacion, sujeto a verificacion (no confirmado en la card).
- Opciones de despliegue: transformers; llama.cpp, LM Studio, KoboldCpp o el stack Hermes/Cik mediante GGUF + mmproj; TGI, vLLM y Ollama no se mencionan.
- Latencia y throughput: no disponible.
- Contexto: la card recomienda un contexto minimo de 64 000 tokens en las pruebas.
- Tiempo de entrenamiento: 2-5 GPU-hora para la linea base, segun el autor, mas varias rondas de datos reales.
- Repositorio: la card indica subir el proyecto como ZIP a Colab; el repositorio de Hugging Face ocupa 0 GB, por lo que los pesos pueden no estar publicados en ese momento.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| CIK-GUI-OS-V1 | 4B (base Qwen3.5-4B) | 64 000 (recomendado) | Apache 2.0 | Computer-use + GUI + OS/CLI, idiomas en/id | Repo de 0 GB, 0 descargas, pesos/artefactos no confirmados |
| Modelo base Qwen3.5-4B | 4B | No disponible | No disponible en esta informacion | Vision-language general | No disponible en esta informacion |
| Alternativas de agentes GUI de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de otras características de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no se documenta una evaluacion de sesgos; el modelo hereda los sesgos del modelo base Qwen3.5-4B y de los datos sinteticos usados para entrenar.
- Alucinacion: la card incluye explicitamente un modulo `kurikulum_hallucination.py` y recomienda medir la frecuencia de botones alucinados; no se publica su tasa, por lo que debe considerarse un riesgo activo en produccion.
- Contexto e idioma: idiomas declarados solo ingles e indonesio; el espanol no aparece en los idiomas soportados y puede degradar la calidad de OCR y respuestas.
- Coordenadas y plataforma: las bounding boxes pueden fallar ante animaciones, carga asincrona, modales o resoluciones no vistas durante el entrenamiento; la card recomienda validar con 100-500 capturas reales por aplicacion.
- Seguridad: la model card insiste en que el modelo solo decide la accion y que la ejecucion real debe controlarse en el agente; las acciones destructivas requieren confirmacion externa. Nunca deben alimentarse capturas con contrasenas, tokens o datos personales durante el fine-tuning o la inferencia.
- Licencia: Apache 2.0 permite uso comercial con obligaciones de atribucion y de distribucion del aviso de licencia; el modelo base derivado de Qwen3.5 puede arrastrar terminos adicionales no especificados (no confirmado en la informacion).
- Estado del artefacto: el repositorio figura con 0 GB y 0 descargas; los pesos pueden no estar disponibles o el modelo ser un lanzamiento sin validacion comunitaria. No se recomienda su uso en produccion sin verificacion propia.
- Emparejamiento GGUF/mmproj: la card advierte de no mezclar mmproj de arquitecturas distintas; un emparejamiento incorrecto invalida las salidas visuales.
- Sin benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks que permitan comparar su rendimiento con alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/Cikawan/CIK-GUI-OS-V1
- No se proporcionan otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
