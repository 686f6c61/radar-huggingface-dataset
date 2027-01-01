# intratechs/vicap-tuoi-gioi

## Resumen

ViCap es un modelo de clasificación de imágenes faciales desarrollado por el autor `intratechs` (proyecto ViCap) que predice simultáneamente el grupo de edad y el género a partir de un recorte de rostro. Su propósito es operativo y acotado: seleccionar automáticamente el nivel de embellecimiento facial que aplica la app ViCap en dispositivos móviles, sustituyendo a dos clasificadores provisionales anteriores (`tinylens/gender-classifier-small` y `tinylens/age-classifier-small`).

La arquitectura subyacente es MobileNetV4, un modelo convolucional ligero pensado para inferencia en dispositivo, exportado a ONNX y cuantizado en int8 para su empaquetado en la aplicación. El modelo recibe una imagen RGB de 224x224 con valores en rango 0-1, normaliza internamente a los parámetros estándar de ImageNet y devuelve dos salidas: 9 logits para grupos de edad y 2 logits para género. Se entrenó sobre el dataset FairFace (HuggingFaceM4/FairFace).

Es relevante porque muestra el patrón actual de modelos de visión compactos orientados a inferencia local: ONNX opset 17 con operadores estándar, cuantización int8 para tamaño mínimo, temperaturas de calibración y umbrales de decisión ajustados para compensar el desbalance de clases. Su alcance declarado limita explícitamente el uso a la app ViCap y prohíbe su uso para identificar personas, verificar edad o tomar decisiones sobre individuos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV4 (clasificación de imágenes) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión) |
| Tipos de cuantización | int8 (ONNX) y fp32 |
| Idiomas soportados | vi (según metadatos; modelo de clasificación de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, IR 8), dos variantes: int8 y fp32 |
| Entrada | `image`: float32, tensor [N, 3, 224, 224], RGB, valores 0-1, N dinámico |
| Salidas | `age`: 9 logits; `gender`: 2 logits (Male, Female), sin softmax |
| Clases de edad | `0-2`, `3-9`, `10-19`, `20-29`, `30-39`, `40-49`, `50-59`, `60-69`, `70+` |
| Preprocesado interno | Normalización ImageNet embebida: resta [0.485, 0.456, 0.406], divide [0.229, 0.224, 0.225] |
| Runtime de referencia | ONNX Runtime 1.20.1 (CPU) |
| Dataset de entrenamiento | HuggingFaceM4/FairFace |
| Tamaño del repositorio | 0.0 GB (según metadatos de HF) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo se basa en MobileNetV4, una familia de redes convolucionales optimizadas para eficiencia en dispositivos móviles. La red tiene una única entrada compartida `image` y dos cabezas de salida independientes (`age` con 9 logits y `gender` con 2 logits), lo que corresponde a un esquema de aprendizaje multi-tarea sobre la representación extraída por el backbone.

El entrenamiento se realizó sobre el dataset FairFace (HuggingFaceM4/FairFace). La model card indica que las clases de edad con menos imágenes recibieron mayor peso durante el entrenamiento, lo que introduce un sesgo hacia la predicción de edades jóvenes: la suma de probabilidades `p_tuoi[0] + p_tuoi[1]` no debe interpretarse como una probabilidad calibrada de ser menor. No se indica el número de tokens ni el detalle del esquema de optimización (RLHF, DPO u otros), por tratarse de un modelo supervisado de visión. El modelo no se ha entrenado sobre imágenes crudas: la entrada debe ser un recorte de rostro alineado horizontalmente por los ojos y ampliado aproximadamente un 25% por cada lado, tal como realiza la app ViCap.

Se incluyen temperaturas de calibración por cabeza (1,149 para edad y 0,847 para género en la variante int8) y umbrales de decisión (0,14 para "niño" y 0,85 para género confiable). Los valores de la variante fp32 son distintos y no se detallan en la información disponible. La violación de estos umbrales o de la temperatura degrada la decisión, por lo que la card insiste en no sustituir el umbral de 0,14 por 0,5.

## Capacidades

- Clasificación de grupo de edad en 9 bandas: 0-2, 3-9, 10-19, 20-29, 30-39, 40-49, 50-59, 60-69 y 70+.
- Clasificación de género binaria: Male y Female.
- Inferencia en dispositivo mediante ONNX Runtime, con cuantización int8 para reducir huella.
- Procesamiento por lotes con dimensión `N` dinámica en la entrada.
- Salida en logits con temperaturas de calibración incorporadas en la metodología de la app (no dentro del grafo ONNX).
- Salidas compatibles con los operadores estándar de ONNX (opset 17, IR 8), portables a otros runtimes.
- Ejemplos oficiales en Python (onnxruntime + numpy + pillow) y Rust (`ort` 2.0.0-rc.15).
- Capacidad de integrarse con un detector de rostros externo (la card menciona un script `vi-du/cat_mat.py` para recortar).

## Casos de uso

- Selección de nivel de embellecimiento en la app ViCap: es el caso de uso declarado. El modelo clasifica cada rostro detectado y decide entre nivel "niño", "hombre", "mujer" o "neutro" según los umbrales de la app, permitiendo aplicar ajustes coherentes sin interacción del usuario.
- Procesamiento local de retratos en dispositivos móviles: al ser un modelo ONNX int8 pequeño, puede empaquetarse dentro de la app y ejecutarse en CPU sin enviar imágenes a la nube, manteniendo la privacidad de los usuarios.
- Pipelines de retoque fotográfico por lotes: el modelo puede etiquetar un censo de imágenes con grupos de edad y género para segmentar flujos de trabajo de edición (por ejemplo, aplicar un preset distinto a retratos de adultos y de niños).
- Validación de preprocesado en desarrollo: gracias a la salida en logits y a los umbrales documentados, sirve como referencia para comprobar que el pipeline de detección y alineamiento facial (rotación por ojos, ampliación del 25%, reescalado a 224x224) produce entradas consistentes.
- Investigación sobre sesgos en clasificación de atributos faciales: por su licencia MIT y su dataset público (FairFace), puede usarse como base reentrenable para estudiar efectos de rebalanceo ponderado en las clases de edad.
- Benchmark de referencia en ONNX apps móviles: sus dos variantes (int8 y fp32) permiten medir cuánto pierde la cuantización int8 respecto a fp32 en la práctica, con el código oficial de Python y Rust como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de exactitud, F1 ni comparativas cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La app lo ejecuta en CPU; el tamaño del modelo no se detalla en los metadatos (repo reportado como 0.0 GB).
- GPU recomendadas: no disponible. El runtime de referencia es ONNX Runtime 1.20.1 sobre CPUExecutionProvider.
- Compatibilidad con GPU de consumo: no especificada. Dado el carácter móvil del caso de uso, está orientado a CPU de dispositivo.
- Opciones de despliegue:
  - ONNX Runtime 1.20.1 (probado).
  - `ort` 2.0.0-rc.15 para Rust (probado y verificado paridad con Python).
  - Cualquier runtime que soporte ONNX opset 17 con operadores estándar.
  - vLLM, llama.cpp, Ollama y TGI no aplican: son runtimes de modelos de lenguaje y este es un modelo de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `intratechs/vicap-tuoi-gioi` | MobileNetV4 | Edad (9 clases) + género (2 clases) en un solo modelo | ONNX int8 / fp32 | MIT | Publicado |
| `tinylens/gender-classifier-small` | no disponible | Género | no disponible | no disponible | Sustituido por ViCap según la card |
| `tinylens/age-classifier-small` | no disponible | Edad | no disponible | no disponible | Sustituido por ViCap según la card |

La información disponible no permite una comparativa numérica de rendimiento entre ViCap y los modelos `tinylens` que reemplaza. La card únicamente indica que los sustituye y que los nuevos modelos combinan ambas tareas en una sola inferencia.

## Limitaciones y advertencias

- Restricción de uso explícita en la card: no usar para reconocimiento de identidad, verificación de edad ni para tomar decisiones sobre personas.
- Sesgo hacia clases jóvenes: el rebalanceo de pesos durante el entrenamiento hace que la suma `p_tuoi[0] + p_tuoi[1]` no sea calibrada, y la card advierte de no usar 0,5 como umbral.
- Sensibilidad al preprocesado: la imagen de entrada debe estar recortada mediante alineación por ojos y ampliación del 25%; desviaciones degradan la precisión.
- Normalización duplicada: el grafo ONNX ya aplica la normalización ImageNet; aplicar otra externamente invalida las predicciones.
- Salida sin softmax: requiere aplicar softmax manualmente, con las temperaturas indicadas, antes de interpretar las probabilidades.
- Umbrales dependientes de la variante: los valores de temperatura y umbral de la variante fp32 no se detallan en la información disponible.
- Mayor riesgo de alucinación no aplicable (es un modelo de visión cerrado), pero sí hay riesgo de clasificación errónea en rostros con oclusiones, iluminación adversa o perspectivas no frontales.
- Cobertura demográfica y étnica ligada al dataset FairFace; no se especifican métricas por subgrupo ni el impacto de la cuantización int8 en la precisión.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el modelo se publicó y actualizó el mismo día (2027-01-01) y no hay evidencia externa de uso.
- La licencia MIT permite uso comercial, pero la card declara restricciones de uso por motivos éticos que conviene respetar aunque no sean exigibles legalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intratechs/vicap-tuoi-gioi
- Dataset utilizado: https://huggingface.co/datasets/HuggingFaceM4/FairFace
- No se han encontrado al repositorio de la app ViCap ni al paper de MobileNetV4 en la información disponible.
