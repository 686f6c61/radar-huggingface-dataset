# iky1e/LibreYOLO26n

## Resumen

LibreYOLO26n es un detector de objetos de tipo nano (variante pequena de la familia LibreYOLO26) entrenado sobre COCO y distribuido originalmente en PyTorch por el autor Xuban Ceccon bajo el identificador `LibreYOLO/LibreYOLO26n`. Esta ficha corresponde a una conversion a Core ML en precision FP16 realizada por Kyle Howells (repositorio `iky1e/LibreYOLO26n`), pensada para ejecutar la inferencia en dispositivos Apple con iOS 17 o macOS 14 y superiores.

El modelo localiza objetos de 80 categorias COCO y devuelve, para cada deteccion, una caja delimitadora alineada con los ejes, la etiqueta de clase y una puntuacion de confianza. La entrada es una imagen fija de 640 x 640 pixeles. Su relevancia practica radica en la latencia: segun las mediciones del autor de la conversion, el pipeline Core ML FP16 tarda 2,62 ms de mediana por imagen en un Apple M4 con 16 GB de memoria unificada (incluyendo preprocesado y postprocesado), frente a 14,64 ms del modelo PyTorch FP32 equivalente sobre Metal Performance Shaders.

El repositorio pesa 0,0 GB declarados y los paquetes Core ML suman 6,99 MB, lo que lo hace adecuado para aplicaciones moviles y de escritorio con restricciones de tamano. No es un modelo para entrenamiento o ajuste fino: los pesos convertidos son solo de inferencia y el autor remite al repositorio upstream de LibreYOLO26 para esas tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos basado en la familia LibreYOLO26 (variante nano); arquitectura interna concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision con entrada fija de 640 x 640 pixeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch se distribuye en FP32 |
| Idiomas soportados | No disponible (modelo de vision; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`LibreYOLO26n.mlpackage`, compilado por Xcode a `.mlmodelc`); modelo base en PyTorch (`.pt`) |

## Arquitectura y entrenamiento

LibreYOLO26n pertenece a la familia de detectores LibreYOLO26, una implementacion abierta de deteccion de objetos en una sola etapa. La variante "n" es la de menor escala de la familia (nano), orientada a inferencia en tiempo real en dispositivos con recursos limitados. El modelo esta entrenado sobre el conjunto COCO con 80 clases; la informacion disponible no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en deteccion).

La conversion a Core ML introduce cambios respecto al modelo original: dimensiones de entrada fijas de 640 x 640, pesos en FP16 y metadatos de modelo para Swift. La inferencia en Swift se realiza a traves del paquete `LibreYOLO26-Swift` (version 0.1.0), que gestiona el preprocesado de la imagen, ejecuta el modelo y devuelve cajas alineadas con los ejes con sus etiquetas y confianzas, mapeadas a pixeles de la imagen original medidas desde la esquina superior izquierda. El paquete debe cargarse una vez fuera del hilo principal y reutilizarse entre fotogramas.

## Capacidades

- Deteccion de objetos en imagenes: localiza 80 categorias COCO y devuelve cajas delimitadoras alineadas con los ejes, etiqueta de clase y puntuacion de confianza.
- Procesamiento de imagen con entrada fija de 640 x 640 pixeles, gestionada por la libreria Swift con preprocesado y postprocesado integrados.
- Ejecucion nativa en dispositivos Apple (iOS 17+ y macOS 14+) mediante Core ML.
- Modo de inferencia por lotes de 30 llamadas en caliente segun la medicion publicada; el modelo se reutiliza entre fotogramas.
- Sin capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni vision general (VLM): es un detector puro.
- No dispone de tool calling, function calling ni soporte de agentes.

## Casos de uso

- Deteccion de objetos en aplicaciones iOS: integrando `LibreYOLO26n.mlpackage` en un target de Xcode y usando `YOLO26Detection` del paquete Swift, una app puede procesar fotogramas de camara en tiempo real con latencias de milisegundos en chips Apple de la serie M.
- Analisis de imagenes en macOS de escritorio: utilidades de gestion de fotos o archivos que clasifican y localizan objetos en bibliotecas locales sin enviar datos a la nube.
- Preprocesado en pipelines de vision artificial: como primer filtro para detectar objetos de interes antes de ejecutar modelos mas costosos (reconocimiento facial, OCR, clasificacion fina).
- Sistemas de seguridad y vigilancia en el borde: al ser un modelo de 6,99 MB con inferencia en el dispositivo, evita la transmision de video a servidores y reduce el consumo de red.
- Automatizacion de catalogos e inventarios: deteccion de productos en fotografias capturadas con movil, integrable en una app iOS que registre cajas y etiquetas.
- Aplicaciones de accesibilidad: descripcion de escenas para usuarios con discapacidad visual, ejecutando localmente el detector sobre la camara del dispositivo.
- Prototipado de investigacion en deteccion: comparativa entre el backend PyTorch/MPS (14,64 ms, 48,37 box AP) y el backend Core ML FP16 (2,62 ms, 48,61 box AP) sobre el mismo conjunto de 100 imagenes de validacion COCO etiquetadas.

## Benchmarks y rendimiento

Mediciones publicadas por el autor de la conversion sobre 100 imagenes de validacion COCO etiquetadas. La latencia es la mediana de 30 llamadas en caliente a una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado y excluyendo la decodificacion y carga de archivos.

| Pipeline | Latencia (mediana) | box AP |
|---|---:|---:|
| Swift + Core ML FP16 | 2,62 ms | 48,61 |
| Python + PyTorch FP32 (MPS) | 14,64 ms | 48,37 |

El autor advierte de que estas puntuaciones de subconjunto y las mediciones dependen del hardware y pueden diferir de los resultados de validacion completa o del rendimiento en otros dispositivos.

## Requisitos de hardware

- Inferencia pensada para Apple Silicon: el benchmark se ha medido en un Apple M4 con 16 GB de memoria unificada.
- Tamano del modelo: los paquetes Core ML suman 6,99 MB en FP16, por lo que la huella de memoria en inferencia es reducida y compatible con dispositivos iOS y macOS con poca RAM.
- Dispositivos objetivo: iPhone, iPad y Mac con iOS 17 o macOS 14 o superior (requisito de Core ML declarado).
- No se proporcionan requisitos de VRAM ni de GPU NVIDIA; el modelo esta empaquetado exclusivamente para el runtime Core ML. Para el modelo base en PyTorch se puede usar Metal Performance Shaders (MPS) en Apple Silicon.
- Opciones de despliegue: Core ML en Xcode (compilacion de `.mlpackage` a `.mlmodelc`) con el paquete Swift `LibreYOLO26-Swift` version 0.1.0; el modelo base PyTorch (`LibreYOLO26n.pt`) se ejecuta con PyTorch y su runtime upstream.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector de objetos).
- Throughput y latencia: 2,62 ms por imagen en Core ML FP16 y 14,64 ms en PyTorch FP32 sobre MPS (mediciones del autor, sujetas a las condiciones descritas).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La unica comparacion disponible es interna: el mismo modelo en dos backends (Core ML FP16 frente a PyTorch FP32/MPS), con los resultados de la tabla de benchmarks. Para comparar con otras familias de detectores COCO (por ejemplo, variantes nano de otras lineas YOLO) seria necesario consultar sus respectivas fichas y mediciones.

## Limitaciones y advertencias

- Los pesos convertidos son solo para inferencia; para entrenamiento o ajuste fino hay que usar el repositorio upstream LibreYOLO26.
- Entrada fija de 640 x 640: las imagenes de otras dimensiones deben redimensionarse, lo que puede afectar a la precision en objetos pequenos o muy grandes.
- Solo detecta las 80 clases de COCO; objetos fuera de ese vocabulario no se reconocen.
- Las puntuaciones de box AP (48,61 / 48,37) provienen de un subconjunto de 100 imagenes de validacion y no equivalen a resultados de validacion completa.
- Las latencias son especificas del Apple M4 con 16 GB de memoria unificada; otros dispositivos pueden ser considerablemente mas lentos.
- Requiere iOS 17+ o macOS 14+; no es ejecutable en versiones anteriores del sistema.
- No se dispone de informacion sobre sesgos, tasas de falsos positivos/negativos ni comportamiento en condiciones de baja iluminacion u oclusion.
- No se ha informado de ningun mecanismo de calibracion de confianza ni de umbrales recomendados.
- Restricciones de licencia: Apache 2.0, sin restriccion explicita de uso comercial en la informacion disponible; debe conservarse la licencia y el archivo NOTICE con las atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/iky1e/LibreYOLO26n
- Modelo base (PyTorch): https://huggingface.co/LibreYOLO/LibreYOLO26n
- Pesos originales: https://huggingface.co/LibreYOLO/LibreYOLO26n/blob/f6ad57553687c5cbfcdc41a43f2ff45774816916/LibreYOLO26n.pt
- Coleccion con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Libreria Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
