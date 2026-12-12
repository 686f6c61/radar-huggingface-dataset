# dawahealth/ultrasam-fetal-abdomen

## Resumen

UltraSam es un modelo de segmentación de imágenes médicas desarrollado por Dawa Health, una organizacion centrada en salud materna en entornos de bajos recursos. Se trata de un ajuste fino del Segment Anything Model (SAM) en su variante ViT-b, especializado en la segmentacion automatica del abdomen fetal en ecografias obstetricas 2D. El modelo parte de los pesos preentrenados de SAM y se adapta al dominio de la ecografia fetal, un tipo de imagen con caracteristicas muy distintas a las fotografias naturales sobre las que SAM fue entrenado originalmente.

El modelo resuelve un problema concreto: la medicion manual del abdomen fetal es lenta y requiere personal especializado, algo escaso en muchos contextos clinicos. UltraSam automatiza esta tarea con un Dice de 0,9421 e IoU de 0,8929, y esta pensado para integrarse en la aplicacion movil de salud materna de Dawa Health. Su tamano de repositorio (0,4 GB) y su arquitectura ViT-b (~93M parametros) lo hacen relativamente ligero para despliegue.

La relevancia actual del modelo radica en su enfoque practico de salud global: un ajuste fino de SAM orientado a un caso de uso clinico concreto, con licencia AGPL-3.0 y pruebas automatizadas de inferencia. No obstante, es un modelo de nicho, con cero descargas y sin validacion publicada mas alla de las metricas declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM ViT-b (Segment Anything Model, Vision Transformer base) ajustado |
| Parametros totales | ~93M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 1024x1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | AGPL-3.0-only |
| Formato de pesos | .pth (PyTorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

UltraSam se basa en SAM ViT-b, un transformer de vision con un codificador de imagen (image encoder) y un decodificador de mascaras (mask decoder). El codificador procesa la imagen de entrada a 1024x1024 pixeles y produce embeddings; el decodificador genera las mascaras de segmentacion. El modelo cuenta con aproximadamente 93 millones de parametros y utiliza patch embedding de 768x3x16x16, segun las pruebas de validacion descritas en la model card.

El ajuste fino se realizo sobre imagenes de ecografia obstetrica 2D para la tarea especifica de segmentar el abdomen fetal. La model card no detalla el numero de imagenes de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de aumento de datos o validacion cruzada. Tampoco se especifica si hubo ajuste con RLHF (no aplicable en segmentacion) ni detalles sobre la funcion de perdida mas alla de la evaluacion con Dice e IoU. La innovacion principal es la adaptacion de un modelo de segmentacion generalista (SAM) a un dominio medico especializado, con un pipeline de preprocesamiento documentado (redimensionado a 1024, normalizacion a [0,1], conversion a tensor CHW y dimension de batch).

## Capacidades

- Segmentacion de imagenes: genera mascaras de segmentacion del abdomen fetal en ecografias obstetricas 2D.
- Preprocesamiento integrado: pipeline documentado para redimensionar, normalizar y convertir imagenes a tensores de entrada (1x3x1024x1024).
- Evaluacion cuantitativa: incluye funciones para calcular Dice e IoU con umbral de 0,5.
- Inferencia verificada: suite de pruebas automatizadas (23 tests, 96% de cobertura) que valida carga de checkpoint, arquitectura, finitud de pesos y determinismo.
- No soporta tool calling ni function calling (es un modelo de segmentacion, no un LLM).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (modelo de vision; la unica etiqueta de idioma es "en").
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la segmentacion.

## Casos de uso

- Medicion automatica del abdomen fetal: el modelo segmenta el abdomen en ecografias 2D, lo que permite calcular biometricos como la circunferencia abdominal de forma automatizada. Es adecuado por su Dice de 0,9421 en esta tarea concreta.
- Asistencia a sonografistas en entornos de bajos recursos: integrado en la aplicacion movil de Dawa Health, ayuda a personal con menos experiencia a obtener mediciones consistentes, reduciendo la dependencia de especialistas.
- Triaje y cribado prenatal: al automatizar la segmentacion, permite procesar ecografias de forma rapida y derivar casos que requieran revision clinica, optimizando el tiempo del personal sanitario.
- Investigacion en salud materna: sirve como base para estudios sobre estimacion de peso fetal y deteccion de anomalias del crecimiento, al proporcionar mascaras de abdomen reutilizables.
- Desarrollo de herramientas de imagen medica: los desarrolladores pueden integrar el checkpoint en pipelines propios (ONNX, PyTorch) gracias al pipeline de preprocesamiento documentado y a las pruebas de inferencia incluidas.
- Educacion y formacion: permite comparar segmentaciones automaticas con las manuales de estudiantes de sonografia, usando las metricas Dice e IoU incluidas.
- Control de calidad en ecografia: la mascara generada puede usarse para verificar que el plano abdominal es correcto antes de la medicion, como paso previo a la revision humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dice Score | 0,9421 |
| IoU (Jaccard) | 0,8929 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las cifras anteriores son las declaradas por el autor en la model card; no se especifica el conjunto de validacion ni el numero de imagenes evaluadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~93M parametros y entrada de 1024x1024, la huella es moderada (tipicamente unos pocos GB en FP32, menos en FP16). No se confirma en la informacion proporcionada.
- GPU recomendadas: no especificadas. Por tamano, cabria en GPUs consumer (RTX 3060/4090) y en A100/H100 para lotes grandes.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo (~93M parametros) y el repositorio de 0,4 GB, aunque no se confirma.
- Opciones de despliegue: PyTorch (checkpoint .pth), ONNX (mencionado como posible en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a segmentacion de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UltraSam (este) | ~93M | Imagen 1024x1024 | Dice 0,9421; IoU 0,8929 | AGPL-3.0 | Hugging Face |
| SAM ViT-b (original) | ~93M | Imagen 1024x1024 | No especializado en ecografia fetal | Apache-2.0 | Publico |
| Otros SAM ajustados a dominio medico | no disponible | no disponible | no disponible | variable | no disponible |

La comparacion directa con alternativas especializadas en segmentacion fetal no esta disponible en la informacion proporcionada. El referente mas claro es el SAM ViT-b original, del que UltraSam deriva, pero no se aportan metricas del original sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- No validado para otras estructuras fetales (cabeza, femur, etc.); su uso fuera del abdomen fetal no esta respaldado.
- No es una herramienta de diagnostico autonoma: la model card exige revision por un clinico cualificado.
- No validado en ecografias 3D; solo se contempla ecografia obstetrica 2D.
- Sesgos conocidos: no se documentan, pero al ser un ajuste fino sobre un dataset no descrito, podria tener sesgos demograficos o de equipamiento no evaluados.
- Riesgo de alucinacion: en segmentacion se traduce en mascaras incorrectas o incompletas; la metrica Dice de 0,9421 es agregada y no garantiza robustez en casos dificiles.
- Limitaciones de idioma: solo etiqueta "en"; no aplica a texto, pero la documentacion y el soporte estan en ingles.
- Restricciones de licencia: AGPL-3.0 implica que el despliegue como servicio en red obliga a liberar el codigo modificado bajo la misma licencia; para uso comercial propietario es necesario contactar con Dawa Health (hello@dawahealth.co).
- Madurez: cero descargas y cero likes en Hugging Face; no hay evidencia de uso en produccion fuera de la aplicacion del propio autor.
- No se especifican el dataset de entrenamiento, el conjunto de validacion ni la metodologia de evaluacion, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dawahealth/ultrasam-fetal-abdomen
- Web de Dawa Health: https://dawahealth.co
- Segment Anything (SAM): https://segment-anything.com/
- Contacto comercial: hello@dawahealth.co
- Citacion (BibTeX en model card): dawahealth2024ultrasam
