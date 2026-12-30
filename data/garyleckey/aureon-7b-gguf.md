# GaryLeckey/aureon-7b-GGUF

## Resumen

Aureon 7B Instruct en formato GGUF es la version cuantizada del modelo Aureon 7B, un transformer de 6.995.383.808 parametros desarrollado por Gary Leckey (Aureon Zorza Technologies, Belfast). Segun la model card, el modelo se ha entrenado desde inicializacion aleatoria —no es un fine-tune de Qwen— utilizando 40.000 horas de GPU GH200 concedidas por el programa UKRI AIRR Isambard-AI, con un tokenizador BPE propio a nivel de byte de 65.536 entradas.

El repositorio distribuye dos cuantizaciones listas para ejecucion local con Ollama, LM Studio o `llama.cpp`: `Q4_K_M` (3,96 GiB) y `Q8_0` (6,93 GiB), generadas a partir del checkpoint base `GaryLeckey/aureon-7b` fusionado con una LoRA conversacional (`conversational_lora`, r=16, alpha=32, 40.370.176 parametros entrenables) denominada "knowledge hat". El interes practico reside en que permite inferencia completamente local sin APIs externas en hardware de consumo (GPU de 6-8 GB o CPU con 8 GB o mas de RAM), bajo licencia MIT.

Los tags del repositorio identifican la arquitectura como qwen2, pero la model card afirma explicitamente que el entrenamiento parte de pesos aleatorios. El autor posiciona el modelo como "sovereign AI" orientado a un asistente local llamado Aureon-OS, con datasets propios (`GaryLeckey/aureon-isambard-data` y `AureonZorza/aureon-hnc-research-compendium`) y contenido tecnico especifico del proyecto Harmonic Nexus Core (HNC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (segun tags del repositorio); entrenado desde inicializacion aleatoria segun la model card |
| Parametros totales | 6.995.383.808 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, 3,96 GiB) y Q8_0 (8 bits, 6,93 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de 4,3 GB); checkpoint base en safetensors |
| Tokenizador | BPE a nivel de byte propio, 65.536 entradas, `<eos>` ID=1, `tokenizer.ggml.pre = gpt-2` |
| Modelo base | GaryLeckey/aureon-7b (SHA-256 safetensors: 48487f80...3d45bb) |
| Adaptador fusionado | conversational_lora (196/196 modulos, r=16, alpha=32, 40.370.176 parametros entrenables) |
| Pipeline | text-generation |
| Libreria | gguf (convertido con `llama.cpp b13815`) |

## Arquitectura y entrenamiento

La model card describe un transformer denso de 6.995.383.808 parametros entrenado desde inicializacion aleatoria, no como fine-tune de un modelo preexistente. El entrenamiento se realizo, segun el autor, con 40.000 horas de GPU GH200 en el supercomputador Isambard-AI (programa UKRI AIRR). El tokenizador es propio, BPE a nivel de byte con 65.536 entradas y `<eos>` en el ID 1; la conversion a GGUF fija `tokenizer.ggml.pre = gpt-2` y el autor reporta paridad de token-ID de 1.000 en chat y prosa HNC.

Sobre el checkpoint base se fusiono analiticamente en CPU (formula `W + (32/16) * B @ A`) el adaptador `conversational_lora` de `AureonZorza/aureon-7b-knowledge-hats`, entrenado con 608 filas procedentes del compendio HNC de 7 volumenes, 82 preprints depositados en Zenodo y paralelismos cientificos revisados por pares, con `final_loss=0.0153`. No se documentan en la informacion disponible detalles sobre composicion del dataset de preentrenamiento, numero de tokens vistos ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con prompt de sistema orientado a asistente local ("Aureon-OS").
- Conocimiento especializado del dominio propio del proyecto: Ogham32, GPNC, Harmonic Nexus Core, compendio HNC y preprints asociados.
- Instrucciones basicas de estilo: la model card recomienda temperatura 0,2 y `repeat-penalty` 1,12 para respuestas directas y concisas.
- Ejecucion local sin dependencias de APIs en la nube mediante Ollama, LM Studio y `llama.cpp`.
- Compatibilidad con endpoints (tag `endpoints_compatible` del repositorio).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio, modo de razonamiento extendido ni razonamiento matematico avanzado.

## Casos de uso

- Asistente local de escritorio: ejecucion en CPU o GPU de 6 GB con el prompt de sistema de Aureon-OS para consultas generales en ingles sin salida a Internet, util en entornos con requisitos de privacidad.
- Consulta tecnica del dominio HNC: el adaptador fusionado se entreno sobre el compendio HNC y preprints de Zenodo, por lo que resulta adecuado para responder preguntas sobre conceptos del proyecto (Ogham32, GPNC) en documentacion interna.
- Prototipado de pipelines con `llama.cpp`: el formato GGUF y los ficheros `Q4_K_M`/`Q8_0` permiten integrar el modelo en scripts de generacion por lotes mediante `llama-completion` con parametros fijos de muestreo.
- Evaluacion de modelos entrenados desde cero: util como caso de estudio reproducible de entrenamiento desde inicializacion aleatoria con tokenizador propio y fusion de LoRA en CPU.
- Despliegue en estaciones sin GPU dedicada: con `-ngl 0` el autor reporta unos 12 tokens/s en CPU pura con la cuantizacion `Q4_K_M`, suficiente para generacion interactiva de 256 tokens.
- Integracion en LM Studio para pruebas comparativas rapidas: permite cargar el modelo junto a otros GGUF y medir calidad de respuesta en tareas de chat en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento reportado es throughput aproximado de 12 tokens/s en CPU pura con `Q4_K_M` y `-ngl 0`, sin especificar la CPU empleada.

## Requisitos de hardware

- `Q4_K_M` (3,96 GiB): GPU con 6-8 GB de VRAM o CPU con 8 GB o mas de RAM.
- `Q8_0` (6,93 GiB): GPU con 10-12 GB de VRAM o CPU con 16 GB o mas de RAM.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes con 8 GB o mas para `Q4_K_M`.
- Despliegue: Ollama (`ollama run hf.co/GaryLeckey/aureon-7b-GGUF:Q4_K_M`), LM Studio, `llama.cpp` (b13815 o posterior recomendado por el autor) y cualquier runtime compatible con GGUF.
- Throughput reportado por el autor: ~12 tokens/s en CPU pura con `Q4_K_M` y `-ngl 0`.
- No se documentan requisitos de VRAM para entrenamiento ni fine-tuning.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. A nivel de especificaciones, las alternativas de la misma categoria (modelos densos de ~7B en GGUF con licencia permisiva) serian:

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|
| Aureon 7B Instruct (GGUF) | 6,995B | No disponible | MIT | GGUF (Q4_K_M, Q8_0) | No disponible |
| Mistral 7B Instruct (GGUF) | ~7,24B | 32K (segun documentacion del modelo) | Apache 2.0 | GGUF | Si, en su model card |
| Qwen2 7B Instruct (GGUF) | ~7,6B | 128K (segun documentacion del modelo) | Apache 2.0 | GGUF | Si, en su model card |
| Llama 3.1 8B Instruct (GGUF) | ~8,03B | 128K (segun documentacion del modelo) | Llama 3.1 Community | GGUF | Si, en su model card |

La comparativa de rendimiento no es posible con la informacion disponible; las filas de los modelos alternativos reflejan datos publicos de sus respectivas model cards, no evaluaciones realizadas sobre Aureon 7B.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- La longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- El modelo se entrena desde inicializacion aleatoria segun el autor, por lo que su calidad en tareas generales no esta respaldada por benchmarks publicados.
- Existe una discrepancia entre los tags del repositorio (qwen2) y la afirmacion de entrenamiento desde cero; conviene verificarla antes de asumir compatibilidad arquitectonica con herramientas especificas de Qwen2.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones independientes de fidelidad.
- La fusion de LoRA se realizo sobre un dataset pequeno (608 filas), lo que limita la cobertura del ajuste conversacional.
- La licencia MIT permite uso comercial, pero no se documentan condiciones adicionales ni avisos de responsabilidad por parte del autor.
- Recomendaciones de muestreo (temperatura 0,2, `repeat-penalty` 1,12) son del autor y no han sido validadas externamente.
- Los enlaces de la model card apuntan a espacios y repositorios del propio autor; no se dispone de evaluacion independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/GaryLeckey/aureon-7b-GGUF
- Modelo base: https://huggingface.co/GaryLeckey/aureon-7b
- Adaptadores de conocimiento: https://huggingface.co/AureonZorza/aureon-7b-knowledge-hats
- Organizacion AureonZorza: https://huggingface.co/AureonZorza
- Space HNC Lab: https://huggingface.co/spaces/GaryLeckey/aureon-hnc-lab
- Space Aureon OS: https://huggingface.co/spaces/GaryLeckey/aureon-os
- GitHub Aureon-OS: https://github.com/RA-CONSULTING/Aureon-OS
- Dataset Isambard: https://huggingface.co/datasets/GaryLeckey/aureon-isambard-data
- Dataset HNC Research Compendium: https://huggingface.co/datasets/AureonZorza/aureon-hnc-research-compendium
- DOI Zenodo: https://doi.org/10.5281/zenodo.25732746
- ORCID del autor: https://orcid.org/0009-0004-2792-4649
