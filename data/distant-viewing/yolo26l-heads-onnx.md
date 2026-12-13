# distant-viewing/yolo26l-heads-ONNX

## Resumen

YOLO26-L heads ONNX es la exportación a formato ONNX del detector de cabezas del Distant Viewing Toolkit, un modelo derivado de YOLO26-L de Ultralytics y ajustado por el equipo de Distant Viewing para detectar cabezas humanas en imágenes. Su propósito es permitir la inferencia en el navegador mediante transformers.js y ONNX Runtime Web, sin necesidad de backend, y es el motor que alimenta la página de detección de cabezas del Distant Viewing Explorer.

El modelo resuelve un problema acotado pero muy específico: la detección de cabezas en corpus audiovisuales y colecciones de imágenes para investigación en humanidades digitales, análisis de multitudes, estudios de encuadre y métricas de presencia en pantalla. Al ser una clase única ("head"), el espacio de salida es mínimo (1 x 5 x 8400), lo que reduce el coste computacional y simplifica el postprocesado.

Es relevante porque demuestra un patrón de despliegue cliente-side para visión por computador: un detector de 99 MB en FP32 (50 MB en FP16) que corre íntegramente en el navegador. La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; no se dispone de datos de entrenamiento, benchmarks ni especificaciones detalladas de arquitectura más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-L (detector de una etapa, familia YOLO de Ultralytics), exportado a ONNX |
| Parametros totales | no disponible (tamaño de pesos: 99 MB FP32, 50 MB FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 1 x 3 x 640 x 640) |
| Tipos de cuantizacion | FP32 (model.onnx) y FP16 (model_fp16.onnx); no se publican variantes INT8 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 (Ultralytics ofrece licencia Enterprise alternativa) |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa basado en la arquitectura YOLO26-L de Ultralytics, exportado a ONNX para su ejecución en navegador. La model card indica que el modelo se entrenó con la librería Ultralytics a partir de su checkpoint `yolo26l.pt`, y que el resultado (`yolo26l_heads.pt`) forma parte del repositorio `distant-viewing/dvt-models`. No se detalla la composición del dataset de ajuste, el número de imágenes, el número de épocas ni si se aplicaron técnicas de aumento de datos o destilación.

La innovación destacable no está en la arquitectura sino en el empaquetado: la exportación a ONNX con dos precisiones (FP32 y FP16) y una interfaz de entrada/salida explícita documentada en la model card. La entrada es un tensor `images` de 1 x 3 x 640 x 640 con valores en [0, 1] en orden RGB y relleno gris (114, 114, 114) para preservar la relación de aspecto. La salida es `output0` de 1 x 5 x 8400: 8400 cajas candidatas con centro x, centro y, ancho, alto y puntuación. El postprocesado (umbral de confianza 0,25 y NMS con IoU 0,7) se implementa en JavaScript en el Explorer, en unas cien líneas.

## Capacidades

- Detección de cabezas humanas en imágenes: una única clase, "head", con cajas delimitadoras y puntuación de confianza.
- Inferencia en navegador: compatible con transformers.js y ONNX Runtime Web, sin backend.
- Ejecución en dos precisiones: FP32 (99 MB) y FP16 (50 MB) según el equilibrio entre precisión y tamaño.
- Entrada de imagen fija de 640 x 640 con relleno gris para mantener la relación de aspecto.
- Postprocesado estándar de detección: filtrado por umbral de confianza y supresión de no máximos (NMS) con IoU 0,7.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola tarea.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Análisis de multitudes en imágenes: el modelo detecta cabezas individuales y permite estimar densidad y distribución espacial en fotografías de eventos, manifestaciones o espacios públicos, con la ventaja de ejecutarse en el navegador del investigador sin subir imágenes a un servidor.
- Investigación en humanidades digitales: integración en el Distant Viewing Explorer para medir presencia y encuadre de personas en corpus audiovisuales, generando métricas cuantitativas sobre planos y composición.
- Medición de tiempo en pantalla: procesamiento por fotogramas de vídeo para calcular qué proporción del encuadre ocupan las cabezas detectadas, útil en estudios de representación y análisis de medios.
- Herramientas de anotación asistida: preetiquetado de cabezas en flujos de trabajo de etiquetado humano, reduciendo el coste manual en la creación de datasets de visión.
- Aplicaciones web de privacidad: detección de personas en el propio dispositivo (cliente-side) para desenfocar o contar cabezas sin transmitir imágenes, aprovechando el formato ONNX y transformers.js.
- Análisis de composición fotográfica: extracción de la posición y tamaño de las cabezas para estudiar reglas de encuadre, planos y jerarquía visual en colecciones de imágenes.
- Prototipado rápido en navegador: validación de ideas de detección de personas con un modelo de 50-99 MB que no requiere infraestructura GPU ni instalación de dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de los pesos, el modelo FP32 (99 MB) y FP16 (50 MB) caben holgadamente en cualquier GPU consumer, e incluso en CPU y en el navegador.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (WebGPU o WebGL en navegador) es suficiente. En servidor, tarjetas como RTX 4090, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU y en dispositivos móviles mediante ONNX Runtime Web.
- Opciones de despliegue: transformers.js, ONNX Runtime Web, ONNX Runtime (CPU/GPU), y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26-L heads ONNX (este) | no disponible (99 MB FP32 / 50 MB FP16) | 640 x 640 | Detección de cabezas (1 clase) | AGPL-3.0 | Hugging Face, ONNX |
| YOLO26-L (Ultralytics, base) | no disponible | 640 x 640 | Detección de objetos (COCO, 80 clases) | AGPL-3.0 / Enterprise | Ultralytics |
| YOLOv8-L (Ultralytics) | no disponible | 640 x 640 | Detección de objetos (COCO) | AGPL-3.0 / Enterprise | Ultralytics, Hugging Face |
| Detector de cabezas de Distant Viewing (PyTorch) | no disponible | 640 x 640 | Detección de cabezas | AGPL-3.0 | Hugging Face (dvt-models) |

La comparativa se limita a la familia YOLO y al propio modelo original en PyTorch, ya que no se dispone de datos de rendimiento ni de parámetros exactos para establecer comparaciones cuantitativas con alternativas especializadas en detección de cabezas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un ajuste sobre YOLO26-L, hereda los sesgos del dataset de ajuste, que no se describe.
- Riesgo de alucinación: como detector, puede producir falsos positivos y cajas espurias; el umbral de confianza (0,25 por defecto) y el NMS (IoU 0,7) son parámetros críticos que deben ajustarse al dominio.
- Limitaciones de contexto o idioma: no aplica contexto textual; la entrada es una imagen fija de 640 x 640, y el relleno gris puede afectar a objetos en los bordes.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte; el uso en servicios en red puede obligar a liberar el código fuente. Ultralytics vende una licencia Enterprise para uso sin las condiciones de la AGPL, lo que es relevante para producción comercial.
- Caveat para producción: el modelo se distribuye como artefacto ONNX para navegador; no se documentan métricas de precisión (mAP), latencia ni robustez, por lo que debe validarse en el dominio objetivo antes de desplegarlo.
- Una sola clase: no distingue personas completas, caras ni otras partes del cuerpo; solo cabezas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuo.

## Enlaces

- Hugging Face: https://huggingface.co/distant-viewing/yolo26l-heads-ONNX
- Repositorio de modelos Distant Viewing: https://huggingface.co/distant-viewing/dvt-models
- Distant Viewing Toolkit (GitHub): https://github.com/distant-viewing/dvt
- Distant Viewing Explorer: https://distantviewing.org/dvexplorer/
- Código de postprocesado YOLO en el Explorer: https://github.com/distant-viewing/dvexplorer/blob/main/js/app/engines/yolo.js
- Ultralytics (librería y licencia Enterprise): https://www.ultralytics.com/
