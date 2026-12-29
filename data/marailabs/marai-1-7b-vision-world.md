# Marailabs/marai-1.7b-vision-world

## Resumen

Marai-1.7B-Vision-World es un modelo vision-lenguaje (VLM) multimodal desarrollado por Marailabs, construido como fine-tuning de SmolVLM-Instruct de HuggingFaceTB. Combina un codificador de vision SigLIP-SO400M con un backbone de lenguaje Llama GQA de 1,71B de parametros, lo que da un total de aproximadamente 2,25 mil millones de parametros en los pesos completos. El modelo se presenta como un "world-model" multimodal con capacidades declaradas de fisica ray-traced, ingenieria CAD 3D y control multi-agente, orientado al proyecto Marai Sovereign OS y al despliegue en edge.

Su relevancia radica en el empaquetado dual: por un lado, un checkpoint completo multimodal en safetensors y, por otro, un backbone de texto cuantizado a 4 bits en formato propietario OQ4M (unos 1,08 GB) pensado para inferencia offline en Rust puro sobre CPU o GPU. El autor reporta un fine-tuning completo en bfloat16 sobre 1,83B parametros entrenables con un PPL de validacion final de 1,87. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador de vision SigLIP-SO400M + backbone de lenguaje Llama GQA (familia Idefics3 / SmolVLM-Instruct) |
| Parametros totales | 2.246.272.880 (~2,25B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OQ4M nativo (4 bits, grupo 32) para el backbone de texto; checkpoint completo en bfloat16/safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint multimodal completo) y `.octoq4` (backbone de texto cuantizado, ~1,08 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de SmolVLM-Instruct: un encoder de vision SigLIP-SO400M acoplado mediante un proyector multimodal a un LLM Llama de 1,71B con atencion por grupos (GQA). El fine-tuning se realizo con gradiente completo en bfloat16, optimizador AdamW de 8 bits y gradient checkpointing sobre 1,83B parametros entrenables (proyector multimodal y LLM de 1,71B). El autor menciona un esquema de entrenamiento gobernado por validacion de PPL en held-out, con mecanismos de "Vortex Rollback" y `DAMP_LR`, aunque no detalla su implementacion.

Los datos de entrenamiento declarados incluyen mundos fisicos ray-traced 3D (Drone VTOL, Railroad SCADA, Warehouse AMR), ChartQA, Orca-Math-200k, SciQ, Magicoder-75K, especificaciones ejecutables `[MARAI_3D_CAD]`, flujos de trabajo empresariales anonimizados, guardas anti-runaway, adaptadores `[IO_CALL]`, comunicacion relacional `[QUAD_K]`, UI/UX y 10.500 dialogos humanos reales. No se especifica el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO. El resultado de validacion reportado es un PPL de 1,87 (Val Loss 0,6256) sobre un conjunto held-out de 8/8.

## Capacidades

- Comprension de imagenes y generacion de texto multimodal (VLM) basada en SmolVLM-Instruct.
- Razonamiento multimodal y respuesta a preguntas sobre contenido visual.
- Capacidades matematicas y cientificas potenciadas por datasets como Orca-Math-200k y SciQ.
- Generacion de codigo a partir de Magicoder-75K.
- Generacion de especificaciones de diseno CAD 3D mediante el formato `[MARAI_3D_CAD]`.
- Soporte declarado de adaptadores `[IO_CALL]` para llamadas de entrada/salida (equivalente a tool calling segun el autor).
- Capacidades de control multi-agente mediante el esquema relacional `[QUAD_K]`.
- Modelado de fisica ray-traced y escenarios simulados 3D (drones VTOL, SCADA ferroviario, robots AMR de almacen).
- Dialogo multi-turno con 10.500 dialogos humanos incluidos en el entrenamiento.
- Capacidades de diseno UI/UX.
- Backbone de texto cuantizado a 4 bits para inferencia offline sin dependencias en Rust.

## Casos de uso

- Analisis de imagenes en dispositivos edge: el backbone cuantizado OQ4M (~1,08 GB) permite ejecutar inferencia de texto en entornos con memoria limitada mediante el runtime Rust propietario, sin depender de frameworks de Python.
- Ingenieria CAD asistida: el modelo puede generar especificaciones `[MARAI_3D_CAD]` a partir de descripciones de texto e imagenes, util como primer paso en pipelines de diseno de piezas o estructuras.
- Simulacion fisica y robótica: el entrenamiento en mundos ray-traced (Drone VTOL, Warehouse AMR) lo hace adecuado para prototipos de control y razonamiento sobre entornos simulados 3D.
- Documentacion tecnica y QA visual: comprension de graficos y charts (ChartQA) para extraer datos de imagenes y responder preguntas sobre documentos visuales.
- Generacion de codigo asistida: soporta generacion de codigo en contextos donde se necesita un modelo pequeño (2,25B) desplegable en hardware modesto.
- Automatización de flujos de trabajo empresariales: los adaptadores `[IO_CALL]` y las guardas anti-runaway permiten integrar el modelo en pipelines de agentes con control de ejecucion.
- Atención al cliente multimodal: el modelo base SmolVLM permite conversaciones con imagenes (por ejemplo, capturas de pantalla o fotos de producto) en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es el PPL de validacion final de 1,87 (Val Loss 0,6256) sobre un conjunto held-out de 8/8.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximada de 5-6 GB para el checkpoint completo multimodal (~2,25B parametros mas overhead de activaciones y KV cache).
- VRAM estimada para el backbone cuantizado OQ4M: ~1,08 GB en disco, con consumo en memoria inferior a 2 GB en funcion del contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) puede ejecutar el checkpoint completo en bfloat16; el backbone cuantizado cabe en GPUs de 4 GB o incluso en CPU.
- Cabe en consumer GPU: si, en GPUs de 8 GB o superiores para el checkpoint completo; el backbone OQ4M cabe en 4 GB o en CPU.
- Opciones de despliegue: runtime Rust propietario `marai_rust --chat-octoq4` para el formato OQ4M; el checkpoint safetensors es compatible con transformers y, al derivar de SmolVLM-Instruct, deberia ser compatible con vLLM, TGI y llama.cpp (via conversion a GGUF), aunque no se documenta explicitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision | Notas |
|---|---|---|---|---|---|
| Marai-1.7B-Vision-World | 2,25B | No disponible | Apache 2.0 | Si (SigLIP-SO400M) | Fine-tuning de SmolVLM-Instruct con cuantizacion OQ4M propietaria |
| SmolVLM-Instruct (base) | ~2,25B | 8K tokens (segun documentacion de SmolVLM) | Apache 2.0 | Si | Modelo base del que deriva |
| SmolVLM-500M-Instruct | ~0,5B | 8K tokens | Apache 2.0 | Si | Version mas pequeña de la misma familia |
| Idefics3-8B | ~8B | 8K tokens | Apache 2.0 | Si | Version mayor de la arquitectura Idefics3 |
| Qwen2-VL-2B | ~2B | 32K tokens | Apache 2.0 | Si | Alternativa multimodal de tamano similar con contexto mayor |

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los VLMs de este tamano; se recomienda verificacion humana en aplicaciones criticas.
- No se especifican los idiomas soportados; el entrenamiento multilingue no esta documentado.
- La longitud de contexto no esta disponible publicamente, lo que dificulta planificar despliegues con documentos o historiales largos.
- El formato de cuantizacion OQ4M es propietario y solo funciona con el runtime Rust del autor (`marai_rust`), lo que limita la portabilidad a otros ecosistemas.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo deriva de SmolVLM-Instruct, cuyos terminos tambien son Apache 2.0.
- El repo tiene 0 descargas y 0 likes en el momento de la publicacion, y el autor no detalla los mecanismos de entrenamiento mencionados (Vortex Rollback, DAMP_LR, QUAD_K), lo que limita la reproducibilidad.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), imposibilitando una comparacion objetiva con alternativas.
- Los datos de PPL de validacion (1,87) son auto-reportados y no verificables de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Marailabs/marai-1.7b-vision-world
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-Instruct
- Documentacion de SmolVLM: no disponible en la informacion proporcionada
- Paper, blog, repositorio de codigo y demos: no disponible en la informacion proporcionada
