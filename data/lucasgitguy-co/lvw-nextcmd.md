# Lucasgitguy-co/LvW-NextCmd

## Resumen

LvW-NextCmd es un modelo de ranking de comandos de shell desarrollado por Lucasgitguy-co, disenado como componente experimental para las aplicaciones Glyphium y TabShell. Se trata de un transformer pequeno de 30.488.640 parametros (aproximadamente 30,5 millones) que clasifica entre 223 comandos revisados y devuelve un sufijo coincidente, sin capacidad de generar argumentos, rutas o nombres de fichero nuevos.

El modelo acepta como entrada hasta ocho comandos previos con sus codigos de salida, el nombre de la carpeta actual, la rama de Git y el prefijo tecleado hasta el momento. Su proposito es ofrecer autocompletado de comandos en la linea de comandos, ejecutandose de forma local en las dos aplicaciones mencionadas. Es relevante como ejemplo de modelo especializado de muy bajo coste computacional (el repo ocupa 0,4 GB y la variante GGUF Q8_0 pesa 32,6 MB) orientado a una tarea acotada de ranking, no a generacion abierta.

Segun la model card, el modelo fallo la puerta de liberacion: su primera opcion para un prompt vacio fue ligeramente menos precisa que la linea base de frecuencia (44,702% frente a 45,199% en top 1), aunque en completado con prefijo parcial obtuvo mejores resultados (85,430% frente a 73,344% de la linea base). Se publica por su mayor puntuacion en prefijos y su menor huella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings compartidos (tied embeddings), RMSNorm, RoPE y SwiGLU; encoder de entrada con hashing de comandos y campos de metadatos a un vocabulario acotado |
| Parametros totales | 30.488.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: hasta 8 comandos previos con codigos de salida, nombre de carpeta, rama Git y prefijo; tensor ONNX de forma [1,19]) |
| Tipos de cuantizacion | FP32 (safetensors), Q8_0 (GGUF), INT8 dinamico (ONNX), FP16 (ONNX y MLX) |
| Idiomas soportados | no disponible (tarea basada en comandos de shell) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch FP32 y MLX FP16), GGUF (llama.cpp Q8_0), ONNX (INT8 dinamico y FP16) |

## Arquitectura y entrenamiento

El modelo es un transformer pequeno con embeddings compartidos, normalizacion RMSNorm, codificacion posicional rotatoria (RoPE) y activacion SwiGLU. El encoder de entrada aplica hashing a cada comando y campo de metadatos hacia un vocabulario acotado, lo que implica que pueden producirse colisiones. La salida es una puntuacion por cada uno de los 223 comandos revisados, ordenada segun el fichero `commands.txt`.

El entrenamiento se realizo sobre el dataset publico Lucasgitguy-co/LvW-NextCmd, compuesto por 1.773 transiciones reales de sesion filtradas (CC BY 4.0), 36 comandos de NL2Bash (MIT) y 160 transiciones sinteticas (CC BY 4.0), de las cuales 76 son ejemplos filtrados de Qwen2.5-Coder-7B-Instruct y 84 son ejemplos escritos manualmente. NL2Bash contribuye unicamente ejemplos de prefijo. El modelo scratch se entreno durante 450 pasos de optimizador en MPS (Apple Silicon), y la variante fine-tune de SmolLM2 durante 350 pasos. No se uso historial personal de shell en ninguno de los candidatos publicados.

## Capacidades

- Ranking de comandos de shell: clasifica entre 223 comandos revisados y devuelve el sufijo coincidente mas probable.
- Autocompletado con prefijo parcial: completa comandos a medio teclear con mayor precision que la linea base de frecuencia (85,430% en prefijo a mitad frente a 73,344%).
- Contexto de sesion: acepta hasta ocho comandos previos con sus codigos de salida, el nombre de la carpeta actual y la rama de Git.
- Restriccion de salida: solo puede devolver comandos de la lista revisada; no genera argumentos, rutas ni nombres de fichero nuevos.
- Sin tool calling, sin soporte de agentes, sin capacidades multilingues declaradas y sin modo de razonamiento.
- Inferencia local en Glyphium (GGUF Q8_0) y TabShell (ONNX INT8), con aceptacion manual de sugerencias (flecha derecha acepta, Escape descarta).

## Casos de uso

- Autocompletado en zsh mediante Glyphium: el modelo recibe el prefijo tecleado y el contexto de los ultimos comandos y sugiere un sufijo en texto atenuado; el usuario acepta con flecha derecha o descarta con Escape. Es adecuado porque la latencia p95 en caliente es de 18,49 ms, por debajo del limite de 30 ms.
- Sugerencias en TabShell (interfaz web de terminal): con ONNX INT8 y una latencia p95 de 50,90 ms (limite 80 ms), el modelo completa comandos en el DOM sin salir del navegador.
- Reduccion de errores de tecleo en comandos frecuentes: al restringir la salida a 223 comandos revisados, evita sugerencias fuera de la lista y limita el riesgo de comandos destructivos (0/500 en pruebas de filtro adversarial).
- Asistencia en flujos de navegacion de directorios: el corpus de evaluacion esta muy sesgado hacia navegacion (547 de 604 objetivos empiezan por `ls` o `cd`), por lo que el modelo es especialmente util en tareas de exploracion de ficheros.
- Prototipado de rankers de comandos en local: al ser un modelo de 30,5 M de parametros con exportaciones a GGUF, ONNX y MLX, sirve como base reproducible para experimentar con ranking de comandos en Apple Silicon.
- Integracion en pipelines de investigacion sobre autocompletado de shell: el repositorio permite reproducir datos, entrenamiento, evaluacion y exportacion con `run.sh`, lo que facilita comparar contra lineas base de frecuencia.

## Benchmarks y rendimiento

Evaluacion congelada sobre 604 predicciones en 34 ficheros de participantes reservados:

| Candidato | Next exact top 1 | Next exact top 3 | Half-prefix exact | Ganancia top 1 |
|---|---:|---:|---:|---:|
| Frecuencia (linea base) | 45,199% | 57,450% | 73,344% | — |
| Scratch, 30.488.640 parametros | 44,702% | 59,106% | 85,430% | −0,497 pp |
| SmolLM2, 134.515.008 parametros | 45,530% | 60,927% | 82,781% | +0,331 pp |

Rendimiento en caliente (microbenchmarks):

| Runtime | p95 en caliente | Limite | Sugerencias destructivas en pruebas de filtro |
|---|---:|---:|---:|
| Glyphium GGUF Q8_0 | 18,49 ms | <30 ms | 0/500 |
| TabShell ONNX INT8 | 50,90 ms | <80 ms | 0/500 |

Ambos candidatos superaron los requisitos absolutos de precision del 35%, 50% y 60%, pero ninguno mejoro el top 1 en los 10 puntos porcentuales exigidos. Las mediciones se realizaron en un Apple M4: Glyphium midio 100 ediciones programadas en un prompt de zsh con presentacion por GPU; TabShell midio 100 rafagas sobre cinco prefijos hasta un sufijo visible en el DOM en Chromium headless. Son microbenchmarks en caliente que excluyen la carga del modelo y no miden el arranque completo de la VM del navegador ni el transporte de red.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de pesos, la variante GGUF Q8_0 ocupa 32,6 MB, ONNX INT8 42,1 MB, MLX FP16 61,0 MB, ONNX FP16 114,2 MB y PyTorch FP32 122,0 MB.
- GPU recomendadas: el modelo se entreno y evaluo en Apple Silicon (MPS, Apple M4); no se especifican GPU NVIDIA o AMD.
- Cabe en cualquier GPU consumer e incluso en CPU, dado que el mayor peso es de 122 MB en FP32.
- Opciones de despliegue: llama.cpp (GGUF Q8_0), ONNX Runtime (INT8 y FP16), MLX (FP16) y PyTorch (safetensors FP32).
- Latencia y throughput: p95 en caliente de 18,49 ms en Glyphium con GGUF Q8_0 y de 50,90 ms en TabShell con ONNX INT8 sobre Apple M4. El throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top 1 (next exact) | Half-prefix exact | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| LvW-NextCmd (scratch) | 30.488.640 | no disponible (entrada fija) | 44,702% | 85,430% | Apache-2.0 | Hugging Face y GitHub |
| SmolLM2 fine-tune (mismo pipeline) | 134.515.008 | no disponible | 45,530% | 82,781% | Apache-2.0 | no disponible como modelo publicado en esta ficha |
| Linea base de frecuencia | no aplica | no aplica | 45,199% | 73,344% | no aplica | implementada en el repositorio |

El fine-tune de SmolLM2 tiene mas del cuádruple de parametros y una precision top 1 ligeramente superior, pero el modelo scratch obtiene mejor puntuacion en prefijos parciales con una huella mucho menor. No se dispone de comparativas con otros rankers de comandos de shell publicos.

## Limitaciones y advertencias

- Fallo la puerta de liberacion: no supero la mejora minima de 10 puntos porcentuales en top 1 frente a la linea base de frecuencia.
- El corpus de evaluacion esta muy sesgado hacia navegacion (547 de 604 objetivos empiezan por `ls` o `cd`) y carece de codigos de salida y datos de rama; los resultados no permiten establecer precision en flujos de desarrollo modernos ni reaccion a errores reales.
- El encoder de entrada usa hashing hacia un vocabulario acotado, por lo que pueden producirse colisiones.
- No genera argumentos, rutas ni nombres de fichero: solo devuelve comandos de la lista revisada de 223.
- Los alias de shell y los scripts locales de proyecto pueden cambiar el comportamiento real de un comando permitido; se recomienda inspeccionar las sugerencias antes de ejecutarlas.
- La paridad entre formatos solo se verifico en los primeros 50 ejemplos reales con prefijos vacios y a mitad; fuera de esas sondas no esta verificada.
- Los datos conservan sus terminos originales (CC BY 4.0 para transiciones reales y sinteticas, MIT para NL2Bash); los pesos y el codigo del proyecto son Apache-2.0.
- No se declaran idiomas soportados ni capacidades de generacion abierta; usar un prompt de chat generico produce resultados sin sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-NextCmd
- Ficheros del modelo: https://huggingface.co/Lucasgitguy-co/LvW-NextCmd/tree/main
- Dataset publico: https://huggingface.co/datasets/Lucasgitguy-co/LvW-NextCmd
- Repositorio de codigo: https://github.com/Gitguy268/LvW-NextCmd
- Pull request de Glyphium: https://github.com/Gitguy268/glyphium/pull/11
- Pull request de TabShell: https://github.com/Gitguy268/tabshell/pull/18
- Dataset de transiciones reales (Zenodo): https://zenodo.org/records/8136017
- NL2Bash: https://github.com/TellinaTool/nl2bash/tree/master/data/bash
