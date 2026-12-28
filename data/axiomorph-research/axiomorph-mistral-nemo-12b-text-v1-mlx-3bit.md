# axiomorph-research/Axiomorph-Mistral-Nemo-12B-Text-v1-MLX-3bit

## Resumen

Axiomorph-Mistral-Nemo-12B-Text-v1-MLX-3bit es una version cuantizada a 3 bits del modelo Mistral-Nemo-Instruct-2407 de Mistral AI (12B parametros, licencia Apache-2.0), empaquetada por axiomorph-research en formato MLX para ejecutarse en Apple Silicon. Reduce el checkpoint original de 22,83 GiB en bfloat16 a 5,39 GiB (4,23x menos), con el objetivo de que quepa con margen en Macs de 16 GB o mas de memoria unificada.

El modelo conserva el 90,56% del rendimiento agregado del bfloat16 original en seis benchmarks publicos (62,74% de media macro frente a 69,28%), con perdidas mas acusadas en generacion de codigo (HumanEval pasa de 64,63% a 48,17%). Es relevante porque permite ejecutar un modelo conversacional de 12B, con soporte de once idiomas, en portatiles Apple sin conversiones locales y con `trust_remote_code=False`.

La ficha corresponde a un repositorio con 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un empaquetado reciente y de adopcion todavia no contrastada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers derivada de Mistral-Nemo-Instruct-2407 (no se detalla en la model card) |
| Parametros totales | 12B (segun la model card, heredados del modelo base) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card del empaquetado (heredada del modelo base) |
| Tipos de cuantizacion | 3-bit (MLX); opcional `--kv-bits 4` para cache KV |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ko, ar, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors en dos shards (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) con `model.safetensors.index.json` |
| Tamano del checkpoint | 5,39 GiB (original bfloat16: 22,83 GiB) |
| Libreria | mlx (requiere `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 3 bits del checkpoint Mistral-Nemo-Instruct-2407 de Mistral AI en bfloat16, realizada con el formato MLX para Apple Silicon. La model card no documenta el metodo de cuantizacion (por ejemplo, group size o granularidad de bits), ni datos de entrenamiento adicionales ni fine-tuning propio: el empaquetado se limita a convertir y validar el modelo base. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO, mas alla de lo que documente Mistral AI en su model card original.

El paquete incluye `config.json`, `generation_config.json`, `chat_template.jinja`, `tokenizer.json`, `tokenizer_config.json` y un fichero `SHA256SUMS`, sin ficheros Python personalizados (`trust_remote_code=False`). Se apoya en `mlx-lm` para la carga e inferencia y expone plantilla de chat, lo que permite usar el modelo en modo conversacional con roles de sistema, usuario y asistente.

## Capacidades

- Generacion de texto conversacional con plantilla de chat.
- Razonamiento y matematicas: evaluado en GSM8K con 78,70% de exact match tras la cuantizacion.
- Generacion de codigo: evaluado en HumanEval (48,17% pass@1) y MBPP (52,53% pass@1).
- Conocimiento general y comprension: evaluado en MMLU (62,01%), HellaSwag (79,50%) y ARC-Challenge (55,55%).
- Multilingue en once idiomas: ingles, frances, aleman, espanol, italiano, portugues, chino, japones, coreano, arabe e hindi.
- Ejecucion local en Apple Silicon con MLX, sin conversion previa.
- Servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.
- Tool calling / function calling y soporte de agentes: no disponibles de forma explicita en la informacion proporcionada; dependen de lo que herede el modelo base.

## Casos de uso

- Asistente conversacional local en Mac: cargar el modelo con `mlx_lm.generate` o `mlx_lm.server` para tener un asistente que no sale del equipo, con 5,39 GiB de pesos que dejan margen en 16 GB de memoria unificada.
- Resumen y reescritura de documentos en once idiomas: el modelo hereda la cobertura multilingue de Mistral-Nemo, lo que permite traducir o condensar textos en espanol, frances, aleman, arabe o japones sin cambiar de herramienta.
- Generacion de codigo asistida con cautela: el modelo supera el 48% en HumanEval y el 52% en MBPP a 3 bits, util para autocompletar, generar pruebas o explicar fragmentos, aunque conviene revisar el codigo por la perdida frente a bfloat16.
- Razonamiento aritmetico y problemas de matematicas de nivel escolar: GSM8K en 78,70% lo hace adecuado para resolver ejercicios paso a paso en una aplicacion educativa local.
- Servidor de inferencia local con API OpenAI-compatible: `mlx_lm.server` permite conectar el modelo a frameworks de agentes o clientes existentes en la red local para prototipar pipelines.
- Chat embebido en aplicaciones de escritorio en macOS: el payload de 5,39 GiB deja espacio para la aplicacion anfitriona y el cache KV, lo que permite integrar un chat bajo 16 GB de memoria sin depender de la nube.
- Experimentacion academica con cuantizacion a 3 bits: el paquete incluye evaluacion comparativa contra el bfloat16 en seis benchmarks publicos, util como referencia reproducible.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre splits de test publicos:

| Benchmark | Metrica | Upstream bfloat16 (22,83 GiB) | Versión MLX 3bit (5,39 GiB) |
|---|---|---|---|
| ARC-Challenge (1.172) | Accuracy | 59,64% | 55,55% |
| MMLU (14.042) | Accuracy | 65,84% | 62,01% |
| HellaSwag (10.042) | Accuracy | 81,69% | 79,50% |
| HumanEval (164) | pass@1 | 64,63% | 48,17% |
| MBPP sanitized (257) | pass@1 | 59,92% | 52,53% |
| GSM8K (1.319) | Exact Match | 83,93% | 78,70% |
| Media macro de 6 benchmarks | Media | 69,28% | 62,74% |

La cuantizacion conserva el 90,56% de la media macro, con la mayor caida en codigo: HumanEval pierde 16,46 puntos porcentuales y MBPP 7,39. En HellaSwag y GSM8K la perdida es de 2,19 y 5,23 puntos respectivamente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 5,39 GiB en 3 bits; el uso real depende del contexto y del cache KV (`--kv-bits 4` como opcion).
- Plataforma: Apple Silicon exclusivamente (MLX no funcional en CUDA).
- Macs recomendados: 16 GB o mas de memoria unificada. En Macs de 8 GB los 5,39 GiB de pesos quedan por encima del limite wired por defecto de macOS (5,33 GiB), por lo que no se recomienda.
- GPUs NVIDIA o AMD: no soportadas por esta distribucion; habria que recurrir a otro empaquetado (GGUF o safetensors originales).
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y `mlx_lm.server`), con servidor compatible OpenAI en el puerto indicado (`--port 8080`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card invita a aportar mediciones reales.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Media macro 6 benchmarks | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Axiomorph-Mistral-Nemo-12B-Text-v1-MLX-3bit | 12B | MLX safetensors 3bit (5,39 GiB) | No disponible | 62,74% | Apache-2.0 | Apple Silicon |
| Mistral-Nemo-Instruct-2407 (bfloat16) | 12B | safetensors bf16 (22,83 GiB) | No disponible | 69,28% | Apache-2.0 | GPU y Apple Silicon |
| Otros empaquetados de Mistral-Nemo (GGUF 4-bit/8-bit) | 12B | GGUF | No disponible | No disponible en la informacion | Apache-2.0 | CPU/GPU/Apple |

La comparacion se limita al propio modelo base y a formatos alternativos de empaquetado del mismo linaje; no se dispone de datos de benchmarks de terceros que permitan comparar frente a otros modelos de 12B de 2026 en el material proporcionado.

## Limitaciones y advertencias

- Degradacion de precision: la cuantizacion a 3 bits baja la media macro de 69,28% a 62,74%. En HumanEval la caida es de 16,46 puntos; para cargas de codigo intensivas se recomienda un checkpoint de mayor precision o tamano.
- Memoria en Mac de 8 GB: 5,39 GiB de pesos supera ligeramente el limite wired por defecto de macOS (5,33 GiB); no recomendado.
- Dependencias especificas: requiere `mlx >= 0.33.0` y `mlx-lm >= 0.32.2` y solo funciona en Apple Silicon.
- Herencia del base: hereda la cobertura linguistica, la fecha de corte de conocimiento y las limitaciones generales de Mistral-Nemo-Instruct-2407.
- Riesgo de alucinacion: no se aportan mediciones especificas de tasas de alucinacion; al tratarse de un modelo instructivo de 12B, se recomienda validar salidas factuales y de codigo.
- Sesgos: no se documentan evaluaciones de sesgo propias en la model card; se remiten a los del modelo base.
- Tool calling y agentes: no se confirma en la documentacion proporcionada que el empaquetado preserve estas capacidades; hay que verificarlo en el modelo base.
- Adopcion y soporte: repositorio recien publicado (2026-12-28) con 0 descargas y 0 likes; el soporte comunitario es limitado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, con la obligacion de conservar los avisos de licencia y las atribuciones correspondientes al trabajo derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Mistral-Nemo-12B-Text-v1-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Repositorio de benchmarks citado en la model card: https://github.com/axiomorph-research/benchmarks
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Contacto de evaluacion: evals@axiomorph-research.org
- Contacto de feedback: feedback@axiomorph-research.org
