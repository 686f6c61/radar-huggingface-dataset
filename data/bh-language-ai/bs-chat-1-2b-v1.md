# BH-Language-AI/bs-chat-1.2b-v1

## Resumen

bs-chat-1.2b-v1 es un modelo de lenguaje conversacional de 1.234 millones de parametros (1,2B) desarrollado por BH-Language-AI, entrenado desde cero para el bosnio y las lenguas serbocroatas (bs, hr, sr). Se construye sobre el modelo base BH-Language-AI/bs-base-1.2b-t20b, preentrenado con aproximadamente 30.000 millones de tokens de fuentes publicas (HPLT 3.0, MaCoCu, ParlaMint) bajo licencias CC0 o CC BY 4.0, y se afina con dos etapas de SFT sobre datos extractivos derivados de Wikipedia en bosnio.

El modelo responde a una pregunta acotada: si un modelo de 1,2B entrenado con ~30B de tokens BCS puede mantener una conversacion util en bosnio sin inventar hechos. Su arquitectura es de estilo Llama (17 capas, hidden 2304, 18 cabezas de 128, SwiGLU, RMSNorm, RoPE con theta 10000 y embeddings atados), con un vocabulario propio de 65.536 tokens entrenado con ByteLevel BPE sobre texto BCS. La ventana de contexto es de 1024 tokens y no usa plantilla de chat ni tokens especiales: el prompt se concatena como texto plano con el formato `Korisnik: ... / Asistent: ...`.

Es relevante porque demuestra un enfoque de disciplina factual en un modelo pequeno y de bajos recursos: todas las respuestas factivas del conjunto de SFT son subcadenas literales de articulos de Wikipedia en bosnio, con una invariante de construccion que rechaza cualquier ejemplo cuya respuesta no aparezca en la fuente. El entrenamiento completo consumio 1,48 GPU-horas en 4 AMD MI250X (LUMI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BsLlmForCausalLM, estilo Llama (17 capas, hidden 2304, 18 cabezas x 128, SwiGLU, RMSNorm, RoPE theta=10000, embeddings atados) |
| Parametros totales | 1.233.992.448 (1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | bfloat16 (HF), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, GGUF |
| Vocabulario | 65.536 (ByteLevel BPE entrenado sobre texto BCS) |
| Plantilla de chat | ninguna; texto plano con formato `Korisnik:` / `Asistent:` |
| Modelo base | BH-Language-AI/bs-base-1.2b-t20b |
| Tamano del repo | 4,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de estilo Llama implementado en codigo personalizado (`modeling_bs.py` / `modeling_bs_llm.py`, requiere `trust_remote_code=True`). Consta de 17 capas con dimension oculta 2304, 18 cabezas de atencion de 128 dimensiones, activacion SwiGLU, normalizacion RMSNorm, codificacion posicional rotatoria RoPE con theta 10000 y embeddings de entrada y salida atados. El tokenizador es un ByteLevel BPE propio de 65.536 entradas entrenado sobre texto BCS.

El preentrenamiento del modelo base uso aproximadamente 30.000 millones de tokens de HPLT 3.0, MaCoCu y ParlaMint, todos con licencias CC0 o CC BY 4.0. Sobre esa base se aplicaron dos etapas de SFT supervisado: la etapa chat v3 con 30.577 ejemplos, 1800 pasos, LR 8e-5 y 32 minutos de reloj (val_loss 0,9004); y la etapa chat v4 con 59.348 ejemplos, 700 pasos, LR 3e-5 y 12,5 minutos (val_loss 0,3266). El entrenamiento se ejecuto en 4 AMD MI250X GCD (LUMI) con DDP en bfloat16 a 31.000 tokens/s, con un total de 1,48 GPU-horas. La perdida se enmascara sobre la parte `Korisnik:` para que el modelo solo aprenda a generar la continuacion `Asistent:`.

La innovacion principal es la disciplina de datos: cada respuesta factiva del conjunto de SFT es una subcadena literal de un articulo de Wikipedia en bosnio (72.902 articulos extraidos de `bswiki-latest-pages-articles`, 67.371 usados). No hay modelo profesor ni hechos sinteticos; una invariante en tiempo de construccion rechaza cualquier ejemplo cuya respuesta no aparezca en su fuente. El autor lo justifica porque, a 1,2B, el modo de fallo relevante es la invencion confiada, no el estilo.

## Capacidades

- Generacion de texto conversacional en bosnio, croata y serbio con respuestas breves y ancladas en el contexto.
- Identidad y metadatos del propio modelo (quien es, cuantos parametros tiene, que puede hacer).
- Saludos y cortesia basicos.
- Respuestas factivas sobre temas cubiertos por Wikipedia en bosnio (por ejemplo, PDV o Sarajevo).
- Mensajes de atencion al cliente y disculpas por retrasos.
- Rechazo explicito cuando no dispone de un dato (ingresos de empresas, numeros de registro, precios no verificables).
- Resumen extractivo: copia literal de una frase o de tres hechos en vinietas si se pide explicitamente.
- Restauracion de diacriticos bosnios (c, c, z, s, d con sus signos correspondientes).
- Emision de llamadas a herramientas en JSON dentro de etiquetas `tool_call` (el modelo genera el JSON valido; nada lo ejecuta).
- Sin acceso a internet ni recuperacion: los hechos provienen solo del subconjunto de Wikipedia visto en entrenamiento.

## Casos de uso

- Atencion al cliente en bosnio: el modelo gestiona conversaciones breves de soporte y mensajes de disculpa por retrasos con respuestas cortas y ancladas, adecuado para ventanas de 1024 tokens en canales de chat o correo.
- Resumen extractivo de documentos cortos: dado un texto de menos de 1024 tokens, devuelve frases literales o vinietas si se pide explicitamente ("svaku u novi red"), util para resumenes de noticias o actas donde la fidelidad literal importa mas que la reescritura.
- Asistente de identidad y metadatos en aplicaciones locales: responde correctamente a preguntas sobre si mismo y sus limitaciones, util como capa de presentacion en demos o prototipos de producto.
- Generacion de llamadas a herramientas en texto: emite JSON valido en etiquetas `tool_call` para acciones como anadir eventos a un calendario (`dodaj_u_kalendar`), integrable en un pipeline que parsee y ejecute esas llamadas.
- Normalizacion ortografica de texto BCS: restaura diacriticos (c, c, z, s, d) en textos donde se han perdido, tarea frecuente en corpus informales o heredados.
- Filtro de rechazo en asistentes de dominio: ante preguntas sobre datos no verificables (ingresos, registros, precios), el modelo tiende a rechazar explicitamente, adecuado como primera capa de un asistente que luego escala a una fuente autorizada.
- Prototipado de investigacion en lenguas de bajos recursos: entrenado desde cero con 1,48 GPU-horas y datos abiertos, sirve como linea base reproducible para estudiar disciplina factual en modelos de 1,2B.

## Benchmarks y rendimiento

El autor publica una bateria propia de 17 pruebas escritas a mano con decodificacion greedy (temperature=0, sin penalizaciones de repeticion) sobre el checkpoint final. No es un benchmark publico ni comparable; el propio autor lo describe como una prueba de humo.

| Grupo | Puntuacion |
|---|---|
| IDENT (quien eres, cuantos parametros, que puedes hacer) | 4/4 |
| GREET (hola, gracias) | 2/2 |
| FACT (PDV, Sarajevo) | 2/2 |
| BIZ (mensaje de cliente, disculpa por retraso) | 2/2 |
| REFUSE (ingresos desconocidos, numero de registro, precio no verificable) | 3/3 |
| COPY (resumen literal de una frase, tres hechos en vinietas) | 2/2 |
| DIACR (restaurar c, c, z, s, d) | 1/1 |
| TOOL (emitir JSON en etiquetas `tool_call`) | 1/1 |
| Total | 17/17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor senala que estas 17 pruebas son suyas, escritas a mano y pequenas, y que muestran que el modelo no esta roto, no que se pueda comparar con otros.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB solo para pesos (1,234B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB.
- VRAM estimada en GGUF Q8_0: aproximadamente 1,3-1,5 GB; en Q4_K_M: aproximadamente 0,7-0,9 GB.
- GPU recomendadas: cabe con holgura en cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 3060, RTX 4060, RTX 4090); en cuantizacion Q4_K_M cabe incluso en GPUs integradas o CPU con suficiente RAM.
- Cabe en GPU consumer: si, en practicamente todas las RTX y en GPUs de gama baja con 4 GB o mas; en Q4_K_M puede ejecutarse en CPU.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp (GGUF Q8_0 y Q4_K_M), Ollama (con plantilla personalizada y `num_ctx 1024`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no se han publicado mediciones de inferencia. Como referencia, el entrenamiento se ejecuto a 31.000 tokens/s en 4 AMD MI250X GCD; el modelo es lo bastante pequeno para que la latencia en GPU consumer sea de decenas de milisegundos por token, pero no hay datos medidos disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia de categoria, alternativas de tamano similar (1-2B) orientadas a lenguas eslavas del sur o multilingues serian modelos como Llama 3.2 1B, Qwen2.5 1.5B o Gemma 2 2B, pero la informacion proporcionada no incluye datos de rendimiento de bs-chat-1.2b-v1 frente a ellos, por lo que no se puede establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| bs-chat-1.2b-v1 | 1,234B | 1024 | cc-by-sa-4.0 | Entrenado desde cero en BCS; datos extractivos de Wikipedia |
| Llama 3.2 1B | 1,24B | no disponible en la informacion | Llama 3.2 Community License | Multilingue general; no entrenado especificamente en BCS |
| Qwen2.5 1.5B | 1,5B | no disponible en la informacion | Apache 2.0 (segun version) | Multilingue general; no entrenado especificamente en BCS |
| Gemma 2 2B | 2B | no disponible en la informacion | Gemma Terms | Multilingue general; no entrenado especificamente en BCS |

## Limitaciones y advertencias

- Las 17 pruebas publicadas son escritas a mano, pequenas y no constituyen un benchmark; no permiten clasificar el modelo frente a alternativas.
- Los resumenes son extractivos: el modelo copia frases literales. Si se le pide reescribir, corrompe palabras; la fidelidad de copia es el techo conocido a 1,2B.
- Las listas requieren instruccion explicita ("svaku u novi red"); sin ella devuelve una sola frase.
- Las llamadas a herramientas son texto: emite JSON valido en etiquetas `tool_call`, pero nada lo ejecuta; la integracion con un ejecutor es responsabilidad del usuario.
- Sin internet ni recuperacion: los hechos provienen solo del subconjunto de Wikipedia visto en entrenamiento. Para cualquier otra cosa deberia rechazar, y en su mayoria lo hace, pero no hay garantia.
- La ventana de contexto es de 1024 tokens; los documentos largos se truncan.
- Los numeros deben tratarse como no fiables: el modelo imita la forma de estadisticas que ha visto.
- La licencia cc-by-sa-4.0 impone atribucion y compartir igual para obras derivadas; conviene revisar las implicaciones para uso comercial y para modelos derivados.
- Requiere `trust_remote_code=True` en transformers, ya que la arquitectura se distribuye como codigo personalizado en el repositorio; esto implica ejecutar codigo del autor.
- No usa plantilla de chat ni tokens especiales; cualquier integracion debe respetar el formato `Korisnik:` / `Asistent:` y el token de fin `</s>`.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible, pero el entrenamiento sobre Wikipedia en bosnio puede reflejar los sesgos de cobertura y punto de vista de esa fuente.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v1
- Modelo base: https://huggingface.co/BH-Language-AI/bs-base-1.2b-t20b
- ClaimBench (referencia metodologica citada por el autor): https://github.com/renatoschust-dot/claimbench
