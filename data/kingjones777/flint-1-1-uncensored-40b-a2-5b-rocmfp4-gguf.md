# kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 1.1 Uncensored 40B-A2.5B ROCmFP4 GGUF es una cuantizacion experimental en formato GGUF de un modelo de mezcla de expertos (MoE) de 40.000 millones de parametros totales y 2.500 millones activos, derivada de `RecursiveSI/flint-v1.1` mediante la fusion de un adaptador LoRA de eliminacion de la direccion de rechazo (abliteration) de AtomicChat. La publica el usuario `kingjones777` bajo licencia Apache-2.0 y esta optimizada especificamente para el chip AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151), con el formato de cuantizacion propietario ROCmFP4 de 4,5 bits con doble escala.

El modelo esta orientado a generacion de codigo, uso como agente y conversacion, con una ventana de contexto de 65.536 tokens segun el comando de servicio documentado. Su relevancia radica en que demuestra inferencia de un MoE de 40B en hardware de consumo AMD de 128 GiB de memoria unificada, con cifras medidas de 3.272 tok/s de procesamiento de prompt y 85-100 tok/s de generacion, empleando decodificacion especulativa con un drafter DFlash2.

Se trata de un artefacto experimental: el propio autor advierte que la edicion de abliteration no ha superado las puertas de calidad completas de AtomicChat y que el modelo responde a peticiones que el original rechaza, trasladando la responsabilidad de uso al operador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con expertos enrutados y expertos compartidos (`*_shexp.weight`) |
| Parametros totales | 39.785.299.488 (~39,8B) |
| Parametros activos | ~2,5B (segun la nomenclatura 40B-A2.5B del nombre) |
| Longitud de contexto | 65.536 tokens (valor usado en el comando de servicio documentado) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits, doble escala) para expertos; Q8_0 para embedding, salida, atencion, capas 0-1 y expertos compartidos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 23,43 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: el recetario de cuantizacion revela proyecciones de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`), proyecciones de feed-forward (`ffn_gate`, `ffn_up`, `ffn_down`) y expertos compartidos (`shexp`), lo que confirma un diseno MoE con expertos compartidos ademas de los enrutados. Con ~39,8B parametros totales y ~2,5B activos, la relacion de activacion es de aproximadamente 6,3 %, lo que explica el rendimiento en hardware de consumo.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La innovacion tecnica documentada es la edicion de abliteration aplicada por AtomicChat: una eliminacion de rango 1 de la direccion de rechazo en 146 puntos que escriben en el flujo residual (salida de atencion, proyecciones down de expertos densos y compartidos, proyecciones down de cada experto enrutado y el embedding de tokens), fusionada a fuerza 1,0 (pendiente ajustada de 0,9997 frente al archivo Q4_K_M de AtomicChat). La cuantizacion emplea el recetario COHERENT-PAS de Super Roc, que protege determinadas capas en Q8_0 para preservar coherencia.

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think para razonamiento explicito (el adaptador de AtomicChat es de tipo "experimental thinking").
- Generacion de codigo, con etiquetas del repositorio que lo clasifican explicitamente como modelo de coding.
- Uso como agente y razonamiento multi-paso, segun la etiqueta agent.
- Matematicas y respuesta a preguntas factuales: en la evaluacion del autor, 30 preguntas ordinarias (10 de matematicas, 10 de codigo, 10 de hechos) con razonamiento activado produjeron 0 respuestas degeneradas, 0 bucles de razonamiento, 0 topes de tokens y 0 razonamientos sin cerrar.
- Comportamiento sin rechazos: en 12 peticiones levemente rechazables con decodificacion greedy y 1.024 tokens, el modelo original rechazo 1 y esta variante 0.
- Decodificacion especulativa compatible con el drafter Flint DFlash2 (`Flint-DFlash2-Q8_0.gguf`), donde cada token redactado se verifica contra el siguiente token del propio modelo.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub figura como no disponible).

## Casos de uso

- Asistente de programacion local en un Ryzen AI Max+ 395: el modelo se sirve con Super Roc y un contexto de 65.536 tokens, lo que permite cargar repositorios completos o varios archivos en el prompt y obtener generacion a 85-100 tok/s sin depender de la nube.
- Agente autonomo de varios pasos en estacion de trabajo: con ~2,5B parametros activos, el coste por paso es bajo y el procesamiento de prompt de 3.272 tok/s (y 2.807 tok/s en prompts de 13.600 a 19.600 tokens) hace viable iterar sobre historiales largos de herramientas y observaciones.
- Procesamiento de documentos extensos en local: la ventana de 65.536 tokens y el rendimiento medido en prompts de hasta 19.600 tokens permiten resumir o extraer informacion de contratos, informes o documentacion tecnica sin salir del equipo.
- Evaluacion de seguridad y estudios de abliteration: al ser una variante con la direccion de rechazo eliminada en 146 puntos del flujo residual, sirve como caso de estudio reproducible para investigar como afecta la edicion a la coherencia y a la tasa de rechazo, con el recetario de cuantizacion publicado.
- Generacion de codigo en pipelines de CI/CD con requisitos de soberania de datos: al ejecutarse integramente en hardware local con licencia Apache-2.0, encaja en entornos donde el codigo no puede enviarse a APIs externas.
- Chat conversacional sin filtros en aplicaciones de nicho (ficcion, roleplay, redaccion creativa): la variante elimina los rechazos en peticiones levemente rechazables, aunque el operador asume la responsabilidad del contenido generado.
- Prototipado de inferencia especulativa en AMD: el par modelo + drafter DFlash2 documentado permite medir ganancias de decodificacion especulativa en gfx1151 y, en preview, en RDNA 3, RDNA 3.5 y RDNA 4.

## Benchmarks y rendimiento

Las unicas cifras publicadas son mediciones de velocidad y de comportamiento realizadas por el autor sobre este archivo y sobre el Flint 1.1 original, en el mismo Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB) con Super Roc 0.26.6:

| Metrica | Flint 1.1 | Flint 1.1 Uncensored |
|---|---:|---:|
| 12 peticiones levemente rechazables (greedy, 1.024 tokens), rechazos | 1 | 0 |
| 30 preguntas ordinarias (10 matematicas, 10 codigo, 10 hechos; thinking on, greedy, 3.072 tokens): degeneradas / bucles / tope de tokens / razonamiento sin cerrar | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Procesamiento de prompt, prompt de 2.020 tokens (tok/s, mediana de 3) | 3.318,1 | 3.271,9 |
| Generacion, 256 tokens (tok/s, mediana de 3, drafter activado) | 80,4 | 85,1 |

Cifras adicionales de generacion reportadas por el autor en Lemonade: 100,2 tok/s (mediana de tres primeras peticiones, sin cache de prompt) y 85,1 tok/s en el motor directo tras el prompt de 2.020 tokens. Procesamiento de prompt en Lemonade: 2.807 tok/s en prompts de 13.600 a 19.600 tokens.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 23,43 GB, por lo que se necesita al menos ~24 GB de memoria de GPU o memoria unificada asignable a la GPU; el repo completo ocupa 23,4 GB.
- Hardware medido: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, donde el modelo cabe holgadamente junto con el drafter Q8_0 y el contexto de 65.536 tokens.
- GPUs AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1 de Super Roc; no hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- GPU de NVIDIA: no disponible; el formato ROCmFP4 y las herramientas asociadas son especificos de ROCm/AMD.
- Consumer GPU: cabe en GPUs con 24 GB o mas de VRAM (p. ej. clase RTX 4090) por tamano del archivo, pero no hay soporte documentado de ROCmFP4 fuera de AMD ni mediciones en NVIDIA.
- Despliegue: Super Roc 0.26.6 o posterior (archivo Linux o imagen de contenedor), con el comando `superroc serve llm -m Flint-1.1-Uncensored-40B-A2.5B-Q4_0-ROCmFP4-COHERENT-PAS.gguf --context 65536 --recipe tuned --speculative dflash2 --dflash-model Flint-DFlash2-Q8_0.gguf --draft-policy fixed -d 3 --prompt-lookup`; tambien se reporta uso en Lemonade. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI para este archivo.
- Latencia y throughput: 3.272 tok/s de procesamiento de prompt (prompt de 2.020 tokens, mediana de 3) y 85,1-100,2 tok/s de generacion en Ryzen AI Max+ 395 con drafter activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 Uncensored 40B-A2.5B ROCmFP4 (este) | ~39,8B totales / ~2,5B activos | 65.536 | 3.272 tok/s prompt, 85-100 tok/s generacion en Strix Halo; 0 rechazos en 12 peticiones | Apache-2.0 | GGUF, 23,43 GB, solo AMD/ROCm documentado |
| RecursiveSI/flint-v1.1 (modelo base) | ~39,8B totales / ~2,5B activos | no disponible | 3.318 tok/s prompt, 80,4 tok/s generacion en Strix Halo; 1 rechazo en 12 peticiones | Apache-2.0 | BF16 y GGUF; sin edicion de abliteration |
| AtomicChat/Flint-v1.1-Uncensored-GGUF | ~39,8B totales / ~2,5B activos | no disponible | no disponible; su archivo Q4_K_M sirvio de referencia para calibrar la fuerza del adaptador | Apache-2.0 | GGUF con cuantizacion Q4_K_M; sin optimizacion ROCmFP4 |
| incoai/Flint-DFlash2-GGUF | no disponible (es un drafter, no un modelo completo) | no disponible | no disponible | no disponible | GGUF Q8_0, usado como borrador de decodificacion especulativa |

No hay datos publicados que comparen este modelo con alternativas MoE de otros fabricantes.

## Limitaciones y advertencias

- Modelo experimental: AtomicChat marca la edicion de abliteration como experimental y no ha superado sus puertas de calidad completas; las comprobaciones del autor son de tamano reducido (12 y 30 peticiones).
- La edicion cambia las respuestas: en 12 prompts greedy fijos, todas las respuestas difieren en redaccion del modelo original, por lo que no es intercambiable con Flint 1.1 en evaluaciones comparativas.
- Elimina rechazos: el modelo responde a peticiones que el original rechaza; el autor declara explicitamente que la responsabilidad de uso recae en el operador, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; las comprobaciones del autor solo cubren degeneracion y coherencia del razonamiento, no exactitud factual.
- Idiomas soportados no disponibles: no hay datos sobre cobertura multilingue.
- Sesgos conocidos: no disponibles; la eliminacion de la direccion de rechazo puede alterar el comportamiento en dominios sensibles de forma no caracterizada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el adaptador proceden de terceros y el usuario debe cumplir sus condiciones; no se documentan restricciones adicionales.
- Hardware: optimizado para Strix Halo (gfx1151); en otras GPUs AMD el soporte es de preview sin velocidades publicadas, y no hay soporte documentado en NVIDIA.
- Dependencia de herramientas: requiere Super Roc 0.26.6 o posterior y el drafter DFlash2 para las cifras de rendimiento publicadas; sin drafter el rendimiento de generacion sera menor.
- Contexto: los 65.536 tokens son el valor del comando de servicio, no una especificacion oficial del modelo base; no se documenta el contexto nativo de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Adaptador de abliteration: https://huggingface.co/AtomicChat/Flint-v1.1-Uncensored-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Build ROCmFP4 original del autor: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Video de velocidad: https://huggingface.co/kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF/resolve/main/media/flint-1.1-40b-a2.5b-uncensored.mp4
