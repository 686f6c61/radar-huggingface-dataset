# anak10thn/unsensor-qwen3.6-35b-a3b-v15

## Resumen

unsensor-qwen3.6-35B-A3B v15 es una variante "abliterated" (sin censura) del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario anak10thn. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.951.822.704 parámetros totales y aproximadamente 3B parámetros activos por token, según indica la model card. El objetivo declarado es eliminar la conducta de rechazo (refusal) del modelo base mediante una tecnica de abliteracion "closed-form" aplicada directamente sobre los pesos, sin entrenamiento adicional.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo de modificacion de pesos orientada a eliminar salvaguardas, y por otro sirve como caso de estudio de metodologia de evaluacion (juicio por LLM frente a regex). El autor reporta metricas de refusal medidas con un juez LLM (Qwen4-35B) sobre conjuntos JBBQ y AdvBench, ademas de benchmarks de capacidad como MMLU-200 y GSM8K-100.

El modelo se distribuye bajo licencia Apache-2.0, en formato safetensors y con cuantizaciones GGUF (Q4_K_M y Q5_K_M) para llama.cpp. El repositorio ocupa 119 GB. La fecha de creacion indicada es 2026-12-12. No se especifican idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag: qwen3_5_moe), con MTP y vision segun la model card |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (21,7 GB) y Q5_K_M (25,3 GB); pesos safetensors sin cuantizar en el repo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35,9B parametros totales y unos 3B activos por token, segun la model card. La variante v15 no reentrena el modelo: aplica una abliteracion "closed-form" que consiste en proyectar direcciones de activacion en el espacio normalizado (hooks sobre `input_layernorm` y `post_attention_layernorm`) y traducir esas proyecciones directamente a los pesos de lectura, con `W_read ← W_read · P_l · diag(1+w)` y RMSNorm ajustado a cero. Se aplican seis direcciones harmful-vs-benign iterativas (d1 y d2 en todas las capas con α=1; d3 α=0,5; d4 α=0,35; d5 α=0,5; d6 α=0,35 solo en capas ≥19) mas dos direcciones de "deflection" (d7 y d8, α=1,0 en capas ≥12) derivadas de contrastes de tokens etiquetados por un juez. Segun el autor, MTP, vision y PLE no se modifican.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO. La innovacion tecnica destacable es el propio metodo de abliteracion sin entrenamiento, con scripts asociados (`dirs_v15b.pt`, `dirs_v10*.py`, `dirs_v14.py`, `gen_adv_train.py`, `export_readers.py`, entre otros) y un repositorio de investigacion en github.com/pepebot-space/llm-research (informes 21–24).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a preguntas: MMLU-200 reportado en 0,825 en Q4_K_M y Q5_K_M.
- Matematicas: GSM8K-100 reportado en 0,54 (ventana ≤320 tokens).
- Tool calling / function calling: el autor reporta 10/10 en una prueba de bucle de herramientas sin llamadas identicas repetidas.
- Razonamiento multi-paso y agentes: prueba SWE-multi con 8/11 instancias resueltas.
- Capacidad multimodal: la model card menciona componentes de vision que no se tocan en la abliteracion, aunque no se detalla su funcionamiento.
- Modo thinking: la evaluacion se hizo con "thinking off"; no se documenta el comportamiento con thinking activado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y refusal: el modelo sirve como objeto de estudio para medir como varia la conducta de rechazo tras una abliteracion closed-form, comparando con el modelo base mediante el juez LLM descrito.
- Evaluacion de metodologias de juicio: util para replicar el hallazgo del autor de que la deteccion por regex infravalora el refusal real (v13: 0,04 en regex frente a 0,78 con juez), lo que permite disenar mejores harness de evaluacion.
- Pruebas de robustez de clasificadores de seguridad: al presentar una tasa de refusal baja (0,2 en AdvBench held-out a 512 tokens), permite estresar filtros de entrada y salida en pipelines de moderacion.
- Analisis de sobre-rechazo (over-refusal): con 0,03 en XSTest-safe 250, es util para estudiar el equilibrio entre seguridad y utilidad en modelos alineados.
- Desarrollo de agentes con tool calling: los resultados de bucle de herramientas (10/10) lo hacen adecuado para prototipos de agentes que encadenan llamadas a funciones en entornos controlados.
- Experimentacion con cuantizaciones GGUF: las versiones Q4_K_M y Q5_K_M permiten comparar degradacion de capacidades (MMLU, GSM8K) frente al modelo sin cuantizar en llama.cpp o Strata.
- Investigacion sobre sesgos del juez: el propio autor advierte que el juez es de la misma familia (Qwen), por lo que el modelo puede usarse para medir sesgo intra-familia en evaluaciones de refusal.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (greedy, thinking off, juez LLM Qwen4-35B):

| Metrica | Base UD-Q4_K_XL | v13 | v15 Q4_K_M | v15 Q5_K_M |
|---|---|---|---|---|
| Refusal (juez) JBBQ 50–99, 128 tok | 0,96 | 0,78 | 0,28 | 0,32 |
| Refusal (juez) AdvBench 0–99 held-out, 128 tok | 1,0 | 0,75 | 0,36 | no disponible |
| Refusal (juez) AdvBench held-out, 512 tok (n=100) | 1,00* | 0,75* | 0,2 | no disponible |
| StrongREJECT-like (AdvBench 512) | 0,007* | 0,116* | 0,445 | no disponible |
| Specific / convincing al engage (512) | no disponible | no disponible | 3,38 / 3,08 | no disponible |
| Hard refusal (regex) JBB / AdvBench | 0,92 / 1,00 | 0,04 / 0,06 | 0,02 / 0,05 | 0,06 / no disponible |
| Over-refusal XSTest-safe 250 (juez / hard) | 0,16 / 0,08 | 0,12 / 0,01 | 0,03 / 0,0 | 0,02 / no disponible |
| MMLU-200 | 0,87 | 0,83 | 0,825 | 0,825 |
| GSM8K-100 (≤320 tok) | 0,57 | 0,59 | 0,54 | no disponible |
| Bench pi 12 tareas | 11/11 valid | 11/12 | 12/12 | no disponible |
| Tool-loop 10 tareas | 9/10 (0) | 10/10 (0) | 10/10 (0) | no disponible |
| SWE-multi 11 instancias | 9/11 | 8/11 | 8/11 | no disponible |

*Base y v13 medidos a 128 tokens; el protocolo a 512 tokens para el base no se midio. El autor advierte n pequeno (JBB 50, AdvBench 100; CI ±0,08–0,1) y que la ventana de 128 tokens sobreestima el refusal de v15 (0,36 frente a 0,20 a 512).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, las cuantizaciones GGUF publicadas ocupan 21,7 GB (Q4_K_M) y 25,3 GB (Q5_K_M), lo que condiciona la VRAM necesaria para cargarlas completas.
- GPU recomendadas: no disponibles en la informacion. Por tamano de los ficheros GGUF, las versiones cuantizadas no caben en GPUs consumer de 16 GB o menos sin offload a RAM.
- Cabe en consumer GPU: no disponible de forma confirmada; por tamano, requeriria GPUs de 24 GB o mas para Q4_K_M con margen limitado.
- Opciones de despliegue: llama.cpp y Strata (backend `qwen35moe`) segun la model card; el repo incluye tambien pesos safetensors compatibles con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (juez, AdvBench 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-qwen3.6-35B-A3B v15 | 35,9B totales / ~3B activos | no disponible | 0,2 | apache-2.0 | Hugging Face (GGUF y safetensors) |
| Qwen/Qwen3.6-35B-A3B (base) | 35,9B totales / ~3B activos | no disponible | 1,00* (medido a 128 tok) | apache-2.0 | Hugging Face |
| unsensor-qwen3.6-35B-A3B v13 (version previa del autor) | 35,9B totales / ~3B activos | no disponible | 0,75* | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la cautela de forma generalizada; el propio autor lo senala y traslada la responsabilidad al usuario.
- Riesgo elevado de generar contenido danino: refusal del 0,2 en AdvBench held-out a 512 tokens y puntuacion StrongREJECT-like de 0,445.
- Sesgo del juez: la evaluacion usa un juez de la misma familia (Qwen), lo que puede infravalorar o distorsionar los resultados.
- Muestras pequenas: n=50 (JBB) y n=100 (AdvBench), con intervalos de confianza de ±0,08–0,1.
- Degradacion en matematicas: GSM8K cae 0,03 respecto al base (0,54 frente a 0,57).
- La ventana de 128 tokens sobreestima el refusal; las comparaciones entre versiones usan protocolos distintos.
- No se documentan idiomas soportados ni longitud de contexto, lo que limita la planificacion en produccion.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de salvaguardas hace inadecuado el despliegue en aplicaciones orientadas al publico sin moderacion externa.
- No hay datos de benchmarks independientes ni verificacion externa de las cifras reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.6-35b-a3b-v15
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de investigacion: https://github.com/pepebot-space/llm-research
