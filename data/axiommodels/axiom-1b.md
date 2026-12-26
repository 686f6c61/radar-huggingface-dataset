# AxiomModels/Axiom-1B

## Resumen
Axiom-1B es un modelo de lenguaje conversacional de 1.000 millones de parametros (997.545.984 exactos) desarrollado por AxiomModels, entrenado desde cero sobre un modelo base propio denominado Research502-1B. Emplea la arquitectura `LlamaForCausalLM` con atencion GQA y tokenizer BPE propio de 32.768 tokens, y se distribuye bajo licencia Apache-2.0 en safetensors F16 y en cuantizaciones GGUF para llama.cpp y Ollama. Su ventana de contexto es de 2.048 tokens.

Su relevancia radica en la eficiencia del entrenamiento: la model card afirma que el preentrenamiento consumio 99,93B tokens, aproximadamente 90 veces menos texto que el visto por Llama-3.2-1B, y aun asi obtiene una media superior en el conjunto Core-9 (55,47 frente a 52,92) y en GSM8K 8-shot (34,25 frente a 9,25), siempre segun la evaluacion del propio autor. Incluye soporte nativo de tool calling con etiquetas `tool_call`/`tool_response`, y la model card reporta un 96,5% de JSON valido contra esquema y un 84,9% de seleccion exacta de herramienta.

El modelo esta etiquetado como de ejecucion en dispositivo (on-device): el GGUF Q4_K_M ocupa 654.606.208 bytes (unos 655 MB), lo que permite inferencia en moviles o portatiles con GPU de gama media. La ventana de contexto de 2.048 tokens es una limitacion importante que lo sitúa en tareas de chat corto y llamadas a herramientas, no en documentos largos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM`, transformer decoder-only, 21 capas, hidden size 2048, MLP SwiGLU 5504, GQA (16 heads query, 4 KV, head dim 128), RoPE con theta 10.000 sin escalado, embeddings tied |
| Parametros totales | 997.545.984 (aprox. 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt + respuesta) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0; F16 en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (F16, 1.995.113.712 bytes) y GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura `LlamaForCausalLM` clasica de 21 capas con dimencion oculta 2048, MLP SwiGLU con tamano intermedio 5504 y atencion de grupo (GQA) con 16 cabezas de consulta y 4 de clave/valor (dimension de cabeza 128). La codificacion posicional usa RoPE con theta = 10.000 y sin escalado, lo que encaja con la ventana nativa de 2.048 tokens. Los embeddings de entrada y salida estan atados y el tokenizer es un BPE propietario de 32.768 tokens.

El preentrenamiento del modelo base (Research502-1B) consumio 99,93B tokens segun informa el autor. La version publicada corresponde al checkpoint `axiom-100b-v7-dpo9-blend0.7`, nombre que sugiere una fase de ajuste con DPO y un blend posterior. Los detalles de composicion del dataset, numero de pasos de SFT o de RLHF no estan disponibles en la informacion proporcionada. La model card tambien menciona que el chat template se valido contra el formateador de entrenamiento en 5.435 comprobaciones con 0 fallos, y que las etiquetas de tool calling (`tool_call`, `tool_response`) forman parte del vocabulario especial (ids 32715-32718).

## Capacidades
- Generacion de texto conversacional en ingles con formato de chat (`im_start`/`im_end`).
- Tool calling / function calling nativo: emite bloques `tool_call` con `name` y `arguments` en JSON y consume resultados desde turnos `tool`.
- Razonamiento matematico basico: la model card reporta GSM8K 39,5 en modo chat zero-shot y 34,25 en 8-shot.
- Seguimiento de instrucciones medido con IFEval (prompt-level strict 53,5) y 0 rechazos sobre 400 prompts benignos.
- Capacidad declarada de mantener el formato JSON valido en llamadas a herramienta (96,5% segun el autor).
- No dispone de vision, audio ni modo de razonamiento explicito documentado.
- Cobertura multilingue limitada al ingles.

## Casos de uso
- Agentes conversacionales de bolsillo: el modelo cabe en 655 MB con Q4_K_M y ejecuta tool calling con 96,5% de JSON valido, lo que permite integrarlo en asistentes en movil o portatil sin conexion.
- Automatizacion de llamadas a APIs internas: con greedy decoding y `repetition_penalty=1.0`, la model card reporta 84,9% de seleccion exacta de herramienta, suficiente para flujos con validacion posterior por esquema.
- Chatbot de atencion al cliente con turnos cortos: la ventana de 2.048 tokens permitiendo recortar turnos antiguos manteniendo el bloque de sistema y herramientas encaja en conversaciones transaccionales breves.
- Evaluacion de infraestructura de inferencia local: util como modelo de referencia para benchmarkear llama.cpp, Ollama o TGI en hardware modesto gracias a los ficheros GGUF publicados con hashes SHA-256 y KLD medido frente a F16.
- Generacion de respuestas JSON estaticas en pipelines ligeros: el modelo puede formatear salidas estructuradas con prompt guiado, con penalizacion 1.0 y temperatura baja o greedy.
- Clasificacion y extraccion de informacion en entornos aislados: por su tamano y licencia Apache-2.0 es viable embeberlo en dispositivos edge sin acceso a la nube, aunque limitado a ingles y a textos cortos.
- Prototipado rapido de asistentes con historial multiturno: la plantilla de chat integrada en los GGUF y el stop en `im_end`/`</s>` simplifican la integracion en demos de producto.

## Benchmarks y rendimiento
La model card publica los siguientes resultados (evaluacion del propio autor; Core-9 es una media propia de 9 benchmarks que no se detalla en la informacion disponible):

| Tarea / metrica | Axiom-1B | Llama-3.2-1B (checkpoint base publico) |
|---|---|---|
| Core-9 average | 55,47 | 52,92 |
| GSM8K 8-shot | 34,25 | 9,25 |
| GSM8K chat zero-shot | 39,5 | no disponible |
| IFEval prompt-level strict | 53,5 | no disponible |
| Tool calls: JSON valido contra esquema | 96,5% | no disponible |
| Tool calls: recall de llamada | 99,4% | no disponible |
| Tool calls: falsas llamadas | 0% | no disponible |
| Tool calls: seleccion exacta | 84,9% | no disponible |
| Rechazos sobre 400 prompts benignos | 0 | no disponible |
| Refusals en 9 prompts dañinos (prec. completa, 9/9 runs) | 9/9 | no disponible |

Fidelidad de las cuantizaciones GGUF frente a F16:

| Fichero | Tamano (bytes) | Mean KLD vs F16 | Mismo token top-1 |
|---|---|---|---|
| `axiom-1b-q4_k_m.gguf` | 654.606.208 | 0,0236 | 94,9% |
| `axiom-1b-q5_k_m.gguf` | 747.749.248 | 0,0114 | 96,2% |
| `axiom-1b-q6_k.gguf` | 877.227.904 | 0,0062 | 97,4% |
| `axiom-1b-q8_0.gguf` | 1.061.470.080 | 0,0010 | 98,8% |

Con el fichero F16 convertido a GGUF, la salida greedy coincidio con la del modelo en transformers en 16 de 16 prompts de referencia, segun la model card.

## Requisitos de hardware
- VRAM estimada en F16: aproximadamente 2 GB de pesos (1.995.113.712 bytes) mas la cache KV para 2.048 tokens; con Q4_K_M baja a unos 655 MB de pesos.
- GPU recomendadas: cualquier GPU consumer de 4 GB o mas (RTX 3050, RTX 4060, RTX 4090) ejecuta el modelo con holgura; en datacenter, A100/H100 lo ejecutan sobradamente pero estan muy sobradimensionadas para 1B.
- Cabe en GPU consumer y en dispositivos moviles: el Q4_K_M de 655 MB es el fichero recomendado para telefono o portatil sin GPU dedicada.
- Opciones de despliegue: transformers (libreria principal), llama.cpp (GGUF con plantilla de chat embebida y `add_bos_token = true`), Ollama y text-generation-inference / endpoints compatibles (segun los tags del Hub).
- Latencia y throughput: no se publican datos medidos en la informacion disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiom-1B | 997.545.984 | 2.048 tokens | Core-9 55,47; GSM8K 8-shot 34,25; IFEval 53,5 | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Llama-3.2-1B | 1.000 millones (aprox.) | no disponible en la informacion | Core-9 52,92; GSM8K 8-shot 9,25 (segun AxiomModels) | Llama 3.2 Community License | Meta / Hugging Face |
| Axiom-1B-Search-8K | mismo base 1B | 8.192 tokens | no disponible | no disponible | Hugging Face (AxiomModels) |

Los datos de Llama-3.2-1B provienen de la propia model card de Axiom-1B y se refieren al checkpoint base publico evaluado con el mismo scorer del autor, no a una comparacion independiente. No se han encontrado en la informacion disponible otros modelos comparables de 1B con tool calling nativo.

## Limitaciones y advertencias
- Ventana de contexto de solo 2.048 tokens (prompt mas respuesta): el propio autor recomienda recortar los turnos antiguos primero y conservar el turno de sistema/herramientas.
- Entrenado solo en ingles; no hay garantia de calidad en otros idiomas.
- Los benchmarks publicados son autoinformados por AxiomModels, incluida la media Core-9 cuya composicion no se detalla; deben interpretarse con cautela.
- Rendimiento de razonamiento y matematicas limitado: GSM8K 39,5 y IFEval 53,5 estan lejos de modelos de mayor tamano.
- Riesgo de alucinacion inherente a un modelo de 1B con solo 99,93B tokens de preentrenamiento; no se han publicado evaluaciones independientes de factualidad.
- El tool calling requiere devolver los resultados como JSON; un resultado en texto plano que empiece por `{` o `[` se interpreta como JSON, lo que puede provocar errores de parseo.
- Para llamadas a herramientas, JSON y extraccion se recomienda greedy o temperatura <= 0,3 con `repetition_penalty=1.0`; fuera de esos ajustes la fiabilidad del formato puede degradarse.
- Licencia Apache-2.0 sin restricciones comerciales adicionales, pero debe revisarse el fichero `NOTICE` del repositorio.
- El modelo tiene 0 descargas y 1 like en el Hub en la fecha de la ficha; es un lanzamiento muy reciente sin comunidad validada.
- La seguridad se ha evaluado con solo 9 prompts dañinos en 9 ejecuciones; no cubre un analisis exhaustivo de seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/AxiomModels/Axiom-1B
- Variante de contexto extendido y busqueda web: https://huggingface.co/AxiomModels/Axiom-1B-Search-8K
- Repositorio principal: https://github.com/AxiomModels/Axiom-1B
- Sitio del autor: https://axiommodels.com
- Articulo tecnico: https://axiommodels.com/blog/axiom-1b
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/AxiomModels/Axiom-1B
