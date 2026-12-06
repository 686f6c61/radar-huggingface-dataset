# LibreYOLO/LibreUniMatchs-flow

## Resumen

LibreUniMatchs-flow es un modelo de estimación de flujo óptico (optical flow) empaquetado para la librería LibreYOLO bajo su tarea `flow`. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador que, dadas dos imágenes consecutivas de una secuencia de vídeo, predice un campo de desplazamiento denso `(H, W, 2)` en píxeles sobre el lienzo original. El modelo es una adaptación del checkpoint GMFlow scale1 del repositorio upstream `autonomousvision/unimatch`, desarrollado por el grupo de Andreas Geiger en la Universidad de Tubinga.

La arquitectura subyacente es GMFlow en su variante scale1: matching global a resolución 1/8 y upsampling convexo, entrenada primero en FlyingChairs y luego en FlyingThings3D. Se trata de una variante "small" y rápida orientada a inferencia ágil, no a máxima precisión en benchmarks. El empaquetado en LibreYOLO es únicamente un envoltorio de metadatos: los tensores upstream se almacenan sin cambios dentro del esquema de checkpoint de LibreYOLO, por lo que los parámetros aprendidos son idénticos a los del modelo original.

La relevancia actual del modelo es práctica: ofrece a los usuarios de LibreYOLO una tarea de flujo óptico integrada en la misma API que usan para detección, con salida en formato de píxeles y utilidades de visualización (rueda de color Middlebury). Es un modelo pequeño, con licencia MIT declarada, y pensado para pipelines de vídeo donde se necesita flujo denso sin recurrir a dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GMFlow scale1 (matching global a 1/8 de resolución, upsampling convexo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de dos imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (declarada por el proyecto publicador; ver advertencias) |
| Formato de pesos | checkpoint `.pt` en esquema LibreYOLO (tensores upstream sin modificar) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GMFlow en configuración scale1, descrita en el paper "Unifying Flow, Stereo and Depth Estimation" (Xu et al., IEEE TPAMI 2023). GMFlow aborda el flujo óptico como un problema de matching global: extrae características de ambas imágenes, calcula una matriz de correlación a resolución reducida (1/8) y realiza un matching global sobre ella, seguido de un upsampling convexo para recuperar el campo de flujo denso a resolución completa. La variante scale1 reduce el coste computacional frente a configuraciones de mayor resolución, lo que la hace adecuada para inferencia rápida.

El entrenamiento se realizó en dos fases secuenciales: primero sobre el dataset sintético FlyingChairs y después sobre FlyingThings3D, ambos datasets estándar de flujo óptico con ground truth denso generado sintéticamente. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de ajuste fino posteriores, algo esperable en un modelo de visión de este tipo. La modificación introducida por LibreYOLO es exclusivamente de empaquetado: los tensores se envuelven en el esquema de checkpoint de LibreYOLO con tarea `flow`, sin alterar los parámetros aprendidos.

## Capacidades

- Estimación de flujo óptico denso entre dos imágenes consecutivas, con salida `(H, W, 2)` en float32 expresada en píxeles sobre el lienzo original.
- Conversión de la salida a representación visual mediante rueda de color Middlebury (`r.flow.to_rgb()`).
- Integración en la API unificada de LibreYOLO: `LibreYOLO("LibreUniMatchs-flow.pt")` y llamada con una lista de dos rutas de imagen.
- Procesamiento de pares de fotogramas en pipelines de vídeo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües, de generación de texto, código, matemáticas, visión general, audio ni modo de razonamiento.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Estimación de movimiento en vídeo: el modelo recibe dos fotogramas consecutivos y devuelve el campo de flujo denso, útil para análisis de movimiento, seguimiento de objetos y estabilización.
- Estabilización de vídeo: el flujo denso permite estimar el desplazamiento global entre fotogramas y compensar el movimiento de cámara en postproducción.
- Interpolación de fotogramas: el flujo entre dos fotogramas puede usarse para generar fotogramas intermedios en pipelines de aumento de tasa de refresco.
- Seguimiento de objetos y regiones: el campo de flujo sirve como señal auxiliar para propagar máscaras o cajas entre fotogramas en tareas de segmentación y tracking.
- Análisis de escenas dinámicas: en investigación, el flujo denso permite estudiar movimiento de multitudes, tráfico o fluidos a partir de secuencias de vídeo.
- Preprocesamiento para modelos de vídeo: el flujo puede alimentar etapas posteriores de modelos de acción, predicción o reconocimiento de actividades que requieren información de movimiento.
- Prototipado rápido en visión: al integrarse en la API de LibreYOLO junto a tareas de detección, permite construir demos de análisis de vídeo con una sola dependencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser una variante "small" de GMFlow scale1, se espera un consumo moderado, pero no se documentan cifras.
- GPU recomendadas: no disponible. Por el perfil "small, fast" del modelo, es plausible que funcione en GPU de consumo, pero no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: la vía documentada es la librería LibreYOLO (`from libreyolo import LibreYOLO`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| LibreUniMatchs-flow | GMFlow scale1 (matching global 1/8 + upsampling convexo) | Par de imágenes | MIT (declarada por el publicador) | Hugging Face, vía LibreYOLO |
| GMFlow (upstream, scale1) | GMFlow scale1 | Par de imágenes | Sin licencia de pesos separada publicada | Repositorio autonomousvision/unimatch |
| UniMatch (upstream, completo) | UniMatch (flujo, estéreo y profundidad unificados) | Par de imágenes | MIT (código) | Repositorio autonomousvision/unimatch |

No se dispone de datos de rendimiento comparativo (EPE, precisión en KITTI o Sintel) en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia MIT es una interpretación declarada por LibreYOLO: el publicador upstream no publica una licencia de pesos separada, por lo que la concesión MIT es implícita del proyecto publicador y no está confirmada por el autor original. Conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Modelo exclusivamente de visión: no procesa texto, no responde preguntas y no tiene capacidades lingüísticas.
- Entrenado en datasets sintéticos (FlyingChairs, FlyingThings3D); el rendimiento en escenas reales con oclusiones, movimiento no rígido o grandes desplazamientos puede degradarse respecto a modelos ajustados en datasets reales.
- La variante scale1 prioriza velocidad sobre precisión; para máxima calidad en benchmarks de flujo óptico existen configuraciones superiores del mismo linaje.
- No se documentan sesgos específicos, pero al ser un modelo entrenado en datos sintéticos puede presentar sesgos de dominio hacia escenas similares a las de entrenamiento.
- No se documentan riesgos de alucinación en el sentido lingüístico, pero sí es posible que el modelo produzca flujo incorrecto en regiones ocluidas o sin textura.
- No se dispone de información sobre cuantizaciones, latencia ni requisitos de hardware, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0.0 GB de tamaño declarado y 75 descargas, con 0 likes: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreUniMatchs-flow
- Repositorio LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio upstream UniMatch: https://github.com/autonomousvision/unimatch
- Checkpoint upstream GMFlow scale1: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale1-things-e9887eda.pth
- Paper: Xu, Zhang, Cai, Rezatofighi, Yu, Tao y Geiger, "Unifying Flow, Stereo and Depth Estimation", IEEE TPAMI 2023.
