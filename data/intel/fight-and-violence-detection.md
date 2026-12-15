# Intel/fight-and-violence-detection

## Resumen

Intel/fight-and-violence-detection es una demo de deteccion de peleas y violencia desarrollada por Intel, empaquetada como modelo de vision-lenguaje (VLM) listo para ejecutarse localmente con OpenVINO GenAI. No es un modelo entrenado desde cero: se construye sobre el VLM Qwen3.5-2B de Alibaba (licencia Apache-2.0), pre-cuantizado a INT4 en formato OpenVINO IR, y se orienta a un caso de uso de analitica urbana (Metro Analytics): detectar actividad fisicamente agresiva en imagenes y flujos de video y mostrar una alerta en pantalla.

El modelo recibe una imagen (un fotograma de video) y un prompt en lenguaje natural que pregunta si se observa boxeo, punetazos o pelea fisica; responde con un unico token "yes" o "no". Las muestras incluidas procesan un video muestreando un fotograma cada `FRAME_STRIDE` fotogramas y superponen un banner "VIOLENCE DETECTED" cuando la respuesta es afirmativa. Su relevancia actual reside en que demuestra un pipeline completo de alerta visual en el borde (CPU/GPU Intel) sin depender de la nube, usando un VLM pequeno (2B) cuantizado a INT4 y ejecutado con OpenVINO 2026.4.1 y DLStreamer 2026.2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen3.5-2B (transformer vision-lenguaje); los detalles internos de la arquitectura base no se detallan en la model card |
| Parametros totales | 2B (heredados de Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (unica precision soportada por el script de exportacion) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (carpeta `qwen3_5_2b_int4_ov/` con pesos y tokenizer); modelo base en PyTorch/Transformers |

## Arquitectura y entrenamiento

El modelo es un VLM derivado de Qwen3.5-2B (Alibaba, Apache-2.0) convertido y cuantizado a INT4 en formato OpenVINO IR. La model card no documenta un entrenamiento propio ni fine-tuning especifico para deteccion de violencia: la deteccion se obtiene mediante prompting en lenguaje natural sobre el VLM pre-cuantizado, preguntando si la imagen muestra boxeo, punetazos o pelea fisica y forzando una respuesta de una sola palabra ("yes"/"no"). No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

La innovacion tecnica practica esta en el pipeline de despliegue: inferencia local con OpenVINO GenAI (pipeline `VLMPipeline`), muestreo de un fotograma cada `FRAME_STRIDE` (15 por defecto) para mantener la respuesta, retencion de la ultima respuesta entre inferencias y superposicion del banner de alerta. El script `export_and_quantize.sh` solo acepta INT4 (valor por defecto) y no exporta pesos ni cuantiza localmente: descarga el modelo ya cuantizado. La model card advierte explicitamente que la deteccion puede fallar (falsos positivos y falsos negativos) y que el sparring se trata como ejemplo positivo sin distinguirlo de una agresion real.

## Capacidades

- Clasificacion binaria visual (yes/no) de actividad violenta: boxeo, punetazos y pelea fisica en imagenes y fotogramas de video.
- Respuesta a prompts en lenguaje natural en ingles; el prompt por defecto pregunta por boxeo, punetazos o pelea fisica.
- Procesamiento de video mediante muestreo de fotogramas y retencion de estado entre inferencias para generar alertas en pantalla.
- Ejecucion local en CPU y GPU Intel mediante OpenVINO GenAI; la NPU no esta soportada.
- Integracion con DLStreamer 2026.2.0 para pipelines de video.
- Capacidades de generacion de texto, razonamiento, codigo o tool calling del VLM base no estan documentadas ni validadas para este caso de uso; la model card indica que cambiar el prompt requiere validacion separada.

## Casos de uso

- Vigilancia de seguridad en espacios publicos: el modelo analiza fotogramas de camaras y marca alertas cuando detecta peleas, para revision por un operador antes de escalar el incidente.
- Analitica de transporte (Metro Analytics): monitorizacion de andenes y vagones para detectar agresiones fisicas y activar avisos visuales en el centro de control.
- Revision de grabaciones de seguridad: procesar videos archivados con muestreo de fotogramas para localizar segmentos con posible violencia y priorizar la revision humana.
- Alertas en el borde (edge AI): despliegue en equipos con CPU o GPU Intel integrada usando OpenVINO, sin enviar video a la nube, reduciendo latencia y coste de ancho de banda.
- Filtrado previo en pipelines de video con DLStreamer: usar el VLM como etapa de clasificacion tras la deteccion de personas para reducir el numero de clips que llegan a un operador.
- Demostraciones y prototipos de seguridad: validar arquitecturas de alerta visual en entornos controlados antes de invertir en un modelo especializado entrenado.
- Control de acceso o entornos deportivos: detectar sparring o combate en gimnasios y recintos, sabiendo que el modelo no distingue sparring de agresion real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo base es de 2B parametros en INT4, por lo que el peso de los pesos ronda 1-1,5 GB; el repo ocupa 0,1 GB (scripts y assets), y el modelo pre-cuantizado se descarga aparte. No se da una cifra oficial de memoria.
- Dispositivos soportados: CPU y GPU Intel (integrada o dedicada) mediante OpenVINO GenAI; la NPU no esta soportada.
- GPU consumer: al ser un VLM de 2B en INT4, cabe en GPU integradas Intel y en GPUs dedicadas de gama media; no se especifican modelos concretos.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`), DLStreamer 2026.2.0 enlazado a OpenVINO 2026.4.1 y GenAI/Tokenizers 2026.4.1.0; requiere Python 3.11+ y FFmpeg. La imagen oficial de DLStreamer 2026.2.0 incluye librerias mas antiguas y no esta soportada para este modelo.
- Latencia y throughput: no disponibles. El muestreo cada 15 fotogramas (`FRAME_STRIDE`) sugiere que la inferencia por fotograma es lo bastante costosa como para no ejecutarse en todos los fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intel/fight-and-violence-detection | 2B (Qwen3.5-2B INT4) | no disponible | Deteccion de violencia via VLM + prompt | MIT | Hugging Face (OpenVINO) |
| Qwen3.5-2B | 2B | no disponible | VLM generico | Apache-2.0 | Hugging Face |
| OpenVINO/Qwen3.5-2B-int4-ov | 2B | no disponible | VLM generico pre-cuantizado INT4 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos especializados en deteccion de violencia en la informacion proporcionada.

## Limitaciones y advertencias

- La deteccion puede fallar: la model card advierte de falsos positivos y falsos negativos.
- El modelo trata el sparring como ejemplo positivo y no lo distingue de una agresion real; los avisos deben revisarse antes de actuar.
- Uso previsto solo como demostracion para revision por operador, no para escalado automatico de incidentes.
- Cambiar el prompt para detectar otros comportamientos requiere validacion separada.
- Solo soporta ingles como idioma.
- Solo CPU y GPU; la NPU no esta soportada.
- Requiere versiones concretas: OpenVINO 2026.4.1 con GenAI y Tokenizers 2026.4.1.0, o DLStreamer 2026.2.0 enlazado a ese stack; la imagen oficial de DLStreamer 2026.2.0 no es compatible.
- La licencia MIT del paquete no exime de revisar la licencia Apache-2.0 del modelo base Qwen3.5-2B.
- Uso en produccion: al ser una demo con validacion limitada, no se recomienda como unico mecanismo de decision en seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/fight-and-violence-detection
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Qwen3.5-2B INT4 OpenVINO: https://huggingface.co/OpenVINO/Qwen3.5-2B-int4-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentacion de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
