# Lucasgitguy-co/PenGPT-Local

## Resumen

PenGPT-Local es un modelo transformer de 1.995.276 parámetros desarrollado por Lucasgitguy-co (repositorio Gitguy268) que genera escritura a mano en forma de trazos vectoriales (pen strokes) imitando el estilo de un escritor dado. El modelo recibe unas pocas palabras de la caligrafía de una persona (dibujadas en una aplicación o trazadas desde una foto) y escribe texto nuevo con ese mismo estilo, muestreando cada movimiento de pluma de forma que cada letra varía ligeramente en cada generación en lugar de copiar literalmente los glifos leídos. Está entrenado como un modelo destilado (student) a partir de un teacher, y se distribuye en múltiples formatos (numpy, PyTorch, safetensors, GGUF, ONNX, OpenVINO y MLX) para ejecutarse íntegramente en local y sin conexión.

Su relevancia radica en que demuestra que un modelo de generación de escritura manuscrita puede caber en un único archivo HTML con el modelo embebido y ejecutarse en el navegador (WebGPU o WebAssembly), además de en CPU con solo numpy. Incluye un lector de fotos basado en InkSight-Small-p cuantizado a 4 bits (274 MB) para extraer el estilo desde una imagen. El modelo supera las cuatro puertas de evaluación (G1–G4) definidas por el autor antes del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (generación autorregresiva de trazos de pluma) |
| Parámetros totales | 1.995.276 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: secuencia de trazos, bytes de texto y vector de escritor) |
| Tipos de cuantización | 8-bit (numpy `clone.npz`, GGUF `q8_0`, ONNX `int8`), float32 (GGUF `f32`, ONNX, OpenVINO, MLX, PyTorch, safetensors) |
| Idiomas soportados | no disponible (la salida es escritura manuscrita; el texto se procesa como bytes) |
| Licencia | Apache-2.0 |
| Formato de pesos | numpy (`.npz`), PyTorch (`.pt`), safetensors, GGUF (`pengpt`), ONNX, OpenVINO, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo que modela la secuencia de movimientos de pluma: recibe la secuencia de trazos, los bytes del texto a escribir y un vector de escritor, y devuelve las log-probabilidades del siguiente movimiento (en el grafo ONNX). La generación se realiza muestreando cada movimiento, lo que produce variación natural entre letras. El modelo fue entrenado mediante destilación a partir de un teacher (student frente a teacher), y el autor indica que lo entrenó en un Apple M4. Los datos de entrenamiento proceden de un conjunto de manos, con 99 manos reservadas para evaluación (held-out); no se especifica el número de tokens ni la composición exacta del dataset.

La innovación técnica destacable es la portabilidad extrema: el mismo modelo se exporta a numpy, PyTorch, safetensors, GGUF, ONNX, OpenVINO y MLX, con paridad verificada en modo greedy (G4: 20/20 prompts idénticos a PyTorch en safetensors, GGUF F32, ONNX, OpenVINO y MLX). Los ficheros GGUF usan una arquitectura `pengpt` propia que no es compatible con llama.cpp ni Ollama; los lee `pen.py`. El lector de fotos usa InkSight-Small-p en 4 bits ejecutado con onnxruntime-web (WebGPU o WebAssembly).

## Capacidades

- Generación de escritura manuscrita como trazos vectoriales (pen strokes) a partir de texto.
- Clonación de estilo: imita la caligrafía de un escritor dado a partir de unas pocas palabras de ejemplo.
- Muestreo estocástico de movimientos: cada generación produce variaciones ligeras (no copia literalmente los glifos).
- Mezcla de estilos: `--mix other.json:0.4` combina dos manos.
- Lectura de estilo desde foto: el lector InkSight-Small-p en 4 bits extrae la escritura de una imagen.
- Exportación a múltiples formatos de salida: SVG, PNG, SVG animado (reproducción del trazo), G-code y SVG para plotter.
- Modo línea de comandos con solo numpy (`pen.py`).
- Aplicación web de un único archivo HTML con el modelo embebido, ejecutable sin conexión.
- Soporte de múltiples backends de inferencia: numpy, PyTorch, ONNX Runtime, OpenVINO, MLX, GGUF.
- No se documentan capacidades de tool calling, agentes, visión general ni multilingüismo textual.

## Casos de uso

- Generación de notas manuscritas personalizadas: el modelo escribe un mensaje en el estilo de una persona a partir de unas palabras de ejemplo, útil para tarjetas, cartas o firmas decorativas con salida SVG o PNG.
- Recreación de escritura para robótica de plotters: la exportación a G-code y SVG de plotter permite enviar directamente el texto generado a una máquina de dibujo o plotter de pluma.
- Animación de escritura: el SVG animado reproduce el orden de los trazos, adecuado para vídeos explicativos, presentaciones o demostraciones de caligrafía.
- Aplicación educativa de caligrafía: al ejecutarse en el navegador sin conexión, permite practicar o comparar estilos de escritura en entornos escolares sin infraestructura.
- Prototipado de fuentes y estilos vectoriales: la salida en trazos vectoriales sirve como base para diseñar glifos o tipografías manuscritas personalizadas.
- Digitalización de estilo desde fotos: mediante el lector InkSight-Small-p, se puede capturar la caligrafía de una nota fotografiada y reutilizarla para escribir texto nuevo.
- Demostraciones offline en dispositivos: el modelo cabe en un HTML único y en CPU con numpy, lo que permite integrarlo en kioscos, tablets o entornos sin red.

## Benchmarks y rendimiento

El autor publica cuatro puertas de evaluación definidas antes del entrenamiento:

| Puerta | Prueba | Umbral | Resultado |
|---|---|---|---|
| G1 copia una mano | Rango de estilo del escritor real entre 16 manos held-out tras 3 palabras | 3,0 o mejor (azar 8,5) | 1,39; escritor real primero el 75,9 % de las veces: pasa |
| G2 legible | Error de carácter de palabras held-out leídas por TrOCR-large (student vs teacher) | ≤ teacher + 0,05 | 0,074 (teacher 0,042): pasa |
| G3 no es copia carbón | Distancia de una palabra copiada respecto a la tinta leída, frente a dos escrituras de una palabra por una mano teacher; diez copias distintas | ≥ 50 %, 10 de 10 | 127 %, 10 de 10: pasa |
| G4 formatos | Movimientos greedy de cada formato float frente a PyTorch, 20 prompts | idénticos | PyTorch, safetensors, GGUF F32, ONNX, OpenVINO y MLX: 20/20: pasa |

Comparativa de formatos y cuantizaciones (20 prompts greedy, error de carácter en 60 palabras held-out leídas por `microsoft/trocr-large-handwritten`):

| Formato | Mismos tokens que PyTorch | Movimientos en paso antes de la primera diferencia | Error de carácter | Segundos |
|---|---|---|---|---|
| PyTorch, `clone.pt` | 20/20 | 100 % | 0,054 | no disponible |
| numpy, `model.safetensors` | 20/20 | 100 % | 0,054 | 17,5 |
| numpy, `gguf/clone-f32.gguf` | 20/20 | 100 % | 0,054 | 17,8 |
| numpy, `gguf/clone-q8_0.gguf` | 3/20 | 40 % | 0,066 | 18,7 |
| numpy, `clone.npz` (8-bit) | 2/20 | 33 % | 0,036 | 18,0 |
| ONNX Runtime, `onnx/model.onnx` | 20/20 | 100 % | 0,054 | 24,7 |
| ONNX Runtime, `onnx/model.int8.onnx` | 0/20 | 16 % | 0,069 | 25,2 |
| OpenVINO, `openvino/model.xml` | 20/20 | 100 % | 0,054 | 36,0 |
| MLX, `mlx/model.safetensors` | 20/20 | 100 % | 0,054 | 27,5 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.995.276 parámetros, el modelo en float32 ocupa del orden de unos pocos MB de pesos, y la cuantización 8-bit reduce ese tamaño a la mitad.
- GPU recomendadas: no se especifican modelos concretos; el autor probó WebGPU en navegador y MLX (Apple Silicon). El modelo está pensado para ejecutarse en CPU (numpy) y en Apple M4.
- Cabe en GPU consumer: sí, por tamaño; no se documentan pruebas específicas en RTX 4090 u otras.
- Opciones de despliegue: `pen.py` (solo numpy), PyTorch (`pengpt.py`), ONNX Runtime (`backends.py --runtime onnx`), OpenVINO (`--runtime openvino`), MLX (`--runtime mlx`), GGUF leído por `pen.py` con `pip install gguf`; aplicación HTML con el modelo embebido. No es compatible con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: en CPU, los tiempos medidos para 20 prompts greedy oscilan entre 17,5 s (numpy safetensors) y 36,0 s (OpenVINO); ONNX Runtime 24,7 s; MLX 27,5 s. No se reporta throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo pertenece a la categoría de generación de escritura manuscrita vectorial (pen strokes), y el único componente comparable mencionado es el teacher y el lector InkSight-Small-p (4 bits, 274 MB) usado para extraer estilo desde fotos; no se ofrecen sus especificaciones completas ni resultados comparativos frente a otros modelos de la categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PenGPT-Local | 1.995.276 | no disponible | Apache-2.0 | Hugging Face, GitHub, app web |
| InkSight-Small-p (lector de fotos) | no disponible | no disponible | no disponible | incluido en el repo (`photo/`) |
| Teacher de destilación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte que G1 y G3 se evalúan sobre 99 manos held-out escritas por el teacher, algunas mezclas de dos manos del propio teacher, por lo que ambos números son más favorables que con escritura real.
- Riesgo de alucinación: no aplica en el sentido textual, pero el modelo puede producir trazos poco legibles; G2 mide un error de carácter de 0,074 frente al 0,042 del teacher.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni el conjunto de idiomas; el texto se procesa como bytes y no hay evaluación multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Caveats para producción: los ficheros GGUF usan arquitectura `pengpt` y no funcionan en llama.cpp ni Ollama; las cuantizaciones 8-bit (`clone.npz`, `q8_0`, `int8`) divergen de los pesos float en los movimientos generados (mismos tokens que PyTorch en 0–3 de 20 prompts), aunque el error de carácter queda dentro del ruido; el lector de fotos requiere descargar 274 MB y WebGPU no está garantizado en todos los navegadores.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/PenGPT-Local
- Aplicación alojada: https://gitguy268.github.io/PenGPT-Local/
- Aplicación offline (HTML): ./PenGPT-Local.html
- Código fuente: https://github.com/Gitguy268/PenGPT-Local
- Pesos numpy: https://huggingface.co/Lucasgitguy-co/PenGPT-Local/resolve/main/clone.npz
- Script de inferencia: https://huggingface.co/Lucasgitguy-co/PenGPT-Local/resolve/main/pen.py
- Hand de ejemplo: https://raw.githubusercontent.com/Gitguy268/PenGPT-Local/main/static/sample_print_hand.json
