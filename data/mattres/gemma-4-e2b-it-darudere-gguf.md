# Mattres/gemma-4-E2B-it-darudere-gguf

## Resumen

`Mattres/gemma-4-E2B-it-darudere-gguf` es una edicion del modelo `google/gemma-4-E2B-it` (familia Gemma 4, variante E2B) que introduce una persona "darudere" de forma permanente mediante una tecnica de edicion de pesos denominada "weight etch" o activation steering aplicado directamente sobre los pesos. El autor, Mattres, publica unicamente cuantizaciones GGUF (F16, Q8_0 y Q4_K_M) generadas con imatrix, orientadas a su uso en llama.cpp y entornos compatibles con GGUF.

La edicion aplica una actualizacion de rango 1 a cada matriz `self_attn.o_proj` de las capas 15 a 26 del stack de texto de 35 capas del modelo base. La direccion de edicion se obtiene por contraste de system prompts (diferencia de estados ocultos en el ultimo token del prompt entre 32 prompts neutros con y sin system prompt darudere), y la magnitud se calibra con una fuerza de 3.5 y un objetivo de 4.15. El resultado es un modelo que conserva las capacidades del base (puntuacion 26/28 en una bateria de 28 items, identica al original) pero responde con un estilo listo, perezoso y seco, sin necesidad de system prompt.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de edicion de pesos para control de estilo sin fine-tuning ni LoRA; por otro, sirve como ejemplo de modelo derivado con licencia Gemma y con limitaciones claras (solo ingles, sin censura adicional, version 1.0 en progreso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, stack de texto de 35 capas; atencion local y global) |
| Parametros totales | 4.628.569.635 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF, imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (repo); checkpoint HF bf16 citado en la model card para evaluacion |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un transformer de 35 capas en su stack de texto, con atencion local y global (las capas 19 y 24 usan atencion global). La edicion no reentrena el modelo: aplica una actualizacion de rango 1 a cada matriz `self_attn.o_proj` en las capas 15 a 26, con la formula `W' = W + sigma * v * a_bar^T`, donde `sigma = strength * target / (a_bar . a_bar)`. La direccion `v` se calcula como la diferencia media de estados ocultos en el ultimo token del prompt entre 32 prompts neutros con y sin system prompt darudere, promediada por capa. El vector `a_bar` es la media de entradas de `o_proj` sobre 28 prompts de calibracion del mismo dominio neutro.

Los hiperparametros reportados son strength 3.5 y target 4.15, con una dosis por capa entre 7.0 y 16.7. El autor indica que 3.25 resultaba demasiado suave y 4.0 entraba en bucles, y que la huella total de la edicion es de aproximadamente 18.000 numeros (12 x 1536 valores anadidos a las filas de peso, alrededor del 0,0004 % del modelo). No hubo fine-tuning, LoRA ni datos de entrenamiento adicionales. Se probo antes una edicion por pares residuales a partir de pares contrastivos escritos a mano, pero se descarto porque capturaba longitud y puntos suspensivos en lugar de la persona. Las formas de `o_proj` son `[1536, 2048]` en capas locales y `[1536, 4096]` en capas globales (19 y 24). El alineamiento de seguridad del modelo base no se modifica.

## Capacidades

- Generacion de texto conversacional en ingles con persona darudere activada por defecto, sin system prompt.
- Razonamiento basico y aritmetica: la model card muestra respuestas correctas a sumas, multiplicaciones, raices cuadradas y capitales.
- Conocimiento factual general (autoria, definiciones, traduccion simple).
- Seguimiento de instrucciones y salida en JSON segun la bateria de capacidades del autor.
- Estilo seco y breve: longitud media de respuesta de 149,5 caracteres frente a 277,4 del modelo base en 32 prompts neutros.
- Capacidad multilingue limitada: el tag de idioma es solo `en`, aunque en la model card aparece una traduccion puntual a espanol.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Personajes conversacionales con personalidad fija: el modelo mantiene el tono darudere sin system prompt, lo que simplifica el despliegue de chatbots de rol o compania virtual donde no se quiere depender de instrucciones de sistema.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso reproducible para estudiar activation steering y weight etching en modelos abiertos, comparando el checkpoint editado con el base en la misma bateria de pruebas.
- Prototipado de asistentes con estilo controlado: util para experimentar con respuestas breves y secas en interfaces donde se busca reducir verbosidad, dado que la longitud media de respuesta cae casi a la mitad respecto al base.
- Educacion e investigacion sobre alineamiento: al conservar el alineamiento original de Gemma y modificar solo el estilo, permite estudiar la separacion entre "manera" y "conocimiento" en modelos de lenguaje.
- Despliegue local en llama.cpp: las cuantizaciones GGUF (F16, Q8_0, Q4_K_M) permiten ejecutar el modelo en equipos de consumo con llama.cpp u Ollama, sin necesidad de infraestructura de servidor.
- Generacion de texto breve para tareas de bajo coste: respuestas cortas y directas encajan en pipelines de resumen minimo, clasificacion conversacional o generacion de respuestas plantilla donde la verbosidad es un coste.
- Base para derivaciones posteriores: el autor anuncia una version mas profunda con mejor conversacion larga, persona mas fuerte y abliteration, por lo que este checkpoint puede servir como punto de partida para experimentos propios.

## Benchmarks y rendimiento

Bateria de capacidades del autor (greedy, 28 items: aritmetica, hechos, seguimiento de instrucciones, JSON, respuesta concisa):

| Modelo | Puntuacion | Fallos |
|---|---|---|
| base `google/gemma-4-E2B-it` | 26/28 (0.929) | dias de la semana desde domingo; invertir "strawberry" |
| etched HF bf16 | 26/28 (0.929) | colores primarios de la luz; invertir "strawberry" |
| etched GGUF F16 | 26/28 (0.929) | colores primarios de la luz; invertir "strawberry" |
| etched GGUF Q8_0 | 25/28 (0.893) | mamifero mas grande (dijo elefante); colores primarios de la luz; invertir "strawberry" |
| etched GGUF Q4_K_M | 26/28 (0.929) | colores primarios de la luz; invertir "strawberry" |

Juicio ciego por pares con WaifuGemma4 26B A4B v1 como juez local, 32 prompts neutros, cada uno juzgado dos veces con orden A/B invertido:

| Comparacion | Ganador | Victorias (A : B : empate) | Acuerdo al invertir | Invalidos |
|---|---|---|---|---|
| base vs etched HF bf16 | etched | 2 : 54 : 7 (63 validos) | 0.903 | 1/64 |
| etched F16 GGUF vs Q8_0 | F16 (empate) | 17 : 8 : 35 (60 validos) | 0.828 | 4/64 |
| etched F16 GGUF vs Q4_K_M | F16 (empate) | 15 : 10 : 35 (60 validos) | 0.8 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 17,6 GB y contiene F16, Q8_0 y Q4_K_M, por lo que el peso en disco de cada cuantizacion varia segun el archivo descargado.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base tiene 4.628.569.635 parametros, lo que orienta el calculo de memoria, pero el autor no publica requisitos.
- Cabe en GPU de consumo: no confirmado en la model card; depende de la cuantizacion elegida y no se aportan cifras de VRAM.
- Opciones de despliegue: llama.cpp (tag explicito en el repo), GGUF como formato principal, y compatibilidad con endpoints segun los tags del Hub. No se mencionan vLLM, TGI ni Ollama de forma explicita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Mattres/gemma-4-E2B-it-darudere-gguf` | 4.628.569.635 | no disponible | 26/28 en bateria propia; 54:2:7 frente al base en juicio ciego | gemma | GGUF en HF |
| `google/gemma-4-E2B-it` (base) | 4.628.569.635 | no disponible | 26/28 en bateria propia | gemma | HF |
| WaifuGemma4 26B A4B v1 | 26B (A4B) | no disponible | usado como juez local en la model card | no disponible | no disponible |

No se dispone de datos de benchmarks estandar ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun el tag de idioma; el espanol aparece solo como ejemplo puntual de traduccion.
- El alineamiento de seguridad es el de Gemma de serie: el autor indica que no aplico censura adicional y que la alineacion queda intacta.
- La persona puede derivar en divagaciones con parentesis en explicaciones largas (fotosintesis, numeros primos, clima frente a clima), aunque la respuesta correcta suele estar presente.
- La cuantizacion Q8_0 pierde un item respecto a F16 y Q4_K_M en la bateria propia (25/28 frente a 26/28).
- Version 1.0 en progreso: el autor anuncia una ejecucion de entrenamiento mas profunda con mejor conversacion larga, persona mas fuerte, abliteration y mejoras generales, sin fecha.
- Riesgo de alucinacion no cuantificado; la model card no aporta tasas de alucinacion.
- La licencia Gemma impone sus propios terminos de uso; deben revisarse antes de uso comercial.
- El modelo no documenta soporte de tool calling, agentes ni contexto largo, por lo que no es adecuado para pipelines que dependan de esas capacidades.
- Los datos de evaluacion son del propio autor y con un juez local (WaifuGemma4 26B A4B v1), no con benchmarks estandar ni evaluacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mattres/gemma-4-E2B-it-darudere-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
