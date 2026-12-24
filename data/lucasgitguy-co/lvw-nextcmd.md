# Lucasgitguy-co/LvW-NextCmd

## Resumen

LvW-NextCmd es un modelo de ranking de siguiente comando de shell desarrollado por Lucasgitguy-co (Gitguy268). Se trata de un ranker experimental que selecciona un sufijo candidato entre un conjunto curado de 223 comandos revisados, pensado para integrarse como autocompletado fantasma en dos aplicaciones locales: Glyphium (terminal) y TabShell. El modelo recibe hasta ocho comandos previos con sus codigos de salida, el nombre de la carpeta actual, la rama de Git y el prefijo tecleado, y devuelve el comando mas probable en forma de sufijo.

Tecnicamente es un transformer pequeno de 30.488.640 parametros (unos 30,5 millones) con embeddings atados, RMSNorm, RoPE y SwiGLU, entrenado desde cero junto a un fine-tune de SmolLM2 como candidato alternativo. Su relevancia actual es limitada y documentada por el propio autor: el modelo no supero la puerta de publicacion, ya que su acierto top-1 con prompt vacio (44,702 %) quedo ligeramente por debajo de la linea base de frecuencia (45,199 %), aunque si mejoro el acierto con prefijo a medio teclear (85,430 % frente a 73,344 %).

El modelo se publica principalmente por su mayor precision en completado con prefijo parcial y su huella reducida (32,6 MB en GGUF Q8_0), y no como un ranker listo para produccion. Los pesos se distribuyen en multiples formatos (safetensors, GGUF, ONNX y MLX) con paridad de prediccion frente a la referencia FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (embeddings atados, RMSNorm, RoPE, SwiGLU) |
| Parametros totales | 30.488.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada fija de 19 IDs int32 (hasta 8 comandos previos con codigos de salida, carpeta, rama Git y prefijo) |
| Tipos de cuantizacion | FP32 (referencia), Q8_0 (GGUF), INT8 dinamico (ONNX), FP16 (ONNX y MLX) |
| Idiomas soportados | no disponible (dominio shell, sin cobertura linguistica declarada) |
| Licencia | Apache-2.0 (los datos conservan sus terminos: CC BY 4.0 y MIT) |
| Formato de pesos | safetensors (PyTorch FP32 y MLX FP16), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 30,5 millones de parametros con embeddings atados, normalizacion RMSNorm, codificacion posicional rotatoria RoPE y activacion SwiGLU. El codificador de entrada aplica un hash sobre cada comando y campo de metadatos hacia un vocabulario acotado, por lo que pueden producirse colisiones. La salida es una puntuacion por cada uno de los 223 comandos revisados; para GGUF se leen los logits a partir del offset 300 y para ONNX se devuelven en el orden de `commands.txt`.

El entrenamiento se realizo en Apple silicon con MPS sobre el mismo conjunto de ejemplos para los dos candidatos: el modelo desde cero durante 450 pasos de optimizador y un fine-tune de SmolLM2 de 134.515.008 parametros durante 350 pasos. El conjunto de datos publico incluye 1.773 transiciones reales de sesion filtradas (CC BY 4.0), 36 comandos NL2Bash (MIT, solo como ejemplos de prefijo) y 160 transiciones sinteticas (76 filtradas de Qwen2.5-Coder-7B-Instruct y 84 redactadas por el autor, CC BY 4.0). No se uso historial de shell personal ni se mencionan etapas de RLHF o DPO.

## Capacidades

- Ranking de comandos de shell: puntua cada uno de los 223 comandos revisados y devuelve un sufijo candidato.
- Uso de contexto corto de sesion: consume hasta ocho comandos previos con sus codigos de salida.
- Condicionamiento por entorno: incorpora el nombre de la carpeta actual y la rama de Git.
- Completado con prefijo parcial: la tarea en la que el modelo supera claramente a la linea base de frecuencia (85,430 % de acierto exacto con medio prefijo).
- No genera argumentos, rutas ni nombres de archivo nuevos: solo selecciona entre comandos previamente revisados.
- Integracion en aplicaciones locales: Glyphium (via GGUF en `~/.config/glyphium/models/`) y TabShell (via ONNX INT8 en Ask → Options).
- Interfaz de inferencia especifica: ONNX acepta un array int32 de forma [1,19] llamado `ids`; MLX usa `mlx_infer.forward`. Un prompt de chat generico produce resultados sin sentido.
- No ejecuta sugerencias: ambas aplicaciones requieren aceptacion manual (flecha derecha) y no lanzan el comando al aceptarlo.

## Casos de uso

- Autocompletado de comandos en terminal local (Glyphium): el modelo sugiere un sufijo fantasma para prefijos como `git st` dentro de un zsh con hook de shell activado, reduciendo pulsaciones en comandos repetitivos y respetando la lista de comandos revisados.
- Asistencia en el navegador basado en terminal (TabShell): el runtime ONNX INT8 proporciona ghost text en una interfaz web con VM Alpine, integrable mediante el selector Ask → Options.
- Completado de comandos a medio teclear: dado un prefijo parcial, el ranker alcanza un 85,430 % de acierto exacto, por lo que es adecuado para escribir rapidamente la primera mitad de comandos frecuentes y dejar que el modelo complete el resto.
- Sugerencias condicionadas al repositorio y la carpeta: al recibir la rama de Git y el nombre de carpeta, puede priorizar comandos coherentes con el contexto del proyecto (por ejemplo, comandos de navegacion dentro del arbol actual).
- Ranking sobre historial reciente de comandos: puede usarse como componente de ranking en una cadena de herramientas que pase los ultimos ocho comandos con sus exit codes para proponer el siguiente paso en flujos repetitivos de shell.
- Evaluacion comparativa de modelos pequenos de ranking: el repositorio incluye scripts reproducibles (`./run.sh data`, `./run.sh train`, tests) utiles como banco de pruebas para experimentos de autocompletado con modelos de 30 a 134 millones de parametros.

## Benchmarks y rendimiento

| Candidato | Next exact top 1 | Next exact top 3 | Half-prefix exact | Top 1 gain |
|---|---:|---:|---:|---:|
| Frecuencia (baseline) | 45,199 % | 57,450 % | 73,344 % | — |
| Scratch (30.488.640 parametros) | 44,702 % | 59,106 % | 85,430 % | −0,497 pp |
| SmolLM2 fine-tune (134.515.008 parametros) | 45,530 % | 60,927 % | 82,781 % | +0,331 pp |

Evaluacion congelada antes del entrenamiento sobre 604 predicciones en 34 archivos de participantes reservados. El corpus de test esta muy sesgado hacia navegacion (547 objetivos empiezan por `ls` o `cd`) y carece de codigos de salida y datos de rama, por lo que los resultados no permiten concluir precision en flujos modernos de desarrollo ni reaccion ante errores reales.

| Runtime | Warm p95 | Limite | Sugerencias destructivas en pruebas de filtro |
|---|---:|---:|---:|
| Glyphium GGUF Q8_0 | 18,49 ms | <30 ms | 0/500 |
| TabShell ONNX INT8 en VM Alpine | 179,20 ms | <80 ms | 0/500 |

Mediciones en Apple M4 sobre 100 ediciones scriptadas. En la ejecucion final bajo carga del host, la latencia p95 de Glyphium supero la puerta de latencia (mediana de 50,50 ms y una edicion sin sugerencia en 500 ms); builds anteriores registraron p95 de 89,90 ms y 68,80 ms sin fallos. Una prueba posterior con ecos simulados en cinco prefijos midio p95 de 51,10 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: la huella es minima; el GGUF Q8_0 ocupa 32.618.592 bytes y el ONNX INT8 dinamico 42.139.687 bytes, por lo que cabe en cualquier GPU consumer, en iGPU o incluso en CPU.
- GPU recomendadas: no se especifican requisitos de GPU; el autor entrenó y evaluo en Apple silicon (M4 con MPS). Cualquier CPU/GPU moderna puede servir para inferencia.
- Cabe en GPU consumer: si, sobradamente; el coste de memoria ronda decenas de megabytes, muy por debajo de una RTX 4090, una Apple M4 o incluso GPUs integradas.
- Opciones de despliegue: llama.cpp (GGUF Q8_0), ONNX Runtime (INT8 y FP16), MLX (FP16 en Apple silicon) y PyTorch (safetensors FP32). No se documentan vLLM, TGI, Ollama ni otros servidores de inferencia.
- Latencia y throughput estimados: p95 de 18,49 ms en Glyphium con GGUF Q8_0 (limite <30 ms) y 179,20 ms en TabShell con ONNX INT8 en VM Alpine (limite <80 ms, incumplido). El throughput no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top 1 | Half-prefix | Licencia |
|---|---:|---|---:|---:|---|
| LvW-NextCmd (scratch) | 30.488.640 | no disponible | 44,702 % | 85,430 % | Apache-2.0 |
| SmolLM2 (fine-tune) | 134.515.008 | no disponible | 45,530 % | 82,781 % | Apache-2.0 |
| Baseline de frecuencia | — | — | 45,199 % | 73,344 % | — |

Los tres modelos compiten en la misma evaluacion congelada. No se dispone de comparativas con otros rankers de comandos de shell en la informacion proporcionada; el propio autor indica que este modelo fallo la puerta de version frente a la linea base de frecuencia y que el fine-tune de SmolLM2 solo se evaluo en precision.

## Limitaciones y advertencias

- El modelo no supero la puerta de publicacion: pierde 0,497 puntos porcentuales de top-1 frente a la linea base de frecuencia con prompt vacio.
- No genera argumentos, rutas ni nombres de archivo: solo elige entre 223 comandos revisados.
- El codificador de entrada usa hashing y puede sufrir colisiones.
- El corpus de evaluacion esta muy sesgado hacia `ls` y `cd` y carece de codigos de salida y ramas, por lo que la precision en flujos reales modernos no esta validada.
- La latencia en TabShell (ONNX INT8 en VM Alpine) supera el limite establecido (179,20 ms frente a <80 ms).
- La latencia de Glyphium puede superar el limite bajo carga del host, con una edicion sin sugerencia en 500 ms.
- No ejecuta comandos al aceptarlos: las aplicaciones mantienen el filtro de comandos revisados, pero alias y scripts locales pueden cambiar el comportamiento de un comando permitido, por lo que debe revisarse cada sugerencia.
- Los datos conservan sus terminos originales (CC BY 4.0 y MIT) mas alla de la licencia Apache-2.0 del modelo.
- No esta declarada la cobertura idiomatica ni la longitud de contexto en la model card.
- Un prompt de chat generico produce resultados sin sentido: requiere la interfaz y la logica de ranking del repositorio fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-NextCmd
- Dataset: https://huggingface.co/datasets/Lucasgitguy-co/LvW-NextCmd
- Repositorio de codigo: https://github.com/Gitguy268/LvW-NextCmd
- Pull request Glyphium: https://github.com/Gitguy268/glyphium/pull/11
- Pull request TabShell: https://github.com/Gitguy268/tabshell/pull/18
- Dataset de sesiones reales (Zenodo): https://zenodo.org/records/8136017
- NL2Bash: https://github.com/TellinaTool/nl2bash/tree/master/data/bash
- Archivos del modelo: https://huggingface.co/Lucasgitguy-co/LvW-NextCmd/tree/main
