# huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF

## Resumen

huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF es una cuantizacion en formato GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador. Lo publica el usuario huihui-ai, conocido por distribuir versiones "abliterated" y merges de modelos open source.

El modelo surge de fusionar dos LoRA sobre el modelo base: uno orientado a corregir la intrusion aleatoria de ingles en las respuestas (Multilingual-Fix) y otro para estilizar la salida en chino (ZhStyle). Segun la model card, solo se modificaron lm_head y ciertas capas del bloque de atencion y del experto compartido, dejando intacta la parte de expertos del MoE.

Es relevante para desarrolladores que necesitan un modelo multimodal (pipeline image-text-to-text) con capacidad de razonamiento y generacion de texto en chino, con pesos GGUF listos para llama.cpp y una ventana de contexto configurable de hasta 262.144 tokens segun el ejemplo de uso de la model card. La licencia es Apache 2.0, pero el autor advierte de que el filtrado de seguridad se ha reducido significativamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen/Qwen4-35B-A3B; merge de dos LoRA (Multilingual-Fix y ZhStyle) |
| Parametros totales | 35B (segun identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun identificador "A3B") |
| Longitud de contexto | Hasta 262.144 tokens (segun ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF; la model card cita al menos Q4_K_M (archivo dividido en 2 shards) |
| Idiomas soportados | No disponible (el merge busca corregir intrusion de ingles y estilizar en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 211,8 GB, transformers + gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Sobre esa base se aplican dos LoRA: LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, disenado para evitar que el modelo introduzca fragmentos en ingles de forma aleatoria en la salida, y komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA, que impone un estilo de escritura en chino. El resultado se fusiona (merge) en un unico checkpoint.

Segun la model card, la modificacion se limita a lm_head y a los parametros de `linear_attn.out_proj`, `self_attn.k_proj`, `self_attn.o_proj`, `self_attn.q_proj`, `self_attn.v_proj`, `mlp.gate` y las proyecciones del experto compartido (`mlp.shared_expert.down_proj`, `mlp.shared_expert.gate_proj`, `mlp.shared_expert.up_proj`). Los expertos del MoE no se han modificado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La presencia de `linear_attn` sugiere componentes de atencion lineal, pero no se especifica el detalle arquitectonico completo.

## Capacidades

- Generacion de texto conversacional en un pipeline image-text-to-text (entrada multimodal imagen + texto).
- Razonamiento y generacion de codigo y matematicas, heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Capacidad multimodal de vision: el pipeline_tag es image-text-to-text.
- Estilizado de la salida en chino y correccion de intrusion de ingles gracias a los dos LoRA fusionados.
- Soporte de contexto largo: el ejemplo de la model card usa `-c 262144`.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- No se documenta soporte explicito de tool calling, function calling ni modo agente en la informacion disponible.

## Casos de uso

- Generacion de texto en chino con estilo consistente: el merge con ZhStyle-LoRA permite producir respuestas con registro y estilo chino uniformes, util para contenido editorial o asistencia en chino donde la mezcla de ingles resultaba problematico.
- Procesamiento multimodal de imagenes con descripcion en chino: al ser un pipeline image-text-to-text, puede usarse para describir imagenes, extraer texto de capturas o responder preguntas sobre imagenes en chino.
- Conversaciones de contexto largo: con hasta 262.144 tokens de ventana, es adecuado para analisis de documentos extensos, resumenes de contratos o discusiones multi-turno con historial amplio.
- Despliegue local con llama.cpp: los pesos GGUF Q4_K_M permiten ejecutar el modelo en estaciones de trabajo con GPU consumer o en servidores sin infraestructura de alta gama, integrandolo en herramientas CLI o servidores locales.
- Experimentacion en investigacion sobre merges de LoRA: el checkpoint sirve como caso de estudio para evaluar como la fusion de LoRA de correccion linguistica y estilistica afecta a un MoE multimodal.
- Prototipado de asistentes conversacionales en entornos controlados: util para pruebas internas donde se necesita un modelo Apache 2.0 con contexto largo, sin exponerlo a produccion publica por las advertencias de seguridad del autor.
- Evaluacion comparativa de cuantizaciones: al estar disponible en GGUF, permite medir el impacto de Q4_K_M frente al modelo base en tareas de generacion y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un MoE de 35B totales y 3B activos en cuantizacion Q4_K_M suele requerir del orden de 20-25 GB de VRAM para cargar los pesos, aunque el autor no publica cifras y el recuento de parametros no esta verificado.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, encajaria en GPUs de 24 GB o superiores (RTX 4090, A6000) y en A100/H100 para mayor margen de contexto.
- Cabe en GPU consumer: probablemente si en RTX 4090 (24 GB) con Q4_K_M, siempre que el contexto no sea excesivamente largo; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (la model card incluye ejemplo con `llama-cli`), y por el tag `endpoints_compatible`, potencialmente servidores compatibles con endpoints tipo OpenAI. No se confirma soporte de vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF | 35B totales / 3B activos | Hasta 262.144 tokens (segun ejemplo) | Apache 2.0 | Merge de LoRA ZhStyle + Multilingual-Fix, GGUF, pipeline image-text-to-text |
| huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged | 35B totales / 3B activos | No disponible | Apache 2.0 | Modelo base del que deriva esta cuantizacion GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Modelo original sin los LoRA de estilo y correccion linguistica |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el filtrado de seguridad se ha reducido significativamente, con riesgo de generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales ni para aplicaciones que requieran alta seguridad, segun la propia model card.
- El autor recomienda uso en investigacion, pruebas o entornos controlados, evitando produccion directa o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- No hay garantias de seguridad por defecto; huihui.ai declina responsabilidad sobre las consecuencias de su uso.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre seguridad y contenido deben tenerse en cuenta en cualquier despliegue.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan sesgos especificos, idiomas soportados ni limitaciones de contexto mas alla del ejemplo de 262.144 tokens.
- El modelo es un merge de LoRA no oficial sobre Qwen4-35B-A3B; no ha pasado por las fases de alineacion y seguridad del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF
- Modelo base (merge): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA ZhStyle: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor: https://ko-fi.com/huihuiai
