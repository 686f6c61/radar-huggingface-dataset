# Laskenta/emotionnet-b0

## Resumen

EmotionNet-B0 es un modelo de clasificacion de imagenes para reconocimiento de expresiones faciales desarrollado por Laskenta (Nnaemeka Kingsley Ugwumba). Clasifica rostros en cinco categorias: felicidad, tristeza, ira, sorpresa y neutro, descartando miedo y asco del conjunto clasico de siete emociones de FER-2013.

El modelo parte de un EfficientNet-B0 preentrenado en ImageNet, con 4,37 millones de parametros, y anade una cabeza clasificadora propia (GAP, dropout, dense swish, dense softmax de cinco clases). Se distribuye en formato Keras 3 (`.keras`) bajo licencia MIT, lo que facilita su integracion en pipelines de TensorFlow.

Su relevancia practica esta en el regimen ligero: la red sola infiere en 10,3 ms en una GPU T4 y en unos 104 ms en cuatro hilos de CPU incluyendo la deteccion y recorte del rostro. Entrena en unos 51 minutos en una T4 y el repo pesa 0,1 GB, lo que lo hace viable para prototipos en borde o servidores modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (pesos ImageNet) + GAP, Dropout 0.3, Dense 256 swish, Dropout 0.3, Dense 5 softmax |
| Parametros totales | 4.378.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224) |
| Tipos de cuantizacion | no disponible (formato Keras sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles) |
| Licencia | MIT (modelo y codigo); consultar licencias de los datasets de entrenamiento |
| Formato de pesos | `.keras` (TensorFlow 2.20 / Keras 3) |

## Arquitectura y entrenamiento

El modelo es una CNN basada en EfficientNet-B0 preentrenada en ImageNet. La entrada es de 224 x 224, en escala de grises replicada a tres canales con valores float de 0 a 255 sin normalizacion adicional. La salida tiene cinco clases en el orden: happiness, sadness, anger, surprise, neutral. El archivo publicado corresponde al modelo propuesto entrenado con semilla 42 (release 2.0.0) y sustituye a la release 1.0.0, entrenada sobre otra particion.

Los datos proceden de FER-2013 y RAF-DB, restringidos a cinco clases (sin miedo ni asco). Se eliminaron duplicados exactos por MD5 (1.470 archivos, 61 de ellos copias de 22 imagenes con etiquetas contradictorias) y se descartaron 19 archivos ilegibles, quedando 42.836 imagenes unicas. Cada clase se reparte en 4.000 imagenes de entrenamiento, 500 de validacion y 500 de test; sorpresa, la clase mas pequena, requirio 122 imagenes de entrenamiento repetidas. Todas las imagenes se convirtieron a escala de grises para evitar que el modelo aprovechase la diferencia de color (RAF-DB) frente a grises (FER-2013) como atajo.

El entrenamiento consta de dos fases: congelacion del backbone y entrenamiento de la cabeza durante 4 epocas con Adam a 1e-3, y despues 26 epocas de red completa con capas BatchNorm congeladas, AdamW (weight decay 1e-4), warmup de 2 epocas hasta 1e-4 y decaimiento coseno. Se aplico label smoothing 0.1, MixUp (alpha 0.2) o CutMix (alpha 1.0) en la mitad de los lotes, y aumentos de volteo, rotacion, zoom, traslacion, contraste y brillo. Se ejecuto en Kaggle con GPU NVIDIA T4 en precision mixta, durante unos 51 minutos.

## Capacidades

- Clasificacion de imagenes de rostros en cinco expresiones faciales: felicidad, tristeza, ira, sorpresa y neutro.
- Deteccion y recorte del rostro mayor como parte del paquete `emotionnet` (`predict` sobre una fotografia).
- Inferencia rapida con el modelo solo (10,3 ms en T4) y con deteccion de rostro incluida (42,7 ms en T4, 103,9 ms en cuatro hilos de CPU).
- Uso directo con TensorFlow/Keras sin dependencias de frameworks de servido.
- No soporta tool calling, agentes, multimodalidad de texto, audio ni generacion de texto: es exclusivamente un clasificador de imagenes.
- No tiene modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis UX en aplicaciones moviles: clasificar grabaciones breves para medir respuestas emocionales a interfaces, aprovechando el bajo coste por inferencia (decenas de milisegundos) y la licencia MIT.
- Investigacion academica en psicologia experimental: etiquetado automatico de conjuntos de fotografias con expresiones dirigidas, usando la salida de probabilidades por clase para posteriores analisis estadisticos.
- Analisis de archivos de fotos y medios: etiquetado y filtrado de imagenes de evento por expresion predominante (por ejemplo, seleccionar candidatas con alta probabilidad de felicidad).
- Prototipos de accesibilidad: detectar expresiones faciales en tiempo real en dispositivos modestos sin GPU dedicada (la inferencia en CPU en cuatro hilos es de unos 104 ms).
- Automatizacion de control de calidad en conjuntos de datos: filtrar imagenes no etiquetadas por expresion y priorizar muestras dudosas (clases tristeza y neutro) para revision humana.
- Docencia en aprendizaje profundo: ejemplo autocontenido de transfer learning sobre EfficientNet-B0 con el codigo y el cuaderno publicados en el repositorio.
- Soporte a estudios de interaccion en entornos controlados (aulas, laboratorios, estudios de usuario) con camara frontal consentida.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test equilibrado de 2.500 imagenes:

| Modelo | Precision | Macro F1 | Macro AUC |
|---|---|---|---|
| Este archivo (semilla 42) | 0,7808 | 0,7823 | 0,9440 |
| Metodo propuesto, cinco semillas | 0,7810 ± 0,0012 | 0,7815 | 0,9446 |
| EfficientNet-B0 estandar, cinco semillas | 0,7602 ± 0,0077 | 0,7602 | 0,9396 |

Resultados por fuente: FER2013 0,7445 y RAF-DB 0,8623. Con test-time augmentation por espejo este archivo alcanza 0,7800 sin esta.

Resultados por clase (media de cinco semillas del metodo propuesto, en %):

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| happiness | 87,84 | 87,52 | 87,68 |
| sadness | 70,15 | 67,60 | 68,84 |
| anger | 79,54 | 71,32 | 75,20 |
| surprise | 88,89 | 88,60 | 88,73 |
| neutral | 65,86 | 75,44 | 70,32 |

En conjuntos no vistos durante el entrenamiento, el mismo metodo alcanzo 68,61% (FER2013 a RAF-DB) y 61,29% (RAF-DB a FER2013).

Tiempos de inferencia: 42,7 ms por fotografia con deteccion de rostro en una T4 y 103,9 ms en cuatro hilos de CPU; la red sola necesita 10,3 ms en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un EfficientNet-B0 de 4,4 millones de parametros, la huella en memoria es muy baja (tipicamente por debajo de 1 GB con lotes pequenos en fp32, aunque no hay dato publicado por el autor).
- GPU recomendadas: NVIDIA T4 (medida oficial); cualquier GPU moderna (A100, H100, L4, RTX 4090, RTX 3090, RTX 3060) sobra para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual y tambien en CPU (medido con cuatro hilos).
- Opciones de despliegue: Keras 3 / TensorFlow 2.20 (formato `.keras`), paquete `emotionnet`, o exportacion y servido con TensorFlow Serving. No hay pesos GGUF ni ONNX disponibles en el repositorio.
- Latencia y throughput estimados: 10,3 ms por imagen (red sola) y 42,7 ms (con deteccion de rostro) en T4; 103,9 ms en cuatro hilos de CPU con deteccion de rostro. El throughput no se publica de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/imagen | Precision en FER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmotionNet-B0 (este) | 4.378.792 | 224 x 224, 5 clases | 0,7808 (test balanceado 2.500) | MIT | Hugging Face, `.keras` |
| EfficientNet-B0 estandar (baseline del autor) | ~4,0 M (base) | 224 x 224, 5 clases | 0,7602 ± 0,0077 | MIT (codigo de referencia) | TensorFlow/Keras |
| Otros clasificadores FER-2013 en Hugging Face | no disponible | variable | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada; la comparacion principal disponible es la linea base del estudio.

## Limitaciones y advertencias

- Solo reconoce cinco clases: miedo y asco no existen en la salida y se asignaran forzosamente a una de las cinco etiquetas.
- Entrenado principalmente con rostros posados y de web (FER-2013 usa imagenes de 48 x 48 pixeles), por lo que la precision caera en expresiones espontaneas, perfiles laterales, iluminacion pobre, mascarillas u oclusiones, y de forma acusada con ruido fuerte.
- Tristeza (F1 0,69) y neutro (F1 0,70) son las clases mas debiles y se confunden entre si a menudo.
- La asignacion de clase es una etiqueta de expresion visible, no una medida de emocion interna; el modelo no puede saber que siente la persona.
- No hay auditoria demografica de los conjuntos de entrenamiento (edad, genero, tono de piel), de modo que el rendimiento puede variar entre grupos.
- El autor desaconseja explicitamente su uso para decisiones sobre personas (contratacion, policia, credito, educacion, salud) o para vigilancia.
- Licencia MIT para el modelo y el codigo, pero las licencias de los datasets de entrenamiento (FER-2013 y RAF-DB) pueden restringir un uso comercial de los pesos derivados; conviene revisarlas antes de produccion.
- El formato `.keras` requiere TensorFlow 2.20 o compatible; no hay pesos cuantizados ni exportaciones alternativas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Laskenta/emotionnet-b0
- Repositorio de codigo, scripts y cuaderno: https://github.com/KingsleyTechie/emotionnet
- Paper oficial: no disponible (la model card solo incluye citacion software)
- Blog o demo: no disponible
