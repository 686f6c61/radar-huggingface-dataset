# Aananda-giri/book-page-cropper

## Resumen

Book Page Cropper es un modelo experimental de vision por computador desarrollado por Aananda-giri que detecta las esquinas de las dos paginas de un libro abierto a partir de una fotografia sin recortar. El modelo no genera texto ni responde a instrucciones: su unica funcion es predecir la geometria de recorte (cuatro pares de coordenadas por pagina) y una puntuacion de presencia por ranura, devolviendo todo en un objeto JSON con esquema `pageprep-spread-crop-v1`.

Tecnicamente se trata de una red MobileNetV3 combinada con un Feature Pyramid Network (FPN) que produce ocho mapas de calor de 96x96 pixeles, uno por cada esquina de las dos paginas candidatas. El checkpoint se entreno sobre 906 fotografias con 74 reservadas para validacion, durante 800 pasos en una Tesla T4 con PyTorch 2.11.0+cu130. El repositorio ocupa aproximadamente 0,1 GB e incluye pesos en formato PyTorch (`.pt`) y una version ONNX equivalente para inferencia en CPU sin dependencias de PyTorch.

Su relevancia es acotada y muy especifica: cubre el paso de preprocesado geometrico en pipelines de digitalizacion de libros, escaneo movil o aplicaciones de captura documental. No es un modelo de lenguaje ni un OCR; es una pieza de vision que propone recortes y que, por diseno, exige revision humana en cada prediccion (`requires_review` siempre es `true`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 como backbone con Feature Pyramid Network (FPN) y cabecera de mapas de calor (ocho mapas de 96x96) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 384x384 con padding) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint PyTorch y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch) y ONNX (`predict_onnx.py`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone MobileNetV3 (disenado para eficiencia en dispositivos con recursos limitados) acoplado a un FPN que agrega caracteristicas multiescala. La cabeza de prediccion genera ocho mapas de calor de 96x96 pixeles, correspondientes a las cuatro esquinas de cada una de las dos ranuras de pagina. El runner redimensiona la foto original a un marco de 384x384 con padding, aplica la orientacion EXIF antes de la inferencia y vuelve a proyectar las coordenadas al espacio de pixeles de la foto original.

El entrenamiento se realizo sobre 906 fotografias de libros, con 74 reservadas para el split de validacion propio del autor, durante 800 pasos en una GPU Tesla T4 usando PyTorch 2.11.0+cu130. El checkpoint supervisa unicamente geometria de recorte y presencia de pagina; no se entreno para predecir rotacion de texto, desenfoque, estado en blanco, necesidad de repetir la captura ni paginas duplicadas. El autor indica que las anotaciones de libros no contienen objetivos confirmados de pagina ausente, por lo que la cabeza de presencia no es un detector validado para fotos de una sola pagina o paginas faltantes. Existe un `initial_checkpoint_sha256` en `model-info.json` que identifica los pesos padre del ultimo stage de entrenamiento (warm start).

## Capacidades

- Deteccion de esquinas de pagina: predice cuatro pares `[x, y]` por cada una de las dos ranuras de pagina de un libro abierto.
- Puntuacion de presencia por ranura: valor bruto entre 0 y 1, no calibrado, que indica si la ranura contiene una pagina candidata (umbral sugerido `>= 0.5`).
- Validacion geometrica: el campo `valid` comprueba convexidad, que las esquinas esten dentro del marco y que el area firmada supere el 2 % del area de la foto. No certifica que el recorte sea correcto.
- Manejo de orientacion EXIF: el runner aplica la transposicion EXIF antes de la inferencia y devuelve coordenadas en el espacio de la foto ya transpuesta.
- Orden geometrico determinista: esquinas en sentido horario empezando por el vertice con menor `x + y`; ranuras ordenadas de izquierda a derecha o de arriba abajo segun el eje dominante del pliego.
- Inferencia en CPU sin PyTorch: la version ONNX (`predict_onnx.py`) devuelve el mismo esquema JSON y no requiere torch, torchvision, la app de libros ni una API remota.
- Salida JSON estructurada: un unico objeto por imagen con esquema versionado, tamano de imagen, espacio de coordenadas, ranuras, `requires_review` y `review_reasons`.
- No soporta: tool calling, agentes, razonamiento multi-paso, generacion de texto, OCR, vision general, audio ni capacidades multilingues.

## Casos de uso

- Digitalizacion de libros con movil: el modelo propone el recorte de las dos paginas de una foto de libro abierto; una app de captura puede mostrar la propuesta al usuario y pedir confirmacion antes de aplicar la transformacion de perspectiva.
- Preprocesado en pipelines de OCR: las coordenadas de esquina permiten enderezar y recortar cada pagina antes de pasarla a un motor OCR, reduciendo el area de imagen procesada y eliminando fondo irrelevante.
- Revision asistida en escaneo masivo: el campo `requires_review` y `review_reasons` permiten encolar automaticamente las propuestas dudosas (`no-page-detected`, `invalid-corners-slot-0/1`) para inspeccion humana, mientras las validas siguen el flujo automatico.
- Herramienta de escritorio sin GPU: gracias al runner ONNX, un equipo sin CUDA puede generar predicciones JSON en local sin instalar PyTorch ni depender de servicios remotos.
- Etiquetado y control de calidad de datasets documentales: las predicciones de esquinas sirven como propuesta inicial para anotadores humanos que corrigen la geometria, acelerando la creacion de datasets de recorte de pagina.
- Integracion en backend de captura documental: el JSON con esquema versionado (`pageprep-spread-crop-v1`) se puede consumir directamente por un servicio que aplique la deformacion de perspectiva y valide el resultado antes de almacenar la imagen.
- Filtro previo en fotografias de una o dos paginas: la puntuacion de presencia por ranura permite distinguir heuristicamente entre un pliego completo y una sola pagina, siempre con la advertencia de que esa cabeza no esta validada para ausencia de pagina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un fichero `onnx-validation.json` con comprobaciones de paridad entre los runners PyTorch y ONNX y con tiempos de ejecucion en CPU en caliente, pero no se proporcionan las cifras en la informacion disponible. Los tiempos citados cubren solo la ejecucion del modelo en caliente y no miden latencia en telefono.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con backbone MobileNetV3 y entrada de 384x384, la huella deberia ser reducida, pero no se publican cifras.
- GPU recomendadas: el autor entreno en una Tesla T4; para inferencia basta una GPU CUDA compatible con PyTorch. No se documentan requisitos minimos.
- GPU de consumo: no se confirma explicitamente, pero el tamano del modelo (repo de 0,1 GB, backbone MobileNetV3) sugiere que cabe en GPU de consumo; no hay datos publicados que lo verifiquen.
- Despliegue: `predict.py` con PyTorch (CPU o CUDA via `--device cuda`) y `predict_onnx.py` con ONNX Runtime en CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. `onnx-validation.json` contiene mediciones de ejecucion en caliente en CPU, pero las cifras no se incluyen en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de esquinas de pagina ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo experimental: `requires_review` es siempre `true` y `review_reasons` incluye siempre `experimental-crop-only-model`. Toda propuesta debe revisarse.
- La puntuacion `presence` es un valor bruto no calibrado; no mide la precision de las esquinas y no debe usarse para eliminar paginas.
- La cabeza de presencia no esta validada para fotos de una sola pagina ni para paginas ausentes, porque las anotaciones de entrenamiento no contenian objetivos confirmados de ausencia.
- `valid: true` solo garantiza convexidad, esquinas dentro del marco y area superior al 2 %; puede ser cierto aunque el modelo haya seleccionado la region equivocada.
- No predice rotacion de texto, desenfoque, estado en blanco, necesidad de repetir la captura ni paginas duplicadas.
- La salida contiene solo propuestas de recorte: no genera ficheros de imagen recortados, texto extraido ni decisiones de calidad.
- El orden de esquinas y ranuras sigue la geometria de la foto y no establece el orden de lectura del texto.
- Entrenamiento limitado: 906 fotos y 800 pasos; no se documenta la composicion del dataset ni sesgos demograficos o de dominio (tipos de libro, iluminacion, angulos).
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion geometrica: el modelo puede proponer poligonos con `valid: true` sobre regiones incorrectas; no se debe deformar una propuesta con geometria invalida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aananda-giri/book-page-cropper
- Ficheros de inferencia incluidos en el repo: `predict.py`, `predict_onnx.py`, `requirements.txt`, `requirements-onnx.txt`, `model-info.json`, `onnx-validation.json`
- Paper, blog, repositorio de codigo independiente o demo: no disponible en la informacion proporcionada.
