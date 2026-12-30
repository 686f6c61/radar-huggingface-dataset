# Lucasgitguy-co/PenGPT-Local

## Resumen

PenGPT Local 2.1 es un modelo generativo de escritura manual desarrollado por Lucasgitguy-co (usuario de Hugging Face y autor del repositorio GitHub Gitguy268). No genera texto en lenguaje natural: produce trazos vectoriales de bolígrafo (secuencias de coordenadas x, y) que reproducen el estilo caligráfico de un escritor a partir de unos pocos ejemplos, de modo que el resultado no es una copia literal de letras sino una síntesis muestreada trazo a trazo. El problema que resuelve es la clonación de estilo de escritura con recursos mínimos: el usuario aporta unas pocas palabras (dibujadas en la app o trazadas desde una foto) y el modelo escribe texto nuevo con esa mano.

Técnicamente es un transformer de 2.001.164 parámetros entrenado por el autor en un Apple M4, pensado para ejecución completamente local y sin conexión. La versión 2.1 incorpora aprendizaje de estilo a partir de doce o más palabras (un vector de estilo de 128 números), soporte de acentos y textos más largos. Su relevancia actual reside en la distribución multiplataforma con pesos en numpy, PyTorch, safetensors, GGUF, ONNX, OpenVINO y MLX, además de una app web de un solo archivo HTML que ejecuta inferencia en el navegador y un lector de fotos basado en InkSight-Small-p cuantizado a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura propietaria `pengpt`) |
| Parametros totales | 2.001.164 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (`clone.npz`, GGUF q8_0, ONNX int8), float32 (GGUF F32); el lector de fotos usa 4-bit |
| Idiomas soportados | no disponible (el modelo genera escritura manual y soporta marcas diacriticas como la de la a anillada) |
| Licencia | Apache 2.0 |
| Formato de pesos | numpy (`.npz`), PyTorch (`.pt`), safetensors, GGUF, ONNX, OpenVINO, MLX |

## Arquitectura y entrenamiento

Se trata de un transformer de 2,0 millones de parámetros que opera sobre secuencias de movimientos de bolígrafo (pen strokes) junto con los bytes del texto objetivo y, en la versión 2.1, un vector de estilo de 128 dimensiones. La salida del grafo ONNX son las log-probabilidades del siguiente trazo, por lo que la generación es autoregresiva y estocástica: cada letra se muestrea y difiere ligeramente en cada pasada. El modelo se distingue de otros enfoques de síntesis de escritura por su tamaño diminuto y por la cantidad de backends soportados (numpy puro, PyTorch, GGUF, ONNX, OpenVINO, MLX), lo que permite ejecutarlo desde un script de Python sin dependencias pesadas hasta en el navegador.

El entrenamiento se realizó en un Apple M4. La model card menciona destilación (tag `distillation`) y referencias a un modelo profesor evaluado con TrOCR-large, así como limitaciones de evaluación reconocidas por el autor: los estilos de prueba G1 y G3 proceden de un profesor que también generó parte de los estilos de entrenamiento, lo que hace las métricas más favorables que con escritura real. Para la evaluación G5 se usaron seis hojas manuscritas del conjunto de datos LvW-Handwriting-2026, no empleadas en entrenamiento. Tras una primera ejecución con 76 % de acierto en el marcado de acentos (G6), el autor reordenó el orden de dibujo de las marcas y triplicó la frecuencia de palabras acentuadas, de modo que esa métrica no procede de un conjunto de test intacto.

## Capacidades

- Generación de escritura manual vectorial a partir de texto y de un estilo de muestra (clonación de mano).
- Muestreo estocástico de trazos: cada ejecución produce una variante distinta; no pega glifos leídos.
- Aprendizaje de estilo a partir de doce o más palabras del usuario, almacenado como vector de 128 números.
- Trazado automático de una mano desde una fotografía mediante el lector InkSight-Small-p en 4 bits (ONNX Runtime Web con WebGPU o WebAssembly).
- Mezcla de dos estilos con proporción configurable (`--mix other.json:0.4`).
- Soporte de acentos y marcas diacríticas (97,5 % de acierto en G6 sobre 200 palabras).
- Exportación a SVG, PNG, SVG animado que reproduce la escritura, G-code y SVG para plotter.
- Generación de páginas rayadas (`--page`).
- Ejecución completamente offline, sin GPU obligatoria, con numpy como única dependencia en el camino mínimo.

## Casos de uso

- Aplicaciones de escritura personalizada en el navegador: la app es un único HTML autocontenido que ejecuta el modelo con numpy embebido, ideal para demos sin instalación ni servidor.
- Plotter o máquina de escribir de precisión: la exportación nativa a G-code y a SVG para plotter permite enviar directamente el resultado a hardware CNC o plotters AxiDraw.
- Documentación con aspecto manuscrito para materiales educativos: se puede entrenar un estilo con la letra de un docente y generar apuntes, fichas o enunciados con acentos correctos.
- Simulación y prototipado de tipografías manuscritas: el muestreo de trazos sirve para generar variantes de un glifo antes de decidir una versión final, con exportación a SVG editable.
- Investigación en reconocimiento de escritura: el modelo puede generar datos sintéticos etiquetados de una mano concreta para ampliar corpus de entrenamiento de OCR manuscrito.
- Generación de cartas o notas personalizadas en local: el pipeline mínimo (`pen.py` con numpy) permite firmar notas con una caligrafía concreta desde la línea de comandos y sin conexión.
- Comunicación aumentativa con estilo propio: personas que quieren conservar su caligrafía en comunicaciones digitales pueden entrenar un estilo de doce palabras y generar mensajes con su mano.

## Benchmarks y rendimiento

El autor publica siete puertas de calidad definidas antes del entrenamiento (G1-G4 heredadas de la versión 2):

| Puerta | Prueba | Criterio | Version 2 | Version 2.1 |
|---|---|---|---|---|
| G1 | Rango de estilo del escritor real entre 16 manos reservadas tras 3 palabras (azar 8,5) | 3,0 o mejor | 1,39 | 1,35; escritor real en primera posición el 81 % |
| G2 | Error de carácter con TrOCR-large (alumno frente a profesor) | <= profesor + 0,05 | 0,074 (profesor 0,042) | 0,074 (profesor 0,042): supera |
| G3 | Distancia de una copia al trazo leído frente a la variabilidad del profesor | >= 50 %, 10 de 10 distintas | 127 %, 10 de 10 | 113 %, 10 de 10: supera |
| G4 | Igualdad de trazos en modo greedy frente a PyTorch, 20 prompts | idénticos | 20 de 20 | 20 de 20 en PyTorch, safetensors, GGUF F32, ONNX, OpenVINO y MLX |
| G5 | Error en palabras reservadas de seis escritores reales, estilo aprendido frente a 3 palabras | menor en al menos 5 de 6 | no incluida | menor en 6 de 6 con 12 palabras: supera |
| G6 | Marca correcta sobre la letra correcta, 200 palabras en manos reservadas | >= 90 % | 3 % | 97,5 %: supera (90,5 % si se cuenta mal el anillo de la a anillada) |
| G7 | Gradientes de estilo de la app frente a PyTorch | diferencia <= 0,001 | no incluida | 0,000006: supera |

Notas del autor sobre las métricas: la lectura de las 60 copias de G3 da un error de carácter de 0,040, frente a 0,074 en la versión 2; en palabras propias del modelo, algunas con acentos, el error es 0,125. Los formatos de 8 bits (`clone.npz`, GGUF q8_0, ONNX int8) producen trazos ligeramente distintos de los pesos en coma flotante. La model card queda truncada en el párrafo sobre el error de carácter de estos formatos, por lo que no se dispone del valor exacto.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 2.001.164 parámetros; en float32 ocupa unos 8 MB y en 8 bits alrededor de 2 MB, por lo que cabe holgadamente en tarjetas integradas y en CPU.
- GPU recomendadas: no requiere GPU dedicada; el autor lo entrenó y ejecutó en un Apple M4. Cualquier RTX o iGPU moderna es más que suficiente.
- Ejecución en consumer GPU: sí, en prácticamente cualquier GPU; también en CPU con numpy.
- Opciones de despliegue: `pen.py` con numpy (camino mínimo), PyTorch (`pengpt.py`), safetensors (clase `Pen`), GGUF mediante `pen.py` con `pip install gguf`, ONNX vía `backends.py --runtime onnx`, OpenVINO vía `--runtime openvino`, MLX vía `--runtime mlx` y navegador con el HTML autocontenido.
- Aviso importante: llama.cpp y Ollama no pueden ejecutar los GGUF, porque usan la arquitectura `pengpt`; solo `pen.py` los lee.
- Latencia y throughput: no disponibles en la información proporcionada. El lector de fotos (InkSight-Small-p a 4 bits, 274 MB) es la parte más pesada y puede ejecutarse en WebGPU o WebAssembly.
- Almacenamiento: el repositorio completo ocupa 0,4 GB; `clone.npz` y `pen.py` son suficientes para el uso mínimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PenGPT Local 2.1 | 2.001.164 | no disponible | Generación de trazos de escritura manual | Apache 2.0 | Hugging Face, app web y repositorio GitHub |
| InkSight-Small-p | no disponible (pesos de 274 MB en 4 bits) | no disponible | Lectura de escritura desde imagen | no disponible | Empaquetado dentro de PenGPT-Local (`photo/`) |
| TrOCR-large | no disponible | no disponible | OCR de texto manuscrito (modelo profesor usado en G2) | no disponible | Modelo de terceros; el dato de licencia no consta en la información proporcionada |

No se dispone de datos en la ficha sobre otros modelos de generación de escritura manuscrita directamente comparables; los dos anteriores se citan porque aparecen en la model card como componentes de evaluación o del propio paquete, no como alternativas equivalentes.

## Limitaciones y advertencias

- Sesgo de evaluación: los estilos de prueba G1 y G3 fueron escritos por el profesor que también generó estilos de entrenamiento, y algunos son mezclas de dos estilos propios; los números son más favorables que con escritura real.
- Reajuste de evaluación en G6: la métrica de acentos se midió tras cambiar el orden de dibujo de las marcas y triplicar su aparición en entrenamiento, por lo que no procede de un test intacto. El anillo de la a anillada mide tan poco que 18 de 21 se ven como un trazo incorrecto; contándolos como fallo, la puntuación baja a 90,5 %.
- En el texto propio del modelo con acentos el error de carácter sube a 0,125, frente a 0,040 en las copias de G3.
- Los formatos de 8 bits y cuantizados no son numéricamente idénticos a los pesos en coma flotante: producen trazos ligeramente distintos.
- Idiomas soportados no documentados; la model card no detalla el conjunto de lenguas cubierto más allá del soporte de acentos.
- Los GGUF no son compatibles con llama.cpp ni Ollama, lo que limita los ecosistemas de despliegue habituales para modelos GGUF.
- La model card está truncada en la sección de resultados, por lo que las métricas de los formatos cuantizados no están completas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero debe conservarse el aviso de licencia y atribución; el lector de fotos derivado de InkSight-Small-p puede estar sujeto a condiciones propias no detalladas en la información disponible.
- El modelo tiene 254 descargas y 1 like en el momento de la consulta; el mantenimiento depende de un único autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/PenGPT-Local
- App web alojada: https://gitguy268.github.io/PenGPT-Local/
- Código fuente: https://github.com/Gitguy268/PenGPT-Local
- Conjunto de datos de evaluación (seis hojas reales): https://huggingface.co/datasets/Lucasgitguy-co/LvW-Handwriting-2026
- Pesos numpy 8-bit: https://huggingface.co/Lucasgitguy-co/PenGPT-Local/resolve/main/clone.npz
- Script de inferencia mínimo: https://huggingface.co/Lucasgitguy-co/PenGPT-Local/resolve/main/pen.py
- Mano de muestra para la línea de comandos: https://raw.githubusercontent.com/Gitguy268/PenGPT-Local/main/static/sample_print_hand.json
