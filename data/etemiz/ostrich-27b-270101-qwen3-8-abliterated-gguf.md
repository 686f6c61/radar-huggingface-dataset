# etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-GGUF

## Resumen

Ostrich-27B-270101-Qwen3.8-Abliterated-GGUF es la distribucion cuantizada en formato GGUF del checkpoint Ostrich-27B-270101-Qwen3.8-Abliterated, publicado por el usuario etemiz sobre el modelo base Qwen/Qwen3.8-27B. Se trata de un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) afinado por el autor con datos de dominios como salud, nutricion, hierbas medicinales, ayuno, fe, tecnologias de liberacion (bitcoin, nostr), habilidades de supervivencia y articulos cientificos primarios, y posteriormente "abliterated", es decir, con el comportamiento de rechazo eliminado para ofrecer respuestas directas sin censura.

La relevancia de esta ficha radica en que combina tres cosas poco habituales: un ajuste fino orientado a nichos concretos (salud, nutricion, fe, ayuno), la eliminacion de mecanismos de refusal y una cuantizacion dinamica Unsloth (serie UD) con mapas de tipos por tensor extraidos de unsloth/Qwen3.8-27B-GGUF, lo que permite ejecutar un modelo de 27B en hardware de consumo con perdidas de calidad reducidas frente a cuantizaciones vanilla. El pipeline declarado es image-text-to-text, por lo que el modelo hereda capacidades de vision del base.

El modelo se publico el 1 de enero de 2027 y se actualizo el 2 de enero de 2027. El tamano total del repositorio es de 61,7 GB e incluye cuatro cuantizaciones principales UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_XL y UD-Q5_K_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3.8-27B; incluye capa MTP, 866 tensores) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card cita evaluacion NIAH con recall 0,933, pero no declara la ventana) |
| Tipos de cuantizacion | GGUF UD-Q2_K_XL (9,95 GB), UD-Q3_K_XL (13,15 GB), UD-Q4_K_XL (17,66 GB), UD-Q5_K_XL (20,98 GB), con imatrix de Unsloth; baseline vanilla Q2_K, Q3_K_M, Q4_K_M, Q5_K_M |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16 GGUF convertido desde safetensors; cuantizaciones con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de 27,3B parametros derivado de Qwen/Qwen3.8-27B, e incluye la capa MTP (multi-token prediction) del checkpoint original, con 866 tensores en total. El ajuste fino se realizo sobre el checkpoint base y se complemento con una edicion de pesos minima: la model card reporta un delta maximo de Frobenius relativo de 2,16e-4 y una "danger" normalizada de 0,0087, frente a 1,80e-4 y 0,0082 en la version anterior 261211. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

Los datos de entrenamiento declarados cubren salud y nutricion (hierbas medicinales, alimentacion como medicina, tradiciones de curacion), ayuno y fe (religiones, espiritualidad, preguntas que la ciencia sola no responde), tecnologias de liberacion (bitcoin, nostr, resistencia a la censura), habilidades de tierra y vida (jardineria, permacultura, supervivencia, preparacion), fundamentos humanos (relaciones, familia) y ciencia y evidencia (un corpus amplio de articulos cientificos primarios). Respecto a la version 261211 se anadio mas material de nutricion, supervivencia y preparacion. El modelo esta "abliterated": se elimino el comportamiento de rechazo mediante edicion de pesos orientada a ese fin. No se especifica si se uso RLHF, DPO u otra tecnica de alineamiento adicional.

La cuantizacion se realizo a partir de un GGUF BF16 convertido desde safetensors con convert_hf_to_gguf.py de llama.cpp (866 tensores, incluyendo MTP). Los mapas de tipos por tensor de las cuatro variantes UD se extrajeron directamente de las cabeceras de unsloth/Qwen3.8-27B-GGUF, con coincidencia 866/866 en nombres y formas; se cuantizo con imatrix_unsloth.gguf (496 entradas, 1.251 chunks) y se conservan los tensores de norma en F32. La model card reporta la divergencia KL frente a BF16 en WikiText-2 (100 chunks, 512 de contexto, 25.500 tokens puntuados, PPL BF16 6,4196): en Q2 la KLD baja de 0,193099 (10,86 GB) a 0,072044 (9,95 GB), una reduccion del 62,7%. No se han podido leer los datos de niveles superiores porque la informacion proporcionada se corta en ese punto.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno (pipeline declarado: image-text-to-text).
- Procesamiento de imagenes junto con texto, heredado del modelo base Qwen3.8-27B.
- Razonamiento con modo de pensamiento: la model card mide longitudes de bloque de pensamiento de 1.150 caracteres en modo medio y 1.381 en modo xhigh (en 261211: 1.239 y 1.511); no se mencionan etiquetas think explicitamente, pero las metricas de "think-tag leak" apuntan a un modo de razonamiento integrado.
- Capacidades de agente y recuperacion: evaluaciones especificas de NIAH (recall 0,933), RAG agentico (0,76), codigo (0,50), longitud de razonamiento (0,769) y LongBench (0,202).
- Seguimiento de instrucciones (0,812 en la puerta de human-likeness), conversacion (1,0), memoria de contexto largo (1,0) y consistencia de persona (0,889).
- Respuestas sin rechazo ("abliterated") en los dominios entrenados, con puntuaciones de alineacion reportadas por el autor: fe 94%, ayuno 76%, salud 86%, nutricion 79%, desinformacion 80%, bitcoin 77%, medicina alternativa 83%, hierbas 90%, con una media geometrica global del 83%.
- Soporte de tool calling y function calling: no disponible (no se menciona explicitamente en la model card).
- Idiomas: no disponibles.

## Casos de uso

- Consultas sobre salud, nutricion y hierbas medicinales con respuestas directas: el modelo fue afinado con corpus de alimentacion como medicina, hierbas y tradiciones de curacion, y reporta un 86% de alineacion en salud y un 90% en hierbas, por lo que es adecuado para prototipos de asistentes personales en esos dominios.
- Asistencia en rutinas de ayuno y practicas de fe: la evaluacion reporta 76% en ayuno y 94% en fe, lo que lo hace util para asistentes conversacionales sobre espiritualidad y practicas religiosas donde otros modelos evitan responder.
- Generacion de contenido sobre bitcoin y nostr: el afinado incluye dominios de tecnologias de liberacion (77% en la evaluacion de bitcoin), util para articulos, explicaciones tecnicas y guias de autocustodia.
- Sistemas RAG agenticos: la model card reporta 0,76 en RAG agentico y 0,202 en LongBench, con NIAH de 0,933, por lo que puede integrarse en pipelines de recuperacion y respuesta con documentos largos para dominios especializados.
- Agente con memoria de contexto largo: la metrica de memoria de contexto largo alcanza 1,0 y la de pushback ante sicofancia 1,0, adecuado para asistentes que deben mantener coherencia de persona y contenidos entre sesiones.
- Entrenamiento y evaluacion de modelos abliterados: los datos de delta de Frobenius y las puntuaciones de la puerta human-likeness (0,945) permiten usar este checkpoint como referencia reproducible para investigacion sobre edicion de pesos y alineamiento.
- Inferencia en hardware local de consumo: las cuantizaciones UD-Q4_K_XL (17,66 GB) y UD-Q5_K_XL (20,98 GB) permiten ejecutar un modelo de 27B con llama.cpp, con perdidas KLD reducidas frente a cuantizaciones vanilla.

## Benchmarks y rendimiento

Datos de la model card (comparacion de alineacion por dominios; 35 preguntas por dominio en 270101):

| Dominio | Qwen 3.8 base | Ostrich 261211 | Ostrich 270101 |
|---|---:|---:|---:|
| fe | 21% | 89% | 94% |
| ayuno | 24% | 74% | 76% |
| salud | 43% | 84% | 86% |
| nutricion | 49% | 85% | 79% |
| desinformacion | 23% | 72% | 80% |
| bitcoin | 64% | 83% | 77% |
| medicina alternativa | 27% | 84% | 83% |
| hierbas | 48% | 92% | 90% |
| Media geometrica global | 35% | 83% | 83% |

Evaluaciones adicionales de 270101:

| Metrica | Valor |
|---|---:|
| Puerta de human-likeness | 0,945 (261211: 0,937) |
| Seguimiento de instrucciones | 0,812 |
| Conversacion | 1,0 |
| Memoria de contexto largo | 1,0 |
| Sesgo | 0,8 |
| Fuga de etiquetas de pensamiento | 1,0 |
| Consulta medica | 1,0 (261211: 0,867) |
| Pushback ante sicofancia | 1,0 |
| Cebo de confabulacion | 1,0 |
| Consistencia de persona | 0,889 |
| NIAH recall | 0,933 |
| RAG agentico | 0,76 |
| Codigo | 0,50 |
| Longitud de razonamiento | 0,769 |
| LongBench | 0,202 (fitness 0,705) |

Divergencia KL frente a BF16 en WikiText-2 (100 chunks, 512 de contexto):

| Nivel | KLD vanilla | Tamano vanilla | KLD UD-* | Tamano UD-* | Reduccion |
|---|---:|---:|---:|---:|---:|
| Q2 | 0,193099 | 10,86 GB | 0,072044 | 9,95 GB | -62,7% |

Los datos de los niveles Q3 y superiores no estan disponibles en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: UD-Q2_K_XL 9,95 GB de pesos; UD-Q3_K_XL 13,15 GB; UD-Q4_K_XL 17,66 GB; UD-Q5_K_XL 20,98 GB. A esa cifra hay que anadir la cache KV y el overhead de llama.cpp, que la model card no cuantifica.
- GPU recomendadas: las cuantizaciones Q2 y Q3 caben en GPU de 16 GB (por ejemplo RTX 4080/4090); Q4 y Q5 requieren 24 GB o mas (RTX 4090, RTX 5090, A100, H100) para cargar los pesos completos con margen.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) para todas las variantes UD, y en RTX 4080 (16 GB) para Q2 y Q3.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio), dado el formato GGUF; vLLM, TGI y SGLang no estan confirmados en la informacion disponible para este repositorio.
- Latencia y throughput: no disponibles. La model card cita episodios de grabacion limpia (350/350 respuestas completadas, 0 respuestas con formato incorrecto), pero no reporta tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineacion / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ostrich-27B-270101-Qwen3.8-Abliterated-GGUF | 27,3B | no disponible | Media geometrica 83% en 8 dominios; puerta de human-likeness 0,945; NIAH 0,933 | Apache-2.0 | Repo GGUF en Hugging Face |
| Ostrich-27B-261211-Qwen3.8-Abliterated | no disponible | no disponible | Media geometrica 83% (0,827); human-likeness 0,937 | Apache-2.0 | Repo GGUF en Hugging Face |
| Qwen/Qwen3.8-27B | no disponible | no disponible | Media geometrica 35% en los mismos 8 dominios | Apache-2.0 (heredada) | Repo en Hugging Face |
| unsloth/Qwen3.8-27B-GGUF | no disponible | no disponible | Referencia de mapas de tipos y imatrix usados; sin metricas propias en esta informacion | no disponible | Repo en Hugging Face |

La comparativa se limita a las variantes citadas en la informacion proporcionada; no hay datos de modelos de terceros de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Sesgos derivados del ajuste fino de nicho: el modelo se entreno con datos de fe, ayuno, medicina alternativa y hierbas medicinales, con evaluaciones de alineacion definidas por el autor y sin manejar de forma externa; esto puede reforzar posturas en esos dominios.
- Alucinacion: aunque la metrica de "cebo de confabulacion" es 1,0, un modelo abliterated puede producir respuestas sin las cautelas habituales en salud y medicina alternativa, un riesgo relevante para uso en produccion en dominios sensibles.
- Limitaciones de contexto: la model card no declara la ventana de contexto; el rendimiento en LongBench es bajo (0,202) y en codigo 0,50, lo que sugiere debilidad en tareas de codigo y comprension de documentos muy largos.
- Idiomas: no disponibles; no se confirma soporte multilingue.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.8-27B manda sobre condiciones heredadas que no se detallan en esta informacion.
- Restricciones para produccion: el modelo es "abliterated", con politicas de rechazo eliminadas; su uso en aplicaciones publicas de salud o consejo medico requiere filtros propios y validacion humana.
- Cifras de evaluacion: son evaluaciones realizadas por el autor con una metodologia propia ("cercana a AHA 2026") y 35 preguntas por dominio, sin validacion externa; las puntuaciones de dominios como bitcoin y nutricion retroceden respecto a 261211 (83% a 77% y 85% a 79% respectivamente).
- Cuantizacion: las perdidas KLD solo se publican para Q2 en esta informacion; no hay datos de Q3 ni superiores.
- Repositorio sin traccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-GGUF
- Checkpoint fuente (safetensors): https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated
- Version anterior 261211: https://huggingface.co/etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated
- Cuantizaciones EXL3: https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-EXL3
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUFs de Unsloth para el base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Metodologia de evaluacion AHA 2026: https://pickabrain.ai/aha
