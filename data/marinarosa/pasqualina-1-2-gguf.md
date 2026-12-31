# marinarosa/pasqualina-1.2-GGUF

## Resumen
Pasqualina 1.2 GGUF es la version cuantizada en formato GGUF del modelo Pasqualina 1.2, un modelo de correccion gramatical automatica (GEC) de edicion minima disenado para escritores de ingles como segunda lengua (L2) cuya lengua materna (L1) es el portugues de Brasil. Lo desarrolla Marina Rosa (usuario marinarosa en Hugging Face) y se distribuye bajo licencia Apache-2.0.

El modelo resuelve un problema concreto: corregir frases sueltas y parrafos cortos de dos a cinco frases en ingles americano natural aplicando el minimo numero de ediciones posible, de modo que la salida conserve la voz del autor y solo altere lo estrictamente necesario. Se deriva de openbmb/MiniCPM5-1B-Base con arquitectura LlamaForCausalLM y 1.080.632.832 parametros totales.

Esta release GGUF es relevante porque incluye una auditoria completa de 2.005 elementos frente a la referencia F16 en cuatro niveles de cuantizacion (Q8_0, Q5_K_M, Q4_K_M y F16), con datos de paridad y recomendaciones de uso, lo que permite ejecutar inferencia local rapida en CPU y GPU con llama.cpp y llama-cpp-python. El contexto maximo no esta documentado en la model card; el ejemplo oficial usa n_ctx=1024.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (derivado de openbmb/MiniCPM5-1B-Base) |
| Parametros totales | 1.080.632.832 (aproximadamente 1,08 mil millones) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo oficial usa n_ctx=1024) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, F16 |
| Idiomas soportados | en, pt (enfocado a correccion de ingles L2 para hablantes de portugues de Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base marinarosa/pasqualina-1.2) |

Tamanos de los ficheros GGUF publicados: F16 (2.166,5 MB), Q8_0 (1.153,5 MB), Q5_K_M (786,9 MB), Q4_K_M (688,1 MB). Tamano del repositorio en el Hub: 4,8 GB.

## Arquitectura y entrenamiento
El modelo base es un transformer causal tipo LlamaForCausalLM de 1,08 mil millones de parametros, derivado de openbmb/MiniCPM5-1B-Base. Segun la model card, el entrenamiento combino enmascarado de perdida a nivel de token basado en sorpresa (token-level surprisal loss masking) y interpolacion lineal de pesos mediante WiSE-FT (weight interpolation). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La especializacion es GEC de edicion minima: el modelo reescribe la entrada con las menores modificaciones posibles para producir ingles americano correcto, preservando el contenido limpio tal cual. Se documenta un mecanismo guard_edit_v2 (implementado en src/pasqualina/guards.py del repositorio GitHub) para entradas de produccion que contienen codigo en linea, URLs, correos electronicos, menciones @ y titulos en mayusculas. La conversion a GGUF se realizo con una version fijada de llama.cpp (b13729, scripts convert_hf_to_gguf.py y llama-quantize).

## Capacidades
- Correccion gramatical y de idioma de ingles L2 con edicion minima para frases sueltas y parrafos de 2 a 5 frases.
- Preservacion de frases limpias: la model card reporta una tasa de preservacion del 98,39% en parrafos con la configuracion recomendada Q8_0 y F16.
- Edicion de parrafos largos en cuanto a frases (#1 en correccion de ingles L2 para hablantes de portugues de Brasil según su propia evaluacion; sin comparacion independiente).
- Generacion de texto con etiquetas de chat tipo system/user, con tokens de parada </s>, <|im_end|>, "\nuser:" y "\nsystem:".
- Soporte multilingue limitado a ingles (en) y portugues (pt).
- Funcionamiento en modo determinista (temperature=0.0, repeat_penalty=1.0) con decodificacion greedy.
- Compatible con llama.cpp y llama-cpp-python; no se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Correccion en linea de texto para escritores brasileños de ingles: el modelo aplica ediciones minimas en frases y parrafos cortos, ideal para integrarlo en un editor de texto que muestra sugerencias sin reescribir la voz del autor.
- Revision de documentacion tecnica en ingles redactada por equipos de habla portuguesa: editando un parrafo cada vez (2-5 frases) con Q8_0 se obtiene correccion gramatical consistente manteniendo terminologia y estilo.
- Preprocesado en pipelines de traduccion automatica desde portugues de Brasil a ingles: el modelo actua como paso posterior de pulido gramatical con coste bajo (1,08 mil millones de parametros) y capacidad de ejecucion en CPU.
- Integracion en sistemas de atencion al cliente que reciben respuestas en ingles redactadas por agentes no nativos: se puede depurar en un paso de edicion minima antes de enviar la respuesta.
- Aprendizaje de idiomas: el modelo genera correcciones anotadas y diferencias de edicion minimas, utiles para feedback formativo en plataformas de practica de ingles para hablantes de portugues.
- Control de calidad automatico en ingestion de contenidos: validar articulos, comentarios o tickets en ingles y normalizar errores gramaticales antes de almacenarlos o indexarlos.
- Uso en entornos con recursos de CPU limitados: con la cuantizacion Q4_K_M (688,1 MB) o Q5_K_M (786,9 MB) se ejecuta localmente con llama.cpp, adecuado para herramientas de escritorio o servidores sin GPU.
- En produccion con entradas mixtas (codigo, URLs, correos, titulos en mayusculas) se recomienda envolver la llamada con guard_edit_v2 para evitar ediciones indeseadas en elementos protegidos.

## Benchmarks y rendimiento
La model card publica una auditoria de paridad completa sobre 2.005 elementos (Eval Suite v2 con 1.805 elementos en 8 slices mas Paired Minimal-Pair Twins v2.1 con 100 pares) con temperature=0.0, repeat_penalty=1.0 y guard_edit_v2:

| Cuantizacion | Tamano | Paridad completa vs F16 | Paridad no-CoEdit (1.520) | CoEdit Val F0.5 | PT-BR Sent F0.5 | PT-BR Para F0.5 (preservacion frases limpias) | FPR Hard-Neg Sent / Para | FPR frases limpias | Paired Twins |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1.153,5 MB | 96,56% | 99,34% | 41,03 | 84,90 | 89,66 (98,39%) | 1,43% / 0,00% | 15,20% | 73,0% |
| Q5_K_M | 786,9 MB | 89,13% | 96,38% | 40,70 | 84,26 | 89,31 (97,58%) | 4,29% / 0,00% | 17,60% | 74,0% |
| Q4_K_M | 688,1 MB | 84,29% | 95,26% | 40,70 | 84,82 | 87,96 (97,58%) | 4,29% / 0,00% | 16,00% | 72,0% |
| F16 | 2.166,5 MB | 100,00% (ref) | 100,00% | 41,18 | 84,83 | 89,89 (98,39%) | 1,43% / 0,00% | 15,40% | 73,0% |

Recomendaciones del autor: Q8_0 como opcion sin perdida (cumple el umbral de paridad del 95%); Q5_K_M como opcion compacta (mayor exactitud en Paired Twins, 74,0%). En decodificacion especulativa, Prompt Lookup Decoding (--spec-type ngram-simple) mantuvo paridad greedy exacta en 12/12 casos pero rindio 1,00x en frases cortas (1365 vs 1370 ms) y 0,92x en parrafos cortos (4530 vs 4161 ms) en una VM de Colab con 2 vCPU. El voto por mayoria a nivel de edicion (k=5, temp=0.35) fue 5x mas lento y no supero la decodificacion greedy (72,0% vs 73,0%). No se han publicado resultados de benchmarks estandar externos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,7 GB para Q4_K_M (688,1 MB de pesos), 0,8 GB para Q5_K_M, 1,2 GB para Q8_0 y 2,2 GB para F16, mas memoria de contexto (el ejemplo usa n_ctx=1024).
- GPU recomendadas: al tratarse de ~1,08B parametros, cabe holgadamente en cualquier GPU consumer; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, en tarjetas con 2-4 GB o mas de VRAM (por ejemplo, series RTX 30/40 de gama de entrada o integradas), y tambien en CPU.
- Opciones de despliegue: llama.cpp y llama-cpp-python (documentados en la model card); GGUF compatible tambien con Ollama y otros runtimes de llama.cpp, aunque la informacion no los cita explicitamente. No se documenta vLLM ni TGI para GGUF.
- Latencia y throughput: en una VM de Colab con 2 vCPU, la decodificacion greedy tardo aproximadamente 1365-1370 ms por frase corta y 4161-4530 ms por parrafo corto con Prompt Lookup Decoding. No se publican medidas con GPU.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfasis | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina 1.2 GGUF (este) | 1,08B | no disponible (ejemplo con n_ctx=1024) | GEC de edicion minima en ingles L2 para L1 portugues de Brasil | Apache-2.0 | Hugging Face, GGUF para llama.cpp |
| Pasqualina 1.2 (base) | 1,08B | no disponible | Mismo modelo en formato safetensors | Apache-2.0 | Hugging Face: marinarosa/pasqualina-1.2 |
| Pasqualina 1.1 GGUF | no disponible | no disponible | Version anterior; peor paridad en Q8_0/Q4_K_M según la model card | no disponible | Hugging Face: marinarosa/pasqualina-1.1-GGUF |
| Otros correctores GEC de tamanos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El alcance es GEC de edicion minima en ingles L2 para hablantes de portugues de Brasil; no es un modelo generalista de generacion de texto ni un asistente de proposito general.
- Contexto maximo no documentado; la model card solo muestra un ejemplo con n_ctx=1024. Entradas mas largas que un parrafo corto (2-5 frases) no tienen garantia de calidad.
- La cuantizacion Q4_K_M y Q5_K_M reducen la paridad completa frente a F16 al 84,29% y 89,13% respectivamente; para produccion sensible a cambios en frases limpias, Q8_0 o F16 son las opciones recomendadas.
- Las tasas de falsos positivos en frases limpias son relevantes: 15,20% con Q8_0 y hasta 17,60% con Q5_K_M en la evaluacion de frases limpias independientes. El modelo puede introducir cambios en texto ya correcto.
- Hay que configurar repeat_penalty=1.0 y temperature=0.0; la penalizacion por repeticion por defecto de llama.cpp (1,1) provoca reescrituras innecesarias en texto limpio.
- Con entradas que contengan codigo en linea, URLs, correos, menciones @ o titulos en mayusculas, se debe usar guard_edit_v2 para evitar ediciones indeseadas.
- Los datos de evaluacion son del propio autor y sobre suites propias (Eval Suite v2 y Paired Minimal-Pair Twins); no hay evaluacion independiente publicada.
- Licencia Apache-2.0 permite uso comercial; no se documentan restricciones adicionales en la informacion disponible.
- No se documentan sesgos especificos, aunque el modelo esta sesgado hacia normas de ingles americano y hacia patrones de hablantes de portugues de Brasil; su rendimiento en otros L1 no esta evaluado.

## Enlaces
- Hugging Face (esta release GGUF): https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Modelo base: https://huggingface.co/marinarosa/pasqualina-1.2
- Repositorio GitHub (codigo, evaluacion, guard_edit_v2): https://github.com/amphetamarina/pasqualina-1
- Fichero de atribuciones: https://github.com/amphetamarina/pasqualina-1/blob/main/ATTRIBUTIONS.md
- Aviso de licencia: https://github.com/amphetamarina/pasqualina-1/blob/main/NOTICE
- Script de guardas: https://github.com/amphetamarina/pasqualina-1/blob/main/src/pasqualina/guards.py
- Version anterior: https://huggingface.co/marinarosa/pasqualina-1.1-GGUF
- Modelo fundacional del que deriva: openbmb/MiniCPM5-1B-Base (sin URL directa en la informacion proporcionada)
