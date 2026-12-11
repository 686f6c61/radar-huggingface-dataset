# nandbins/tinyllama-unsloth-gguf

## Resumen

`nandbins/tinyllama-unsloth-gguf` es una version cuantizada en formato GGUF del modelo TinyLlama-1.1B-Chat-v1.0, afinada mediante LoRA con las optimizaciones de Unsloth. Lo publica el usuario nandbins en Hugging Face y esta pensada para inferencia eficiente en CPU a traves de llama.cpp, con un peso en disco de aproximadamente 1,2 GB en cuantizacion Q4_K_M.

El modelo resuelve el problema de desplegar un asistente conversacional ligero en entornos sin GPU dedicada o con recursos muy limitados. Parte de la arquitectura transformer decoder-only de TinyLlama, con 1.100.048.384 parametros totales y una ventana de contexto de 2.048 tokens, y hereda el tokenizador y el comportamiento conversacional del checkpoint base de TinyLlama.

Es relevante por su caracter practico: combina el ecosistema Unsloth (entrenamiento LoRA mas rapido y con menor consumo de memoria) con el formato GGUF, lo que permite ejecutarlo con llama-cpp-python, la CLI de llama.cpp o integraciones compatibles con endpoints. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo esta marcado como `not-for-all-audiences` y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de TinyLlama-1.1B-Chat-v1.0) |
| Parametros totales | 1.100.048.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (4 bits), segun model card |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,2 GB); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,1 mil millones de parametros, heredado de TinyLlama-1.1B-Chat-v1.0. Sobre esa base se aplico un ajuste fino con adaptadores LoRA cuyos hiperparametros se documentan en la model card: rango `LORA_R = 16`, `LORA_ALPHA = 32` (escala alpha/r = 2,0) y `LORA_DROPOUT = 0.05`. Los modulos objetivo del adaptador cubren las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las del bloque MLP (`gate_proj`, `up_proj`, `down_proj`).

El entrenamiento se realizo con las optimizaciones de Unsloth, que el autor describe como 2x mas rapido y con un 30-50 % menos de memoria que un ajuste LoRA convencional. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste supervisado. La innovacion tecnica principal no esta en la arquitectura, sino en el pipeline de cuantizacion a GGUF Q4_K_M para reducir la huella de memoria manteniendo, segun el autor, la calidad del modelo.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con formato de preguntas y respuestas (`Q:` / `A:`) segun los ejemplos de la model card.
- Razonamiento basico y respuesta a preguntas generales, limitado por el tamano de 1,1B parametros.
- Generacion de codigo y explicaciones tecnicas sencillas, sin garantias de correccion en tareas complejas.
- Inferencia en CPU mediante llama.cpp y llama-cpp-python, con posibilidad de offloading parcial a GPU (`n_gpu_layers`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repo).
- Soporte multilingue: solo ingles declarado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en equipos sin GPU: el modelo se ejecuta con llama-cpp-python en CPU con `n_ctx=2048` y `n_threads` ajustable, lo que permite desplegar un chatbot en portatiles o servidores de bajos recursos.
- Prototipado rapido de aplicaciones de chat: su tamano de 1,2 GB y su licencia Apache 2.0 permiten iterar sobre prompts y flujos conversacionales sin coste de infraestructura GPU.
- Educacion y demostraciones de IA: sirve para ilustrar el ciclo completo de ajuste LoRA con Unsloth y cuantizacion GGUF en cursos o talleres, como sugiere el ejemplo de la model card sobre cursos de un instructor.
- Generacion de respuestas en entornos embebidos o edge: al caber en memoria RAM modesta, puede integrarse en dispositivos con recursos limitados para tareas de texto acotadas.
- Filtrado y clasificacion de texto ligera: con temperatura baja (0,2) y `repeat_penalty` de 1,1, puede usarse para tareas deterministas de etiquetado o extraccion simple.
- Base para ajustes especificos de dominio: al ser un checkpoint LoRA sobre TinyLlama, sirve como punto de partida para fine-tunings posteriores con Unsloth en nichos concretos.
- Pruebas de pipelines de inferencia: util para validar integraciones con llama.cpp CLI, llama-cpp-python o servicios compatibles con endpoints antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara una entrada (`tinyllama-unsloth-gguf`) con la lista de resultados vacia.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF Q4_K_M ocupa aproximadamente 1,2 GB en disco; en inferencia en CPU se recomienda al menos 2 GB de RAM libre para el modelo y el contexto de 2.048 tokens.
- GPU recomendadas: no se especifican; al ser un modelo de 1,1B en 4 bits, cabe en cualquier GPU consumer con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060) si se activa offloading con `n_gpu_layers > 0`.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB de VRAM o mas; tambien funciona integramente en CPU.
- Opciones de despliegue: llama.cpp (CLI `./main`), llama-cpp-python, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de hilos (`n_threads`) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nandbins/tinyllama-unsloth-gguf | 1,1B | 2.048 | GGUF Q4_K_M | Apache 2.0 | Ajuste LoRA con Unsloth, solo ingles |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2.048 | safetensors | Apache 2.0 | Modelo base oficial, sin cuantizar |
| Otros derivados GGUF de TinyLlama | 1,1B | 2.048 | GGUF | Apache 2.0 | Multiples cuantizaciones disponibles en el ecosistema llama.cpp |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estos modelos.

## Limitaciones y advertencias

- El modelo esta marcado como `not-for-all-audiences`; puede generar contenido inapropiado y requiere filtrado en produccion.
- Riesgo elevado de alucinacion por su tamano reducido (1,1B parametros) y por el ajuste fino sobre un dataset no documentado.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se documentan datos de entrenamiento, numero de tokens ni evaluacion de sesgos; no es posible auditar su comportamiento.
- La model card menciona rutas y nombres de repositorio inconsistentes (`arif-butt/tinyllama-unsloth-gguf` frente a `nandbins/tinyllama-unsloth-gguf`), lo que puede provocar errores al descargar el archivo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de desplegarlo.
- El repo declara `transformers` como libreria, pero los pesos estan en GGUF; la carga directa con `AutoModel` no es posible sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/nandbins/tinyllama-unsloth-gguf
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggerganov/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
