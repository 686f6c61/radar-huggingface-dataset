# cliff003/Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT

## Resumen

Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT es un ajuste fino de `google/gemma-4-E4B-it` especializado en resolver los puzles logicos de Murdoku, un juego de deduccion creado por Manuel Garand. El modelo actua como agente que utiliza herramientas (un tablero interactivo, memoria persistente y un sandbox de Python con NumPy, SciPy y OR-Tools) para colocar a *n* personas en un plano de *n*×*n* cumpliendo pistas en lenguaje natural y senalando al asesino. Lo desarrolla el usuario de Hugging Face cliff003 y se distribuye bajo licencia Apache-2.0.

El entrenamiento consistio en un ajuste fino supervisado de parametros completos sobre 928 trayectorias generadas por el modelo profesor `meta-models/Muse-Glimmer-30B`, verificadas exactamente y una por puzle. El modelo base almacena 7.941.100.874 parametros (aproximadamente 4B efectivos, segun la model card), con una ventana de contexto de 131.072 tokens en la configuracion de evaluacion. Los pesos se publican en bf16 safetensors en un unico archivo de 15,9 GB.

Su relevancia radica en el salto de rendimiento demostrado: en las 1.000 pruebas clasicas de Murdoku Bench resuelve 936 frente a las 43 del Gemma-4-E4B sin entrenar, acercandose al profesor (987). Es un especialista estrecho, no un modelo de proposito general: espera el arnes de herramientas y los prompts de Murdoku Lab y sus capacidades generales no fueron evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma-4-E4B, no se detalla mas) |
| Parametros totales | 7.941.100.874 (8,0B almacenados, ~4B efectivos) |
| Parametros activos | no disponible (no se confirma si el base es MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, un unico archivo) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` en la revision `ee0ef6023621cff504d758262d4e04895a5af4a2` y entrena todos los pesos mediante SFT de parametros completos. Los datos son 928 trayectorias del profesor Muse-Glimmer-30B, una por puzle de entrenamiento, generadas en modo thinking con las mismas herramientas y prompts que en test, con un maximo de 20 turnos por episodio. El verificador solo conservo trayectorias que resolvian su puzle al reproducirlas. En total, 17,3 millones de tokens por pasada, con trayectorias de hasta 49.152 tokens (la mas larga, 45.573).

La perdida es entropia cruzada de siguiente token unicamente sobre los tokens del profesor (razonamiento y llamadas a herramientas); el prompt de sistema, el puzle y los resultados de herramientas estan enmascarados. Se uso AdamW con learning rate 1e-5, warm-up lineal del 5% y luego constante, weight decay 0,01 y clipping de gradiente 1,0; cuatro pasadas sobre los datos con cuatro trayectorias por paso (232 pasos por pasada). Los pesos y el estado del optimizador se mantuvieron en fp32 con gradient checkpointing, porque una actualizacion a lr 1e-5 queda por debajo de la resolucion bf16 de la mayoria de pesos; los pesos publicados son la exportacion bf16 del paso final. El entrenamiento se hizo con el entrenador FSDP de veRL, PyTorch 2.11 y Transformers 5.9.0, en una porcion de 48 GB de una NVIDIA RTX PRO 6000 Blackwell, con 29,9 horas-porcion repartidas en cuatro trabajos. El checkpoint se eligio sobre dev antes de cualquier ejecucion en test. El entrenamiento uso solo texto: los codificadores de vision y audio nunca recibieron entrada.

## Capacidades

- Razonamiento logico y resolucion de puzles de restricciones (Murdoku) mediante busqueda y deduccion multi-paso.
- Uso de herramientas (tool calling): `murdoku` (mostrar tablero, colocar, quitar y marcar personas, comprobar reglas basicas y enviar respuesta), `memory` (notas que sobreviven al vaciado de contexto) y `run_python` (sandbox con NumPy, SciPy y OR-Tools).
- Razonamiento agentico multi-turno: hasta 50 turnos por puzle en evaluacion, con modo thinking activado.
- Gestion de contexto largo con vaciado selectivo: el contexto se recorta de 49.152 a 32.768 tokens cuando se supera el umbral, conservando las notas en `memory`.
- Generacion de codigo para resolucion de restricciones dentro del sandbox de Python.
- Capacidades multilingues: limitadas al ingles.
- Capacidades de vision y audio: el modelo base las incluye, pero no fueron entrenadas ni evaluadas en este ajuste.

## Casos de uso

- Resolucion automatizada de puzles de logica: el modelo recibe el tablero y las pistas en lenguaje natural y planifica colocaciones mediante las herramientas, con verificacion de reglas en cada paso. Adecuado por su 93,6% de acierto en tableros de 6×6 a 9×9.
- Generacion de datos sinteticos de razonamiento: sus trayectorias de solucion pueden servir como datos de entrenamiento o evaluacion para otros modelos de razonamiento logico.
- Investigacion en destilacion de agentes: sirve como caso de estudio de destilacion de trayectorias verificadas desde un profesor de 30B a un alumno de ~4B efectivos.
- Evaluacion de arneses de herramientas: util para probar integraciones de tool calling, parsers de razonamiento y gestion de contexto en entornos vLLM.
- Benchmarking de razonamiento restringido: permite medir la brecha entre modelos pequenos especializados y profesores grandes en tareas con solucion unica verificable.
- Automatizacion de tareas de planificacion con restricciones: el patron (tablero + memoria + Python) es trasladable a problemas de scheduling o asignacion con reglas verificables, aunque requeriria reentrenamiento o adaptacion del arnes.
- Demostraciones de agentes con memoria persistente: el uso de `memory` para sobrevivir al vaciado de contexto es un ejemplo practico de gestion de estado en agentes de contexto largo.

## Benchmarks y rendimiento

Murdoku Bench, pista de texto; cada modelo juega cada puzle una vez y solo cuenta como resuelto si la colocacion y el asesino coinciden con la solucion unica. Intervalo de Wilson al 95% entre parentesis.

| Conjunto | Este modelo | Gemma-4-E4B sin entrenar | Profesor Muse-Glimmer-30B |
|---|---|---|---|
| Test: 1.000 puzles clasicos, 6×6 a 9×9 | 936 (91,9–95,0%) | 43 | 987 |
| 6×6 (de 300) | 293 | 33 | 294 |
| 7×7 (de 300) | 286 | 10 | 297 |
| 8×8 (de 200) | 185 | 0 | 197 |
| 9×9 (de 200) | 172 | 0 | 199 |
| Escalera: 60 tableros grandes, 10×10 a 24×24 | 4 (3 en 10×10, 1 en 12×12) | 0 | 42 |
| Dev: 300 puzles reservados de la generacion de entrenamiento | 285 (88 / 86 / 55 / 56 por tamano) | no ejecutado | – |

- Contra el Gemma-4-E4B sin entrenar en los mismos 1.000 puzles de test: 894 resueltos solo por este modelo, 1 solo por el base.
- Comparte las mismas 928 trayectorias que Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT, por lo que solo difieren en el modelo base: 936 frente a 929 en test (66 frente a 59 puzles resueltos solo por uno de ellos, McNemar exacto p = 0,59) y 285 frente a 279 en dev; ninguna diferencia es significativa.
- En test envio respuesta en 946 episodios y agoto los turnos en 54.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos bf16 ocupan aproximadamente 15,9 GB; con contexto de 131.072 tokens y cache KV la huella crece de forma notable, por lo que se recomienda al menos 24-48 GB segun la longitud de contexto utilizada.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (48 GB) es la configuracion usada en la evaluacion; A100 40/80 GB y H100 son adecuadas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) si se limita la longitud de contexto o se cuantiza; no se publican pesos cuantizados.
- Opciones de despliegue: vLLM 0.31.0 con `--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4` y `--max-model-len 131072`; tambien es compatible con la libreria transformers. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test Murdoku Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT | 7,94B (~4B efectivos) | 131.072 | 936/1.000 | Apache-2.0 | Hugging Face |
| Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT | no disponible | no disponible | 929/1.000 | no disponible | Hugging Face |
| Muse-Glimmer-30B (profesor) | no disponible | no disponible | 987/1.000 | Apache-2.0 | Hugging Face |
| Gemma-4-E4B-it (base sin entrenar) | 7,94B (~4B efectivos) | no disponible | 43/1.000 | no disponible | Hugging Face |

El alumno Gemma queda a 51 puzles del profesor y a 7 del alumno Qwen, diferencia no significativa segun la prueba de McNemar reportada.

## Limitaciones y advertencias

- Es un especialista estrecho: entrenado solo con episodios de Murdoku y espera el arnes de herramientas y los prompts de Murdoku Lab; fuera de ese entorno su comportamiento no esta garantizado.
- Sus capacidades generales no fueron evaluadas; el ajuste puede haber degradado habilidades del modelo base.
- Solo soporta ingles como idioma de entrada y salida.
- Entrada solo de texto: los codificadores de vision y audio del modelo base no recibieron entrenamiento.
- Riesgo de alucinacion en puzles grandes: en la escalera de 10×10 a 24×24 solo resuelve 4 de 60, frente a 42 del profesor.
- Agota los turnos en 54 de los 1.000 puzles de test, lo que implica fallo en esos episodios.
- El benchmark Murdoku Bench no es publico, lo que limita la reproducibilidad externa de los resultados.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma puede tener condiciones adicionales que conviene revisar.
- La model card no documenta sesgos; no hay datos disponibles sobre ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cliff003/Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Profesor: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Alumno hermano: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT
- Juego original: https://murdoku.com
- Implementacion de reglas (Murdoku Lab): https://github.com/EverywhereSafety/murdoku-lab
