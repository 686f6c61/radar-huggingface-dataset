# Cold-ServeLabs/Mimic-Soseki-LoRA

## Resumen

Mimic-Soseki-LoRA es un adaptador LoRA de estilo literario desarrollado por Cold-Serve Labs, un laboratorio independiente de una sola persona, sobre el modelo base thinkingmachines/Inkling-2-Mini (26,4B-A5B, MoE con bucles). Su objetivo es transferir el estilo de escritura del novelista japones Natsume Soseki a texto moderno en japones, sin caer en la imitacion arcaizante ni en el "cosplay" literario. Forma parte de la familia Mimic de adaptadores de escritura creativa, siendo la cuarta ola y el primer adaptador de estilo literario japones de la serie.

El adaptador se presenta como un LoRA entrenado con DPO sobre textos de dominio publico de Aozora Bunko (grafia shinjitai shinkana), lo que permite una licencia Apache-2.0 limpia sin dependencias de terceros con licencias CC-BY. El modelo base es un MoE de 26,4B parametros totales con 5,4B activos, y el adaptador en si contiene 812.285.952 parametros en formato safetensors. La model card destaca que funciona sin system prompt, es decir, el estilo emerge de forma natural sin instrucciones largas.

La relevancia actual reside en su enfoque de evaluacion: benchmarks ciegos de cuatro vias contra modelos frontier como claude-opus-5-5, con resultados que muestran un empate en rango medio bajo el juez Opus y una ventaja clara frente al modelo base sin prompt. Es un ejemplo de adaptador de estilo de bajo coste (entrenado en el tier gratuito de Tinker) con evaluacion rigurosa y licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un MoE con bucles (26,4B-A5B) |
| Parametros totales | 812.285.952 (adaptador LoRA); modelo base: 26,4B |
| Parametros activos | 5,4B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (via gguf-lora); cuantizaciones del base no especificadas |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (gguf-lora) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, descrito en la model card como un MoE con bucles ("looped MoE") de 26,4B parametros totales y 5,4B activos. El LoRA en si tiene 812.285.952 parametros y se distribuye en formato safetensors y GGUF para su uso con llama.cpp mediante la opcion `--lora`. La libreria declarada es peft y la relacion con el modelo base es de adaptador.

El entrenamiento se realizo con DPO (Direct Preference Optimization) sobre textos oficiales de Natsume Soseki en dominio publico procedentes de Aozora Bunko, en grafia shinjitai shinkana. La model card indica que el adaptador fue entrenado en el tier gratuito de Tinker (coste 0,00 USD) y que la version evaluada es `phaseC2v2-s10`. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros de DPO mas alla de la mencion al metodo. La model card incluye checksums SHA-256 exactos de los pesos, lo que facilita la verificacion de integridad.

## Capacidades

- Generacion de texto creativo en japones con estilo literario inspirado en Natsume Soseki (ensayo, vineta literaria, comentario social seco, conversacion cortes en desu-masu).
- Transferencia de estilo sin system prompt: el estilo emerge de forma natural sin instrucciones largas.
- Escritura de forma larga: la model card reporta pruebas de estres con `max_tokens=4096` y objetivos de 1.500-2.500 caracteres, con 0/8 bucles y 0/24 truncamientos en 3 semillas.
- Conversacion natural en japones con registro cortes (desu-masu) y trato respetuoso al interlocutor.
- Capacidad de escribir sobre temas modernos (trabajo, hogar, amistades, redes sociales, reuniones, cambios de estacion) manteniendo el tono observacional.
- Soporte bilingue declarado ja/en, aunque el enfoque principal es el japones.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de ficcion literaria en japones: el adaptador produce vinetas y relatos cortos con un tono contemplativo y ritmo pausado, adecuado para editoriales o revistas que buscan una voz literaria japonesa contemporanea con ecos clasicos.
- Escritura de ensayo personal y memoiristica: su capacidad para dejar "espacios en blanco" y no sobreexplicar emociones lo hace util para columnas de opinion o blogs personales en japones.
- Localizacion creativa con tono literario: para adaptar textos al japones manteniendo una voz autoral reconocible, el adaptador ofrece un registro mas matizado que una traduccion neutra.
- Prototipado de personajes narrativos: escritores y guionistas pueden usarlo para generar dialogos y escenas con una voz consistente sin necesidad de prompts de estilo extensos.
- Investigacion en transferencia de estilo: el adaptador sirve como caso de estudio reproducible (checksums publicados, evaluacion ciega de cuatro vias) para estudiar como un LoRA de 812M parametros modifica el estilo de un MoE de 26,4B.
- Generacion de contenido editorial de bajo coste: al haberse entrenado en el tier gratuito de Tinker y publicarse con Apache-2.0, es viable para experimentacion y produccion sin coste de licencia.
- Educacion y divulgacion literaria: puede generar introducciones o resumenes con un tono que evoca la prosa de Soseki para materiales didacticos sobre literatura japonesa moderna.

## Benchmarks y rendimiento

La model card presenta resultados de evaluacion ciega sobre prompts japoneses modernos estrictamente reservados (sin solapamiento con entrenamiento). Se incluyen dos suites: `soseki_step0_20.jsonl` (n=20) y `longform_8` (n=8, objetivo 1.500-2.500 caracteres, `max_tokens=4096`, 3 semillas).

### Marcador ciego de cuatro vias (n=20, `T=0.80, top_p=0.92`)

| Modelo / brazo (n=20) | Opus #1 | Opus Top-2 | Opus rango medio | Opus media 4 ejes | Opus p_ai | Neon #1 | Neon Top-2 | Neon rango medio | Neon media 4 ejes | Neon p_ai |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Frontier claude-opus-5-5 (zero-sys) | 12/20 (60%) | 13/20 (65%) | 2,05 | 3,56 | 48,0% | 12/20 (60%) | 12/20 (60%) | 2,20 | 3,51 | 52,0% |
| Mimic-Soseki-LoRA (C2v2-s10, zero-sys) | 7/20 (35%) | 15/20 (75%) | 2,05 (empatado #1) | 3,41 | 56,4% | 4/20 (20%) | 13/20 (65%) | 2,30 | 2,80 | 72,7% |
| Base Inkling-2-Mini + sysprompt Soseki | 1/20 (5%) | 9/20 (45%) | 2,75 | 2,73 | 70,5% | 4/20 (20%) | 12/20 (60%) | 2,40 | 2,83 | 70,2% |
| Base Inkling-2-Mini (zero-sys) | 0/20 (0%) | 3/20 (15%) | 3,15 | 2,50 | 80,3% | 0/20 (0%) | 3/20 (15%) | 3,10 | 2,24 | 87,0% |

### Auditoria por pares ciega con doble familia de jueces

| Suite y enfrentamiento (`T=0.80, top_p=0.92`) | Juez | Victorias ciegas (nuestro-ref-empate) | Media 4 ejes | Marca de "AI-slop" | Cosplay / brainhole |
|---|---|---|---:|---:|---:|
| step0_20 vs Base brazo A (zero-sys) | claude-opus-5-5 | 18-2-0 (90,0%) | 3,61 vs 2,65 (+0,96) | 3/20 vs 16/20 | 0/20 vs 0/20 |
| step0_20 vs Base con prompt brazo B | claude-opus-5-5 | 16-4-0 (80,0%) | 3,46 vs 2,80 (+0,66) | 3/20 vs 9/20 | 0/20 vs 3/20 |
| step0_20 vs Base brazo A (zero-sys) | gemini-4-neon-high | 15-4-1 (75,0%) | 3,68 vs 2,61 (+1,06) | 2/20 vs 14/20 | 0/20 vs 0/20 |
| step0_20 vs Base con prompt brazo B | gemini-4-neon-high | 9-10-1 (45,0%) | 3,30 vs 3,28 (+0,02) | 3/20 vs 4/20 | 0/20 vs 5/20 |

Los datos son los publicados por el autor en la model card; no se han verificado de forma independiente.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 3,1 GB en el repositorio (safetensors y GGUF); el modelo base completo de 26,4B-A5B requiere VRAM adicional segun cuantizacion.
- No se dispone de estimaciones de VRAM para el modelo base en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende del modelo base y su cuantizacion, no especificada.
- Opciones de despliegue: llama.cpp con `--lora` (mencionado en la model card), y por tanto potencialmente Ollama u otros frontends basados en llama.cpp; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic-Soseki-LoRA | 812M (adaptador); base 26,4B-A5B | no disponible | Estilo literario japones (Soseki) | Apache-2.0 | Hugging Face |
| Mimic-Twain-LoRA | no disponible | no disponible | Estilo literario ingles (Twain) sobre el mismo base | no disponible | Hugging Face |
| Mimic-Wilde-LoRA | no disponible | no disponible | Estilo literario ingles (Wilde) sobre el mismo base | no disponible | Hugging Face |
| Mimic-Human-LoRA | no disponible | no disponible | Estilo humano sobre el mismo base | no disponible | Hugging Face |

Los adaptadores de la familia Mimic comparten el mismo modelo base (thinkingmachines/Inkling-2-Mini), por lo que la comparacion relevante es de estilo y evaluacion, no de arquitectura. No se dispone de datos de benchmarks de los otros adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es Soseki y no pretende serlo; el estilo es una evocacion, no una imitacion exacta.
- Riesgo de "cosplay" literario o de arcaismo excesivo en algunos prompts, aunque la model card reporta 0/20 en esa metrica para el adaptador en la suite evaluada.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan medidas especificas de mitigacion.
- El enfoque principal es el japones; el soporte de ingles esta declarado pero no se evalua en la model card.
- La longitud de contexto no esta especificada; las pruebas de forma larga se limitan a `max_tokens=4096`.
- La licencia Apache-2.0 es permisiva para uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) debe verificarse por separado para confirmar compatibilidad.
- Los benchmarks son autoinformados por el autor y usan modelos juez de la competencia (claude-opus-5-5, gemini-4-neon-high); no se han replicado de forma independiente.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Mimic-Soseki-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Familia Mimic: https://coldservelabs.com/mimic
- Mimic-Human-LoRA: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Mimic-Twain-LoRA: https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA
- Mimic-Wilde-LoRA: https://huggingface.co/Cold-ServeLabs/Mimic-Wilde-LoRA
- Apoyo al autor (Ko-fi): https://ko-fi.com/coldservelabs
- Textos de Natsume Soseki (Aozora Bunko): https://www.aozora.gr.jp
