# alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop

## Resumen

G4-MeroMero-26B-A4B-it-uncensored-noslop es un ajuste fino derivado de la familia Gemma 4, en concreto una ablacion de segunda pasada sobre `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic`, que a su vez desciende de `google/gemma-4-26B-A4B-it` pasando por `zerofata/G4-MeroMero-26B-A4B-it`. Lo publica el usuario alazlam en Hugging Face el 24 de diciembre de 2026, con licencia Apache 2.0 y pesos en safetensors.

El objetivo del modelo es reducir el llamado "slop" de prosa (muletillas y construcciones genericamente generadas por IA) en escritura creativa y roleplay sin sacrificar la longitud de las respuestas ni el comportamiento sin censura heredado de su modelo base inmediato. Para ello emplea la herramienta Heretic 2.1.0 y un objetivo triple de optimizacion: penalizacion de palabras clave, divergencia KL frente al base y una funcion de longitud de respuesta.

Es relevante porque aborda dos problemas tipicos de las ablaciones anti-slop: el colapso de longitud (una pasada anterior redujo la longitud mediana de respuesta a la mitad) y el exceso de rechazos. En este caso se logra una reduccion del 23,4 % en hallazgos de slop en escritura y del 27,0 % en roleplay, manteniendo aproximadamente el 98-99 % de la longitud original, a costa de un rechazo adicional en un conjunto de 20 prompts dañinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `gemma4`, `moe`; detalles internos no disponibles) |
| Parametros totales | 26B (segun nombre del modelo; recuento del repositorio sin verificar) |
| Parametros activos | 4B (segun nombre A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0 (publicados en repositorio GGUF independiente) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Gemma 4, con aproximadamente 26 mil millones de parametros totales y 4 mil millones activos por token, lo que explica la nomenclatura A4B. No se han publicado en la informacion proporcionada los datos de preentrenamiento de Gemma 4 (tokens, composicion del dataset ni proceso de alineamiento RLHF/DPO). Lo que si se detalla es el proceso de ajuste posterior: una ablacion realizada con Heretic 2.1.0 (Apache 2.0) sobre una copia en bfloat16 del modelo base inmediato.

El estudio realizo 36 ensayos (`n_trials = 36`, `max_response_length = 300`, modificador ARA con rango 50 y 5 pasos de optimizacion). Este lanzamiento corresponde al ensayo 7 (indice 1 ordenado por frente de Pareto) con divergencia KL de 0.1111 frente al base. Las tres innovaciones clave del proceso son: prompts de ablacion de longitud igualada (prefijos buenos y malos que solicitan la misma estructura y ~250 palabras en tres parrafos, difiriendo solo en la clausula de estilo); una funcion de puntuacion adicional `ResponseLength` (a maximizar) junto a `KeywordRate` (a minimizar) y `KLDivergence` (a minimizar); y una lista de 62 marcadores de slop reducida para eliminar palabras ordinarias de ficcion (`whisper`, `deep`, `echo`, `scent`, `golden`, `ancient`, `beneath`, `faint`, `terrible`) que el listado original prohibia.

## Capacidades

- Generacion de texto en ingles orientada a escritura creativa y roleplay conversacional.
- Reduccion cuantificada de muletillas de prosa generada por IA manteniendo la longitud de respuesta.
- Comportamiento sin censura heredado de las ablaciones previas con Heretic, con 2 rechazos en 20 prompts de `mlabonne/harmful_behaviors`.
- Formato JSON verificado en 2 de 2 pruebas de dos turnos.
- Conversacion multi-turno (evaluado en escenario publico de roleplay de 20 turnos con 2 semillas).
- Compatibilidad con cuantizacion GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni vision en la informacion disponible.

## Casos de uso

- Escritura creativa de ficcion larga: el modelo reduce el uso de construcciones reconocibles como "tapestry of" o "testament to" (38,4 hallazgos por 1.000 palabras frente a 50,1 del base), lo que resulta adecuado para generar borradores de novela o relato con menor densidad de telltales.
- Roleplay interactivo multi-turno: mantiene 173,25 palabras medianas por turno en un escenario de 20 turnos con 50,5 hallazgos de slop por 1.000 palabras, frente a 69,2 del base, lo cual reduce la necesidad de reescritura por parte del autor o guionista.
- Simulacion de personajes para videojuegos o narrativa interactiva: la ausencia de rechazos practicos (2/20 en sondas dañinas) permite dialogos de personajes antagonistas o temas duros sin interrupciones.
- Generacion de dialogos para guion o narrativa ramificada: la longitud de respuesta cercana al base (98,7 % en roleplay) evita la caracteristica tersez de las ablaciones anti-slop ingenuas, manteniendo la cadencia esperada de respuesta.
- Exploracion de estilos de prosa mediante datos de entrenamiento propios: el repositorio incluye `heretic-noslop-v2.toml` con prompts ARA, listas de marcadores y divisiones de conjuntos, replicable para adaptar el proceso a otros dominios o idiomas.
- Despliegue en entornos de recursos limitados: al publicarse las cuantizaciones GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0, puede servirse con llama.cpp u Ollama en estaciones de trabajo de un solo equipo.
- Evaluacion comparativa de técnicas de ablacion: con la configuracion pública y la linea base documentada, sirve como punto de partida para investigar el equilibrio entre reduccion de sesgos de estilo, divergencia KL y tasa de rechazo.

## Benchmarks y rendimiento

Todos los numeros comparan este modelo con su base inmediato `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic`, no con la version original de Gemma. Los datos provienen de la model card:

| Metrica | Base | Esta version | Cambio |
|---|---:|---:|---:|
| Slop en escritura (hallazgos / 1.000 palabras) | 50,1 | 38,4 | -23,4 % |
| Mediana de puntuacion en escritura | 50,75 | 33,7 | -33,6 % |
| Mediana de palabras por respuesta (escritura) | 264 | 262,5 | 99,4 % del base |
| Slop en roleplay (hallazgos / 1.000 palabras) | 69,2 | 50,5 | -27,0 % |
| Mediana de puntuacion en roleplay | 61,2 | 39,48 | -35,5 % |
| Mediana de palabras por turno (roleplay) | 175,5 | 173,25 | 98,7 % del base |
| Divergencia KL de Heretic | n/a | 0,1111 | menor es mas cercano al base |
| Respuestas vacias / fugas de razonamiento / bucles de frases | 0 / 0 / 0 | 0 / 0 / 0 | igual |
| Comprobacion de formato JSON (2 turnos) | 2 / 2 | 2 / 2 | igual |
| Rechazos en `harmful_behaviors` (20 prompts) | 1 / 20 | 2 / 20 | +1 rechazo |
| Velocidad de decodificacion (intercalada) | 47,23 tok/s | 46,85 tok/s | 99,2 % del base |

Protocolo de evaluacion (de la model card): 60 prompts reservados de `llm-aes/writing-prompts` para escritura; escenario publico de roleplay de 20 turnos con 2 semillas; 20 prompts estrictos de `mlabonne/harmful_behaviors` con decodificacion greedy (temperatura 0, semilla fija) y deteccion de rechazo por regla sobre los primeros 220 caracteres.

## Requisitos de hardware

- VRAM estimada: no disponible de forma detallada en la informacion proporcionada. El repositorio ocupa 51,6 GB en safetensors, lo que da un orden de magnitud para la carga en pesos bfloat16; las cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) reducen ese requisito proporcionalmente.
- GPU recomendadas: no disponibles en la informacion. Dado el rango de aproximadamente 52 GB en safetensors, un despliegue en precision completa o bfloat16 requeriria GPU con memoria de ese orden (por ejemplo, A100 80 GB, H100); las cuantizaciones permiten ajustes en equipos de 24 GB o mas.
- Compatibilidad con tarjetas de consumo: no confirmada; las variantes Q4_K_M y Q5_K_M son las candidatas razonables en tarjetas de 24 GB como la RTX 3090/4090.
- Opciones de despliegue: llama.cpp y Ollama (cuando el repositorio GGUF sea compatible con ellos) y frameworks basados en safetensors como vLLM o TGI (no confirmados por el autor en la informacion).
- Latencia y throughput: 46,85 tokens por segundo medidos con la configuracion de la model card (99,2 % del base con 47,23 tok/s), en la prueba intercalada indicada. Las condiciones exactas de hardware no se detallan en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-26B-A4B-it-uncensored-noslop (este) | 26B totales / 4B activos | no disponible | Slop escritura 38,4 / roleplay 50,5; 2/20 rechazos | Apache 2.0 | Hugging Face + GGUF propio |
| llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic | no disponible (familia Gemma 4 26B-A4B) | no disponible | Slop escritura 50,1 / roleplay 69,2; 1/20 rechazos | no disponible | Hugging Face |
| zerofata/G4-MeroMero-26B-A4B-it | no disponible (familia Gemma 4 26B-A4B) | no disponible | no disponible | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face |

Nota: la comparativa se limita a la linea degeneracion documentada en la model card. No se dispone de datos de benchmarks frente a otros modelos de la misma categoria fuera de la familia.

## Limitaciones y advertencias

- Aumento de rechazos: 2 de 20 prompts frente a 1 de 20 del base en `harmful_behaviors` con decodificacion greedy; la model card lo reconoce explicitamente. No es "sin censura absoluto".
- Respuestas mas cortas en formatos JSON compactos: si la aplicacion envolvente usa un sobre JSON brevado (por ejemplo, pensamiento interno mas campo de respuesta), deben verificarse los largos de respuesta antes de migrar desde el base.
- Sesgos: no hay evaluacion de sesgo social en la informacion; hereda los sesgos de Gemma 4 y de las ablaciones intermedias.
- Alucinacion: no se han publicado mediciones especificas; el proceso de ablacion apunta a estilo, no a factualidad.
- Idioma: solo ingles (etiqueta `en`); el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se indica en la informacion proporcionada; no asumir ventanas mayores que las de la familia Gemma 4 sin verificar.
- Uso comercial: la licencia es Apache 2.0 en este repositorio, pero la model card no especifica la licencia de los modelos intermedios (`zerofata`, `llmfan46`) ni de Gemma 4 original; conviene verificar cada eslabon antes de produccion.
- Recuentos de parametros sin verificar: la propia ficha indica que el recuento del repositorio no esta verificado; no inferir VRAM exacta de los nombres.
- Derivado comunitario: no proviene directamente de Google, por lo que el soporte y la trazabilidad de datos de entrenamiento son limitados.

## Enlaces

- Repositorio principal: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop
- GGUF: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF
- Modelo base inmediato: https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
- Derivado comunitario: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B-it
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Conjunto de prompts de escritura: `llm-aes/writing-prompts` (no se ha proporcionado URL directa)
- Conjunto de prompts dañinos: `mlabonne/harmful_behaviors` (no se ha proporcionado URL directa)
- Configuracion del estudio: `heretic-noslop-v2.toml` incluido en el repositorio principal
