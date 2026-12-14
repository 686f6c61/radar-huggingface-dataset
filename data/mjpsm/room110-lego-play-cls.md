# mjpsm/room110-lego-play-cls

## Resumen

`mjpsm/room110-lego-play-cls` es un clasificador de imágenes basado en YOLO11s-cls (Ultralytics) que determina si un fotograma completo de la cámara de la sala 110 muestra a un niño jugando o manipulando robots de Lego en la mesa de robótica. Devuelve una de dos etiquetas: `kids_lego_play` o `no_play`, y se utiliza para disparar notificaciones del tipo "niños detectados usando robots de Lego en la sala 110".

El modelo lo publica el usuario `mjpsm` y está pensado para un caso de uso muy concreto: monitorización de una única cámara AXIS M3044-V en una sala concreta. No es un modelo de propósito general, sino una primera versión entrenada con un conjunto de datos muy pequeño (23 fotogramas reales de una sesión de unos 25 minutos, ampliados sintéticamente hasta unas 1.400 imágenes) y evaluado sobre una posición de cámara reservada.

Su relevancia es limitada fuera de ese entorno: sirve como ejemplo de pipeline de clasificación con YOLO11 y de aumento de datos sintético mediante segmentación e inpaiting, pero no debe considerarse un detector fiable de niños en otros contextos. La licencia AGPL-3.0, heredada de Ultralytics YOLO11, condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-cls (clasificador de imágenes Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de Ultralytics) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics), fichero `room110-lego-play.pt` |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes YOLO11s-cls de Ultralytics, entrenado para clasificar fotogramas completos en dos clases (`kids_lego_play` y `no_play`). La entrada debe rellenarse a un cuadrado (letterbox) antes de la inferencia, ya que el modelo se entrenó así; el recorte central elimina los extremos de la mesa. En el ejemplo de la model card se usa `imgsz=384` en inferencia.

El entrenamiento parte de 23 fotogramas etiquetados de una sesión de unos 25 minutos (2026-12-12). Cada persona se localizó con YOLO11x-seg y se etiquetó manualmente como adulto o niño, enmascarando a quienes estaban demasiado cerca de la lente o cortados en el borde. A partir de esos fotogramas se generaron escenas sintéticas con etiquetas exactas: eliminación de personas mediante alineación ORB + homografía RANSAC y copia del fondo real (mediana por píxel de varios fotogramas alineados, con inpaiting solo para huecos pequeños); adición de niños y adultos recortados con sus máscaras de segmentación, escalados según la perspectiva de la sala y ajustados en color; y cambios fotométricos (brillo, contraste, tono, desenfoque, ruido, JPEG). Un verificador de modelo grande rechazó composiciones con personas sin etiquetar. El conjunto se amplió a unas 1.400 imágenes.

El entrenamiento se realizó hasta 30 épocas, a 384 px sobre fotogramas rellenados a cuadrado, con recortes que conservan al menos el 85 % del fotograma. La última posición de cámara de la sesión se reservó íntegramente para evaluación; el modelo publicado se reentrenó después con todos los fotogramas etiquetados con la misma receta.

## Capacidades

- Clasificación binaria de fotogramas completos: `kids_lego_play` frente a `no_play`.
- Detección de la presencia de niños en la mesa de robots de Lego (no localización por caja, solo etiqueta global).
- Inferencia rápida sobre imágenes de cámara con entrada rellenada a cuadrado (letterbox) y tamaño de 384 px.
- Integración con la librería Ultralytics (`YOLO(...).predict(...)`) y descarga de pesos vía `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Notificaciones de uso de la mesa de robótica en la sala 110: el modelo clasifica cada fotograma y, en el proyecto original, se ejecuta cada 2 s y solo dispara la alerta tras dos respuestas "jugando" consecutivas, lo que reduce falsos positivos por fotogramas aislados.
- Monitorización de ocupación de un aula concreta: al devolver una etiqueta global, permite registrar intervalos en los que hay actividad infantil en la mesa sin necesidad de detección por persona.
- Prototipo de pipeline de visión con YOLO11: sirve como referencia para construir clasificadores de escena con aumento de datos sintético (eliminación e inserción de personas con segmentación e inpaiting).
- Filtro previo en un sistema mayor de robótica educativa: el clasificador puede actuar como etapa barata que decide si merece la pena ejecutar un detector más costoso (por ejemplo, YOLO11x-seg) sobre el fotograma.
- Validación de técnicas de composición sintética: el propio proceso de generación de negativos (escenas con los niños eliminados) permite comprobar que el modelo mira a las personas de la mesa y no solo a la sala.
- Investigación sobre sesgos en clasificadores de apariencia: el modelo documenta explícitamente que "niño" significa "parece un niño al etiquetador" según altura y constitución, lo que lo convierte en un caso de estudio útil sobre límites de la clasificación basada en apariencia.
- Demostración educativa de despliegue con Ultralytics y Hugging Face: el código de la model card muestra el flujo completo de descarga, preprocesado letterbox e inferencia.

## Benchmarks y rendimiento

| Metrica | Este modelo | Regla anterior YOLOE "robot junto a un niño" |
|---|---|---|
| Fotogramas reales evaluados | 16 | 16 |
| Exactitud real | 94 % | 62 % (10/16) |
| Fotogramas reales "jugando" detectados | 6/7 | no disponible |
| Fotogramas reales "no jugando" correctos | 9/9 | no disponible |
| Exactitud en validación sintética | 96 % de 89 | no disponible |
| Sintéticos "no jugando" (niños eliminados) correctos | 42/44 | no disponible |

La evaluación se realizó sobre una posición de cámara reservada no usada en entrenamiento; el modelo publicado se reentrenó después con todos los fotogramas etiquetados con la misma receta. Los negativos reales disponibles eran fotogramas de manipulación de cámara o del techo, ya que la sesión no contenía momentos reales de "sala en uso sin nadie en la mesa".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (YOLO11s-cls, fichero en un repositorio de 0,0 GB) es previsible que quepa en cualquier GPU consumer, aunque no se publica una cifra concreta.
- GPU recomendadas: no disponible. Al ser un clasificador pequeño a 384 px, cualquier GPU moderna (incluidas RTX 4090, A100 o H100) es sobrada; también es viable en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer reciente, aunque no se aporta medición.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict(...)`), con descarga de pesos mediante `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI (estas últimas no aplican a un clasificador de visión).
- Latencia y throughput estimados: no disponibles. En el proyecto original se ejecuta cada 2 s, pero no se publica latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mjpsm/room110-lego-play-cls` | Clasificador de imagen YOLO11s-cls | no disponible | no aplica | 94 % en 16 fotogramas reales; 96 % en 89 sintéticos | AGPL-3.0 | Hugging Face |
| Regla YOLOE "robot junto a un niño" | Regla heurística sobre detector | no disponible | no aplica | 62 % (10/16) en los mismos fotogramas reales | no disponible | usada en el proyecto original |
| YOLO11s-cls genérico (Ultralytics) | Clasificador de imagen | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLO11x-seg | Segmentación de instancias | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de comparativas con otros clasificadores de escena entrenados para la misma tarea; los únicos datos comparativos publicados son frente a la regla YOLOE anterior.

## Limitaciones y advertencias

- Conjunto de datos muy pequeño y de una sola sesión: 23 fotogramas reales de una sesión de unos 25 minutos, ampliados sintéticamente a unas 1.400 imágenes. Las mismas pocas personas aparecen en entrenamiento y evaluación (la evaluación usa una posición de cámara posterior, no personas nuevas), por lo que la exactitud real en días, personas e iluminación nuevos será inferior a las cifras publicadas. Debe tratarse como una primera versión.
- Solo para la sala 110: construido para una única cámara AXIS M3044-V en una sala concreta; no transfiere a otras salas o cámaras sin reentrenamiento.
- Personas no aprendidas: quienes no pudieron etiquetarse (justo delante de la lente o cortados en el borde) se enmascararon en entrenamiento, por lo que el modelo no tiene respuesta para ellos y a menudo los clasifica como "niño". Es previsible que el recuento de niños se dispare cuando alguien se sienta frente a la cámara.
- Basado en apariencia: "niño" significa "parece un niño al etiquetador", juzgado por altura y constitución en una vista de gran angular; adolescentes y adultos de baja estatura se confundirán.
- No apto para identificar personas: no reconoce individuos y no debe usarse para vigilancia, disciplina ni toma de decisiones sobre personas.
- Privacidad: las imágenes de entrenamiento son de niños y no se publican.
- Negativos reales insuficientes: la sesión no contenía momentos reales de "sala en uso sin nadie en la mesa"; los negativos reales eran fotogramas de manipulación de cámara o del techo. Conviene recoger negativos reales antes de confiar en el modelo.
- Licencia AGPL-3.0 heredada de Ultralytics YOLO11: impone obligaciones de copyleft que afectan al uso comercial y a la distribución de obras derivadas.
- No se documentan sesgos demográficos medidos, ni tasas de alucinación (no aplica a clasificación), ni límites de idioma (modelo sin componente de texto).

## Enlaces

- Hugging Face: https://huggingface.co/mjpsm/room110-lego-play-cls
- Ultralytics YOLO11 (librería y documentación): https://docs.ultralytics.com/models/yolo11/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
