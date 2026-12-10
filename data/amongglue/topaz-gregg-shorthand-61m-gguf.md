# amongglue/topaz-gregg-shorthand-61m-gguf

## Resumen

Topaz Gregg Shorthand 61M es un modelo de reconocimiento óptico de escritura taquigráfica Gregg, empaquetado en formato GGUF junto con un ejecutable C++ autocontenido (`gregg`). Lo desarrolla el usuario amongglue y deriva del checkpoint original en PyTorch (Topaz-61M). Resuelve un problema muy específico: convertir imágenes de líneas o páginas de taquigrafía Gregg en una representación textual intermedia (Grascii) con sugerencias de diccionario, en lugar de texto plano.

El modelo tiene 62.842.515 parámetros y una arquitectura convolucional de tipo CTC (Connectionist Temporal Classification) para image-to-text, complementada por un localizador de líneas aprendido. El contexto de entrada no es una ventana de tokens sino una imagen de línea, procesada de forma individual; la salida es una secuencia de contornos taquigráficos con alternativas léxicas.

Es relevante para digitalización de archivos históricos y notas personales en taquigrafía Gregg, un nicho con pocos recursos abiertos. La distribución combina pesos en GGUF (16 bits para el reconocedor, 32 bits para el detector de líneas), vocabulario de 73 tokens, diccionario de contornos y prompt para LLM, todo bajo licencia MIT y ejecutable en CPU sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN con cabeza CTC para image-to-text, más localizador de líneas aprendido |
| Parámetros totales | 62.842.515 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (entrada de imagen por línea; no hay ventana de tokens) |
| Tipos de cuantización | f16 (reconocedor), f32 (detector de líneas); no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (`gregg.gguf`), más binario ejecutable Linux x86-64 estáticamente enlazado |

## Arquitectura y entrenamiento

El modelo es una red convolucional con decodificación CTC que transforma una imagen de línea de taquigrafía en una secuencia de contornos Grascii. El paquete incluye dos componentes: el reconocedor (pesos en 16 bits, con BatchNorm plegada en las convoluciones) y un detector de líneas aprendido (pesos en 32 bits) que segmenta páginas completas en líneas individuales. El vocabulario de salida es de 73 tokens y se acompaña de un diccionario de contornos que aporta sugerencias léxicas por cada símbolo reconocido.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el checkpoint citado corresponde al paso de entrenamiento 92.000. La innovación práctica es el empaquetado: un binario estático con ggml v0.9.9 que ejecuta inferencia en CPU con AVX2 y FMA, sin dependencias de Python ni GPU. Se documenta una alternativa clásica de detección de líneas por perfil de proyección (`--classic`) frente al detector aprendido.

## Capacidades

- Reconocimiento de taquigrafía Gregg en imágenes PNG, JPEG y BMP, con orientación EXIF aplicada en JPEG.
- Segmentación automática de páginas en líneas mediante detector aprendido, o tratamiento de cada imagen como una línea ya recortada (`--lines`).
- Salida en Grascii: cada contorno taquigráfico se representa con su notación y se acompaña de sugerencias del diccionario (por ejemplo, `TH (the/their/there)`).
- Conservación literal de puntuación y números tal como aparecen en el original.
- Generación opcional de un prompt listo para LLM (`--with-prompt`), pensado para que un modelo de lenguaje posterior convierta las sugerencias en una transcripción final.
- Procesamiento por lotes de múltiples imágenes con directorio de salida configurable.
- Control de hilos (`-t`) para escalar en CPU; no requiere GPU.
- No soporta tool calling, agentes, visión general ni audio; su alcance es exclusivamente OCR de taquigrafía Gregg en inglés.

## Casos de uso

- Digitalización de archivos históricos en taquigrafía Gregg: el ejecutable procesa páginas escaneadas, detecta las líneas y genera Grascii con sugerencias, que luego un LLM puede convertir en texto corrido; adecuado por su bajo consumo de memoria (unos 260 MB por página) y su funcionamiento en CPU.
- Transcripción de cuadernos de notas personales: con `--lines` sobre recortes de líneas, el modelo produce contornos y alternativas léxicas en aproximadamente 1-2 segundos por línea en una CPU modesta.
- Pipeline híbrido OCR + LLM: usando `--with-prompt`, la salida incluye el prompt, una línea en blanco, `Transcript:` y las líneas reconocidas, de modo que un modelo de lenguaje puede resolver la ambigüedad entre las sugerencias del diccionario.
- Investigación en reconocimiento de escritura manuscrita: el código fuente C++, el conversor y los tests de paridad con PyTorch y OpenCV permiten reproducir y auditar el comportamiento del modelo.
- Despliegue en entornos sin GPU: al ser un binario estático Linux x86-64 con AVX2 y FMA, se puede ejecutar en servidores de bajo coste o en contenedores mínimos sin instalar Python ni CUDA.
- Procesamiento por lotes de colecciones de imágenes: `./gregg -o out/ *.png` permite convertir carpetas completas con salida centralizada, útil para digitalizaciones masivas con paralelización por hilos.
- Validación cruzada de transcripciones: las sugerencias del diccionario por contorno sirven para comparar hipótesis y detectar líneas dudosas en flujos de revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son mediciones de velocidad y memoria en una CPU Xeon a 2,0 GHz con 2 hilos:

| Escenario | Tiempo | Memoria pico |
|---|---|---|
| Una línea de 500 px de ancho | ~1 s | ~200 MB |
| Una línea de 950 px de ancho | ~2 s | ~200 MB |
| Página de 31 líneas | ~40 s (2,4 s para detección de líneas) | ~260 MB |

En esa CPU el binario es aproximadamente 2 veces más lento que PyTorch, y el escalado con más núcleos es casi lineal. En cuanto a paridad, con el paso de entrenamiento 92.000 el ejecutable coincidió con PyTorch en Grascii y sugerencias en 30 de 30 líneas de libro, y en Grascii en 66 de 70 líneas de dos páginas escaneadas; la conversión a 32 bits coincidió exactamente en 197 líneas de tres páginas de test y 50 líneas de libro, y la búsqueda en diccionario coincidió en 889 de 889 líneas.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de reconocimiento de taquigrafía Gregg en la información disponible.

## Limitaciones y advertencias

- Solo reconoce taquigrafía Gregg en inglés; no cubre otros sistemas taquigráficos ni otros idiomas.
- La salida no es texto plano: es Grascii con sugerencias de diccionario, por lo que requiere un paso posterior (LLM o revisión humana) para obtener una transcripción final.
- La conversión a 16 bits del reconocedor introduce diferencias ocasionales frente a PyTorch: en las pruebas, 4 de 70 líneas difirieron en uno o dos trazos.
- La decodificación JPEG usa stb_image en lugar de libjpeg-turbo; alrededor del 1,5 % de los píxeles puede diferir en un nivel de gris, lo que en raras ocasiones altera un trazo. La entrada PNG decodifica de forma idéntica.
- Las líneas se procesan de una en una; agrupar líneas de anchos distintos en lote cambia algunas lecturas porque el padding afecta a las características del borde derecho.
- El ejecutable precompilado requiere CPU x86-64 con AVX2 y FMA (la mayoría de CPUs x86 desde 2013); no hay binarios para ARM ni otras arquitecturas en la información disponible.
- Riesgo de alucinación léxica: las sugerencias del diccionario pueden incluir palabras plausibles que no correspondan al trazo original, por lo que conviene validarlas con contexto.
- No se documentan sesgos específicos del modelo; al ser un OCR de nicho, el riesgo principal es la degradación en imágenes de baja calidad o estilos de escritura no representados en el entrenamiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre la exactitud en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amongglue/topaz-gregg-shorthand-61m-gguf
- Modelo original en PyTorch (Topaz-61M): https://huggingface.co/amongglue/topaz-gregg-shorthand-61m
