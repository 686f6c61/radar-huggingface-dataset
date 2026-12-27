# Lucasgitguy-co/PenGPT-Local

## Resumen

PenGPT Local 2.1 es un modelo transformer de 2.001.164 parámetros especializado en generación de escritura manuscrita como trazos vectoriales de bolígrafo. Desarrollado por Lucasgitguy-co (Gitguy268) y entrenado en un Apple M4, el modelo recibe unas pocas palabras de la escritura de una persona (dibujadas en la app o trazadas desde una foto) y genera texto nuevo imitando esa caligrafía, muestreando cada movimiento del lápiz de forma estocástica para que cada letra varíe ligeramente.

La versión 2.1 añade aprendizaje del estilo del usuario con doce o más palabras, soporte de acentos y textos más largos. Su relevancia radica en que se distribuye como un único HTML autoejecutable con inferencia offline en el navegador (WebGPU o WebAssembly), además de múltiples formatos de pesos (numpy, PyTorch, safetensors, GGUF, ONNX, OpenVINO, MLX) y una implementación de referencia en numpy puro. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (generación secuencial de trazos de bolígrafo; detalles de capas y dimensiones no disponibles) |
| Parámetros totales | 2.001.164 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float32, 8-bit (clone.npz, GGUF q8_0, ONNX int8); lector de fotos InkSight-Small-p en 4 bits |
| Idiomas soportados | no disponible (soporta acentos y textos largos según la model card; la lista de idiomas no se detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | numpy (.npz), PyTorch (.pt), safetensors, GGUF (f32, q8_0), ONNX (f32, int8), OpenVINO, MLX |
| Librería | pengpt |
| Tamaño del repositorio | 0,4 GB |
| Descargas | 109 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo es un transformer de 2,0 millones de parámetros que opera sobre trazos de bolígrafo como secuencia: cada movimiento del lápiz se modela de forma autoregresiva y se muestrea, de modo que el modelo no copia las letras leídas sino que las vuelve a trazar generando variación natural. El formato de entrada es un archivo de "mano" con la estructura `{"words": [{"text": ..., "strokes": [[[x, y], ...], ...]}]}`, con la línea base en y = 0 y una x-height de 0,123. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información disponible.

El entrenamiento se realizó en un Apple M4 y se basa en destilación desde un modelo profesor (la evaluación G2 mide el error de caracteres de TrOCR-large sobre palabras generadas, con 0,042 de error para el profesor y 0,074 para el estudiante). La versión 2.1 introduce el aprendizaje de un vector de estilo de 128 números que se entrena en la propia página con doce o más palabras del usuario, y reordena los movimientos de los acentos y triplica la frecuencia de palabras acentuadas respecto al ajuste inicial. Los gates G1 a G7 se fijaron antes del entrenamiento y se publican con el modelo, pasando los siete en la versión 2.1.

## Capacidades

- Generación de escritura manuscrita como trazos vectoriales de bolígrafo, con muestreo estocástico que produce una versión distinta de cada letra en cada generación.
- Clonación de caligrafía a partir de unas pocas palabras: la tasa de acierto identifica al escritor verdadero en primer lugar el 81 % de las veces entre 16 manos de hold-out (rango de estilo 1,35 frente a azar de 8,5).
- Aprendizaje del estilo de la mano a partir de doce o más palabras (vector de estilo de 128 números, entrenado en el propio navegador).
- Soporte de acentos: 97,5 % de marcas correctas sobre la letra correcta en 200 palabras; con el anillo de å contado como incorrecto, 90,5 %.
- Mezcla de dos manos mediante el parámetro `--mix other.json:0.4`.
- Lectura de palabras desde una fotografía mediante el lector InkSight-Small-p en 4 bits (ONNX, WebGPU o WebAssembly en el navegador).
- Exportación en SVG, PNG, SVG animado que reproduce la escritura, G-code y SVG para plotter.
- Modo de página rayada (`--page`) y animación (`--animate`).
- Inferencia offline en navegador (app de un solo HTML) y por línea de comandos con numpy puro.

## Casos de uso

- Generación de notas manuscritas personalizadas: el usuario escribe unas palabras o sube una foto y el modelo produce cartas o mensajes en su propia caligrafía, exportables como SVG o PNG para impresión.
- Creación de fuentes y tipografías manuscritas: a partir de muestras de una mano se generan trazos vectoriales reutilizables en diseños, con salida SVG animado y G-code.
- Rotulación con plotter o máquina de escribir de punta: la exportación a G-code y SVG para plotter permite ejecutar el texto generado directamente en hardware de trazado.
-Investigación en síntesis de escritura manuscrita: el modelo ofrece pesos en siete formatos y una implementación numpy pura, lo que permite reproducir y comparar los gates G1-G7 (estilo, legibilidad, copia, formatos, aprendizaje, acentos, navegador) como referencia de línea base.
- Aplicaciones educativas y de accesibilidad: la generación de texto manuscrito legible en distintas manos puede emplearse en materiales didácticos o para simular libros de caligrafía.
- Generación de datos sintéticos de escritura: las trazas estocásticas permiten crear conjuntos de datos de escritura manuscrita con variación controlada para entrenar sistemas OCR o de reconocimiento de escritura.
- Demostración interactiva en web offline: la app de un solo HTML con inferencia en WebGPU o WebAssembly permite desplegar la funcionalidad sin servidor ni conexión, útil en entornos con restricciones de red.

## Benchmarks y rendimiento

Resultados de los gates publicados por el autor (versión 2.1 frente a versión 2):

| Gate | Test | Umbral de paso | Versión 2 | Versión 2.1 |
|---|---|---|---|---|
| G1 clonación de mano | Rango de estilo del escritor real entre 16 manos de hold-out tras 3 palabras (azar 8,5) | ≤ 3,0 | 1,39 | 1,35; escritor real primero el 81 %: superado |
| G2 legibilidad | Error de caracteres de palabras de hold-out leídas con TrOCR-large, estudiante frente a profesor | ≤ profesor + 0,05 | 0,074 (profesor 0,042) | 0,074 (profesor 0,042): superado |
| G3 no es copia literal | Distancia de una palabra copiada respecto a la tinta leída frente a dos escrituras de una mano del profesor; 10 copias distintas | ≥ 50 %, 10 de 10 | 127 %, 10 de 10 | 113 %, 10 de 10: superado |
| G4 formatos | Movimientos greedy de cada formato float frente a PyTorch, 20 prompts | Idénticos | 20 de 20 | 20 de 20 en PyTorch, safetensors, GGUF F32, ONNX, OpenVINO y MLX: superado |
| G5 el aprendizaje ayuda | Error en palabras de hold-out de seis escritores reales, estilo aprendido frente a lectura de 3 palabras | Menor en al menos 5 de 6 | no aplica | Menor en 6 de 6 tras 12 palabras: superado |
| G6 acentos | Marca correcta sobre la letra correcta, 200 palabras en manos de hold-out | 90 % | 3 % | 97,5 %: superado |
| G7 navegador | Gradientes de estilo de la app frente a PyTorch | Dentro de 0,001 | no aplica | 0,000006: superado |

Datos adicionales: sobre las palabras de la versión 2, las 60 copias de G3 se leen con error de caracteres 0,040 frente a 0,074 de la versión 2; sobre palabras propias, con acentos, 0,125. En G6, 56 de las 71 palabras distintas no aparecen en entrenamiento; el primer entrenamiento obtenía 76 % y el anillo de å se confunde con un Tick en 18 de 21 casos.

## Requisitos de hardware

- VRAM estimada: muy reducida por el tamaño de 2,0 M de parámetros; los pesos float32 ocupan en el orden de 8 MB y la versión 8-bit del orden de 2 MB, por lo que la inferencia cabe en cualquier CPU o GPU moderna.
- GPU recomendadas: no se especifica ninguna; el entrenamiento se realizó en un Apple M4 y la inferencia de la app usa WebGPU cuando el navegador lo soporta y WebAssembly en caso contrario.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU, dado el tamaño de 2,0 M de parámetros; el cuello de botella es el lector de fotos InkSight-Small-p en 4 bits (274 MB), que también está pensado para ejecutarse en navegador.
- Opciones de despliegue: app HTML autoejecutable en navegador (WebGPU/WebAssembly), `pen.py` con numpy puro para los formatos npz, safetensors y GGUF (con `pip install gguf`), `pengpt.py` para PyTorch, `backends.py` con runtimes ONNX, OpenVINO y MLX. Los GGUF usan arquitectura `pengpt` y no son ejecutables por llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PenGPT Local 2.1 | 2,0 M | no disponible | Apache 2.0 | Hugging Face (multiformato) + app offline | Clonación de caligrafía y generación de trazos; gates publicados G1-G7 |
| InkSight-Small-p | no disponible | no disponible | no disponible | Empaquetado en el repo como lector de fotos en 4 bits | Tarea de lectura de escritura desde imagen, no de generación |
| TrOCR-large | no disponible | no disponible | no disponible | Usado como evaluador externo (referenciado en la model card) | Reconocimiento de texto manuscrito desde imagen; error de caracteres 0,042 |

No se dispone de comparativas con otros generadores de trazos manuscritos en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de evaluación: G1 y G3 usan manos de hold-out escritas por el profesor, algunas mezclas de dos manos suyas, por lo que los resultados son más favorables que con escritura real.
- El gate G6 no parte de un conjunto de test intacto: el autor cambió el orden de los acentos y triplicó su frecuencia tras un primer entrenamiento con 76 %; una palabra de 200 falla la marca y el anillo de å se confunde en 18 de 21 casos (90,5 % contando esos fallos).
- Los archivos de 8 bits (clone.npz, GGUF q8_0 y ONNX int8) producen movimientos de lápiz ligeramente distintos a los pesos float, por lo que la equivalencia bit a bit de G4 no aplica a las versiones cuantizadas.
- Los GGUF tienen arquitectura `pengpt` y no se pueden ejecutar con llama.cpp ni Ollama; requieren `pen.py`.
- La lista de idiomas soportados no está disponible; el soporte multilingüe no está documentado.
- El aprendizaje de la mano (G5) requiere PyTorch en línea de comandos y un mínimo de doce palabras; con menos palabras la mejora no está garantizada.
- Riesgo de alucinación en el sentido de trazos ilegibles: legibilidad medida por error de caracteres 0,074 frente a 0,042 del profesor, es decir, la salida es menos legible que la escritura de referencia.
- El repositorio tiene un tamaño de 0,4 GB por la inclusión del lector de fotos de 274 MB, aunque el modelo en sí ocupa pocos megabytes.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas; no se han documentado restricciones específicas más allá de la licencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/PenGPT-Local
- App alojada: https://gitguy268.github.io/PenGPT-Local/
- Código fuente: https://github.com/Gitguy268/PenGPT-Local
- Dataset de seis escritores reales (LvW-Handwriting-2026): https://huggingface.co/datasets/Lucasgitguy-co/LvW-Handwriting-2026
- Script de ejemplo: https://raw.githubusercontent.com/Gitguy268/PenGPT-Local/main/static/sample_print_hand.json
