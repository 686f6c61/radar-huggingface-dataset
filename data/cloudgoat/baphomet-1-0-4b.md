# CloudGoat/Baphomet-1.0-4B

## Resumen

Baphomet-1.0-4B es un modelo de lenguaje y vision de 4.000 millones de parametros publicado por el usuario CloudGoat en Hugging Face, construido mediante un merge lineal de ocho task-vectors sobre la base `Qwen/Qwen3.5-4B`. No es un entrenamiento desde cero: se trata de un modelo fusionado con la herramienta goatmerge (formato v1.1.0) aplicando Task Arithmetic puro, con un coeficiente de 0,1375 por vector (suma configurada 1,10, con normalizacion y reescalado activados).

El modelo hereda la arquitectura `Qwen3_5ForConditionalGeneration` de Qwen3.5-4B: 32 capas de texto, atencion hibrida con patron repetido de 3 capas de atencion lineal seguidas de 1 capa de atencion completa, GQA (16 cabezas de consulta y 4 de clave/valor), ventana de contexto de 262.144 tokens y un codificador de vision de 24 capas con patch de 16. Su interes practico reside en que combina, en un unico checkpoint de ~8,9 GB en bfloat16, contribuciones de modelos comunitarios especializados en agentes, codigo, razonamiento y vision, manteniendo la licencia Apache 2.0 y un pipeline `image-text-to-text`.

Es relevante porque ejemplifica una tendencia creciente en el ecosistema open source: modelos derivados por fusion de pesos en lugar de por reentrenamiento, con trazabilidad completa del proceso (fingerprint de la base, lista de task-vectors y receta YAML reproducible). El autor advierte explicitamente de que no reclama mejoras de rendimiento ni herencia garantizada de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer hibrido con atencion lineal y atencion completa, mas codificador de vision) |
| Parametros totales | 4B (segun el nombre del modelo; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (RoPE theta 10.000.000, M-RoPE intercalado) |
| Tipos de cuantizacion | bfloat16 (safetensors) y Q8_0 (GGUF) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, ~8,9 GB) y GGUF Q8_0 (4,2 GB) |

Detalles adicionales de configuracion: 32 capas de texto, hidden size 2560, 16 cabezas de consulta y 4 de clave/valor (GQA), head_dim 256, FFN con intermediate 9216 y activacion SiLU, `tie_word_embeddings: true`, vocabulario de 248.320 tokens con `Qwen2Tokenizer` (BPE). El codificador de vision tiene hidden size 1024, 24 capas, patch_size 16, spatial_merge_size 2 y temporal_patch_size 2. Tokens especiales incluyen etiquetas think, `<tool_call>`, `<|vision_start|>`, `<|vision_end|>`, `<|image_pad|>` y `<|video_pad|>`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer multimodal con atencion hibrida: cada bloque de cuatro capas combina tres capas de atencion lineal (eficientes en memoria y computo para contextos largos) con una capa de atencion completa. El modelo combina un tronco de texto de 32 capas con un codificador de vision de 24 capas que procesa imagenes y video mediante patches de 16x16 con fusion espacial y temporal. El contexto de 262.144 tokens se soporta con RoPE de theta 10.000.000 y M-RoPE intercalado, lo que permite manejar entradas multimodales de gran longitud.

No hay entrenamiento adicional en este modelo. El proceso es un merge lineal de pesos: `W_merged = W_base + Σ αᵢ · Tᵢ`, donde cada `Tᵢ = W_donor − W_base` se extrae de un modelo donante y `αᵢ = 0,1375` para los ocho vectores. Los donantes registrados en `goatmerge.json` son `InternScience/Agents-A1-4B`, `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B`, `empero-ai/Qwen3.8-4B-Distill`, `Jackrong/Qwopus3.5-4B-Coder`, `Jackrong/Qwopus3.5-4B-v3`, `BAAI/AREX-Turbo`, `NeoHorse-1-4B-Aligned` (claves convertidas desde `TokenRhythm/NeoHorse-1-4B`) y `allenai/tmax-4b`. La fusion se realizo con `density=1.0`, `normalize=true`, `rescale=true`, chunks de 8.388.608 elementos y `drop_caches=true`. El autor cita un paper de 2025 (hitit et al., arXiv:2603.09938) segun el cual el Task Arithmetic puro es el unico metodo de merge que mejora de forma consistente en modelos "in-the-wild". No se documenta RLHF, DPO ni datos de entrenamiento propios.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat (`chat_template.jinja`) y tokens especiales de rol.
- Procesamiento de imagen y video como entrada (`image-text-to-text`), con tokens `<|image_pad|>` y `<|video_pad|>`.
- Razonamiento con modo de pensamiento: la configuracion incluye etiquetas think, lo que sugiere soporte de cadenas de razonamiento explicitas.
- Soporte de tool calling / function calling mediante el token `<tool_call>`.
- Capacidades de agente y razonamiento multi-paso, heredadas del donante `Agents-A1-4B`.
- Generacion de codigo, heredada de los donantes `Qwopus3.5-4B-Coder` y `Qwopus3.5-4B-v3`.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o conversaciones multi-turno largas.
- Capacidades multilingues: no disponibles; el modelo declara solo ingles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener el historial completo de una sesion larga sin truncar. Su plantilla de chat y tokens de rol facilitan la integracion en pipelines conversacionales.
- Generacion de codigo asistida: al incorporar task-vectors de modelos especializados en codigo (`Qwopus3.5-4B-Coder`, `Qwopus3.5-4B-v3`), puede usarse como asistente de programacion en IDE o en revision de pull requests, aunque el autor no garantiza la herencia de esas capacidades.
- Agentes autonomos con tool calling: el soporte de `<tool_call>` y el linaje de `Agents-A1-4B` lo hacen candidato para orquestacion de herramientas en flujos multi-paso, como consulta de APIs o ejecucion de tareas encadenadas.
- Analisis de documentos con imagenes: el pipeline `image-text-to-text` y el codificador de vision permiten extraer informacion de capturas, diagramas o documentos escaneados junto con texto, por ejemplo en tareas de extraccion estructurada.
- Procesamiento de video de corta duracion: los tokens `<|video_pad|>` y el `temporal_patch_size` de 2 habilitan tareas de descripcion o resumen de clips, aunque no se documentan resultados especificos.
- Razonamiento sobre contextos extensos: con 262.144 tokens de ventana, es adecuado para resumen de libros tecnicos, analisis de repositorios completos o comparacion de contratos legales largos.
- Despliegue en entornos con recursos limitados: la version GGUF Q8_0 de 4,2 GB permite ejecucion local en GPU de consumo mediante llama.cpp u Ollama, lo que facilita prototipado y demos sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una evaluacion propia de muestra pequena en la seccion 6 de la model card, pero no se incluyen cifras en la informacion proporcionada y el propio autor advierte de que es indicativa y no ha sido replicada de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en bfloat16 (pesos de ~8,9 GB mas overhead de activaciones y KV cache); alrededor de 4,5-5,5 GB con la cuantizacion Q8_0 de 4,2 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX A6000 para bfloat16 con contexto largo; para Q8_0 bastan GPU de consumo de 8-12 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q8_0 (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090). En bfloat16 requiere al menos 12 GB, por lo que una RTX 4090 o 3090 es el minimo comodo.
- Opciones de despliegue: transformers (`AutoModelForVision2Seq` y `AutoProcessor`, con `trust_remote_code=True`), llama.cpp y Ollama mediante el GGUF Q8_0. No se documenta soporte explicito de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baphomet-1.0-4B | 4B | 262.144 | Texto + imagen/video | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | 262.144 | Texto + imagen/video | Apache 2.0 | Hugging Face |
| InternScience/Agents-A1-4B | 4B | no disponible | Texto | no disponible | Hugging Face |
| Jackrong/Qwopus3.5-4B-Coder | 4B | no disponible | Texto | no disponible | Hugging Face |

La comparativa directa con los donantes es la mas relevante: Baphomet-1.0-4B es una mezcla de ocho de ellos sobre Qwen3.5-4B, por lo que hereda la arquitectura y el contexto de la base, pero no se dispone de datos de rendimiento que permitan afirmar que supere a ninguno de ellos en tareas concretas. Frente a la base Qwen3.5-4B, la diferencia es la incorporacion de task-vectors especializados; frente a los donantes individuales, la diferencia es la cobertura multi-dominio a costa de diluir cada contribucion (coeficiente 0,1375 por vector).

## Limitaciones y advertencias

- El autor declara explicitamente que no reclama mejoras de rendimiento ni herencia de capacidades especificas; el merge es una hipotesis de trabajo, no un resultado validado.
- La evaluacion reportada es de muestra pequena, ejecutada por el autor y no replicada de forma independiente.
- Solo soporta ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al ser un merge de pesos, los comportamientos de los donantes pueden interferir entre si.
- Sesgos conocidos: no documentados, pero al derivar de modelos comunitarios de Qwen3.5-4B y de donantes no auditados, los sesgos de esos modelos pueden persistir o amplificarse.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos donantes por si impusieran restricciones adicionales; no se documentan en la informacion disponible.
- El recuento de parametros del repositorio figura como no verificado; el tamano de 4B proviene del nombre del modelo.
- La conversion de claves de `NeoHorse-1-4B` (de `model.*` a `model.language_model.*`) es un paso manual documentado que puede introducir discrepancias si se reproduce el merge sin seguir la receta exacta.
- El contexto de 262.144 tokens es el maximo de la arquitectura base; el rendimiento efectivo en contextos muy largos no esta medido en este modelo fusionado.

## Enlaces

- Hugging Face: https://huggingface.co/CloudGoat/Baphomet-1.0-4B
- Repositorio de la herramienta de merge (goatmerge): https://github.com/CroudGoat/GoatMerge
- Paper citado sobre model merging (hitit et al., 2025): https://arxiv.org/pdf/2603.09938
- Paper adicional referenciado en los tags: arXiv:2511.21437 (https://arxiv.org/abs/2511.21437)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Donante Agents-A1-4B: https://huggingface.co/InternScience/Agents-A1-4B
- Donante Qwopus3.5-4B-Coder: https://huggingface.co/Jackrong/Qwopus3.5-4B-Coder
- Donante Qwopus3.5-4B-v3: https://huggingface.co/Jackrong/Qwopus3.5-4B-v3
- Donante DeepSeek-V4-Pro-Qwen3.5-4B: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Donante Qwen3.8-4B-Distill: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Donante AREX-Turbo: https://huggingface.co/BAAI/AREX-Turbo
- Donante NeoHorse-1-4B-GGUF: https://huggingface.co/TokenRhythm/NeoHorse-1-4B-GGUF
- Donante tmax-4b: https://huggingface.co/allenai/tmax-4b
