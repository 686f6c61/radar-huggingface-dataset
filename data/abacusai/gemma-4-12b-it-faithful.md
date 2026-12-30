# abacusai/gemma-4-12B-it-faithful

## Resumen

`abacusai/gemma-4-12B-it-faithful` es un modelo de 12B de parametros publicado por Abacus.AI el 19 de diciembre de 2026, obtenido a partir de `google/gemma-4-12B-it` mediante la aplicacion de un DIAL (Dynamic Inference-Time Activation Levels). Un DIAL es un fichero de niveles de activacion de apenas 3,0 MB que modifica el comportamiento del modelo sin necesidad de un fine-tune completo, de un adaptador LoRA ni de un system prompt; en esta publicacion, el efecto del DIAL ya esta fusionado en los pesos, de modo que el modelo se usa exactamente igual que el base.

El problema que ataca es la fidelidad de los resumenes: el modelo base tiende a introducir datos, cifras o causas que no aparecen en el documento fuente. Segun las mediciones del autor, la tasa de alucinacion con HHEM-2.1-Open sobre el conjunto publico de 1.006 documentos de Vectara baja del 3,68 % al 0,50 % (de 5 resumenes marcados en 1.006), manteniendo una tasa de respuesta del 100 % y una puntuacion IFEval de 89,1 frente a 88,9 del base.

Es relevante ahora porque demuestra un mecanismo de ajuste de comportamiento mucho mas barato que un fine-tuning (menos de 1 % del peso en un parche de activaciones) que reduce a la practica la tasa de alucinacion en tareas de resumen documental, un cuello de botella habitual en pipelines de RAG y de resumen de informes largos. Los pesos se distribuyen en safetensors (24,0 GB a bf16) con builds GGUF separados para llama.cpp, Ollama y LM Studio, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 4 (`gemma4_unified`); modificacion de activaciones via DIAL aplicada a `google/gemma-4-12B-it` |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (no es MoE en la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita en la ficha; el autor menciona inferencia a 32K de contexto en las tablas de memoria GGUF |
| Tipos de cuantizacion | bf16 (pesos originales); GGUF en IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0; projector multimodal en F32; importance matrix (imatrix) publicada |
| Idiomas soportados | No disponibles en los metadatos del Hub ni en la model card |
| Licencia | Apache 2.0 (con NOTICE de ficheros modificados y sujeta a la politica de usos prohibidos de Gemma) |
| Formato de pesos | safetensors (repo principal, 24,0 GB); GGUF en repositorio separado |
| Pipeline declarado | summarization |
| DIAL aplicado | Niveles de activacion fusionados en `mlp.down_proj` de las capas de texto; fichero original de 3,0 MB |
| Precision recomendada | bf16 |
| Modo thinking | Por defecto desactivado; todos los numeros publicados se miden con thinking off |

## Arquitectura y entrenamiento

El modelo es una adaptacion de `google/gemma-4-12B-it`, un transformer multimodal de la familia Gemma 4 (tag `gemma4_unified`) que admite entrada de texto e imagen mediante un proyector multimodal (`mmproj` en los builds GGUF). Sobre esa base, Abacus.AI aplica un DIAL: un conjunto de niveles de activacion, de 3,0 MB, que reescala los pesos `mlp.down_proj` de las capas de texto y no altera ninguna otra parte del modelo. El resultado se fusiona en los pesos publicados, por lo que el usuario carga un unico safetensors o GGUF y no necesita cargar ningun artefacto adicional.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO en la model card proporcionada; el procedimiento de optimizacion de los niveles de activacion del DIAL tampoco se detalla. La innovacion tecnica destacable es precisamente el mecanismo DIAL: un ajuste en inferencia que modifica el comportamiento del modelo (aqui, la adherencia del resumen al texto fuente) sin fine-tune, sin adaptadores y sin system prompt, y que conserva la tasa de respuesta y el rendimiento en instrucciones (IFEval 88,9 → 89,1).

## Capacidades

- Generacion de texto y resumen documental, con enfasis declarado en fidelidad al documento fuente: sin hechos externos ni cifras, nombres o causas inventados.
- Resumen de documentos largos: el autor reporta una tasa HHEM del 1,0 % en sus propios articulos largos, frente al 4,6 % del modelo base.
- Capacidad multimodal: la card indica soporte de imagenes mediante el proyector `mmproj` (formato GGUF) y la clase `AutoModelForMultimodalLM`.
- Seguimiento de instrucciones: IFEval de 89,1 frente a 88,9 del base, es decir, sin degradacion.
- Modo thinking integrado en la plantilla de chat, desactivable con `enable_thinking=False`; la configuracion de referencia de todos los resultados es thinking off.
- Decodificacion determinista (greedy, `do_sample=False`, temperatura 0) como ajuste recomendado para resumenes reproductibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible; los idiomas no se listan en los metadatos.

## Casos de uso

- Resumen de documentacion juridica o regulatoria en pipelines de compliance: el modelo puede condensar contratos o normativas largas sin introducir cifras ni clausulas inexistentes, que es el fallo critico en este dominio; la tasa HHEM del 0,50 % en el conjunto publico de Vectara respalda esta eleccion frente al base.
- Generacion de resumenes en un pipeline RAG: tras la recuperacion de fragmentos, el modelo resume solo el contexto recuperado, reduciendo las alucinaciones por contaminacion con conocimiento parametrico.
- Resumen de articulos tecnicos o informes largos: el autor mide una caida del 4,6 % al 1,0 % de tasa HHEM en articulos propios, lo que lo hace adecuado para boletines o revisiones periodicas de documentacion.
- Extraccion de puntos clave en centros de documentacion y bibliotecas: con decodificacion greedy y thinking off se obtienen salidas reproducibles, requisito habitual en flujos auditables.
- Integracion como paso de post-procesado en un pipeline de CI/CD de documentacion: el modelo puede integrarse via vLLM o llama.cpp para generar resumenes de changelogs o PRs sin inventar commits ni numeros de version.
- Transcripcion resumida de informes con imagenes (graficos o capturas): con el proyector multimodal, el modelo admite entradas mixtas texto-imagen y puede resumir informes que incluyan figuras, manteniendo la adherencia declarada al material fuente.
- Evaluacion automatizada de fidelidad en investigacion: como punto de comparacion para estudiar el efecto de tecnicas de ajuste de activaciones en modelos de 12B, ya que el autor publica tambien el base sin modificar en el mismo nivel de cuantizacion.

## Benchmarks y rendimiento

Resultados publicados por el autor (Vectara, 1.006 documentos publicos, prompt actual de Vectara, greedy, thinking off):

| Metrica | Base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Tasa de alucinacion HHEM-2.1-Open (umbral 0,5; menor es mejor) | 3,68 % | 0,50 % | −3,18 puntos |
| Resumenes con error real, juez 1 (menor es mejor) | 20,3 % | 7,0 % | −13,3 puntos |
| Resumenes con error real, juez 2 (menor es mejor) | 10,6 % | 6,7 % | −4,0 puntos |
| Tasa HHEM en articulos largos propios (menor es mejor) | 4,60 % | 1,00 % | −3,60 puntos |
| Tasa de respuesta | 100 % | 100 % | sin cambio |
| IFEval | 88,9 | 89,1 | +0,2 |
| Resumenes marcados | — | 5 de 1.006 | — |

Intervalos de confianza del 95 % reportados para la tasa HHEM: 3,68 % [2,49; 4,97] → 0,50 % [0,10; 0,99]. El autor advierte que no son entradas de leaderboard: Vectara usa un scorer comercial distinto (HHEM-2.3) sobre documentos privados y no ha evaluado este modelo, por lo que sus numeros no son directamente comparables. El modelo se sirvio con SGLang; el comando de vLLM sugerido no es la configuracion medida.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 24 GB de pesos, lo que exige GPU de 24 GB o mas (RTX 4090 de 24 GB queda al limite; recomendables A100 40/80 GB, H100 o L40S para dejar margen para el KV cache y el proyector multimodal).
- Cuantizacion GGUF y memoria GPU a 32K de contexto, segun la tabla del autor:
  - IQ4_XS: 6,64 GB de fichero, 7,8 GiB de memoria.
  - Q4_K_M: 7,38 GB de fichero, 8,5 GiB de memoria.
  - Q5_K_M: 8,55 GB de fichero, 9,6 GiB de memoria.
  - Q6_K: 9,79 GB de fichero, 10,7 GiB de memoria.
  - Q8_0: 12,67 GB de fichero, 13,4 GiB de memoria.
  - `imatrix.gguf`: 0,01 GB; `mmproj-gemma-4-12B-it-faithful-F32.gguf`: 0,21 GB.
- Cabe en GPU de consumo: si, desde 8 GB en Q4_K_M o IQ4_XS para 32K de contexto (por ejemplo, RTX 3080/4070 en 10-12 GB, RTX 4080/4090 en 16-24 GB con cuantizaciones mayores o bf16 al limite).
- Opciones de despliegue: transformers con `AutoProcessor` y `AutoModelForMultimodalLM` (bf16, `device_map="auto"`); vLLM (`vllm serve ... --dtype bfloat16`); llama.cpp (`llama-server -hf ... --jinja -c 32768 --temp 0`); Ollama (`ollama run hf.co/abacusai/gemma-4-12B-it-faithful-GGUF:Q4_K_M`); LM Studio; SGLang fue el servidor usado en las mediciones del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abacusai/gemma-4-12B-it-faithful` | ~12B | 32K mencionado en tablas GGUF | HHEM 0,50 %; IFEval 89,1 | Apache 2.0 | safetensors + GGUF |
| `google/gemma-4-12B-it` (base) | ~12B | 32K mencionado en tablas GGUF | HHEM 3,68 %; IFEval 88,9 | Apache 2.0 | safetensors + GGUF (repo del autor) |
| `abacusai/gemma-4-12B-it-GGUF` | ~12B | 32K | Base sin modificar, mismo nivel de cuantizacion | Apache 2.0 | GGUF |
| Otros modelos de resumen de ~12B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es con el propio base: misma arquitectura, mismos parametros, mismo contexto y misma licencia, con una reduccion de la tasa de alucinacion de 3,68 % a 0,50 % a costa de un cambio en `mlp.down_proj` de las capas de texto. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados son ejecuciones propias del autor, no entradas de leaderboard; el leaderboard oficial de Vectara usa un scorer comercial (HHEM-2.3) sobre documentos privados y no ha evaluado este modelo, por lo que las cifras no son comparables con las del ranking publico.
- La medicion se realizo con SGLang; el comando de vLLM sugerido no es la configuracion medida y podria no reproducir exactamente el comportamiento.
- Todos los numeros de fidelidad corresponden a thinking off y decodificacion greedy; activar thinking o cambiar la temperatura puede alterar la tasa de alucinacion.
- El modelo ha sido modificado respecto a `google/gemma-4-12B-it` (pesos `mlp.down_proj` reescalados); no esta avalado por Google y su uso queda sujeto a la politica de usos prohibidos de Gemma referenciada en la model card del base.
- Licencia Apache 2.0 con obligacion de notificar ficheros modificados (seccion 4b); revisar `LICENSE` y `NOTICE` antes de redistribuir.
- Idioma y cobertura: los idiomas soportados no estan declarados; el comportamiento en idiomas distintos del ingles no esta verificado.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; al heredar la base, los sesgos de la familia Gemma no se mitigan con este ajuste.
- Riesgo de alucinacion residual: la tasa HHEM de 0,50 % no es cero; en 1.006 documentos quedan 5 resumenes marcados y entre el 6,7 % y el 7,0 % con error detectado por jueces independientes.
- No hay informacion sobre soporte de tool calling, capacidades de agente, latencia o throughput; no asumir estas funciones sin validacion previa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/gemma-4-12B-it-faithful
- GGUF del modelo: https://huggingface.co/abacusai/gemma-4-12B-it-faithful-GGUF
- GGUF del base sin modificar: https://huggingface.co/abacusai/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Perfil del autor: https://huggingface.co/abacusai
- Web de Abacus.AI: https://abacus.ai
