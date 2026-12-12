# lemonteaa/falcon-ocr-onnx-int8

## Resumen

Falcon-OCR ONNX int8 es una exportación cuantizada del modelo `tiiuae/Falcon-OCR`, un VLM de fusión temprana de 270 millones de parámetros especializado en reconocimiento óptico de caracteres sobre escritura manual y fórmulas matemáticas, que devuelve el resultado en LaTeX. La conversión, realizada por el usuario lemonteaa, transforma los pesos originales en dos grafos ONNX (prefill y decode) con cuantización int8 por bloques, pensados para ejecutarse en dispositivos Android mediante ONNX Runtime sin dependencia de PyTorch ni de la librería `transformers`.

El objetivo del proyecto es el despliegue on-device: la app MathInk carga los cinco ficheros del export desde una carpeta elegida por el usuario, de modo que los pesos ya no se empaquetan dentro del APK. El export actual, `448-int8-shared/`, ocupa unos 355 MB en total y trabaja sobre un lienzo fijo de 448×448 píxeles que produce 784 parches de 16×16 y un prompt de 800 tokens.

La relevancia de esta ficha radica en que documenta un caso poco habitual: cuantización int8 de un VLM multimodal con requisitos estrictos de fidelidad (los logits de prefill mantienen un coseno de 0.9999 frente a fp32) y un contrato de inferencia completamente explícito, legible en un script de referencia de 10 KB que solo usa numpy, onnxruntime y Pillow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM de fusión temprana (transformer) exportado a dos grafos ONNX: prefill y decode con caché KV |
| Parametros totales | 270 M (modelo base `tiiuae/Falcon-OCR`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | prompt fijo de 800 tokens; caché KV preasignada a 1056 filas (a 448 px) |
| Tipos de cuantizacion | int8 por bloques (block size 32, simétrico, `MatMulNBits`); solo pesos, activaciones en fp32. Per-tensor y per-channel int8 no son viables; 4-bit degenera la salida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + datos externos `falcon_ocr_shared.bin`), vocabulario BPE a nivel de byte en `.bin` |
| Tamano del export | ~355 MB (`448-int8-shared/`); export antiguo `896-int8/` ~650 MB |
| Resolucion de entrada | lienzo fijo 448×448 px, 784 parches de 16×16 |
| Libreria de inferencia | onnxruntime |

## Arquitectura y entrenamiento

El modelo base es un VLM de fusión temprana de 270 M de parámetros: las imágenes se convierten en parches de 16×16 píxeles en orden row-major con los canales en la dimensión más interna, se normalizan a `[-1, 1]` y se proyectan directamente en la secuencia de tokens del transformer, sin un codificador visual separado. La exportación divide el cómputo en dos grafos: un prefill que recibe los 784 parches y devuelve logits junto con las claves y valores iniciales, y un decode que procesa un token por paso contra una caché KV preasignada.

El prompt, las tablas de posición RoPE y la máscara de atención están horneados como constantes para el lienzo de 448 px, de modo que cambiar la resolución exige reexportar. La caché se gestiona con un índice `slot` que arranca en la longitud del prompt (800) e incrementa por paso, independiente de la posición RoPE (`pos_t`), que avanza por separado porque las posiciones temporales del prompt están comprimidas. La cuantización es exclusivamente de pesos, por bloques de 32 y simétrica; el autor documenta que las variantes per-tensor y per-channel destruyen el modelo (el primer token predicho pasa a ser EOS) y que 4-bit no es usable.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO. El export incluye un script de inferencia de referencia que implementa el contrato completo: preprocesado (recorte a la caja de tinta con 2 % de padding, letterbox sobre blanco, redimensionado a 448, normalización y troceado), bucle de generación, detokenización a nivel de byte con una única decodificación UTF-8 y una guarda de repetición para evitar bucles infinitos.

## Capacidades

- Reconocimiento de escritura manual y fórmulas matemáticas, con salida en LaTeX envuelto en bloques `$$ … $$`.
- Emisión de un bloque `$$ … $$` por cada línea de escritura detectada, lo que preserva la estructura multi-línea.
- Inferencia totalmente local en Android mediante ONNX Runtime, sin subida de datos ni telemetría (`ORT_DISABLE_TELEMETRY=1`).
- Ejecución sin PyTorch ni `transformers`: solo numpy, onnxruntime y Pillow.
- Generación autorregresiva con argmax y parada por identificadores en `stopTokenIds`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo thinking.
- El soporte multilingüe no está especificado; el vocabulario es BPE a nivel de byte.

## Casos de uso

- Digitalización de apuntes matemáticos en Android: la app captura o selecciona una imagen de una fórmula manuscrita, la recorta a la caja de tinta y la pasa por el grafo de prefill y el bucle de decode para obtener LaTeX editable, todo sin conexión y sin enviar la imagen a ningún servidor.
- Corrección de ejercicios en clase: un docente fotografía la pizarra o el cuaderno de un alumno y obtiene la expresión en LaTeX para compararla con la solución canónica; el modelo es adecuado porque preserva la estructura por líneas mediante bloques `$$` separados.
- Entrada de ecuaciones en editores científicos: integración en un editor de LaTeX o Markdown donde el usuario dibuja una fórmula y el modelo la inserta como código; el contrato de inferencia explícito y el script de referencia facilitan el empotrado en apps nativas.
- Procesamiento por regiones en documentos: dado que un lienzo de 448 px pierde líneas en páginas completas, el modelo se usa junto con un detector de layout que recorta cada fórmula o región antes de la inferencia, tal como hace MathInk.
- Prototipado rápido en escritorio: el script `infer.py` permite validar el pipeline con `python infer.py --image formula.png` y salida JSON, útil para construir conjuntos de prueba y comparar los exports de 448 y 896 px.
- Aplicaciones con requisitos de privacidad: cualquier flujo donde la imagen no pueda salir del dispositivo (entornos sanitarios, educación con menores, trabajo de campo sin conectividad) se beneficia de un modelo de 355 MB que corre íntegramente en local.
- Investigación sobre cuantización de VLMs: el export sirve como referencia reproducible de que int8 por bloques conserva la fidelidad (coseno 0.9999 en prefill) mientras las variantes per-tensor y per-channel fallan, un dato útil para quien cuantice modelos multimodales similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de fidelidad de la cuantización y tiempos de inferencia de referencia:

| Metrica | Valor |
|---|---|
| Coseno de logits de prefill int8 vs fp32 | 0.9999 |
| Tiempo de prefill (ejemplo del autor) | 2.1 s |
| Velocidad de decode (ejemplo del autor) | 0.39 s/token, 23 tokens generados |
| Cuantizaciones descartadas | per-tensor int8, per-channel int8 (primer token = EOS); 4-bit (salida degenerada) |

## Requisitos de hardware

- Almacenamiento: ~355 MB para el export `448-int8-shared/` (cinco ficheros, incluido `falcon_ocr_shared.bin` de 253 MB) y ~650 MB para el export antiguo `896-int8/`.
- Memoria: no se especifica VRAM ni RAM mínima; el modelo es de 270 M de parámetros y los grafos ONNX pesan 51 MB cada uno, por lo que el consumo es modesto para estándares de escritorio.
- GPU: no se documentan GPU recomendadas; el destino declarado es CPU de Android mediante ONNX Runtime. En escritorio, cualquier CPU moderna es suficiente para el script de referencia.
- Cabe en GPU de consumo: sí, con amplio margen, aunque no se publican cifras de VRAM ni de throughput en GPU.
- Opciones de despliegue: ONNX Runtime (única soportada oficialmente por el export); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2.1 s de prefill y 0.39 s/token en el ejemplo del autor, medidos en el dispositivo o máquina de referencia (no se especifica cuál).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio export se puede comparar consigo mismo en dos variantes:

| Variante | Resolucion | Tamano | Uso recomendado |
|---|---|---|---|
| `448-int8-shared/` | 448 px | ~355 MB | Export actual; opción por defecto |
| `896-int8/` | 896 px | ~650 MB | Export antiguo, conservado para comparación |

## Limitaciones y advertencias

- Resolución limitada: el lienzo fijo de 448 px hace que una página completa de cuatro líneas llegue con cada línea varias veces más pequeña; en int8 se pierden líneas (una página de prueba de cuatro líneas devolvió dos líneas fusionadas). Es imprescindible dividir la página en regiones antes de inferir.
- El recorte a la caja de tinta no es cosmético: sin él, una fórmula ancha con letterbox directo degenera la salida (una suma salió como una ristra de `∞`).
- Los grafos asumen un layout fijo: cambiar el lienzo, el prompt o la máscara exige reexportar, ya que están horneados como constantes.
- La cuantización es frágil: per-tensor y per-channel int8 rompen el modelo y 4-bit no es usable; solo el esquema por bloques de 32 conserva la calidad.
- El fichero `falcon_ocr_shared.bin` debe acompañar a los `.onnx`; copiarlos sin él produce un error de carga, no un modelo más pequeño.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura de idiomas; el riesgo de alucinación en LaTeX mal formado existe y el script incluye una guarda de repetición precisamente por ello.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base `tiiuae/Falcon-OCR` y citar la procedencia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y no hay pipeline declarado: es un artefacto de nicho mantenido por un tercero, no un export oficial de TII.

## Enlaces

- Hugging Face: https://huggingface.co/lemonteaa/falcon-ocr-onnx-int8
- Modelo base: https://huggingface.co/tiiuae/Falcon-OCR
- Repositorio MathInk (referenciado en la model card, ruta `docs/onnx-runtime-audit.md`): no disponible como URL directa en la información proporcionada
- Paper, blog o demo oficiales del modelo base: no disponibles en la información proporcionada
