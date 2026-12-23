# mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF` es una cuantizacion en formato GGUF, generada con metodo imatrix, del modelo `DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x`. Se trata de un fine-tune no censurado (abliterated) sobre una base Qwen4 de arquitectura Mixture of Experts (MoE), con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del identificador.

El modelo destaca por su orientacion a casos de uso sin filtros de contenido, con modos de razonamiento e instruct diferenciados (el autor declara 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, ademas de constructos de agente, coder, profesor universal y brainstorming) y soporte para 16 idiomas. La cuantizacion i1 de mradermacher reduce el peso original en bfloat16 (56.376.690.560 parametros segun metadatos del Hub, repositorio de 89,3 GB) a ficheros GGUF entre 25,7 GB y 35,3 GB, lo que permite ejecutarlo en hardware de consumo de gama alta.

Es relevante ahora porque combina tres tendencias activas: modelos MoE de bajo coste por token, fine-tunes sin censura para investigacion de seguridad y despliegue local mediante llama.cpp u Ollama. Sin embargo, la ausencia de benchmarks publicados y de informacion detallada sobre el entrenamiento obliga a tratarlo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiquetado como `qwen4_moe` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun nombre del modelo |
| Parametros activos | Aproximadamente 3B (denominacion A3B; dato no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-Q2_K (25,7 GB), i1-IQ3_M (28,2 GB), i1-Q4_K_S (35,3 GB); fichero imatrix (0,5 GB) para generar cuantizaciones propias |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); el modelo base en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts, identificado en las etiquetas como `Mixture of Experts`, `MOE`, `Qwen4` y `qwen4_moe`. El identificador `35B-A3B` indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, un patron habitual en MoE que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Los metadatos del Hub registran 56.376.690.560 parametros, cifra que puede incluir embeddings y cabezas de salida o corresponder a una variante distinta del modelo; la model card no aclara la discrepancia.

El modelo base es `DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x`, un fine-tune abliterated (sin censura) etiquetado con `unsloth` en las etiquetas, lo que sugiere un entrenamiento o ajuste realizado con el framework Unsloth. El autor declara multiples modos de operacion (instruct, razonamiento bajo, alto y Xhigh) y constructos especializados (agente, coder, profesor universal, brainstorming), aunque la model card no documenta el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del fine-tune mas alla de la etiqueta "Turbo-Brilliance V 2.0". La cuantizacion i1 de mradermacher emplea un fichero imatrix generado con el propio modelo para ponderar la importancia de cada tensor durante la cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto, razonamiento y modo thinking (etiquetas think) segun las etiquetas `thinking`, `reasoning` e `instruct`.
- Generacion de codigo, con etiqueta `coder` y constructo `Coder AI Construct`.
- Escritura creativa, ficcion y roleplaying (`creative writing`, `all genres`, `story`, `fiction`, `roleplaying`).
- Soporte de tool calling y function calling (`tools`, `agents`, `harness`).
- Operacion como agente y razonamiento multi-paso (`Agent AI Construct`).
- Capacidades multilingues en 16 idiomas, incluidos espanol, arabe, chino, hindi, tailandes y vietnamita.
- Modos de razonamiento con cuatro niveles declarados (instruct, low, high, Xhigh), con 54 variantes cada uno segun el autor.
- Constructos especializados declarados: 15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs, Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct y Coder AI Construct.
- Capacidad de vision: la model card indica "This is a vision model" y remite a los ficheros mmproj del repositorio estatico, aunque no se detalla el modelo visual asociado.
- Contenido sin censura (abliterated), orientado a respuestas sin filtros de rechazo.

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo sirve para estudiar el comportamiento de modelos abliterated frente a prompts adversarios, analizando tasas de rechazo y deriva de contenido en entornos controlados de laboratorio.
- Generacion de ficcion y narrativa sin restricciones editoriales: con modos de escritura creativa y roleplaying, puede usarse en proyectos de novela, guiones o juegos de rol donde el autor necesita respuestas sin filtros tematicos.
- Desarrollo de agentes autonomos: las etiquetas `agents`, `tools` y `harness`, junto con el Agent AI Construct, permiten integrarlo en pipelines que requieren llamadas a herramientas y razonamiento multi-paso.
- Asistencia de programacion en local: el constructo Coder y el soporte de tool calling lo hacen adecuado para autocompletado y generacion de codigo en entornos sin conexion, siempre que se valide la calidad sin benchmarks.
- Atencion al cliente multilingue: los 16 idiomas soportados permiten desplegar conversaciones multi-turno en mercados como el arabe, chino, hindi o espanol, aunque la ausencia de datos de contexto impide garantizar ventanas largas.
- Generacion de contenido educativo: el Universal Teacher AI Construct sugiere su uso como tutor en plataformas de aprendizaje, con la advertencia de revisar alucinaciones y sesgos por la falta de evaluacion publicada.
- Prototipado rapido en hardware de consumo: las cuantizaciones i1-Q4_K_S (35,3 GB) e i1-IQ3_M (28,2 GB) permiten ejecutar el modelo en estaciones de trabajo con 32-48 GB de VRAM o con offloading a CPU, util para pruebas locales sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 26 GB y 36 GB segun cuantizacion (i1-Q2_K 25,7 GB, i1-IQ3_M 28,2 GB, i1-Q4_K_S 35,3 GB), mas overhead de contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas sin offloading; RTX 4090 (24 GB) solo con cuantizaciones bajas y offloading parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 con i1-Q2_K o i1-IQ3_M y offloading; en GPUs de 24 GB o menos requiere gestion cuidadosa del contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repositorio estatico de mradermacher ofrece quants adicionales (Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S).
- Latencia y throughput estimados: no disponible; al ser un MoE con aproximadamente 3B activos, se espera un throughput superior a un denso de 35B, pero no hay mediciones publicadas.
- Para vision, los ficheros mmproj estan en el repositorio estatico, no en el repositorio i1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x (i1-GGUF) | 35B totales / ~3B activos | No disponible | Sin benchmarks publicados | apache-2.0 | GGUF i1 e imatrix en HF |
| Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x (estatico GGUF) | 35B totales / ~3B activos | No disponible | Sin benchmarks publicados | apache-2.0 | GGUF estatico en HF |
| Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x (base bfloat16) | 35B totales / ~3B activos | No disponible | Sin benchmarks publicados | apache-2.0 | Pesos completos en HF |
| Modelos MoE abliterated comparables de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un fine-tune abliterated, se han eliminado mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal sin advertencia.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; en un modelo sin censura y sin benchmarks, la propension a inventar hechos no esta cuantificada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; aunque se declaran 16 idiomas, no hay datos de calidad por idioma.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial, pero el modelo base y el fine-tune pueden arrastrar obligaciones adicionales no detalladas en la model card; conviene revisar la licencia del modelo original Qwen4.
- Caveats para produccion: no hay benchmarks, no se documenta el dataset de entrenamiento, la discrepancia entre 35B y 56.376.690.560 parametros no esta aclarada y la calidad de las cuantizaciones bajas (Q2_K, IQ2) puede degradar notablemente el rendimiento.
- La model card indica que es un modelo de vision, pero no detalla el codificador visual ni el procedimiento de carga de los ficheros mmproj.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
- Repositorio estatico GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
