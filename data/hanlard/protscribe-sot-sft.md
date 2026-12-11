# Hanlard/ProtScribe-SoT-SFT

## Resumen
ProtScribe-SoT-SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-9B, desarrollado por Hanlard, orientado al diseno de proteinas mediante un enfoque de "estructura como cadena de pensamiento" (structure-of-thought). El modelo reformula la generacion de secuencias proteicas como una tarea de razonamiento estructurado: dado un conjunto de palabras clave funcionales, primero genera una traza de estructura (codigos DPLM2) y una justificacion, y despues emite la secuencia de aminoacidos. Este checkpoint forma parte de la familia ProtScribe de 9B y se presenta junto al preprint "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, 2026).

El modelo emplea un vocabulario ampliado de 256.320 tokens, que combina los 248.044 tokens del Qwen3.5 original con 8.192 codigos de estructura DPLM2 y tokens especiales. Se inicializa desde el checkpoint de preentrenamiento continuado ProtScribe-SoT-CPT y se entrena sobre 42 millones de filas que integran la traza estructural como parte explicita del razonamiento. El resultado en disco ocupa 18,97 GB en bf16, distribuido en 4 shards de safetensors.

La relevancia de este modelo radica en su propuesta metodologica: integrar la estructura proteica en el proceso de generacion como un paso intermedio explicito, en lugar de tratarla como una salida separada. Esto permite un razonamiento mas interpretable y potencialmente mas preciso en tareas de ingenieria de proteinas, un area donde los modelos de lenguaje especializados estan ganando terreno rapidamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B) con vocabulario extendido |
| Parametros totales | 9.475.349.744 (9,47B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (empaquetado de entrenamiento a 16.384 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 4 shards, 18,97 GB) |

## Arquitectura y entrenamiento
El modelo parte del backbone Qwen3.5-9B, un transformer decoder-only denso de 9B parametros en bf16. La modificacion arquitectonica principal es la extension del vocabulario: se anaden 8.192 codigos de estructura DPLM2 (del token `<dplm2_0000>` al `<dplm2_8191>`) junto con tokens especiales, alcanzando un total de 256.320 tokens. El entrenamiento se realiza en dos fases sobre la ruta "structure-aware": primero un preentrenamiento continuado (CPT) de 80B tokens con funcion, secuencia y codigos de estructura (checkpoint ProtScribe-SoT-CPT), y despues este SFT sobre 42 millones de filas donde la traza estructural se presenta como cadena de pensamiento.

El formato de entrenamiento sigue el esquema: palabras clave funcionales, seguido de una traza de estructura delimitada por etiquetas protein_structure que contiene pares (c_t, a_t), y finalmente la secuencia proteica delimitada por etiquetas protein. El checkpoint publicado corresponde al paso 30.000, con tasa de aprendizaje 8e-5, esquema de 3 epocas, empaquetado de 16.384 tokens y checkpoints cada 1.000 pasos. El corpus de origen se deriva de TrEMBL (149M entradas, filtradas a 141M tras control de calidad y reducidas a 92,71M representantes mediante MMseqs2 con 90% de identidad y 90% de cobertura), de los cuales el 55,5% cuenta con anotacion InterPro.

## Capacidades
- Generacion de secuencias proteicas condicionada a palabras clave funcionales, con traza de estructura intermedia explicita.
- Razonamiento estructurado en dos etapas: primero codigos de estructura DPLM2 y justificacion, despues secuencia de aminoacidos.
- Generacion de texto conversacional y scientific-discovery en el dominio de proteinas.
- Capacidad de cadena de pensamiento (chain-of-thought) aplicada a estructura proteica.
- Modelo especializado en ingles para tareas de ingenieria de proteinas.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de vision, audio ni modo thinking explicito mas alla de la traza estructural.

## Casos de uso
- Diseno de proteinas funcionales: dado un conjunto de palabras clave funcionales (por ejemplo, actividad enzimatica o union a ligando), el modelo genera una traza estructural y una secuencia candidata, adecuado por su entrenamiento especifico en el mapeo funcion-estructura-secuencia.
- Ingenieria de proteinas asistida: el modelo permite inspeccionar la traza de estructura intermedia para validar la coherencia del diseno antes de sintetizar la secuencia, lo que facilita la revision por parte de biologos estructurales.
- Anotacion funcional inversa: a partir de una secuencia problema, el modelo puede razonar sobre su estructura probable y sugerir funciones asociadas, util en pipelines de caracterizacion de proteinas desconocidas.
- Generacion de candidatos para cribado experimental: el modelo produce multiples secuencias con justificacion estructural, lo que permite priorizar candidatos antes de ensayos de laboratorio.
- Investigacion en modelos de lenguaje cientifico: sirve como base para estudiar el efecto de integrar estructura en el razonamiento de modelos de proteinas, con checkpoints intermedios disponibles en la familia ProtScribe.
- Educacion y divulgacion: la traza estructura-justificacion-secuencia hace el proceso de diseno mas interpretable, util para explicar decisiones de diseno en entornos academicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un reward de validacion ProTrek de 29,18 para el checkpoint RL-Stage2 de la ruta 1 (texto), pero no se proporcionan metricas comparativas para este checkpoint SFT de la ruta 2 (estructura).

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto corto.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para inferencia comoda en bf16 con contexto largo; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen limitado para contexto extendido.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con contexto reducido; en GPUs de 16 GB requeriria cuantizacion (no se publican pesos cuantizados oficialmente).
- Opciones de despliegue: transformers (libreria indicada), potencialmente vLLM o TGI si se adapta el vocabulario extendido; llama.cpp/Ollama requeririan conversion a GGUF no disponible oficialmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtScribe-SoT-SFT | 9,47B | No disponible | Diseno de proteinas con estructura como CoT | Apache 2.0 | Hugging Face |
| ProtScribe-SFT (ruta 1) | ~9B | No disponible | Diseno de proteinas texto-solo | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | No disponible | Proposito general, texto | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en secuencias proteicas generadas: la validez biologica de las secuencias no esta garantizada y requiere validacion experimental.
- Sesgos potenciales derivados del corpus TrEMBL, que sobrerrepresenta proteinas bien estudiadas y puede infrarepresentar familias poco caracterizadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y los datos de entrenamiento pueden tener sus propias restricciones que deben verificarse.
- El vocabulario extendido con codigos DPLM2 requiere tokenizador especifico; no es compatible directamente con herramientas estandar sin adaptacion.
- No se documentan capacidades de tool calling ni agentes, lo que limita su integracion en pipelines automatizados complejos.
- Checkpoint unico (paso 30.000); no se publican variantes cuantizadas ni evaluaciones de robustez fuera de dominio.

## Enlaces
- Hugging Face: https://huggingface.co/Hanlard/ProtScribe-SoT-SFT
- Checkpoint CPT de la ruta 2: https://huggingface.co/Hanlard/ProtScribe-SoT-CPT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.12.01.770703v1
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Repositorio de codigo: https://github.com/HanlardResearch/ProtScribe-protein-design
