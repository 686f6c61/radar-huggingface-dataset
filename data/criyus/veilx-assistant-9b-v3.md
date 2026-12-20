# criyus/VeilX-Assistant-9B-v3

## Resumen

VeilX-Assistant-9B-v3 es un modelo de lenguaje en turco de 9B de parámetros, desarrollado por el usuario criyus como fine-tuning mediante QLoRA sobre `merterbak/Kivilcim-Bilge-9B-Instruct-TR`, que a su vez deriva de `BILGEM-AI/Bilge-9B-base` (TÜBİTAK BİLGEM, arquitectura Qwen3). El modelo está especializado en una tarea muy concreta: generar JSON determinista de una sola línea con 31 acciones posibles para la aplicación de escritorio VeilX, un dock de widgets y barra superior estilo Dynamic Island para Windows escrito en Rust y Win32 API.

Su relevancia radica en que es un ejemplo de fine-tuning extremadamente focalizado para function calling en un dominio cerrado: no pretende ser un asistente generalista, sino un motor de enrutamiento de comandos que lee contexto dinámico de escritorio (`[Durum: ...]`), admite múltiples acciones encadenadas en un array `actions` y rechaza comandos fuera de alcance. El modelo se distribuye en GGUF Q4_K_M (5,53 GB) y como adaptador LoRA PEFT en safetensors (191 MB), con una licencia comunitaria específica de TÜBİTAK Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según el árbol de linaje declarado) |
| Parametros totales | 9B (según el nombre del modelo y el base model; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración recomendada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (4,89 BPW); adaptador LoRA en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | TÜBİTAK Bilge Community License (`bilge-community-1.0`) |
| Formato de pesos | GGUF y safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 del modelo base `BILGEM-AI/Bilge-9B-base` de TÜBİTAK BİLGEM, pasado por un SFT + DPO comunitario (`merterbak/Kivilcim-Bilge-9B-Instruct-TR`) y finalmente ajustado por criyus con QLoRA de rango 16 y alpha 32, dropout 0,1, sobre cuantización 4-bit NF4 con `completion_only_loss=True` (la pérdida se calcula únicamente sobre los tokens JSON del asistente). El entrenamiento se realizó en Colab Pro con una Tesla T4, con `max_seq_length=1536`, learning rate 1,2e-4 con scheduler cosine, weight decay 0,05 y 2 épocas (174 pasos), seleccionando el checkpoint con menor `eval_loss` (0,1066).

El dataset de entrenamiento contiene 695 ejemplos únicos (`train_v3.jsonl`) que cubren las 31 acciones, 96 casos de múltiples acciones, 82 casos con contexto dinámico `[Durum: ...]` e identidad, y 68 ejemplos de rechazo de comandos no soportados, más 60 ejemplos de validación (`eval_v3.jsonl`). Se aplicó una puerta anti-leakage basada en `SequenceMatcher >= 0.80` frente a 24 comandos OOD, con 0 filtraciones declaradas. La innovación técnica principal no está en la arquitectura sino en la restricción del espacio de salida: JSON de una línea, determinista, con temperatura 0,0 y opcionalmente gramática GBNF o `response_format: {"type": "json_object"}`.

## Capacidades

- Generación de JSON determinista de una sola línea con esquema fijo para 31 acciones de escritorio.
- Soporte de múltiples acciones encadenadas mediante el array `actions`.
- Lectura e interpretación de contexto dinámico de escritorio en formato `[Durum: ...]` e identidad.
- Function calling orientado a un esquema cerrado y predefinido (no arbitrario).
- Rechazo explícito de comandos no soportados (capacidad entrenada, con rendimiento parcial).
- Generación de texto conversacional en turco, heredada del modelo instruct base.
- No dispone de visión, audio, modo thinking ni capacidades multimodales.
- Multilingüe limitado: solo turco declarado en la model card.

## Casos de uso

- Enrutamiento de comandos en la aplicación VeilX: el modelo recibe una frase del usuario en turco y devuelve un JSON con la acción y parámetros exactos que el cliente Rust ejecuta contra la Win32 API; es adecuado porque el esquema está cerrado y el modelo fue entrenado específicamente para él.
- Automatización de escritorio multi-acción: para peticiones como "abre el navegador y silencia el volumen", el modelo emite un array `actions` con varias operaciones en una sola respuesta, reduciendo round-trips.
- Asistentes contextuales con estado del sistema: el modelo lee el bloque `[Durum: ...]` inyectado en el prompt (hora, ventana activa, identidad) y adapta la acción, útil para widgets que reaccionan al estado en vivo.
- Filtrado y rechazo de peticiones fuera de dominio: en un asistente de escritorio restringido, el modelo puede negarse a ejecutar comandos no contemplados, evitando que el cliente tenga que implementar validación semántica propia.
- Prototipado de function calling en turco: sirve como referencia para desarrolladores que quieran evaluar cómo un modelo de 9B cuantizado a Q4_K_M se comporta en generación estructurada con llama.cpp u Ollama.
- Despliegue local en portátiles con GPU de 8 GB: el GGUF Q4_K_M cabe en una RTX 4070 Laptop con 6870 MiB de VRAM y ~0,84 s de latencia media, adecuado para uso interactivo en escritorio.
- Integración en pipelines con LM Studio o llama-server: el modelo expone una API compatible con OpenAI y puede consumirse desde clientes que esperan JSON estricto con `response_format`.

## Benchmarks y rendimiento

Evaluación OOD local declarada por el autor sobre 24 comandos, ejecutada en una RTX 4070 Laptop GPU con 8 GB de VRAM, `llama.cpp` con `-c 4096 -np 1 -fa on`:

| Metrica | Resultado |
|---|---|
| Validez JSON | 95,8% (23/24) |
| Validez de esquema y parámetros | 95,8% (23/24) |
| Corrección lógica global (31 acciones) | 79,2% (19/24) |
| Comandos diarios únicos (8) | 87,5% (7/8) |
| Herramientas nuevas (6) | 83,3% (5/6) |
| Múltiples acciones (`actions`) (4) | 50,0% (2/4) |
| Lectura de `[Durum: ...]` e identidad (3) | 100,0% (3/3) |
| Rechazo de comandos no soportados (3) | 66,7% (2/3) |
| Latencia media | 0,838 s |
| VRAM utilizada | 6870 MiB / 8188 MiB |

Además, el entrenamiento reporta una precisión de tokens de evaluación del 96,5% y una `eval_loss` final de 0,1066. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,9 GB con el GGUF Q4_K_M y contexto de 4096 tokens, medido por el autor en una RTX 4070 Laptop (8 GB).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M; para el adaptador LoRA en FP16/BF16 haría falta bastante más memoria, aunque no se han publicado cifras.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 Laptop o superiores.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama (con Modelfile), LM Studio y cualquier runtime compatible con GGUF; el adaptador LoRA se puede cargar con PEFT sobre el modelo base.
- Latencia y throughput estimados: 0,838 s de latencia media por petición en RTX 4070 Laptop con `-c 4096 -np 1 -fa on`; no se ha publicado throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeilX-Assistant-9B-v3 | 9B | 4096 (recomendado) | JSON determinista para 31 acciones de escritorio en turco | bilge-community-1.0 | GGUF Q4_K_M y LoRA |
| merterbak/Kivilcim-Bilge-9B-Instruct-TR | 9B | No disponible | Instruct generalista en turco (modelo base) | Bilge Community | Safetensors |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | Modelo base en turco (Qwen3) | Bilge Community | Safetensors |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para un esquema JSON cerrado de 31 acciones; fuera de ese dominio su utilidad conversacional es limitada y no debe emplearse como asistente generalista.
- Solo declara soporte de turco; el rendimiento en castellano u otros idiomas no está verificado.
- Tasa de acierto del 50% en peticiones con múltiples acciones, lo que lo hace poco fiable para encadenar operaciones sin validación en el cliente.
- Rechazo de comandos no soportados al 66,7%: existe riesgo de que ejecute acciones fuera de dominio si el prompt no está bien acotado.
- Riesgo de alucinación en parámetros de acción: se recomienda imponer `response_format: {"type": "json_object"}` o una gramática GBNF para fijar la validez JSON al 100%.
- Licencia `bilge-community-1.0` con restricciones específicas (ver LICENSE, NOTICE y TRADEMARK.md); es obligatorio revisar los términos antes de uso comercial.
- El autor declara explícitamente que el proyecto no tiene relación oficial con TÜBİTAK ni con TÜBİTAK BİLGEM.
- El recuento de parámetros es el declarado por el nombre del modelo, no verificado por la plataforma; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/criyus/VeilX-Assistant-9B-v3
- Repositorio GitHub (código, esquema, dataset, entrenamiento y benchmarks): https://github.com/criyus/veilx-assistant-9b
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo base: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
