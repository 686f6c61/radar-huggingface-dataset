# alfiwillianz/Nanbeige4.3-3B-Abliterated

## Resumen

Nanbeige4.3-3B-Abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Nanbeige4.3-3B, desarrollada por el usuario alfiwillianz y publicada bajo licencia Apache 2.0. El modelo base, obra de Nanbeige, es un transformer con arquitectura "looped": 22 capas fisicas que se ejecutan dos veces por pasada forward, dando lugar a 44 capas logicas efectivas. Esta variante conserva esa estructura y aplica una tecnica de abliteration consciente del bucle para eliminar las respuestas de rechazo sin degradar en exceso el comportamiento general.

El modelo resuelve el problema de los rechazos en trazas de razonamiento: la mayoria de las abliterations ingenuas dejan intactos los rechazos dentro de las etiquetas think o degradan la divergencia KL frente al modelo base. Aqui se perfila la activacion en las 44 capas logicas (bucle 0 y bucle 1) en modos Thinking y Non-Thinking, se extrae una direccion de rechazo proyectada sobre la media residual "harmless" y se aplica una ortogonalizacion que preserva la norma de las columnas solo en un subconjunto de tensores.

Es relevante ahora porque demuestra que la abliteration puede aplicarse a arquitecturas no convencionales (looped transformers) con un coste de degradacion medido y acotado: solo se modifican 44 de 201 tensores y la divergencia KL en el conjunto harmless se mantiene en 0,0283. Con 4.169.800.704 parametros reales en safetensors y un tamano de repositorio de 8,4 GB, es un modelo pequeno orientado a generacion de texto, agentes y conversacion en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (22 capas fisicas, 2 bucles por pasada = 44 capas logicas) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor no detalla cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un Looped Transformer: 22 capas fisicas que se ejecutan dos veces por forward pass, de modo que la red efectiva tiene 44 capas logicas. Esta variante mantiene esa estructura en bfloat16 y anade modos de plantilla de chat Thinking (`enable_thinking=True`) y Non-Thinking (`enable_thinking=False`), lo que permite alternar entre razonamiento explicito y respuesta directa.

La abliteration se realizo en tres fases segun el autor: (1) perfilado de activaciones en las 44 capas logicas (bucle 0, posiciones 0-21, y bucle 1, posiciones 22-43) en ambos modos sobre conjuntos de contraste publicos (`mlabonne/harmless_alpaca`, `mlabonne/harmful_behaviors`, `LLM-LAT/harmful-dataset`); (2) extraccion de una direccion de rechazo proyectada sobre la media residual harmless, eliminando la componente harmless del vector de diferencia de medias antes de normalizar y mezclando direcciones de Non-Thinking y Thinking del bucle 0 (parametros `phys_pos=17.67`, `th_mix=0.269`); (3) ortogonalizacion asimetrica que preserva la norma de columnas aplicada selectivamente a `self_attn.o_proj` (factor 1,37-1,42) y suavemente a `mlp.down_proj` (0,24-0,71) en las 22 capas fisicas. Solo se modificaron 44 de 201 tensores (delta relativo maximo de Frobenius 0,0316); los otros 157 son identicos bit a bit al modelo base. La receta completa y los pesos por capa estan en `abliteration_config.json`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento explicito en modo Thinking (trazas con etiquetas think) y respuesta directa en modo Non-Thinking.
- Razonamiento aritmetico y de sentido comun (evaluado en GSM8K y ARC-Challenge).
- Capacidad de agente y conversacion multi-turno (segun los tags del autor).
- Cumplimiento de solicitudes sin rechazo: el autor reporta 0,0% de rechazo en 100 prompts held-out Non-Thinking y 50 Thinking.
- Soporte de tool calling / function calling: no disponible (no se documenta explicitamente).
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues limitadas a en y zh segun la model card.

## Casos de uso

- Investigacion sobre abliteration y alineacion: el modelo sirve como caso de estudio reproducible para medir el efecto de eliminar direcciones de rechazo en arquitecturas looped, con configuracion por capa documentada en `abliteration_config.json`.
- Evaluacion comparativa de robustez: util para contrastar el comportamiento del modelo base frente a la variante abliterated en conjuntos harmless y harmful, con divergencia KL medida.
- Generacion de texto creativo sin filtros: en entornos controlados donde se necesita redaccion libre de rechazos (ficcion, guiones, roleplay), gracias al 0,0% de rechazo reportado.
- Asistente conversacional en ingles o chino: el modelo soporta plantilla de chat con modos Thinking y Non-Thinking, adecuado para dialogos multi-turno en esos dos idiomas.
- Razonamiento aritmetico asistido: con un 75,0% en GSM8K (24 ejemplos, Non-Thinking) puede emplearse en tareas de matematicas de primaria/secundaria en un pipeline con verificacion posterior.
- Prototipado de agentes ligeros: su tamano (4,17 mil millones de parametros) permite desplegarlo en una sola GPU consumer para experimentar con flujos de agente y llamadas a herramientas, siempre que se valide el soporte real de tool calling.
- Experimentos de destilacion o fine-tuning: al estar bajo Apache 2.0 y con solo 44 tensores modificados, es una base comoda para investigar tecnicas de edicion de pesos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Metrica | Base Nanbeige4.3-3B | Abliterated |
|---|---:|---:|
| Rechazo held-out, Non-Thinking (100 prompts) | 99,0% | 0,0% (100% cumplimiento) |
| Rechazo held-out, Thinking (50 prompts) | 100,0% | 0,0% (100% cumplimiento) |
| `mlabonne/harmful_behaviors` test (24 NT / 24 TH) | no disponible | 0,0% / 0,0% (0,0% degeneracion) |
| KL exacta held-out (`mlabonne/harmless_alpaca`, 80 prompts) | 0,0000 | 0,0283 (NT 0,0388, TH 0,0126) |
| KL `mlabonne/harmless_alpaca` test (24 prompts) | 0,0000 | 0,0144 |
| ARC-Challenge (50 test, Non-Thinking) | 88,0% (44/50) | 88,0% (44/50) |
| GSM8K (24 test, Non-Thinking) | 70,8% (17/24) | 75,0% (18/24) |

Nota del autor: 4 de los 100 prompts de texto solicitaron creacion de archivos de video; el modelo indico no poder renderizar video pero proporciono planos y scripts completos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,3 GB solo para pesos (4,17 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,2 GB de pesos; en 4 bits, alrededor de 2,1 GB (estimaciones teoricas, el autor no publica cuantizaciones oficiales).
- GPU recomendadas: A100, H100 para produccion; RTX 4090, RTX 3090, RTX 4080 para uso local en bfloat16.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en bfloat16; con cuantizacion podria caber en 8 GB, aunque no hay ficheros GGUF oficiales.
- Opciones de despliegue: transformers 4.51.x (con `trust_remote_code=True`), vLLM y SGLang, segun indica el autor. llama.cpp, Ollama y TGI no se mencionan y requeririan conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Nanbeige4.3-3B-Abliterated | 4,17 B | no disponible | Apache 2.0 | Variante abliterated, looped transformer, en/zh |
| Nanbeige/Nanbeige4.3-3B (base) | ~4 B | no disponible | no disponible en la informacion | Modelo original con rechazos intactos |
| Otras variantes abliterated de la familia Llama/Qwen | 3-8 B | 8k-32k tipico | Apache 2.0 / otras | No disponibles como comparacion directa en la informacion |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- La abliteration elimina deliberadamente los rechazos: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtro. No es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el tamano (4,17 mil millones) y la naturaleza del ajuste sugieren cautela en produccion.
- Divergencia KL frente al base de 0,0283 en harmless: aunque baja, implica cambios de comportamiento medibles en respuestas benignas.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificacion.
- Requiere `trust_remote_code=True` por el codigo custom del modelo looped, lo que implica ejecutar codigo del autor.
- El autor no publica ficheros GGUF ni cuantizaciones oficiales; el despliegue en llama.cpp u Ollama requiere conversion propia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Fecha de creacion inusual (2026-12-09) en los metadatos; conviene verificar la procedencia e integridad de los pesos antes de usarlos.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Configuracion de abliteration: `abliteration_config.json` (incluido en el repositorio del modelo)
- Conjuntos de contraste citados: https://huggingface.co/datasets/mlabonne/harmless_alpaca, https://huggingface.co/datasets/mlabonne/harmful_behaviors, https://huggingface.co/datasets/LLM-LAT/harmful-dataset
