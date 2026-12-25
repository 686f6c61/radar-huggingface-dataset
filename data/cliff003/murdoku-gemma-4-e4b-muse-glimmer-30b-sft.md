# cliff003/Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT

## Resumen

Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT es un ajuste fino de `google/gemma-4-E4B-it` (8.0B parametros almacenados, unos 4B efectivos) realizado por el usuario de Hugging Face cliff003 para resolver los puzles logicos de Murdoku como agente con uso de herramientas. El modelo se entrena mediante SFT de parametros completos sobre 928 trayectorias generadas por el profesor Muse-Glimmer-30B que un verificador exacto acepto, y juega a traves de tres herramientas: `murdoku` (tablero y colocaciones), `memory` (notas persistentes al limpiar contexto) y `run_python` (entorno en sandbox con NumPy, SciPy y OR-Tools).

Su relevancia es acotada y muy especifica: en 1.000 puzles clasicos del conjunto de test de MurdokuBench (tableros de 6x6 a 9x9) resuelve 936 frente a los 43 de Gemma-4-E4B sin entrenar y los 987 del profesor. Es, por tanto, un especialista estrecho que demuestra como la destilacion de trayectorias verificadas con un modelo mayor puede transferir capacidad de resolucion de tareas a un modelo de ~4B efectivos, aunque pierde rendimiento en tableros grandes (4 de 60 en la escalera de 10x10 a 24x24).

El autor advierte explicitamente de que el modelo solo se entreno con episodios de Murdoku, espera el arnes de herramientas y los prompts de Murdoku Lab, y que sus capacidades generales no se evaluaron. Sus encoders de vision y audio nunca recibieron entrada durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B); no se especifica el detalle interno en la informacion disponible |
| Parametros totales | 7.941.100.874 (segun metadatos del Hub; ~8.0B almacenados, ~4B efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens en evaluacion (limpia a 32.768 cuando supera 49.152); 49.152 tokens maximo por trayectoria de entrenamiento |
| Tipos de cuantizacion | no disponible (pesos liberados en bf16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, un fichero; repo de 15,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` en la revision `ee0ef6023621cff504d758262d4e04995a5af4a2`, con todos los pesos entrenables. El ajuste es un SFT de parametros completos con perdida de entropia cruzada por token siguiente calculada solo sobre los tokens del profesor (razonamiento y llamadas a herramientas), enmascarando el prompt de sistema, el puzle y los resultados de herramientas. Se usó AdamW con tasa de aprendizaje 1e-5, warm-up lineal del 5% y luego constante, weight decay 0.01, recorte de gradiente 1.0, 4 pasadas sobre los datos y 4 trayectorias por paso (232 pasos por pasada).

Los datos son 928 trayectorias de Muse-Glimmer-30B (Apache-2.0), una por puzle de entrenamiento, generadas por una nueva generacion del setter de Murdoku Lab (6x6 a 9x9, casi todas en dificultad media y alta), con modo de razonamiento activo, maximo de 20 turnos por episodio y verificacion exacta en replay. Son 17,3M tokens por pasada, con trayectorias de hasta 49.152 tokens (la mayor, 45.573). Los 928 puzles son los que resolvieron tanto Muse-Glimmer-30B como Qwen3.8-Flash-Next. El entrenamiento se hizo en precision fp32 con gradient checkpointing (una actualizacion a lr 1e-5 esta por debajo de la resolucion bf16 de la mayoria de los pesos) usando el entrenador FSDP de veRL, PyTorch 2.11 y Transformers 5.9.0, sobre una porcion de 48 GB de una NVIDIA RTX PRO 6000 Blackwell: 29.9 horas-porcion en cuatro trabajos de una pasada cada uno. Los pesos publicados son la exportacion bf16 del paso final, elegido sobre el conjunto de desarrollo antes de ejecutar test.

En la evaluacion el modelo opera con las etiquetas think activadas, hasta 50 turnos por puzle, 81.920 tokens generados por turno y 300k tokens generados por puzle (600k en la escalera). El contexto se limpia por encima de 49.152 tokens conservando las notas en `memory`. `run_python` tiene timeout de 120 s y un episodio puede durar 4 horas. El muestreo es temperatura 1.0, top-p 0.95 y top-k 64, con semilla 42 mas el indice de turno.

## Capacidades

- Resolucion de puzles logicos de Murdoku mediante agente con uso de herramientas, razonamiento en modo think y planificacion multiacto.
- Uso de tres herramientas: `murdoku` (mostrar tablero, colocar, quitar y marcar personas, comprobar reglas basicas y enviar respuesta), `memory` (notas que sobreviven al borrado de contexto) y `run_python` (sandbox con NumPy, SciPy y OR-Tools).
- Aprovechamiento de code execution como apoyo al razonamiento: puede escribir resolutores en Python en lugar de derivar la solucion solo por razonamiento en lenguaje natural.
- Gestion de contexto largo con borrado controlado de ventana (hasta 131.072 tokens de contexto y 300k generados por episodio), apoyado en memoria externa.
- Solo entrada de texto y en ingles. Aunque la etiqueta de pipeline sea `any-to-any` y el modelo base sea multimodal, los encoders de vision y audio no vieron ningun dato durante el ajuste y no hay evaluacion de esas capacidades.
- Capacidades generales de chat, codigo, matematicas o ingless multi-turno no evaluadas por el autor.

## Casos de uso

- Evaluacion de agentes con herramientas en entornos verificables: Murdoku ofrece solucion unica y verificacion exacta, por lo que el modelo sirve como entorno de prueba reproducible para medir tecnicas de memoria, borrado de contexto y razonamiento en think.
- Estudio de destilacion de trayectorias: al compartir las mismas 928 trayectorias con `Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT`, permite comparar bases de ~4B con datos identicos (936 frente a 929 en test, McNemar exacto p = 0.59).
- Canalizaciones de resolucion de puzles en produccion academica o de laboratorio: desplegado con vLLM y los parsers `gemma4`, se integra en un arnes que expone las herramientas `murdoku`, `memory` y `run_python`.
- Generacion y depuracion de codigo con restricciones: el resolutor puede respaldarse en `run_python` con OR-Tools para modelar restricciones de colocacion, util como caso de estudio de razonamiento neurosimbolico.
- Punto de partida para ajustes especificos: serviria como base para nuevos dominios que requieran el mismo esquema de bucle de herramientas, siempre re-ajustando sobre trayectorias verificadas del nuevo dominio.
- Investigacion sobre fiabilidad de verifier-in-the-loop: los fallos se analizan por tamano de tablero (293/300 en 6x6 frente a 172/200 en 9x9), lo que lo hace adecuado para estudios de escalado de dificultad.

## Benchmarks y rendimiento

MurdokuBench, pista de texto; cada modelo juega cada puzle una vez y solo cuenta como resuelto si la colocacion y el culpable coinciden con la solucion unica. Intervalo de Wilson al 95% entre parentesis cuando el autor lo aporta.

| Conjunto | Este modelo | Gemma-4-E4B sin entrenar | Profesor Muse-Glimmer-30B |
|---|---|---|---|
| Test: 1.000 puzles clasicos, 6x6 a 9x9 | 936 (91,9-95,0%) | 43 | 987 |
| 6x6 (de 300) | 293 | 33 | 294 |
| 7x7 (de 300) | 286 | 10 | 297 |
| 8x8 (de 200) | 185 | 0 | 197 |
| 9x9 (de 200) | 172 | 0 | 199 |
| Escalera: 60 tableros grandes, 10x10 a 24x24 | 4 (3 en 10x10, 1 en 12x12) | 0 | 42 |
| Dev: 300 puzles retenidos de la generacion de entrenamiento | 285 (88/86/55/56 por tamano) | no ejecutado | no disponible |

Otros datos publicados: frente a la base sin entrenar, 894 puzles de test resueltos solo por este modelo y 1 solo por la base. Frente a `Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT` (mismas trayectorias, distinta base): 936 contra 929 en test (66 contra 59 resueltos por uno solo, McNemar exacto p = 0.59) y 285 contra 279 en dev; ninguna diferencia es significativa. En test envio respuesta en 946 episodios y agoto turnos en 54. No hay benchmarks generales (MMLU, HumanEval, GSM8K) publicados: no disponible.

## Requisitos de hardware

- Inferencia en bf16: los pesos ocupan ~15,9 GB; con cache KV y margen de ejecucion hacen falta alrededor de 20-24 GB de VRAM. No hay datos oficiales de VRAM minima ni de cuantizaciones publicadas.
- El autor evaluo con vLLM 0.31.0 (`--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`) sobre una porcion de 48 GB de una NVIDIA RTX PRO 6000 Blackwell. Ese es el unico despliegue verificado.
- Cabria en GPU de consumo con 24 GB (RTX 3090/4090) solo si la memoria real se mantiene en el rango de 20-24 GB y con contexto moderado; con contexto de 131.072 tokens y generaciones largas es probable que se requiera mas VRAM. No confirmado por el autor.
- Opciones de despliegue: vLLM con los parsers `gemma4` (ruta verificada). No hay evidencia de soporte GGUF, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia de coste, el entrenamiento consumio 29.9 horas-porcion de 48 GB para cuatro pasadas de una epoca sobre 928 trayectorias (17,3M tokens por pasada).
- La evaluacion necesita ademas un sandbox de Python con NumPy, SciPy y OR-Tools y timeouts de 120 s para `run_python`, y hasta 4 horas por episodio con 50 turnos y 300k tokens generados por puzle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MurdokuBench test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT | ~8.0B almacenados, ~4B efectivos | 131.072 tokens (max 49.152 por trayectoria en entrenamiento) | 936 / 1.000 | Apache-2.0 | Hugging Face, transformers, safetensors |
| Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT | no disponible en la informacion proporcionada | no disponible | 929 / 1.000 | no disponible en esta busqueda | Hugging Face |
| google/gemma-4-E4B-it (base, sin entrenar en la tarea) | ~8.0B almacenados, ~4B efectivos | no disponible | 43 / 1.000 | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-30B (profesor) | no disponible | no disponible | 987 / 1.000 | Apache-2.0 | Hugging Face |

Diferencias relevantes: frente a Qwen3.5-4B con datos identicos, el rendimiento es estadisticamente indistinguible (p = 0.59). Frente al profesor de 30B, la brecha aparece sobre todo en tableros grandes: 4 frente a 42 en la escalera de 10x10 a 24x24 y 172 frente a 199 en 9x9.

## Limitaciones y advertencias

- Especialista estrecho: solo se entreno con episodios de Murdoku y espera el arnes de herramientas y los prompts de Murdoku Lab; fuera de ese formato no hay garantias de funcionamiento.
- Capacidades generales no evaluadas: no hay datos de chat, codigo general, matematicas ni multilingue; la cedula admite que no se midieron.
- Solo texto y solo ingles, pese a que la etiqueta de pipeline sea `any-to-any`; los encoders de vision y audio nunca recibieron entrada, por lo que no deben usarse con imagenes o audio.
- Degradacion fuerte con el tamano del tablero: acierta 185/200 en 8x8 y 172/200 en 9x9, y solo 4 de 60 en tableros de 10x10 a 24x24; no es fiable fuera del rango de entrenamiento (6x6 a 9x9).
- En 54 de 1.000 episodios de test agoto turnos sin enviar respuesta, un modo de fallo que hay que acotar con timeouts y contingencia.
- Riesgo de alucinacion en las notas de `memory` y en las justificaciones del razonamiento: no hay verificacion automatica de los textos intermedios, solo de la colocacion final.
- Dependencia de un sandbox con NumPy, SciPy y OR-Tools y de timeouts de 120 s; sin ese entorno, el rendimiento medido no es trasladable.
- El ajuste usó fp32 con gradient checkpointing porque a lr 1e-5 las actualizaciones no representaban en bf16; efectos no previstos de la exportacion bf16 no se documentan.
- Licencia Apache-2.0, sin restricciones documentadas de uso comercial en la informacion proporcionada, siempre que se asuman los requisitos de la licencia de la base Gemma-4-E4B-it.
- No hay cuantizaciones publicadas ni datos de VRAM minima, latencia o throughput; cualquier despliegue en produccion requerira mediciones propias.
- 110 descargas y 0 likes en el Hub; popularidad baja y revision sin soporte de comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cliff003/Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Profesor: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo hermano con base Qwen3.5-4B: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT
- Codigo y resultados de MurdokuBench: https://github.com/cliff003/murdoku-bench
- Conjuntos de problemas (dataset): https://huggingface.co/datasets/EverywhereSafety/murdoku-bench
- Murdoku Lab (implementacion independiente de las reglas): https://github.com/EverywhereSafety/murdoku-lab
- Juego original Murdoku: https://murdoku.com
