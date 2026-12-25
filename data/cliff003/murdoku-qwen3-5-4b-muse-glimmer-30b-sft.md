# cliff003/Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT

## Resumen

Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT es un ajuste fino de Qwen/Qwen3.5-4B realizado por el usuario cliff003 para resolver Murdoku, un juego de logica en el que *n* personas deben colocarse en un plano de *n*×*n* (una por fila y columna) de modo que se cumplan pistas en lenguaje natural y el asesino quede como la unica persona sola con la victima. El modelo se entrena como agente que usa herramientas (`murdoku`, `memory` y `run_python` con NumPy, SciPy y OR-Tools) y se distribuye bajo licencia Apache-2.0.

El entrenamiento consiste en SFT de parametros completos sobre 928 trayectorias generadas por el profesor Muse-Glimmer-30B que un verificador exacto acepto. Sobre los 1.000 puzzles clasicos de MurdokuBench, el modelo resuelve 929 frente a 41 del Qwen3.5-4B sin entrenar y 987 del profesor. Es un especialista muy estrecho: solo ha visto episodios de Murdoku, espera el harness y los prompts de Murdoku Lab, su entrada es unicamente texto en ingles y sus capacidades generales no se han evaluado, pese a que la model card declare el pipeline como image-text-to-text.

La relevancia practica esta en que demuestra que un modelo de 4,5B puede igualar casi a un profesor de 30B en una tarea de razonamiento con herramientas cuando se destila con verificacion exacta y trazas de alta calidad: el modelo base importa menos que las trayectorias del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5) con codificador de vision; el modelo esta entrenado y evaluado solo con texto e imagen no usada |
| Parametros totales | 4.539.265.536 segun metadatos del Hub; 4,66B segun la model card, que incluye un codificador de vision de 0,33B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en el protocolo de evaluacion; se limpia hasta 32.768 cuando supera 49.152, conservando las notas de la herramienta `memory` |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en bf16, un unico archivo; tamano del repo 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y se reentrena con SFT de parametros completos sobre 928 trayectorias de Muse-Glimmer-30B, una por puzzle de entrenamiento. Los puzzles proceden de una generacion nueva del generador de Murdoku Lab, de tableros 6×6 a 9×9, casi todos en dificultad media y alta, independiente de MurdokuBench; los 300 puzzles de desarrollo estan separados de los de entrenamiento. El profesor jugo en modo pensamiento con las mismas herramientas y prompts que en test, con un maximo de 20 turnos por episodio, y el verificador solo conservo las trayectorias que resolvian el puzzle al ser reproducidas: 17,1M de tokens por pasada y un maximo de 49.152 tokens por trayectoria. Los 928 puzzles son aquellos que tanto Muse-Glimmer-30B como Qwen3.8-Flash-Next resolvieron, para que alumnos de profesores distintos entrenen sobre los mismos datos.

La perdida es entropia cruzada de siguiente token solo sobre los tokens del profesor (razonamiento y llamadas a herramientas); el prompt de sistema, el enunciado y los resultados de las herramientas estan enmascarados. Se usa AdamW con learning rate 1e-5, warm-up lineal del 5% y luego constante, weight decay 0,01 y clipping de gradiente 1,0, con 4 pasadas sobre los datos y 4 trayectorias por paso (232 pasos por pasada). El entrenamiento se hizo en fp32 con gradient checkpointing (una actualizacion a lr 1e-5 queda por debajo de la resolucion bf16 de la mayoria de pesos) y los pesos publicados son la exportacion a bf16 del paso final. Se empleo el entrenador FSDP de veRL, PyTorch 2.11 y Transformers 5.9.0, sobre un segmento de 48 GB de una NVIDIA RTX PRO 6000 Blackwell, con 14,1 horas-segmento en un solo job. El checkpoint se eligio en dev antes de cualquier ejecucion en test.

## Capacidades

- Resolucion de puzzles de logica Murdoku mediante colocacion de personas en tableros de 6×6 a 9×9, con pistas en lenguaje natural y verificacion de reglas de fila, columna y unicidad de solucion.
- Razonamiento multi-paso en modo pensamiento (thinking on) con hasta 50 turnos por puzzle, 81.920 tokens generados por turno y 300k tokens generados por puzzle (600k en la escalera de tableros grandes).
- Uso de herramientas (`tool calling`): `murdoku` para mostrar el tablero, colocar, retirar y marcar personas, comprobar reglas basicas y enviar respuesta; `memory` para notas persistentes que sobreviven al vaciado de contexto; `run_python` para codigo en sandbox con NumPy, SciPy y OR-Tools, con timeout de 120 s.
- Composicion de agente: puede escribir y ejecutar codigo para resolver restricciones y volcar resultados al tablero mediante herramientas.
- Capacidad multilingue: no disponible (solo ingles y evaluado en ingles).
- Vision: el pipeline declarado es image-text-to-text y el modelo base incluye codificador de vision, pero el entrenamiento y la evaluacion son exclusivamente de texto; no hay evidencia de uso multimodal.

## Casos de uso

- Evaluacion de agentes de razonamiento con herramientas: MurdokuBench proporciona un punto fijo y verificable (solucion unica) para medir la capacidad de un agente de planificar, invocar herramientas y persistir estado entre turnos; el modelo sirve como referencia de alumno de 4,5B que resuelve el 92,9% del test.
- Destilacion de profesores en tareas verificables: el caso demuestra un flujo replicable (trayectorias del profesor filtradas por verificador exacto, SFT solo sobre los tokens del profesor, seleccion de checkpoint en dev) aplicable a otras tareas con comprobacion exacta de solucion.
- Generacion de codigo para resolucion de restricciones: el uso real de `run_python` con OR-Tools y NumPy permite construir formulaciones CP-SAT o SAT y volcar la solucion al tablero; se puede reutilizar como componente de pipelines de satisfaccion de restricciones combinatorias.
- Investigacion en evaluacion de agentes y analisis de sensibilidad: con dos ejecuciones en test (929 y 921, con 136 puzzles cambiando de resultado) el modelo sirve para estudiar varianza de evaluacion y estabilidad de agentes con muestreo y contexto limpiado.
- Comparativas de destilacion entre profesores: comparar este modelo con Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT (753) y Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT (936) permite aislar el efecto del profesor frente al efecto del modelo base.
- Docencia y demostraciones de arquitecturas de agentes: el harness de tres herramientas, la limpieza de contexto y la memoria externa son un caso didactico completo para explicar agentes con estado y codigo en sandbox.
- Base para fine-tunes de nicho: al ser un checkpoint Apache-2.0 de 4,54B en un unico safetensors bf16, es viable reentrenarlo para otros puzzles o reglas derivadas de Murdoku (variantes de tablero, pistas adicionales) sin restricciones de licencia.

## Benchmarks y rendimiento

MurdokuBench, pista de texto: cada modelo juega cada puzzle una vez; se cuenta como resuelto solo si la colocacion y el asesino coinciden con la solucion unica. Intervalo de Wilson al 95% entre parentesis.

| Conjunto | Este modelo | Qwen3.5-4B sin entrenar | Profesor Muse-Glimmer-30B |
|---|---|---|---|
| Test: 1.000 puzzles clasicos, 6×6 a 9×9 | 929 (91,1–94,3%) | 41 | 987 |
| 6×6 (de 300) | 293 | 25 | 294 |
| 7×7 (de 300) | 286 | 14 | 297 |
| 8×8 (de 200) | 183 | 2 | 197 |
| 9×9 (de 200) | 167 | 0 | 199 |
| Escalera: 60 tableros mayores, 10×10 a 24×24 | 4 (3 en 10×10, 1 en 12×12) | 0 | 42 |
| Dev: 300 puzzles apartados de la generacion de entrenamiento | 279 (88 / 84 / 53 / 54 por tamano) | 12 | no disponible |

Otras cifras del autor: frente al Qwen3.5-4B sin entrenar, 888 puzzles resueltos solo por este modelo y 0 solo por el base (McNemar exacto p < 10^-200). Una segunda ejecucion completa del test en GPUs H100/H200 obtuvo 921 (90,3–93,6%), con 136 puzzles que cambiaron de resultado (72 a favor y 64 en contra, p = 0,55). Con el mismo base y ajustes y otro profesor, Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT resuelve 753 (226 solo por este modelo, 50 solo por aquel, p < 10^-27); Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT, entrenado con las mismas 928 trayectorias sobre otra base, resuelve 936 (sin diferencia significativa). En el test envio respuesta en 958 episodios y agoto los turnos en 42.

## Requisitos de hardware

- VRAM estimada: alrededor de 9-10 GB en bf16 para el archivo de 4,54B parametros, mas el kit de cache de contexto; en fp16/bf16 cabe en GPUs consumer de 12-16 GB (por ejemplo RTX 3060 12 GB o RTX 4080 16 GB) si se limita el contexto. Con cuantizacion a 8 bits o 4 bits el requisito baja a unos 5-7 GB o 3-4 GB, pero el autor no ha publicado pesos cuantizados ni pruebas de calidad tras cuantizar.
- El protocolo de evaluacion usa contexto de 131.072 tokens con vaciado a 32.768 al superar 49.152, por lo que reproducir esas cifras exige planificar la VRAM de la cache KV; no se especifica en el repositorio.
- GPU de entrenamiento: un segmento de 48 GB de NVIDIA RTX PRO 6000 Blackwell, 14,1 horas-segmento en un solo job. La evaluacion se ejecuto en H100/H200.
- Opciones de despliegue: el modelo usa la libreria `transformers` (Transformers 5.9.0, PyTorch 2.11) y el repositorio esta marcado como compatible con Inference Endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF, aunque al ser safetensors bf16 y estar marcado `endpoints_compatible` deberia poder servirse con transformers y, previsiblemente, con motores que carguen safetensors; no hay confirmacion en la informacion disponible.
- Latencia y throughput: no disponible. Solo se conocen los limites del protocolo: timeout de 120 s en `run_python`, hasta 50 turnos, 81.920 tokens por turno, 300k tokens por puzzle y hasta 4 horas por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Profesor | Contexto | MurdokuBench test (1.000) | Licencia |
|---|---|---|---|---|---|---|
| Este modelo | 4,54B | Qwen3.5-4B | Muse-Glimmer-30B | 131.072 en evaluacion | 929 | Apache-2.0 |
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT | no disponible en la informacion | Qwen3.5-4B | Qwen3.8-27B | no disponible | 753 | Apache-2.0 |
| Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT | no disponible en la informacion | Gemma 4 E4B | Muse-Glimmer-30B | no disponible | 936 | Apache-2.0 |
| Qwen3.5-4B sin entrenar | 4,66B (incluye 0,33B de vision) | – | – | no disponible | 41 | Apache-2.0 |
| Profesor Muse-Glimmer-30B | 30B | – | – | no disponible | 987 | Apache-2.0 |

## Limitaciones y advertencias

- Especialista estrecho: solo ha visto episodios de Murdoku y espera el harness de herramientas y los prompts de Murdoku Lab; fuera de ese entorno el rendimiento no esta caracterizado y las capacidades generales no se han evaluado.
- Entrada solo de texto y solo en ingles; el codificador de vision nunca recibio datos durante el entrenamiento, pese a la etiqueta image-text-to-text del pipeline.
- Riesgo de alucinacion en las pistas en lenguaje natural y en las llamadas a herramientas: en 42 de 1.000 episodios de test agoto los turnos sin enviar respuesta, y en la escalera de tableros grandes solo resuelve 4 de 60, con 0 en tableros mayores de 12×12.
- Estabilidad: en dos ejecuciones completas del mismo test con los mismos ajustes se obtuvieron 929 y 921 resultados, con 136 puzzles cambiando de resultado; la puntuacion no es determinista y conviene reportar medias o intervalos.
- Depende de muestreo y de un presupuesto de tokens alto: el protocolo evaluado usa modo pensamiento, hasta 50 turnos, 81.920 tokens por turno y 300k (600k en la escalera); con presupuestos reducidos las cifras probablemente no se mantienen.
- Requiere ejecucion de codigo en sandbox (`run_python` con NumPy, SciPy y OR-Tools) y estado externo persistente (`memory`); en entornos sin esas herramientas el comportamiento del agente no esta definido.
- Licencia Apache-2.0, sin restricciones conocidas para uso comercial, pero el repositorio no incluye avisos adicionales sobre los datos de entrenamiento mas alla de indicar que los puzzles provienen de Murdoku Lab y no de la obra original de Manuel Garand.
- Los tamales de cuantizacion y las recetas de despliegue en motores de alto rendimiento no estan documentados; cualquier uso en produccion con cuantizacion o en vLLM/TGI habria de validarse por cuenta propia.
- La model card no esta completa en la informacion disponible (el bloque de muestreo y evaluacion queda truncado), por lo que los ajustes de temperatura y el resto de parametros de generacion deben consultarse en la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT
- Juego Murdoku: https://murdoku.com
- Implementacion independiente Murdoku Lab: https://github.com/EverywhereSafety/murdoku-lab
- Codigo y resultados de MurdokuBench: https://github.com/cliff003/murdoku-bench
- Conjuntos de problemas de MurdokuBench: https://huggingface.co/datasets/EverywhereSafety/murdoku-bench
- Modelo hermano con otro profesor: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT
- Modelo hermano sobre Gemma 4 E4B: https://huggingface.co/cliff003/Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
