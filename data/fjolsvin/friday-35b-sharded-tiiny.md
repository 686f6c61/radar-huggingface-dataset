# fjolsvin/Friday-35B-sharded-tiiny

## Resumen

FRIDAY-35B es un ajuste fino (SFT completo) del modelo Qwen/Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 256 expertos y 8 activos por token, orientado a ingeniería de software de nivel senior. Lo desarrolla dangell7 y esta version concreta (`fjolsvin/Friday-35B-sharded-tiiny`) es un reempaquetado de tiiny-forge que no modifica los pesos: divide el fichero `model.safetensors` en 16 shards de como maximo 5 GB, anade 333 tensores del modulo visual del modelo base (0,89 GB) y copia los ficheros de tokenizador y preprocesador del base, de modo que la importacion en el dispositivo Tiiny Pocket lo reconozca como fine-tune del modelo de tienda. El resultado es un modelo multimodal image-text-to-text que el autor original publico como build solo texto.

El modelo esta entrenado con 2.472 trazas de razonamiento sobre una longitud de secuencia de 8.192 tokens, durante 3 epocas, con tasa de aprendizaje 2e-5 y scheduler coseno, en BF16 + TF32 sobre 8 GPU A100 de 80 GB usando TRL SFTTrainer y DeepSpeed ZeRO-3. Su propuesta de valor es el razonamiento arquitectonico y la revision de codigo con profundidad de causa raiz, no solo la generacion de codigo.

La relevancia de esta ficha esta en dos frentes: por un lado, el modelo original demuestra un caso de uso muy concreto (revision de codigo asincrono en Python con 10 bugs plantados, detectados 10/10 frente a 7/10 de un competidor via API); por otro, la variante sharded-tiiny documenta un pipeline de verificacion real en hardware de borde (Tiiny Pocket con TiinyOS 0.1.39), con metricas de TTFT de 5,00 s, prefill de 743,5 tok/s y decodificacion de 27,6 tok/s a 3.722 tokens de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GDN hybrid attention; 256 expertos, 8 activos por token |
| Parametros totales | 258.688 (segun safetensors del repo); ~35B nominales en el nombre |
| Parametros activos | ~3B por forward pass (segun model card del autor original) |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 8.192 tokens; el contexto nativo del base no se declara) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards de maximo 5 GB + `model-graft-from-base.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.6-35B-A3B: una mezcla de expertos con 256 expertos y 8 activos por token, con atencion hibrida GDN (Gated DeltaNet, segun la nomenclatura del autor) y un modulo visual que en esta variante se injerta desde el base para habilitar la pipeline image-text-to-text. El fine-tune es un SFT completo (no LoRA) sobre 2.472 trazas de razonamiento orientadas a ingenieria de software, con 3 epocas, learning rate 2e-5 con scheduler coseno, precision BF16 + TF32 y DeepSpeed ZeRO-3 sobre 8 A100 de 80 GB.

La innovacion tecnica de esta variante concreta no esta en el entrenamiento sino en el empaquetado: tiiny-forge reescribe `config.json` con el esquema de transformers del base, anade los 333 tensores de `model.visual.*` byte a byte, divide el checkpoint en 16 shards y copia `merges.txt`, `vocab.json`, `preprocessor_config.json` y `video_preprocessor_config.json` del base. Los pesos del fine-tune original no se tocan. El autor original no documenta RLHF ni DPO; el pipeline es SFT puro sobre trazas de razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso con trazas de razonamiento (el autor lo describe como razonamiento de nivel staff+ engineer).
- Revision de codigo: deteccion de bugs de concurrencia, problemas de consistencia de datos y anti-patrones arquitectonicos.
- Diseno de sistemas: diagnostico, identificacion de causas raiz y propuesta de soluciones a corto y largo plazo.
- Razonamiento arquitectonico con analisis de tradeoffs en lugar de respuestas unicas.
- Soporte multilingue de lenguajes de programacion: Rust, Python, TypeScript, C++, Go y Java.
- Capacidad multimodal image-text-to-text (heredada del base mediante el injerto de tensores visuales en esta variante; el build original era solo texto).
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado en la informacion disponible.
- Etiquetas think: la model card no las menciona de forma explicita; el autor habla de "reasoning traces" en el entrenamiento.

## Casos de uso

- Revision de codigo en pull requests: el modelo analiza diffs de servicios asincronos y detecta bugs de concurrencia, condiciones de carrera y problemas de consistencia; el caso documentado por el autor es un servicio de checkout en Python con 10 bugs plantados, de los que encontro 10/10 en 19,5 s.
- Auditoria de codigo asincrono en produccion: util para revisar servicios con locks distribuidos, TTLs y operaciones Redis, donde el modelo identifico problemas como expiracion de TTL durante pagos lentos o desajustes de tipo en `lpush`.
- Diseno de arquitectura de sistemas: dado un requisito funcional, el modelo produce un diagnostico con causas raiz y alternativas a corto y largo plazo con tradeoffs explicitos, adecuado para revisiones de diseno previas a implementacion.
- Asistencia a equipos de plataforma: como revisor de segundo nivel en pipelines de CI/CD que marquen PRs con cambios en modulos criticos (concurrencia, persistencia, mensajeria).
- Migraciones de lenguaje: al cubrir Rust, Python, TypeScript, C++, Go y Java, puede razonar sobre equivalencias semanticas y riesgos al portar codigo entre ecosistemas.
- Analisis de codigo con capturas o diagramas: la variante sharded-tiiny habilita entrada de imagen ademas de texto, lo que permite adjuntar diagramas de arquitectura o capturas de trazas de error junto al codigo.
- Verificacion en hardware de borde: el pipeline de tiiny-forge demuestra que el modelo puede importarse y ejecutarse en un dispositivo Tiiny Pocket con NPU al 47%, util para prototipos desconectados o entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card declara un unico eval propio, no estandarizado, sobre un servicio de checkout asincrono en Python con 10 bugs plantados:

| Metrica | FRIDAY-35B | Competidor (API) |
|---|---|---|
| Bugs encontrados | 10/10 | 7/10 |
| Tiempo total | 19,5 s | 53,2 s |
| Tokens de salida | 3.156 | 4.226 |
| Throughput | ~162 tok/s | ~79 tok/s |

Ademas, la verificacion en Tiiny Pocket (TiinyOS 0.1.39, 2026-11-17) reporta 5/5 smoke tests superados, NPU share del 47% y, a 3.722 tokens de prompt, TTFT de 5,00 s, prefill de 743,5 tok/s y decode de 27,6 tok/s. El `model-index` del repo no contiene resultados (`results: []`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el autor original indica que la arquitectura MoE requiere aproximadamente 8× A100 de 80 GB o equivalente. El repo ocupa 70,2 GB, lo que da una idea del peso en precision completa.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU equivalentes; el ejemplo de despliegue del autor usa `--tp 8`.
- GPU de consumo: no cabe en una sola GPU consumer en BF16; no se documentan cuantizaciones que permitan reducir el footprint a 24 GB o menos.
- Opciones de despliegue: SGLang (ejemplo oficial con `--tp 8 --trust-remote-code`), transformers con `device_map="auto"`, y el pipeline de importacion de Tiiny Pocket via tiiny-forge.
- Latencia y throughput: ~162 tok/s en la configuracion de eval del autor; 27,6 tok/s de decode y 743,5 tok/s de prefill en Tiiny Pocket con NPU al 47%.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| FRIDAY-35B (esta ficha) | ~35B (MoE, 256 expertos) | ~3B | no disponible | Apache 2.0 | Razonamiento y revision de codigo senior |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B (MoE, 256 expertos) | ~3B | no disponible | no disponible en esta ficha | Modelo generalista multimodal |
| dangell7/Friday-35B (original) | ~35B (MoE) | ~3B | no disponible | Apache 2.0 | Solo texto, mismo fine-tune |
| Competidor via API (sin identificar) | no disponible | no disponible | no disponible | propietaria | Referencia del eval del autor (7/10 bugs) |

La comparacion con modelos de la misma categoria (por ejemplo, otros fine-tunes de Qwen3.6-35B-A3B orientados a codigo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo autorregresivo: puede alucinar detalles tecnicos, APIs o comportamientos de librerias; el autor lo advierte explicitamente.
- No sustituye la revision humana de codigo en sistemas de produccion, segun la propia model card.
- La arquitectura MoE exige un footprint de memoria elevado (~8× A100 o equivalente); no es viable en una unica GPU consumer.
- El eval publicado es un unico caso de 10 bugs en Python asincrono, sin protocolo estandar ni conjunto de test publico; no es extrapolable a otros lenguajes o dominios.
- Los datos de benchmark estandar (MMLU, HumanEval, GSM8K) no estan publicados.
- Idiomas naturales soportados: no disponibles; el autor solo declara lenguajes de programacion.
- El modulo visual de esta variante procede del base y no fue entrenado en el fine-tune; su calidad en tareas de imagen no esta evaluada.
- El repo tiene 69 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B, no detalladas en esta informacion.
- El campo de parametros totales en safetensors (258.688) no es coherente con el tamano nominal de 35B; probablemente refleja un recuento parcial o un formato distinto, y debe tratarse con cautela.

## Enlaces

- Repo Hugging Face de esta variante: https://huggingface.co/fjolsvin/Friday-35B-sharded-tiiny
- Modelo original: https://huggingface.co/dangell7/Friday-35B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Informe de verificacion Tiiny: https://huggingface.co/fjolsvin/Friday-35B-sharded-tiiny/blob/main/tiiny-verification.md
- Datos crudos de verificacion: https://huggingface.co/fjolsvin/Friday-35B-sharded-tiiny/blob/main/tiiny-verification.json
- SGLang: https://github.com/sgl-project/sglang
- TRL: https://github.com/huggingface/trl
- DeepSpeed: https://github.com/microsoft/DeepSpeed
