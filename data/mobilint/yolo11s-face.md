# mobilint/YOLO11s-face

## Resumen

YOLO11s-face es un modelo de deteccion de rostros derivado de YOLO11s y entrenado originalmente en el proyecto `yolo-face` de akanametov. La version publicada por mobilint es una version cuantizada y compilada para el acelerador ARIES-RB de Mobilint, distribuida en formato MXQv7 (y con pesos ONNX asociados en el repositorio). Resuelve el problema de deteccion de caras en imagenes, incluyendo escenarios dificiles de la categoria "hard" del conjunto WiderFace.

El modelo es relevante porque demuestra el flujo de despliegue de un detector YOLO11 de tamano pequeno ("s") sobre hardware de inferencia dedicado, con un resultado de hard_ap de 0,82503 en WiderFace (3226 muestras) y una retencion del 99,09 % respecto al modelo de referencia. El repositorio ocupa aproximadamente 0,1 GB y contiene los artefactos necesarios para ejecutar inferencia en los modos `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de objetos de una etapa, familia YOLO11) adaptado a deteccion de rostros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Cuantizacion asimetrica GPTAQ (variante `c0923-asym-gptaq`), formato MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES-RB) y ONNX |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa basado en la arquitectura YOLO11 en su variante pequena (s). El modelo original proviene del repositorio `akanametov/yolo-face`, orientado especificamente a la deteccion de rostros. La version de mobilint es una version cuantizada (`base_model_relation: quantized`) y compilada con su toolchain (hash `2ce0bc8a4676`, release 1.5.1) para el acelerador ARIES-RB, con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de ajuste fino o destilacion en la model card. La evaluacion publicada se realizo sobre WiderFace (3226 muestras, split `val/all-3226`), con un protocolo `widerface/widerface-hard-ap@1` y un resultado de hard_ap de 0,82503.

## Capacidades

- Deteccion de rostros en imagenes, incluyendo caras de pequeno tamano y escenarios dificiles (categoria hard de WiderFace).
- Inferencia en cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelizacion o agregacion en el acelerador ARIES-RB.
- Ejecucion compilada para hardware ARIES-RB mediante el formato MXQv7.
- Exportacion en ONNX para integracion en pipelines de vision por computador.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No dispone de capacidades multilingues ni de modalidades distintas de la imagen.

## Casos de uso

- Control de acceso y verificacion de presencia: el modelo detecta rostros en tiempo real en flujos de camara para activar sistemas de acceso o registrar entradas, aprovechando su bajo coste computacional al ser un YOLO11s.
- Anonimizacion automatica de imagenes: deteccion de caras para aplicar desenfoque o pixelado en fotografias antes de su publicacion, con hard_ap de 0,825 en WiderFace que reduce falsos negativos en caras dificiles.
- Analisis de aforo y conteo de personas: integracion en pipelines de video para contar rostros en escenas concurridas, usando los modos `multi` o `global4`/`global8` segun el despliegue en ARIES-RB.
- Sistemas de videovigilancia en el borde: despliegue en dispositivos con acelerador ARIES-RB para deteccion local de rostros sin enviar video a la nube.
- Preprocesado para reconocimiento facial: el detector actua como etapa previa que recorta y alinea caras antes de pasarlas a un modelo de embedding facial.
- Investigacion en deteccion de caras: uso como baseline cuantizado para comparar la retencion de precision (99,09 % en hard_ap) frente al modelo original en FP32.
- Automatizacion de etiquetado: generacion de bounding boxes preliminares sobre grandes colecciones de imagenes para acelerar la anotacion manual.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| WiderFace (val/all-3226, 3226 muestras) | hard_ap | 0,82503 |
| WiderFace | Retencion de hard_ap respecto al modelo de referencia | 99,09 % |

No se han publicado resultados de benchmarks adicionales (easy, medium, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 11 767 172 bytes (aproximadamente 11,2 MB), lo que sugiere un requisito de memoria muy bajo.
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de Mobilint; no se especifican GPU convencionales compatibles.
- Compatibilidad con GPU de consumo: no disponible; al estar en formato MXQv7 para ARIES-RB, no se garantiza ejecucion en RTX 4090 u otras GPU consumer sin conversion previa desde ONNX.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB (libreria `mobilint`), y exportacion ONNX para ejecucion con ONNX Runtime u otros motores compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s-face (mobilint, cuantizado) | no disponible | no aplica | hard_ap 0,82503 en WiderFace | GPL-3.0 | Hugging Face (mobilint/YOLO11s-face) |
| YOLO11s-face (akanametov, original) | no disponible | no aplica | no disponible en esta ficha | no disponible | GitHub (akanametov/yolo-face) |
| Otros detectores de rostros YOLO-based | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa numerica con alternativas concretas; la unica referencia directa es el modelo original de `yolo-face`, del que este es una version cuantizada.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial implica obligaciones de copyleft; debe revisarse antes de integrar en productos propietarios.
- El modelo esta compilado especificamente para el acelerador ARIES-RB; su ejecucion en otro hardware requiere conversion desde ONNX y puede no reproducir el rendimiento reportado.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en demografias subrepresentadas.
- Riesgo de falsos positivos y falsos negativos en condiciones de oclusion, iluminacion extrema o caras muy pequenas, aunque el benchmark hard de WiderFace mitiga parcialmente esta preocupacion.
- Al ser un modelo de vision, no tiene capacidades linguisticas ni de razonamiento; no debe usarse fuera de tareas de deteccion.
- La cuantizacion asimetrica GPTAQ introduce una perdida de precision del 0,91 % en hard_ap respecto al modelo de referencia; en aplicaciones criticas debe validarse el impacto.
- No se especifican los terminos de uso del acelerador ARIES-RB ni del toolchain de Mobilint, que pueden anadir restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11s-face
- Repositorio del modelo original: https://github.com/akanametov/yolo-face
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLO11s_face
