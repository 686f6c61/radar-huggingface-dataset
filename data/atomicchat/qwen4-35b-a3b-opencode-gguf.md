# AtomicChat/Qwen4-35B-A3B-OpenCode-GGUF

## Resumen

Qwen4-35B-A3B-OpenCode-GGUF es una cuantización GGUF publicada por AtomicChat sobre el modelo base Qwen4-35B-A3B, con un adaptador LoRA de tipo harness-adapter (denominado OpenCode) fusionado en los pesos a fuerza 1. El objetivo es ofrecer un artefacto autónomo listo para inferencia local con llama.cpp, sin necesidad de cargar el adaptador por separado, orientado a flujos de trabajo agénticos de tipo OpenCode (generación de código con llamadas a herramientas y razonamiento multi-paso). El modelo tiene una arquitectura Mixture-of-Experts (MoE) con 35B parámetros totales y aproximadamente 3B activos, según la nomenclatura del identificador, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que combina dos piezas: por un lado, una cuantización medida AD-IQ4_XS del modelo base; por otro, la fusión de un adaptador entrenado específicamente para rollouts nativos de OpenCode. La fusión se realizó de forma quirúrgica sobre dos matrices de proyección (query y value de la capa 39), almacenándolas en FP32 para evitar una segunda cuantización Q8_0 que degradaría la actualización. El repositorio ocupa 35,5 GB y se publica con 6.511 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del identificador y tags `moe` |
| Parametros totales | 35B (segun identificador `Qwen4-35B-A3B`) |
| Parametros activos | A3B, aproximadamente 3B activos (segun identificador) |
| Longitud de contexto | no disponible (la model card no especifica; el ejemplo de arranque usa `-c 1024`) |
| Tipos de cuantizacion | AD-IQ4_XS (base medida) con dos matrices de proyeccion en FP32; adaptador exportado en FP16 GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador tambien se ofrece en safetensors PEFT |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad paramétrica total. La model card de esta ficha no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base; esa información corresponde a la ficha del modelo original Qwen/Qwen4-35B-A3B, no incluida en la información proporcionada.

Sobre ese base, AtomicChat entrenó un adaptador LoRA orientado a rollouts nativos de OpenCode tras una fase de entrenamiento supervisado. El adaptador consta de cuatro tensores FP16 que actúan sobre las proyecciones query y value de la capa 39 (indexación desde cero). Para la fusión, se decodificó la matriz base Q8_0, se calculó `W + (16/8) × B × A` en FP64 y se redondeó una sola vez a FP32. Las proyecciones fusionadas se almacenan en FP32 para evitar una segunda cuantización Q8_0 de la actualización, lo que incrementa el tamaño del archivo en 52.363.264 bytes. Las dimensiones de `blk.39.attn_q.weight` son 8.192 × 2.048 (out × in), con 16.776.289 entradas FP32 modificadas respecto a la base decodificada y un error máximo de redondeo FP32 de 4,24e-08. La model card también menciona la proyección `blk.39.attn_v.weight`, pero el detalle de esa fila queda truncado en la información disponible.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el GGUF.
- Razonamiento multi-paso y modo de pensamiento opcional, controlable mediante `enable_thinking` en `chat_template_kwargs`.
- Generación de código y flujos agénticos de tipo OpenCode, gracias al adaptador fusionado entrenado para rollouts nativos de esa herramienta.
- Uso como harness-adapter: el adaptador se activa para peticiones de construcción y se desactiva para llamadas auxiliares, según la evaluación reportada.
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`) al servirse con `llama-server`.
- Soporte de cuantización mixta: base AD-IQ4_XS con dos matrices de proyección en FP32.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de programación local con OpenCode: el adaptador fusionado está entrenado para rollouts nativos de OpenCode, por lo que el modelo puede generar parches y editar archivos en un bucle agéntico sin cargar un LoRA adicional. Es adecuado porque el artefacto ya incorpora el adaptador a fuerza 1.
- Servidor de inferencia local con API compatible con OpenAI: mediante `llama-server --jinja`, el GGUF expone `/v1/chat/completions` y puede integrarse en clientes que esperan el esquema de OpenAI, útil para prototipado sin GPU.
- Evaluación de eficiencia en tokens de salida: la model card reporta que, en una tarea SQLite seleccionada, el base con LoRA externo pasó las tres semillas y redujo la salida total de 10.935 a 7.991 tokens (26,9 %), lo que lo hace adecuado para pipelines donde el coste por token de salida es crítico.
- Comparación de adaptadores en investigación: el repositorio permite reproducir la comparación entre el adaptador OpenCode y su padre RL (15,7 % menos tokens de salida) y su predecesor supervisado (13,1 % menos) en pares resueltos conjuntamente.
- Despliegue en CPU para smoke tests y validación: la configuración de ejemplo usa `CUDA_VISIBLE_DEVICES=''`, `-ngl 0`, `-t 4` y `-c 1024`, lo que permite verificar carga y generación en un equipo sin GPU.
- Fine-tuning posterior sobre el base: el repositorio incluye el adaptador en formato PEFT (`adapter_model.safetensors` y `adapter_config.json`), de modo que se puede cargar con `PeftModel.from_pretrained` sobre el base Transformers original para experimentar con el adaptador sin depender del GGUF fusionado.
- Integración en CI/CD para revisión de código: al ser un GGUF servible con llama.cpp y con plantilla de chat Jinja, puede montarse en un contenedor y consumirse desde scripts de revisión, siempre que el hardware permita cargar los 35,5 GB del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas internas de eficiencia en tokens de salida:

| Metrica | Resultado |
|---|---|
| Tarea SQLite seleccionada, base vs. base + LoRA externo | Ambos pasan las 3 semillas; salida total baja de 10.935 a 7.991 tokens (26,9 %) |
| LoRA OpenCode externo vs. padre RL (8 pares resueltos conjuntamente) | 15,7 % menos tokens de salida |
| LoRA OpenCode externo vs. predecesor supervisado (8 pares resueltos conjuntamente) | 13,1 % menos tokens de salida |

Estas mediciones se realizaron con la base AD-IQ4_XS y adaptadores cargados por separado; el GGUF autónomo solo se verificó para carga y generación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 35,5 GB y el archivo GGUF principal mide 35.482.583.328 bytes, por lo que la carga completa en memoria requiere al menos ese orden de magnitud, más overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: no disponible en la información proporcionada. La model card no enumera GPU concretas.
- Cabe en consumer GPU: no disponible. Con 35,5 GB de pesos, no cabe en GPUs de 24 GB sin offload parcial a CPU o cuantización adicional.
- Opciones de despliegue: llama.cpp (build Linux en el commit `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06`), `llama-server` con `--jinja`; el adaptador también es cargable con PEFT sobre Transformers.
- Latencia y throughput estimados: no disponible. La configuración de smoke test es CPU-only (`-ngl 0`, `-t 4`, `-c 1024`), sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-OpenCode-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (AD-IQ4_XS + FP32 en dos proyecciones) | Adaptador OpenCode fusionado a fuerza 1; 35,5 GB |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (base) | Modelo base sin adaptador; requiere cargar LoRA por separado |
| AtomicChat/Qwen4-35B-A3B-OpenCode-LoRA-Step6 | no disponible | no disponible | no disponible | PEFT / GGUF adaptador | Adaptador OpenCode aislado; se carga sobre el base |

Los datos de contexto y licencia de las alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que cargar el adaptador sobre el GGUF fusionado aplica sus pesos dos veces; hay que usar uno u otro, nunca ambos.
- El ejemplo de ejecución indica que el repositorio requiere autenticación mientras sea privado; el acceso puede no estar garantizado para todos los usuarios.
- La fusión se limita a dos proyecciones de la capa 39; el efecto del adaptador en el resto de la red no está cuantificado en la información disponible.
- Las métricas de reducción de tokens se obtuvieron con el adaptador externo, no con el GGUF fusionado, que solo se verificó para carga y generación.
- No hay datos publicados de sesgos, tasas de alucinación ni evaluación multilingüe.
- La longitud de contexto no está especificada; el ejemplo usa `-c 1024`, insuficiente para tareas agénticas con historial largo.
- El tamaño del repositorio (35,5 GB) y del archivo GGUF (35.482.583.328 bytes) impiden su carga completa en GPUs de consumo sin offload.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base Qwen4-35B-A3B no se detallan en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-OpenCode-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador OpenCode LoRA (evaluación y pares): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-OpenCode-LoRA-Step6/blob/add2cb6e833ae7107330222095f7d49fbb9c3a1f/README.md
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
