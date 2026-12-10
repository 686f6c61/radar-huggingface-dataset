# hassnain973/wheat_disease_classifier

## Resumen

El Wheat Disease Classifier es un modelo de clasificacion de imagenes desarrollado por Muhammad Hassnain y Allah Nawaz en el marco del proyecto de fin de carrera CropCare AI, en el Government Graduate College de Sahiwal (Pakistan). Su proposito es identificar enfermedades en hojas de trigo a partir de fotografias, una tarea de vision por computador aplicada al ambito agricola. El modelo se distribuye en formato TensorFlow Lite con cuantizacion de rango dinamico, lo que lo hace apto para despliegue en dispositivos con recursos limitados, como moviles o sistemas embebidos en campo.

Tecnicamente se trata de una red ResNet50 entrenada con TensorFlow/Keras y exportada a TFLite. El repositorio es extremadamente ligero (0.0 GB reportados) y contiene unicamente dos artefactos: el fichero `model.tflite` con los pesos y el fichero `class_names.json` con las etiquetas de clase. No se publican datos sobre el numero de parametros, la longitud de contexto (no aplica, al ser un clasificador de imagenes), el dataset de entrenamiento ni los resultados de evaluacion.

La relevancia del modelo es acotada: se trata de un proyecto academico con 12 descargas y ningun "like" en el momento de la consulta, sin benchmarks publicados y con una model card que indica explicitamente que la evaluacion esta pendiente. Resulta util como referencia educativa o como punto de partida para prototipos de deteccion de enfermedades en trigo, pero no debe considerarse un modelo listo para produccion sin una validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (red neuronal convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | cuantizacion de rango dinamico (dynamic range) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT (la model card contiene ademas una etiqueta `license: other` en conflicto) |
| Formato de pesos | TensorFlow Lite (`.tflite`) |
| Framework de entrenamiento | TensorFlow / Keras |
| Tarea | Clasificacion de imagenes (enfermedades de la hoja de trigo) |
| Tamano del repositorio | 0.0 GB reportados |
| Ficheros incluidos | `model.tflite`, `class_names.json` |

## Arquitectura y entrenamiento

El modelo emplea una ResNet50, una CNN con conexiones residuales de 50 capas ampliamente utilizada en clasificacion de imagenes. La red se entreno con TensorFlow/Keras y se convirtio a TensorFlow Lite aplicando cuantizacion de rango dinamico, una tecnica que reduce el peso del modelo cuantizando los pesos a enteros de 8 bits mientras mantiene las activaciones en coma flotante durante la inferencia. Esto reduce el tamano del fichero y acelera la ejecucion en CPU, a costa de una ligera perdida de precision frente al modelo original en coma flotante.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, las clases concretas (el autor solo indica que estan en `class_names.json`), el numero de epocas, las tecnicas de aumento de datos ni si se aplico algun ajuste fino. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del uso de ResNet50 con transferencia de aprendizaje (no confirmado en la model card) y la exportacion a TFLite. La model card menciona que la evaluacion se realizara con accuracy, precision, recall, macro F1 y matriz de confusion, pero los resultados no estan publicados.

## Capacidades

- Clasificacion de imagenes de hojas de trigo en categorias de enfermedad (las etiquetas concretas estan en `class_names.json` y no se detallan en la model card).
- Inferencia en dispositivos de bajos recursos gracias al formato TensorFlow Lite con cuantizacion de rango dinamico.
- Integracion en aplicaciones moviles o embebidas mediante el interprete de TensorFlow Lite.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), audio ni ninguna capacidad multimodal mas alla de la clasificacion de imagenes.

## Casos de uso

- Aplicacion movil de diagnostico en campo: el modelo puede integrarse en una app Android o iOS mediante el interprete TFLite para que un agricultor fotografíe una hoja de trigo y obtenga una prediccion preliminar de la enfermedad, sin necesidad de conexion a internet.
- Prototipo educativo de vision por computador: sirve como ejemplo practico de transferencia de aprendizaje con ResNet50 y despliegue en TFLite para cursos y talleres de aprendizaje automatico.
- Sistema de alerta temprana en explotaciones agricolas: combinado con capturas periodicas de imagenes, podria emplearse para detectar brotes de enfermedad en parcelas de trigo y activar avisos al agricultor.
- Herramienta de apoyo a tecnicos agricolas: como primera criba en la identificacion de enfermedades antes de un analisis fitopatologico mas detallado, reduciendo el tiempo de triaje.
- Investigacion sobre clasificacion de enfermedades de cultivos: punto de partida para comparar arquitecturas (ResNet50 frente a EfficientNet, MobileNet, etc.) en el mismo dominio.
- Despliegue en dispositivos edge sin GPU: al estar cuantizado y en formato TFLite, puede ejecutarse en Raspberry Pi u otros SoC con CPU ARM para monitorizacion continua en invernadero o campo.
- Base para un pipeline de datos agricolas: las predicciones podrian registrarse junto con metadatos (fecha, ubicacion, variedad de trigo) para construir series temporales de incidencia de enfermedades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion (accuracy, precision, recall, macro F1 y matriz de confusion) se realizara y se anadira tras las pruebas, pero no incluye cifras. Tampoco se dispone de datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al ser un modelo ResNet50 cuantizado a TFLite, el consumo de memoria es reducido y cabe en dispositivos con pocos cientos de MB de RAM.
- GPU recomendadas: no requiere GPU; el modelo esta pensado para inferencia en CPU mediante el interprete TFLite.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU, aunque el interprete TFLite no aprovecha GPU por defecto.
- Opciones de despliegue: TensorFlow Lite (interprete Python, Android, iOS), TensorFlow Lite Delegate para GPU o NNAPI en moviles; no aplica vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de la categoria, cabria comparar con clasificadores de enfermedades de cultivos basados en MobileNetV2 o EfficientNet, pero no se han facilitado datos de rendimiento de este modelo que permitan una comparacion rigurosa. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- La model card advierte que las predicciones estan destinadas a la identificacion preliminar de enfermedades del trigo y a fines educativos; los resultados pueden variar con la calidad de la imagen y las condiciones reales del campo.
- No se han publicado metricas de evaluacion, por lo que se desconoce su precision real y su robustez ante imagenes fuera de distribucion.
- El modelo solo cubre el trigo; no es aplicable a otros cultivos ni a tareas generales de vision.
- Posible riesgo de sesgo si el dataset de entrenamiento procede de una region o variedad de trigo concreta (no documentado), lo que limitaria su generalizacion a otras zonas geograficas.
- Riesgo de clasificacion erronea ante imagenes con poca luz, desenfoque, oclusiones o enfermedades no representadas en las clases de entrenamiento.
- La licencia MIT figura en la model card, pero tambien aparece una etiqueta `license: other` en conflicto; conviene verificar los terminos antes de un uso comercial.
- No apto para produccion sin validacion independiente y sin una evaluacion sobre datos reales de campo.
- No dispone de documentacion sobre el dataset, el proceso de entrenamiento ni las clases, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hassnain973/wheat_disease_classifier
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
