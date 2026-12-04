# LeonardoDiasRR/detectorr-models

## Resumen

Detectorr-models es un repositorio de pesos y motores de inferencia para el sistema de detección de objetos Detectorr, desarrollado por LeonardoDiasRR. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de una colección de pesos YOLO (familia yolo26n) especializados en tres tareas de visión por computador: seguimiento de cuerpos, detección de rostros y detección de matrículas de vehículos. Los pesos se distribuyen tanto en formato PyTorch (`.pt`) como en motores TensorRT precompilados para aceleración en GPU.

El repositorio resuelve el problema de despliegue de un pipeline de detección en producción: ofrece artefactos compilados para cuatro arquitecturas de GPU (Turing, Ampere, Hopper y Blackwell) con perfiles de optimización de batch y resolución definidos, junto con un manifiesto de hashes SHA-256 y un instalador que verifica la integridad de cada archivo. Esto es relevante para equipos que necesitan baja latencia en inferencia por cámara y quieren evitar recompilar motores TensorRT en cada despliegue.

La relevancia del repositorio es operativa más que algorítmica: la innovación está en la ingeniería de despliegue (perfiles de compilación, portabilidad por capacidad de cómputo, medición de VRAM por contexto de ejecución) y no en una arquitectura nueva. El tamaño del repositorio es de 0,6 GB y la licencia es AGPL-3.0, lo que condiciona su uso en productos de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia yolo26n), exportada a ONNX y compilada a TensorRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 en los motores TensorRT; pesos PyTorch en precisión nativa no especificada |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch), `.engine` (TensorRT), ONNX como paso intermedio de exportación |

## Arquitectura y entrenamiento

Los pesos corresponden a la familia yolo26n, una variante de la arquitectura YOLO de ultralytics (versión 8.4.220 en la pila de compilación). Se ofrecen tres modelos: `yolo26n.pt` para detección y seguimiento de cuerpos, `yolo26n-face.pt` para rostros y `yolo26n-license-plate.pt` para matrículas. La información disponible no detalla el dataset de entrenamiento, el número de imágenes ni si se aplicaron técnicas de aumento de datos o destilación; únicamente se documenta el proceso de exportación y compilación.

La innovación técnica del repositorio reside en el pipeline de compilación TensorRT: se exporta ONNX dinámico con opset 17 y se compila con FP16 y un workspace de 6 GiB, usando perfiles de optimización de batch y lado de imagen. Cada arquitectura se compiló en una GPU de su misma familia (RTX 2080 Super para Turing, RTX 3060 para Ampere, H200 para Hopper y RTX 5060 Ti para Blackwell), lo que garantiza que los motores se generaron en hardware representativo. Existe además una variante `track-b16x32` con batch máximo de 32 para el modelo de seguimiento, pensada para escenarios de muchas cámaras concurrentes.

## Capacidades

- Detección de objetos en imágenes y vídeo para tres clases de tarea: cuerpos/personas, rostros y matrículas de vehículos.
- Seguimiento (tracking) de cuerpos mediante el modelo `yolo26n` con perfil de batch 1.
- Detección de rostros con soporte de recortes rectangulares (por ejemplo 512×640) gracias al perfil de lado mínimo 32.
- Detección de matrículas con el mismo soporte de recortes rectangulares (por ejemplo 640×320).
- Inferencia acelerada en GPU mediante motores TensorRT FP16 para cuatro arquitecturas: Turing (sm_75), Ampere (sm_86), Hopper (sm_90) y Blackwell (sm_120).
- Procesamiento por lotes configurable: batch hasta 16 en rostros y matrículas, y hasta 32 en la variante `track-b16x32`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Videovigilancia con múltiples cámaras: el modelo `yolo26n` con perfil de batch 1 y 17,4 MiB de VRAM por contexto permite desplegar un contexto de ejecución por cámara en una sola GPU, escalando horizontalmente el número de cámaras según la memoria disponible.
- Control de acceso y análisis de afluencia: el modelo de rostros con batch hasta 16 y aproximadamente 293 MiB por contexto sirve para detectar caras en flujos de entrada y contar personas en tiempo real.
- Gestión de aparcamiento y peajes: el modelo de matrículas con batch hasta 16 y aproximadamente 278 MiB por contexto permite leer placas en imágenes de entrada y salida de recintos, con recortes rectangulares compatibles con cámaras de formato panorámico.
- Analítica de tráfico urbano: la variante `track-b16x32` con batch máximo de 32 y 550–569 MiB por contexto está pensada para procesar muchas cámaras o fotogramas simultáneos en un mismo nodo GPU, reduciendo el coste por flujo.
- Despliegue en estaciones de trabajo con GPU de consumo: los motores para Turing (RTX 2080 Super) y Ampere (RTX 3060) permiten ejecutar el pipeline en hardware asequible sin recompilar, siempre que la capacidad de cómputo coincida.
- Integración en pipelines de vídeo existentes: al ofrecer pesos `.pt` y motores `.engine` con hashes verificables, el repositorio encaja en procesos de CI/CD que descargan artefactos, verifican SHA-256 y despliegan el motor correspondiente a la GPU destino.
- Prototipado rápido con PyTorch: los pesos `.pt` permiten experimentar con ultralytics antes de compilar el motor TensorRT definitivo para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta mediciones de VRAM por contexto de ejecución (17,4 MiB para track estándar, aproximadamente 293 MiB para rostros, aproximadamente 278 MiB para matrículas y 550–569 MiB para `track-b16x32`), sin métricas de precisión (mAP), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada por contexto de ejecución: 17,4 MiB para el modelo de seguimiento con batch 1; aproximadamente 293 MiB para rostros con batch 16; aproximadamente 278 MiB para matrículas con batch 16; 550–569 MiB para `track-b16x32` con batch 32.
- La reserva de VRAM escala con el batch máximo del perfil, por lo que conviene elegir el menor batch máximo que la aplicación vaya a enviar realmente.
- GPU compatibles: arquitecturas Turing (sm_75), Ampere (sm_86), Hopper (sm_90) y Blackwell (sm_120). Los motores se compilaron en RTX 2080 Super, RTX 3060, H200 y RTX 5060 Ti respectivamente.
- Cabe en GPU de consumo: sí, en tarjetas Turing y Ampere (por ejemplo RTX 2080 Super y RTX 3060), siempre que la capacidad de cómputo coincida con la del motor.
- Un motor TensorRT no es portable entre capacidades de cómputo ni entre versiones de TensorRT: debe coincidir con el sufijo `sm_` y la versión del directorio.
- Opciones de despliegue: TensorRT 11.4.0.106 con motores precompilados, o ultralytics 8.4.220 con los pesos PyTorch `.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Formatos | Licencia | Despliegue acelerado | Disponibilidad |
|---|---|---|---|---|---|
| Detectorr-models (yolo26n) | Detección de cuerpos, rostros y matrículas | `.pt`, `.engine` TensorRT | AGPL-3.0 | Motores TensorRT FP16 para 4 arquitecturas | Hugging Face y GitHub del autor |
| YOLOv8/YOLO11 de ultralytics | Detección de objetos genérica | `.pt`, ONNX, TensorRT | AGPL-3.0 | Requiere compilación propia de motores | Repositorio oficial de ultralytics |
| Detectron2 (FAIR) | Detección y segmentación | PyTorch | Apache-2.0 | No incluye motores precompilados | Repositorio oficial de Facebook AI |
| YOLO-NAS (Deci) | Detección de objetos | PyTorch, ONNX | Apache-2.0 | Requiere exportación propia | Repositorio de Deci |

La comparativa es aproximada: Detectorr-models no aporta una arquitectura nueva, sino artefactos compilados y verificables de la familia YOLO. Su ventaja frente a ultralytics es la disponibilidad de motores TensorRT ya compilados con perfiles medidos; su desventaja es el alcance limitado a tres tareas concretas y la dependencia de la versión exacta de TensorRT.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier ficha que lo trate como LLM sería incorrecta.
- Los motores TensorRT no son portables: solo cargan en la misma capacidad de cómputo (`sm_`) y la misma versión de TensorRT indicadas en el nombre del directorio.
- El instalador `install.sh` solo selecciona los archivos del perfil estándar; la variante `track-b16x32` no se instala automáticamente y requiere selección manual.
- La reserva de VRAM se calcula por el shape máximo del perfil, no por el uso real; un batch máximo sobredimensionado desperdicia memoria por cámara.
- No se documentan métricas de precisión (mAP), sesgos del dataset de entrenamiento ni dominios de aplicación validados; el rendimiento en condiciones reales distintas a las de entrenamiento es desconocido.
- Riesgo de falsos positivos y negativos inherente a la detección de objetos, sin umbrales de confianza documentados en la información disponible.
- La licencia AGPL-3.0 impone obligaciones de liberación del código fuente a quienes ofrezcan el modelo como servicio en red; es una restricción relevante para uso comercial en productos SaaS.
- El repositorio legado `LeonardoDiasRR/detectorr-multi-models` no se usa y no debe tomarse como referencia; el repositorio canónico es este.
- Los pesos y motores se publicaron entre noviembre y diciembre de 2026; la pila de compilación (TensorRT 11.4.0.106, ultralytics 8.4.220, opset 17) está fijada y puede quedar desactualizada respecto a versiones posteriores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LeonardoDiasRR/detectorr-models
- Repositorio GitHub del proyecto: https://github.com/LeonardoDiasRR/detectorr
- Manifiesto de despliegue (referencia de rutas y SHA-256): `deploy/models-manifest.env` en el repositorio GitHub
- Script de compilación de motores: `build_engine_batched.py` en el repositorio GitHub
- Repositorio legado (no usado): https://huggingface.co/LeonardoDiasRR/detectorr-multi-models
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
