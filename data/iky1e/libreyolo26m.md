# iky1e/LibreYOLO26m

## Resumen
LibreYOLO26m · Core ML es la conversion a Core ML en FP16 del modelo de deteccion de objetos LibreYOLO/LibreYOLO26m, un detector de tamano medio entrenado sobre COCO para localizar 80 categorias de objetos con una caja delimitadora por deteccion. La conversion la ha realizado Kyle Howells a partir de los pesos originales en PyTorch de Xuban Ceccon y la publica el usuario iky1e en Hugging Face.

El objetivo de esta version no es el entrenamiento sino la inferencia nativa en el ecosistema Apple: el paquete Core ML toma una imagen fija de 640 × 640 y se ejecuta en iOS 17+ y macOS 14+ mediante el paquete Swift LibreYOLO26 for Swift (version 0.1.0), que gestiona el preprocesado y devuelve cajas alineadas a los ejes, etiquetas de clase y puntuaciones de confianza en pixeles de la imagen original medidas desde la esquina superior izquierda.

Es relevante porque demuestra una ruta completa de despliegue on-device: frente a PyTorch en MPS (28,02 ms por imagen), la version Core ML FP16 registra 7,22 ms de latencia mediana en un Apple M4 con 16 GB de memoria unificada, con un box AP de 57,53 frente a 57,17 en el pipeline de Python, sobre 100 imagenes de validacion COCO etiquetadas. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO de deteccion de objetos de una sola etapa, familia LibreYOLO26 (tamano medium); solo se declara el pipeline object-detection y la generacion Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable: modelo de vision con entrada fija |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base dispone de variantes cuantizadas segun los tags del repo (base_model:quantized:LibreYOLO/LibreYOLO26m) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc en Xcode) |

## Arquitectura y entrenamiento
LibreYOLO26m es un detector de objetos de una etapa de la familia YOLO, en variante medium, entrenado sobre COCO con 80 clases. La model card no documenta el numero de parametros, la composicion exacta del dataset de entrenamiento ni detalles del bloque de cuello o cabeza. Esta publicacion concreta es una conversion: Kyle Howells transformo `LibreYOLO26m.pt` de Xuban Ceccon a Core ML en precision FP16, con dimensiones de imagen fijas (640 × 640) y metadatos de modelo para Swift. Los pesos convertidos son solo para inferencia; el entrenamiento y el ajuste fino deben hacerse con el proyecto upstream LibreYOLO26.

La capa Swift (`YOLO26Detection`) encapsula el preprocesado de la imagen, la ejecucion del grafo Core ML y la decodificacion (supresion de duplicados incluida, segun el comportamiento observable del API) y devuelve cajas alineadas a los ejes, etiquetas y confianza, remapeando las coordenadas a los pixeles de la imagen fuente. La carga del modelo se recomienda una sola vez fuera del hilo principal y reutilizar la instancia entre fotogramas.

## Capacidades
- Deteccion de objetos en imagen con 80 clases COCO y una caja delimitadora por instancia, con etiqueta de clase y puntuacion de confianza.
- Inferencia nativa on-device en iOS 17+ y macOS 14+ mediante Core ML, sin dependencias de PyTorch.
- Entrada de imagen fija de 640 × 640 con preprocesado y postprocesado gestionados por el paquete Swift.
- Salida de coordenadas en pixeles de la imagen original, medidas desde la esquina superior izquierda.
- Ejecucion en FP16 sobre Neural Engine, GPU o CPU segun la politica de Core ML (no se detalla el dispositivo por defecto en la documentacion).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni modo de pensamiento.
- Capacidades multilingues: no disponibles (no es un modelo de lenguaje).

## Casos de uso
- Deteccion de objetos en tiempo real en apps iOS: con 7,22 ms de latencia mediana por fotograma en M4, el modelo puede alimentar un pipeline de camara a una tasa holgada para tiempo real, reutilizando la instancia `YOLO26Detection` entre fotogramas.
- Analisis de fotos en la biblioteca del dispositivo: clasificar y localizar personas, vehiculos, animales u objetos en lotes de imagenes sin enviar datos a la nube, gracias a la ejecucion local en Core ML.
- Accesibilidad para usuarios con discapacidad visual: generar descripciones de escena con etiquetas y posiciones de objetos usando VoiceOver sobre las cajas detectadas, con la latencia baja de la version FP16.
- Redaccion automatica de fotos (privacidad): aplicar cuadros o suavizado sobre rostros o matriculas detectadas antes de compartir imagenes, ejecutando todo en el dispositivo.
- Automatizacion de inventario o recuento en apps de empresa: usar la deteccion de clases COCO como base para contar productos o equipos en fotos tomadas con el movil, con la opcion de reentrenar el modelo upstream para clases propias.
- Complemento de pipelines de vision en macOS: integrar el `.mlmodelc` en herramientas de escritorio para clasificar imagenes de carpetas o extraer metadatos de deteccion en un flujo de trabajo Swift.
- Prototipos de roboteica o domotica con iPhone/iPad: procesar la camara del dispositivo para detectar obstaculos o presencia de personas en el entorno local.

## Benchmarks y rendimiento
Evaluacion sobre un subconjunto de 100 imagenes etiquetadas de validacion COCO. La latencia es la mediana de 30 llamadas en caliente con una sola imagen, incluyendo preprocesado y postprocesado, en Apple M4 con 16 GB de memoria unificada; se excluye la lectura y carga de ficheros.

| Pipeline | Latencia | box AP |
|---|---:|---:|
| Swift · Core ML FP16 | 7,22 ms | 57,53 |
| Python · PyTorch FP32 en MPS | 28,02 ms | 57,17 |

Estas puntuaciones de subconjunto y los tiempos son especificos del hardware y pueden diferir de los resultados de validacion completa. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K y similares no son aplicables). El repositorio Core ML totaliza 25,04 MB.

## Requisitos de hardware
- Tamanos de paquete Core ML: 25,04 MB en total, lo que reduce la huella en disco del bundle de la app.
- Latencia medida: 7,22 ms medianos por imagen 640 × 640 en Apple M4 con 16 GB de memoria unificada (Core ML FP16), frente a 28,02 ms en PyTorch FP32 sobre MPS.
- Compatibilidad de sistema: iOS 17 o superior y macOS 14 o superior.
- GPU recomendadas: hardware Apple con Neural Engine; no se han publicado mediciones en A100, H100 ni RTX 4090, ni existe soporte CUDA para este formato.
- VRAM estimada en GPU consumer: no disponible; el modelo esta pensado para memoria unificada de Apple Silicon.
- Cabe en iPhone y iPad compatibles con iOS 17+, dado el tamano de 25,04 MB y la ejecucion en FP16.
- Opciones de despliegue: Core ML mediante Xcode (`.mlpackage` se compila a `.mlmodelc`) y el paquete Swift LibreYOLO26 for Swift 0.1.0. No se soportan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 7,22 ms; no se publica throughput agregado.
- Descarga del repositorio: `hf download iky1e/LibreYOLO26m --local-dir LibreYOLO26m`.

## Comparativa con modelos similares
No hay datos de modelos comparables en la informacion proporcionada para el resto de columnas; se incluye la version PyTorch del mismo modelo como referencia.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iky1e/LibreYOLO26m (Core ML FP16) | no disponible | 640 × 640 fijo | box AP 57,53; 7,22 ms en M4 | Apache 2.0 | Hugging Face, repo de 0,0 GB |
| LibreYOLO/LibreYOLO26m (PyTorch) | no disponible | 640 × 640 | box AP 57,17; 28,02 ms en M4 (MPS) | Apache 2.0 | Hugging Face |
| Otros detectores COCO de tamano medio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Tasa de error y sesgos: no se publican analisis de sesgo; como ocurre en COCO, las 80 clases son un conjunto limitado y no cubren objetos fuera de esas categorias.
- Riesgo de falsos positivos y falsas detecciones, especialmente en imagenes con oclusiones, objetos pequenos o condiciones de iluminacion extremas; la confianza del modelo debe filtrarse en la aplicacion.
- Resolucion fija de 640 × 640: las imagenes se redimensionan, con perdida de detalle en objetos muy pequenos o en entradas de resolucion muy distinta.
- La conversion es solo para inferencia; no permite entrenamiento ni ajuste fino. Para adaptar el modelo a clases propias hay que usar el proyecto upstream LibreYOLO26.
- Las puntuaciones y latencias del repositorio provienen de un subconjunto de 100 imagenes y de un M4; no son resultados de validacion completa ni garantizan el rendimiento en otros dispositivos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existen obligaciones de atribucion e inclusion del LICENSE y las notas de credito de NOTICE; conviene revisar ambos ficheros al redistribuir.
- No es un modelo de lenguaje: no soporta texto, conversacion, tool calling ni agente; su uso es exclusivamente deteccion visual.
- Requiere iOS 17+ o macOS 14+; no funciona en versiones anteriores ni en plataformas fuera del ecosistema Apple.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin comunidad verificada, por lo que la validacion manual del rendimiento en produccion es recomendable.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26m
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26m
- Peso original PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26m/blob/0276ef451404304c75d20a5fbd571b5b4c9dbb16/LibreYOLO26m.pt
- Coleccion con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Paquete Swift LibreYOLO26-Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Proyecto upstream para entrenamiento: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Licencia Apache 2.0: https://huggingface.co/iky1e/LibreYOLO26m/blob/main/LICENSE
- Credito y atribucion: https://huggingface.co/iky1e/LibreYOLO26m/blob/main/NOTICE
