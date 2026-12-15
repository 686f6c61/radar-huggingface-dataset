# asim-alam/ghurni-drone-flood

## Resumen

Ghurni-drone-flood es un modelo de segmentacion de imagenes orientado a respuesta ante desastres, desarrollado por el usuario asim-alam. Su proposito es marcar agua visible, carreteras inundadas y edificios inundados en fotografias diurnas tomadas por drones, para que un operador humano pueda revisarlas antes de tomar decisiones. El modelo se distribuye en formato ONNX (opset 17) y se deriva de un checkpoint previo de Kaggle entrenado sobre el conjunto de datos FloodNet.

El modelo segmenta cuatro clases: fondo ("other"), agua visible, carretera inundada y edificio inundado. Sobre 448 imagenes de test de Hurricane Harvey alcanza un IoU medio de 0,471 entre las tres clases de primer plano, con recall alto pero precision baja en las clases de inundacion (42% en carretera, 39% en edificio). Es, por tanto, una herramienta de apoyo a la revision humana, no un sistema autonomo de decision.

Su relevancia actual radica en su caracter de piloto de investigacion reproducible: incluye contrato de entrada/salida ONNX, informe de paridad numerica con PyTorch, manifiesto de particiones y ejemplos de fallo documentados. No obstante, su licencia es exclusivamente de investigacion y su validacion geografica se limita a un unico ciclon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de segmentacion de imagenes exportado a ONNX; arquitectura base no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija [1, 3, 192, 256]) |
| Tipos de cuantizacion | No disponible (artefacto en float32) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | research-only (licencia "other"; datos FloodNet bajo CDLA-Permissive) |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se especifica si es una U-Net, un transformer de segmentacion u otra familia). Lo que si se documenta es el contrato de inferencia: la entrada `rgb` es un tensor float32 en rango 0-1 con forma `[1, 3, 192, 256]`, y el grafo incluye la normalizacion ImageNet. La salida `logits` es float32 con forma `[1, 4, 192, 256]` en el orden de clases other, visible_water, flooded_road y flooded_building.

El entrenamiento parte del checkpoint original de Kaggle, que utilizo 1.445 imagenes de entrenamiento, 450 de validacion y 448 de test del conjunto FloodNet. Se selecciono la epoca 8 segun validacion. La exportacion a ONNX opset 17 se verifico contra PyTorch sobre 20 fotos originales de test, con un error absoluto maximo de 2,68221e-05. La latencia mediana solo del modelo fue de 2,65 ms en CPU local con dos hilos de ORT.

## Capacidades

- Segmentacion semantica de imagenes aereas diurnas de drones en cuatro clases: fondo, agua visible, carretera inundada y edificio inundado.
- Deteccion de agua visible con recall alto (0,937) y precision moderada (0,708).
- Deteccion de carreteras inundadas (recall 0,811, precision 0,419) y edificios inundados (recall 0,782, precision 0,394).
- Inferencia en CPU con latencia muy baja (2,65 ms en el entorno medido), adecuada para procesamiento por lotes o casi en tiempo real.
- Exportacion ONNX con contrato de entrada/salida fijo y paridad numerica verificada frente a PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Triaje de imagenes de dron tras una inundacion: el modelo genera mascaras de agua, carreteras y edificios inundados que un operador revisa antes de priorizar zonas de rescate; su recall alto en agua visible ayuda a no pasar por alto areas afectadas.
- Apoyo a sistemas de informacion geografica (GIS): las mascaras de salida pueden superponerse sobre mapas para estimar extension de carreteras cortadas, siempre con revision humana por la baja precision en clases de inundacion.
- Procesamiento por lotes en servidor CPU: gracias a su latencia de milisegundos y su formato ONNX, puede ejecutarse sobre cientos de fotos en un equipo sin GPU para generar inventarios preliminares de danos.
- Investigacion academica en segmentacion de desastres: sirve como linea base reproducible para comparar nuevos modelos sobre FloodNet, con particiones y metricas documentadas.
- Validacion de pipelines de vision en produccion: el contrato ONNX fijo y el informe de paridad permiten integrarlo en pruebas de regresion de sistemas de inferencia.
- Prototipado de alertas tempranas: combinado con un umbral de confianza y revision humana, puede senalar imagenes con alta proporcion de pixeles de agua visible para inspeccion prioritaria.
- Educacion y demostraciones: los ejemplos de fallo incluidos y las metricas por clase lo convierten en un caso practico para ensenar limitaciones de modelos de segmentacion en entornos reales.

## Benchmarks y rendimiento

Resultados sobre 448 imagenes de test de Hurricane Harvey (conjunto FloodNet):

| Clase | Precision | Recall | IoU |
|---|---:|---:|---:|
| other | 0,994 | 0,911 | 0,906 |
| visible_water | 0,708 | 0,937 | 0,676 |
| flooded_road | 0,419 | 0,811 | 0,382 |
| flooded_building | 0,394 | 0,782 | 0,355 |

El IoU medio entre las tres clases de primer plano es de 0,471.

Comprobacion independiente en Bangladesh (una unica imagen AIFloodSense de Char Shildaha, solo agua visible): IoU 0,497, precision 0,818 y recall 0,558. No habia mascaras disponibles de carretera ni edificio inundado para esa region.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en CPU y el tamano del repo es de 0,0 GB (artefacto muy pequeno), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, e incluso CPU es viable.
- Cabe en GPU consumer: si, practicamente en cualquier modelo, dado el reducido tamano del artefacto.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con dos hilos de CPU medidos; el modelo no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que son frameworks de LLM.
- Latencia y throughput: latencia mediana solo del modelo de 2,65 ms en CPU local con dos hilos de ORT; no se midio la latencia en CPU de Kaggle para esta reexportacion.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de segmentacion de inundaciones en la informacion proporcionada. Como referencia del propio ecosistema, el modelo se compara internamente con el checkpoint original de Kaggle del que deriva, pero no se ofrecen metricas de terceros.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghurni-drone-flood | no disponible | no aplica (vision) | mIoU 0,471 (3 clases) | research-only | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precision baja en carreteras inundadas (0,419) y edificios inundados (0,394): genera muchos falsos positivos, por lo que requiere revision humana obligatoria.
- El modelo es un piloto de investigacion y no debe usarse en decisiones operativas o criticas para la seguridad sin revision.
- Entrenado y evaluado sobre un unico ciclon (Hurricane Harvey); no hay precision confirmada a nivel de vuelo ni para carreteras y edificios de Bangladesh.
- La comprobacion en Bangladesh se limita a una sola imagen y solo para agua visible.
- Agua permanente, reflejos y edificios o carreteras poco familiares provocan errores.
- Licencia research-only: no permite uso comercial sin autorizacion; los datos FloodNet estan bajo CDLA-Permissive con atribucion a Maryam Rahnemoonfar y coautores.
- El repositorio omite paneles de prediccion de ejemplo y superposiciones de Bangladesh por restricciones de redistribucion de las imagenes fuente.
- Entrada fija de 192x256: imagenes de mayor resolucion deben redimensionarse, lo que puede degradar la deteccion de estructuras pequenas.
- No dispone de estimaciones de sesgo demografico ni geografico mas alla de las advertencias sobre generalizacion a otras regiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asim-alam/ghurni-drone-flood
- Repositorio FloodNet: https://github.com/BinaLab/FloodNet-Supervised_v1.0
- Licencia de FloodNet: https://github.com/BinaLab/FloodNet-Supervised_v1.0#license
- Articulo AIFloodSense: https://www.mdpi.com/2072-4292/18/6/938
