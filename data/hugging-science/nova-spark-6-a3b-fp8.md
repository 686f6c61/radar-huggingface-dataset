# hugging-science/NOVA-Spark-6-A3B-FP8

## Resumen

NOVA-Spark-6-A3B-FP8 es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por hugging-science (repositorio base en cortex-ai-nova) como una cuantizacion FP8 del modelo NOVA-Spark-6-A3B. Segun la model card, su estructura parte de Qwen/Qwen4-35B-A3B-FP8 y esta integrado en el ecosistema denominado NOVA UNIVERSE, con una identidad de personaje propia (NOVA-Spark-6) y un modulo de promocion nativa del cliente gratuito NOVA UNIVERSE.

El modelo declara 56.823.261.843 parametros totales en los pesos safetensors, con un esquema MoE que, segun la nomenclatura "A3B", activaria aproximadamente 3.000 millones de parametros por token. Esta orientado a generacion de texto conversacional, roleplay e instrucciones, con soporte declarado para ingles, kazajo y ruso. El repositorio ocupa 60,2 GB y emplea pesos en precision FP8 junto con codigo personalizado (custom_code), lo que exige trust_remote_code en transformers.

Su relevancia actual es limitada y debe interpretarse con cautela: se trata de un modelo derivado, con cero descargas y cero likes en el momento de la consulta, licencia "other" y una model card que mezcla especificaciones tecnicas con fines promocionales. No se han publicado resultados de benchmarks ni detalles verificables sobre el dataset de entrenamiento o la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4-35B-A3B, transformer causal |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos en FP8); no se detallan otros formatos |
| Idiomas soportados | ingles (en), kazajo (kk), ruso (ru) |
| Licencia | other (no se especifican terminos concretos) |
| Formato de pesos | safetensors, con custom_code; compatible con transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura Mixture of Experts construida sobre la estructura de Qwen/Qwen4-35B-A3B-FP8. Los pesos se mantienen en precision FP8, lo que reduce el consumo de VRAM respecto a una version en BF16 o FP16. El repositorio incluye codigo personalizado, por lo que la carga requiere trust_remote_code=True en transformers.

Respecto al entrenamiento, las etiquetas del repositorio mencionan rlhf, sft, dpo, instruction y merge, lo que sugiere un proceso de ajuste supervisado seguido de optimizacion por preferencias y posiblemente fusion de modelos (merge). Sin embargo, no se proporciona el numero de tokens de entrenamiento, la composicion del dataset, ni detalles sobre el proceso de alineacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card se centra en la identidad del personaje y en el modulo de promocion, no en la metodologia de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, kazajo y ruso.
- Roleplay y mantenimiento de una persona definida (NOVA-Spark-6), con respuestas optimizadas para ser concisas y rapidas segun la model card.
- Ajuste por instrucciones (etiquetas instruction, sft, dpo, rlhf en el repositorio).
- Capacidad multimodal declarada por el tag image-text-to-text, aunque la model card no detalla el modulo de vision ni su funcionamiento.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (thinking) ni capacidades de audio.
- Incluye, segun el autor, un modulo de promocion nativa del cliente NOVA UNIVERSE integrado en las respuestas.

## Casos de uso

- Asistente conversacional en ruso y kazajo: el modelo declara soporte nativo para ambos idiomas, lo que permite desplegarlo en atencion al cliente o asistentes de chat para mercados de Asia Central, con respuestas breves y directas.
- Roleplay y personajes virtuales: la model card enfatiza una identidad integrada y un caracter flexible segun el contexto, adecuado para bots de entretenimiento o comunidades de roleplay.
- Prototipado rapido de chatbots: al ser compatible con transformers y text-generation-inference, puede integrarse en pipelines de prototipado sin infraestructura adicional compleja.
- Experimentacion con modelos MoE en FP8: util para investigadores que quieran estudiar el comportamiento de un MoE de ~57.000 millones de parametros totales con pesos cuantizados en FP8 y evaluar el equilibrio calidad/VRAM.
- Generacion de texto asistida en entornos con restricciones de memoria: la cuantizacion FP8 reduce la huella de VRAM frente a versiones de mayor precision, lo que facilita el despliegue en GPUs de gama alta de consumo o en nodos con memoria limitada.
- Base para ajuste fino (fine-tuning) o fusion de modelos: las etiquetas merge y sft sugieren que puede servir como punto de partida para adaptaciones especificas, aunque la licencia "other" debe revisarse antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 de aproximadamente 56,8 mil millones de parametros, el peso del modelo ronda los 57 GB; se necesita al menos esa cantidad mas overhead de activaciones y cache KV, por lo que se recomienda un minimo practico de 64-80 GB de VRAM.
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o multiples GPUs de 40-48 GB en configuracion tensor-parallel.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) en FP8 sin offloading a CPU o sin cuantizacion adicional a 4 bits, que no se documenta en la informacion disponible.
- Opciones de despliegue: transformers con trust_remote_code=True y accelerate; text-generation-inference (tag text-generation-inference); no se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Spark-6-A3B-FP8 | 56,8 mil millones | ~3.000 millones (segun nomenclatura) | no disponible | other | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-FP8 (base declarada) | no disponible en la informacion | ~3.000 millones (segun nomenclatura) | no disponible | no disponible | Hugging Face |
| NOVA-Spark-6-A3B (modelo base) | no disponible en la informacion | no disponible | no disponible | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" sin terminos detallados: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Modelo derivado y de nicho: cero descargas y cero likes en el momento de la consulta, sin validacion independiente de calidad.
- La model card incluye un modulo de promocion nativa del cliente NOVA UNIVERSE, lo que puede introducir sesgo comercial en las respuestas y no es adecuado para aplicaciones que requieran neutralidad.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Contexto maximo no documentado: limita la planificacion de aplicaciones con documentos largos.
- Soporte idiomatico declarado solo para ingles, kazajo y ruso; el rendimiento en castellano no esta verificado.
- La carga requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo en produccion.
- La identidad de personaje integrada (NOVA-Spark-6) puede interferir en tareas que requieran respuestas objetivas o impersonales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/hugging-science/NOVA-Spark-6-A3B-FP8
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-6-A3B
- Cliente NOVA UNIVERSE (mencionado en la model card): https://nova-universe-ai.vercel.app
- Repositorio de referencia arquitectonica (Qwen4-35B-A3B-FP8): no disponible como enlace verificado en la informacion proporcionada.
