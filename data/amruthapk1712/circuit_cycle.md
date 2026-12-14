# AmruthaPK1712/Circuit_Cycle

## Resumen

CircuitCycle es una aplicación de clasificación de residuos electrónicos (e-waste) y guía de reciclaje publicada en Hugging Face bajo el identificador `AmruthaPK1712/Circuit_Cycle`. El componente principal es un clasificador de imágenes basado en EfficientNetV2S implementado con TensorFlow/Keras, que reconoce 11 categorías de componentes de portátil (batería, teclado, placa base, RAM, tarjeta WiFi, altavoz, disco duro, pantalla LCD, SSD, ventilador de CPU y procesador) y devuelve un resultado "desconocido" cuando la imagen no supera un umbral de rechazo configurable.

El proyecto se distribuye como una aplicación web Flask con frontend HTML y una interfaz alternativa en Streamlit, que además de clasificar la imagen indica si el componente es peligroso y sugiere puntos de reciclaje por estado en India. Incluye también registro e inicio de sesión de usuarios, scripts de auditoría del dataset y utilidades de entrenamiento y evaluación independiente.

Su relevancia es limitada en el contexto de modelos de IA generativa: no es un modelo de lenguaje ni un modelo fundacional, sino un clasificador de visión de dominio muy específico, empaquetado como demostración de aplicación de reciclaje. El repositorio ocupa 0,1 GB y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2S (clasificador de imágenes, CNN con compound scaling) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida de etiquetas en inglés) |
| Licencia | no disponible |
| Formato de pesos | formato nativo de Keras/TensorFlow (no se especifica extensión; el repo ocupa 0,1 GB) |
| Numero de clases | 11 categorías de componentes de portátil |
| Libreria | Keras / TensorFlow |
| Entrada | imagen (subida o captura de cámara) |
| Umbral de rechazo | incluido en el repositorio junto con el mapeo de clases |

## Arquitectura y entrenamiento

El modelo es un EfficientNetV2S preentrenado en ImageNet y ajustado (fine-tuning) sobre un dataset propio de componentes de portátil. El repositorio incluye el dataset bajo `dataset/Laptop Components Image Dataset to Classify Different Components/`, con 11 carpetas de clase: Battery, Keyboard, Motherboard, RAM, WifiCard, Speaker, HardDiskDrive, LCDScreen, SSD, CPUFan y Processor.

El pipeline de entrenamiento (`backend.train_model`) divide cada clase de forma determinista en 80% entrenamiento, 10% validación y 10% test reservado. Las imágenes duplicadas byte a byte se mantienen en el mismo split, y si un duplicado aparece con etiquetas conflictivas el entrenamiento se detiene. Se excluye la carpeta pre-aumentada para evitar fuga de datos. El script admite `--architecture EfficientNetV2S`, `--validation-fraction 0.1`, `--test-fraction 0.1` y `--seed 42`. Existe además una utilidad de auditoría (`backend.inspect_dataset`) que genera `backend/artifacts/dataset_audit.json` con recuentos por clase, dimensiones, imágenes corruptas y duplicados exactos.

No se documenta el número de tokens ni de imágenes efectivas de entrenamiento, la composición del dataset más allá de las 11 clases, ni si se aplicó aumento de datos adicional, regularización o técnicas de calibración del umbral de rechazo. Tampoco se especifica si el umbral de rechazo se ajustó sobre el conjunto de validación.

## Capacidades

- Clasificación de imágenes de componentes de portátil en 11 categorías.
- Detección de imágenes fuera de distribución mediante un umbral de rechazo que devuelve "unknown".
- Entrada desde subida de fichero o captura de cámara.
- Indicación de si el componente identificado es peligroso o no.
- Recomendación de puntos de reciclaje por estado en India.
- Gestión de cuentas de usuario (registro e inicio de sesión) en la aplicación Flask.
- Interfaz alternativa en Streamlit para clasificación.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión generativa ni capacidades multilingües.

## Casos de uso

- Clasificación de componentes de portátil en puntos limpios: el operador fotografía el componente y la aplicación devuelve la categoría y si es peligroso, lo que permite separar baterías y componentes con riesgo antes de su gestión.
- Guía de reciclaje para ciudadanos en India: tras la clasificación, la aplicación sugiere puntos de reciclaje por estado, reduciendo la barrera de entrada para usuarios sin conocimientos técnicos.
- Auditoría de inventario de componentes en talleres de reparación: el clasificador permite etiquetar rápidamente piezas sueltas (RAM, SSD, ventiladores) para su registro o reventa.
- Educación ambiental en talleres y escuelas: la interfaz Streamlit y la web permiten demostrar el ciclo de vida de un componente y su tratamiento al final de la vida útil.
- Base para un pipeline de triaje en plantas de reciclaje: el modelo puede integrarse como primer filtro de clasificación antes de la inspección manual, siempre que se valide con imágenes reales de la planta.
- Extensión a otras categorías de residuos electrónicos: el script de entrenamiento permite añadir nuevas carpetas de clase y reentrenar EfficientNetV2S con el mismo pipeline de splits y auditoría.
- Evaluación independiente de generalización: el repositorio contempla `dataset/independent_test/<Component>/` para medir el rendimiento con fotos de cámara o de internet sin contaminar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un modo `--benchmark` que estima el tiempo por época y el throughput de inferencia con lotes sintéticos, pero no reporta métricas de precisión, recall, F1 ni matriz de confusión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; EfficientNetV2S es un modelo de visión de tamaño moderado y cabe con holgura en GPU de consumo, aunque el repositorio no publica cifras.
- GPU recomendadas: no disponible. El autor menciona un entorno Windows con NVIDIA RTX 4050, pero señala que el TensorFlow nativo de Windows expone solo CPU, por lo que recomienda WSL2/Linux con CUDA para entrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se especifica el mínimo.
- Opciones de despliegue: aplicación Flask (`backend.app`) y clasificador Streamlit; no se documenta exportación a ONNX, TensorFlow Lite, TensorRT ni integración con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de visión).
- Latencia y throughput estimados: no disponible; el script de benchmark puede medirlos en el entorno del usuario.
- Requisitos de software: Python 3.12, TensorFlow y dependencias de `requirements.txt`; script de arranque `run-project.bat` para Windows PowerShell.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de clasificación de componentes de portátil ni métricas que permitan una comparación rigurosa con alternativas como ResNet, ViT o ConvNeXt ajustados a la misma tarea.

## Limitaciones y advertencias

- Es un clasificador cerrado de 11 clases; cualquier componente fuera de esas categorías solo puede devolverse como "unknown" si supera el umbral de rechazo.
- No se documenta la licencia, por lo que el uso comercial queda sin garantías jurídicas hasta que el autor la especifique.
- No se publican métricas de precisión, recall ni matriz de confusión; no hay evidencia cuantitativa de rendimiento en producción.
- El entrenamiento se ha realizado sobre un dataset propio con posible sesgo de dominio (fotos de un conjunto limitado); la generalización a fotos reales de cámara o de internet no está cuantificada.
- El umbral de rechazo incluido puede no estar calibrado para dominios distintos al de entrenamiento.
- La aplicación está orientada a India (recomendaciones de reciclaje por estado) y las etiquetas de salida están en inglés.
- El entorno de entrenamiento documentado es Windows con TensorFlow en CPU, lo que limita la reproducibilidad y el rendimiento del reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin señales de mantenimiento o comunidad.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/AmruthaPK1712/Circuit_Cycle
- Repositorio GitHub: https://github.com/Ewaste-Classification/E-waste-classification-and-recycling-recommendations.git
- Aplicación local (tras arranque): http://localhost:5000
