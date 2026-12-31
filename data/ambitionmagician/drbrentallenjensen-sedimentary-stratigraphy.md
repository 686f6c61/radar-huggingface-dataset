# ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy

## Resumen

Sedimentary Stratigraphy Specialist es un ajuste fino de tipo especialista sobre el modelo base SmolLM2-1.7B de Hugging Face, desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado bajo el identificador `ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy`. Responde preguntas de estratigrafia sedimentaria: sucesion de formaciones, correlacion, discordancias, facies, litologia, tiempo geologico, secciones tipo y cartografia geologica, con respuestas breves de pocas frases.

El modelo se distribuye unicamente en formato GGUF cuantizado (Q4_K_M, aproximadamente 1,1 GB) y se ejecuta de forma completamente offline en hardware convencional, incluyendo GPUs de consumo. Su relevancia radica en que demuestra un caso de especializacion vertical de un modelo pequeno (1.700 millones de parametros) mediante ajuste fino sobre literatura de dominio publico, con una mejora medida y verificable frente al modelo base en un examen retenido de 65 preguntas.

El autor lo presenta explicitamente como una demo o modelo inicial; existe una version Pro de pago (kit en Gumroad) que no forma parte de este repositorio. La licencia es Apache 2.0, el unico idioma declarado es ingles y la longitud de contexto no se especifica en la informacion disponible (heredada del modelo base, no confirmada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B; no se detalla en la ficha) |
| Parametros totales | 1.711.376.384 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no declarada en la informacion proporcionada) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-1.7B`, un transformer decoder-only de 1.711 millones de parametros. La ficha no documenta la arquitectura interna ni el proceso de ajuste fino: no se indican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT supervisado. La unica evidencia de entrenamiento es la mejora medida en el examen retenido frente al modelo base, lo que confirma que hubo ajuste fino sobre el dominio de estratigrafia.

Los datos fuente declarados son textos de dominio publico sobre estratigrafia: Grabau, *Principles of Stratigraphy* (1913); Miller, *An Introduction to Historical Geology* (1916); y Marr, *The Principles of Stratigraphical Geology* (1898). Esto implica un corpus de conocimiento clasico (principios del siglo XX), no datos de sondeos, cartografias o revisiones estratigraficas contemporaneas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

El formato de prompt indicado por el autor es:

```
Instruction: <your question>
Response:
```

## Capacidades

- Generacion de texto en ingles orientada a preguntas y respuestas de estratigrafia sedimentaria.
- Respuestas concisas (pocas frases) sobre sucesion de formaciones, correlacion estratigrafica, discordancias (incluida la angular), facies, litologia, tiempo geologico, secciones tipo y cartografia geologica.
- Ejecucion completamente offline mediante Ollama o cualquier runtime compatible con GGUF.
- Compatible con endpoints de inferencia de texto (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.
- Capacidades multilingues no disponibles: solo ingles declarado.

## Casos de uso

- Consulta academica rapida en asignaturas de geologia: el modelo responde en una o dos frases preguntas tipo examen sobre discordancias, facies o correlacion, util como apoyo de repaso sin conexion.
- Apoyo a la docencia en campo sin cobertura de red: al ejecutarse en GGUF Q4_K_M (1,1 GB) con Ollama, puede desplegarse en un portatil para resolver dudas terminologicas basicas durante practicas de cartografia.
- Generacion de glosarios y material de estudio: el modelo produce definiciones breves de terminos estratigraficos clasicos, que un docente puede revisar y editar para elaborar apuntes.
- Punto de partida para especializacion adicional: investigadores que quieran ajustar un modelo de 1.700 millones de parametros sobre un dominio cientifico concreto pueden usar este como referencia de flujo de trabajo (base pequena, corpus de dominio publico, evaluacion por F1 sobre conjunto retenido).
- Integracion en scripts de extraccion de texto tecnico historico: al estar entrenado con textos de 1898-1916, resulta adecuado para contextualizar o resumir terminologia de esas fuentes en procesos de digitalizacion de archivos geologicos historicos.
- Evaluacion de fiabilidad de modelos pequenos especializados: la tabla de resultados publicada (F1 media 0.2393 frente a 0.1123 del base sobre 65 preguntas) sirve como caso de estudio metodologico sobre evaluacion de ajustes finos de bajo coste.
- Asistente de consulta terminologica en aplicaciones educativas offline: integrable via API compatible con Ollama en un chatbot restringido al temario de estratigrafia, con respuestas acotadas y verificables.

## Benchmarks y rendimiento

Unico resultado publicado: examen retenido de 65 preguntas de estratigrafia, metrica token-set F1, decodificacion greedy, mismo evaluador para ambos modelos.

| Modelo | F1 medio (token-set) |
|---|---|
| Base (SmolLM2-1.7B) | 0.1123 |
| Sedimentary Stratigraphy Specialist | 0.2393 |
| Ganancia | +0.1270 |

La ganancia supera el liston preestablecido de +0.05; el intervalo de confianza al 95% por bootstrap emparejado es [+0.0850, +0.1697], calificado como PASS. En 50 de las 65 filas del examen el modelo mejora; en 12 empeora. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,6 GB con GGUF Q4_K_M (tamano del repo: 1,1 GB), dependiendo del runtime y de la longitud de contexto configurada.
- Cabe con holgura en cualquier GPU de consumo con 4 GB o mas: GTX 1650, RTX 3050, RTX 4060, RTX 4090, entre otras.
- Tambien ejecutable solo en CPU con llama.cpp u Ollama, con memoria RAM entorno a 1,5-2 GB.
- Opciones de despliegue confirmadas: Ollama (`ollama run ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy`) y cualquier runtime GGUF (llama.cpp). vLLM, TGI y otros motores orientados a safetensors no estan confirmados, ya que el repositorio solo contiene GGUF.
- Latencia y throughput: no disponibles (no se publican mediciones).
- En GPU dedicadas de gama media-alta, un modelo de 1.700 millones de parametros en Q4_K_M se ejecuta con latencias del orden de milisegundos por token; no obstante, no hay cifras oficiales del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedimentary Stratigraphy Specialist | 1,7 B | No disponible | F1 0.2393 en examen propio de 65 preguntas | Apache-2.0 | Hugging Face, Ollama |
| SmolLM2-1.7B (base) | 1,7 B | No disponible en esta ficha | F1 0.1123 en el mismo examen | Apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| Otros especialistas geologia de ~1-2 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos verificables es frente al modelo base, del que se separa por +0.1270 puntos de F1 en el examen del autor. No se dispone de modelos comparables con resultados publicados en el mismo examen.

## Limitaciones y advertencias

- Conocimiento anclado a textos clasicos (Marr 1898, Grabau 1913, Miller 1916): la terminologia, los nombres de formaciones y las correlaciones siguen esas fuentes; las revisiones de los servicios geologicos actuales y el uso moderno de estratigrafia secuencial pueden diferir.
- El propio autor la califica como demo o modelo inicial, no como herramienta profesional: debe verificarse cualquier dato critico contra publicaciones de los servicios geologicos vigentes antes de un uso profesional.
- Riesgo de alucinacion: al ser un modelo de 1.700 millones de parametros ajustado sobre un dominio estrecho, las preguntas fuera de dominio o sobre datos actuales pueden producir respuestas plausibles pero incorrectas. No hay evaluacion publicada de tasa de alucinacion.
- F1 medio de solo 0.2393 en el examen retenido: aunque supone una mejora clara sobre el base, el nivel absoluto indica que muchas respuestas no coinciden con la referencia; 12 de 65 preguntas empeoran.
- Solo ingles: no hay soporte documentado de castellano ni otros idiomas.
- Longitud de contexto no declarada: no conviene usar el modelo para documentos largos o conversaciones extensas sin verificar el limite efectivo del runtime.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero las fuentes de entrenamiento son textos de dominio publico de autores fallecidos hace decadas; no se documenta analisis adicional de derechos sobre el corpus.
- El modelo no incluye herramientas de citado ni trazabilidad a las fuentes: no genera referencias verificables por respuesta.
- La version Pro y el kit de pago son productos distintos de este repositorio y no estan cubiertos por esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Kit de inicio (Gumroad): https://drbrentallenjensen.gumroad.com/l/zhsakl
- Kit Pro (Gumroad): https://drbrentallenjensen.gumroad.com/l/wejnuf
