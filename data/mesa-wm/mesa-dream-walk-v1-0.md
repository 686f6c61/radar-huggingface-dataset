# mesa-wm/mesa-dream-walk-v1.0

## Resumen

MESA Dream Walk v1.0 es un modelo generativo de tipo "world model" desarrollado por el usuario mesa-wm que resuelve una tarea de síntesis de vistas novedosas (novel view synthesis) en un único paso: dada una imagen en primera persona de 128×128 píxeles de la localidad simulada de MESA y una instrucción de movimiento (avanzar, desplazarse lateralmente o girar), genera la imagen que se vería tras ese desplazamiento sin disponer de mapa, geometría 3D ni mapa de profundidad.

El sistema se compone de varios grafos ONNX: `dream.onnx` (3,1 M de parámetros) reproyecta la imagen fuente bajo 9 hipótesis de profundidad y selecciona una por píxel; `paint.onnx` (20,9 M de parámetros) rellena mediante flow matching en un espacio latente de 16×16×16 (24 pasos) las zonas que nunca fueron visibles, y `encode.onnx`/`decode.onnx` (4,3 M en conjunto) convierten entre imagen y latente. Un script (`walker.py`) mantiene la memoria de vistas pintadas por posición para permitir encadenar movimientos y volver atrás.

Es relevante ahora porque demuestra que un modelo de menos de 30 M de parámetros puede sostener una simulación interactiva de navegación en primera persona enteramente en CPU (0,4 s por vista pintada y 0,05 s por fotograma intermedio en una Apple M4), entrenado en 7 horas sobre un Mac con 16 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: reproyección geométrica con selección neuronal por píxel (`dream.onnx`) + flow matching en espacio latente 16×16×16 (`paint.onnx`) + autoencoder latente (`encode.onnx`/`decode.onnx`) |
| Parametros totales | 28,3 M (3,1 M + 20,9 M + 4,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de imagen 128×128 RGB con FOV de 60°) |
| Tipos de cuantizacion | No disponible; pesos distribuidos en formato ONNX (repo de 0,1 GB) |
| Idiomas soportados | en, ja (etiquetas de la model card; la salida es imagen, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El pipeline se divide en tres etapas. Primero, `dream.onnx` (3,1 M de parámetros) reproyecta la imagen fuente bajo 9 hipótesis de profundidad usando geometría de cámara explícita y la red elige una hipótesis por píxel, indicando además qué píxeles pueden copiarse realmente de la fuente. Segundo, `paint.onnx` (20,9 M de parámetros) aplica flow matching en un espacio latente de 16×16×16 durante 24 pasos para generar las regiones nunca observadas, conservando las conocidas de la etapa anterior; `encode.onnx` y `decode.onnx` (4,3 M en total) convierten entre imagen y latente. Tercero, `walker.py` almacena las vistas pintadas por posición y las mezcla de vuelta, de modo que girar y volver muestra el mismo paisaje y retroceder recupera la imagen original.

El entrenamiento usó 540.000 fotogramas de 128×128 en primera persona procedentes de 9 ejecuciones de la simulación `mesa-clouds-renderer`, grabados mientras 100 residentes simulados caminaban. Ocho ejecuciones se destinaron a entrenamiento y una (semilla 99, 60.000 fotogramas) se reservó para evaluación. Las nueve ejecuciones parten del mismo trazado de calles y parcelas; solo cambian comercios y residentes, por lo que la ejecución reservada no constituye una localidad nueva. El entrenamiento se realizó en una Apple M4 con 16 GB: 1 hora para la etapa 1 y unas 6 horas para la etapa 2. No se emplean fotografías de lugares ni personas reales: edificios, coches, personas y carteles son generados por código, y las texturas de hierba y suelo desnudo se generaron con Google Gemini.

## Capacidades

- Síntesis de vistas noveladas en primera persona a partir de una única imagen RGB de 128×128 (FOV de 60°, altura de ojo 1,7 m).
- Control de movimiento mediante tupla `(forward, right, turn)` con distancias en celdas (1 celda ≈ 9,7 m) y giro en radianes (positivo en sentido horario).
- Reproyección geométrica con 9 hipótesis de profundidad y selección neuronal por píxel.
- Generación de regiones nunca observadas mediante flow matching latente en 24 pasos.
- Memoria posicional de vistas para mantener coherencia al girar y al retroceder.
- Inferencia en CPU sin GPU (0,4 s por vista pintada, 0,05 s por fotograma intermedio en Apple M4).
- Etiquetas de idioma en/ja declaradas en la model card, si bien la salida es imagen.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de texto, audio o visión general fuera del dominio MESA.

## Casos de uso

- Simulación interactiva de navegación en primera persona: encadenando movimientos con `walker.py` se puede "caminar" por la localidad imaginada a partir de un único fotograma inicial, útil para prototipos de videojuegos o demostraciones de world models.
- Investigación en world models y novel view synthesis: el modelo sirve como banco de pruebas de bajo coste (28 M de parámetros, entrenamiento en 7 h en un Mac) para estudiar flow matching latente y reproyección geométrica.
- Generación de GIFs de paseo (`walk.gif`): el script `example.py` produce animaciones a partir de una imagen de entrada, aplicable a visualizaciones divulgativas.
- Demostraciones educativas de geometría de cámara: la combinación de reproyección con hipótesis de profundidad y selección neuronal ilustra conceptos de visión por computador en talleres.
- Evaluación de técnicas de memoria posicional: el mecanismo de mezcla por posición permite estudiar coherencia temporal de vistas generadas.
- Despliegue ligero en dispositivos sin GPU: al ejecutarse en ONNX Runtime sobre CPU, es viable en portátiles o entornos embebidos para demos offline.

## Benchmarks y rendimiento

Diferencia media absoluta de color frente a la vista real, solo etapa 1 (menor es mejor), en la ejecución reservada con el mismo trazado que entrenamiento:

| Movimiento | Modelo | Imagen fuente sin cambios |
|---|---|---|
| Avanzar 2–6 m | 0,035 | 0,083 |
| Avanzar 6–14 m | 0,052 | 0,105 |
| Retroceder 2–6 m | 0,050 | 0,085 |
| Girar 10–30° sobre el sitio | 0,038 | 0,106 |
| Girar 30–60° sobre el sitio | 0,071 | 0,132 |

Para paisaje nunca visible se compara la distribución de características mediante distancia de Fréchet en una red de visión propia, con 1.536 pares y giros de 20–60° (no comparable con FID de otros trabajos):

| Imágenes | Distancia |
|---|---|
| Vistas reales de otros lugares (referencia) | 0,046 |
| Solo etapa 1 (zonas no vistas quedan con niebla) | 0,543 |
| Etapas 1 + 2 | 0,109 |

## Requisitos de hardware

- Repo de 0,1 GB en ONNX; el modelo completo son 28,3 M de parámetros, por lo que la VRAM necesaria es mínima (no se publica cifra concreta, pero cabe holgadamente en cualquier GPU de consumo e incluso en CPU).
- GPU recomendadas: no se especifican; la model card destaca ejecución sin GPU en Apple M4.
- Cabe en GPU de consumo (cualquier RTX o equivalente) y en CPU; el ejemplo de referencia funciona en Apple M4 con 16 GB.
- Opciones de despliegue: ONNX Runtime (`pip install numpy pillow onnxruntime`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0,4 s por vista pintada y 0,05 s por fotograma intermedio en Apple M4 CPU. No se publica throughput en GPU.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de síntesis de vistas noveladas sobre un dominio simulado con esta arquitectura concreta (reproyección geométrica + flow matching latente en ONNX). Queda como referencia la propia `mesa-clouds-renderer`, el simulador del que proceden los datos de entrenamiento, que no es un modelo neuronal sino el generador del entorno.

## Limitaciones y advertencias

- El paisaje pintado es inventado: se parece a la localidad pero no coincide con el mapa real y varía en cada ejecución.
- Los edificios cercanos grandes aparecen emborronados; ventanas y carteles pierden forma.
- Coches y personas no se mueven.
- Caminar hacia delante durante mucho tiempo estira lo que era visible y la imagen pierde nitidez.
- Solo ha visto un trazado de calles; el rendimiento en otros diseños de MESA puede empeorar.
- Solo conoce la localidad MESA; no funciona con fotografías reales.
- No repite exactamente la vista al retroceder: es una reconstrucción aproximada.
- Los datos de evaluación proceden de una ejecución con la misma disposición de calles que el entrenamiento (corregido el 24-12-2026 en la propia model card).

## Enlaces

- Hugging Face: https://huggingface.co/mesa-wm/mesa-dream-walk-v1.0
- GitHub: https://github.com/oggata/mesa-clouds-renderer
- Retransmisión en directo de la localidad: https://www.youtube.com/live/MXz9-ZCeH6w
- Blog (japonés): https://zenn.dev/oggata/books/fccaa80b4c38bb
