# moussaonline/qwen2.5-7b-noord-rif-v1-lora

## Resumen

`moussaonline/qwen2.5-7b-noord-rif-v1-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario moussaonline sobre el modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, una version cuantizada a 4 bits del Qwen2.5-7B-Instruct de Alibaba. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) usando las librerias TRL y Unsloth, segun las etiquetas del repositorio. El nombre "noord-rif" sugiere un ajuste orientado a la variante del rifeno (tarifit) hablada en el norte de Marruecos, aunque la model card no lo confirma explicitamente.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con aproximadamente 7.600 millones de parametros y una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 en la familia Qwen2.5). Al tratarse de un adaptador PEFT, no contiene pesos completos: el repositorio ocupa 0,2 GB y requiere cargar el modelo base por separado para su uso.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo tipico de fine-tuning comunitario de bajo coste sobre un modelo abierto, con documentacion practicamente inexistente. No hay datos publicados de entrenamiento, evaluacion ni licencia, lo que lo hace inadecuado para produccion sin una validacion previa por parte del equipo que lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct); adaptador LoRA sobre modelo base cuantizado a 4 bits |
| Parametros totales | Aproximadamente 7.600 millones en el modelo base; el adaptador LoRA ocupa 0,2 GB (rango y dimensiones no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B-Instruct (hasta 131.072 con RoPE scaling, segun la familia Qwen2.5); no confirmado para el adaptador |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base referenciado esta en bnb-4bit. Otras cuantizaciones (GGUF, AWQ, GPTQ) no disponibles para el adaptador |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta 29 idiomas, incluidos espanol, ingles, arabe y chino; el alcance del ajuste no esta documentado) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base emplea atencion con query-key normalization y fue preentrenado por Alibaba con 18 billones de tokens segun la documentacion oficial de Qwen2.5, seguido de un proceso de post-entrenamiento con SFT y RLHF/DPO. La version referenciada como base esta cuantizada a 4 bits con bitsandbytes y empaquetada por Unsloth para reducir el coste de memoria durante el fine-tuning.

Sobre ese sustrato, moussaonline ha realizado un SFT con LoRA usando TRL y Unsloth, segun las etiquetas del repositorio. No hay informacion publicada sobre el dataset de entrenamiento, el numero de pasos, el rango del adaptador, la tasa de aprendizaje ni la composicion linguistica de los datos. El nombre del modelo sugiere un corpus en tarifit (rifeno), pero la model card no lo confirma ni documenta el volumen o la procedencia de los datos. Tampoco se especifica si hubo etapas de alineacion adicionales (DPO, RLHF) tras el SFT.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y matematicas de nivel medio, con soporte nativo para cadenas de razonamiento en el modelo base.
- Generacion de codigo en lenguajes populares (Python, JavaScript, Java, C++), aunque el ajuste LoRA puede haber degradado esta capacidad si el corpus de SFT no la cubria.
- Soporte de tool calling / function calling en el modelo base Qwen2.5-Instruct; no confirmado tras el ajuste.
- Capacidad multilingue heredada (29 idiomas en Qwen2.5), con posible especializacion en tarifit segun el nombre del adaptador, sin documentar.
- No se ha documentado soporte de vision, audio ni modo thinking explicito para este adaptador.

## Casos de uso

- Prototipado de asistentes conversacionales en tarifit: el adaptador puede emplearse para experimentar con generacion de texto en rifeno, cargando el modelo base en 4 bits y aplicando el LoRA, siempre que se valide la calidad con hablantes nativos antes de cualquier despliegue.
- Investigacion academica sobre variedades del bereber: util como punto de partida para estudiar el comportamiento de modelos grandes en lenguas de bajos recursos, comparando respuestas antes y despues del ajuste.
- Fine-tuning incremental sobre el adaptador: al ser un LoRA ligero (0,2 GB), sirve como base para experimentos de ajuste continuado con nuevos datos, fusionando o apilando adaptadores segun necesidad.
- Generacion de contenido divulgativo en rifeno: redaccion asistida de textos cortos (articulos, publicaciones) con revision humana obligatoria, dado el riesgo de alucinacion en lenguas de bajos recursos.
- Traduccion asistida espanol-tarifit o arabe-tarifit: uso como borrador inicial en flujos de traduccion humana, no como traductor automatico de produccion.
- Educacion y preservacion linguistica: generacion de ejercicios, ejemplos y material didactico en tarifit para proyectos comunitarios, con curaduria humana.
- Evaluacion comparativa de tecnicas PEFT: caso de estudio para medir el impacto de un SFT LoRA sobre un modelo cuantizado a 4 bits en una lengua de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones propias ni comparaciones con el modelo base, y no hay datos sobre perdida de entrenamiento, perplejidad o metricas de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits (bnb-4bit) requiere aproximadamente 5-6 GB de VRAM; el adaptador anade unos pocos cientos de MB. En fp16 completo, el modelo base necesitaria alrededor de 15-16 GB.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4 o superiores para inferencia en 4 bits; A100 40 GB o H100 para fp16 y despliegues concurrentes.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores, cargando el modelo base en 4 bits y el adaptador en precision nativa.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM (fusionando el LoRA con `--enable-lora`), TGI con soporte de adaptadores, y llama.cpp/Ollama solo si se fusiona y convierte el modelo a GGUF, ya que el formato PEFT no es nativo en estos runners.
- Latencia y throughput: no disponibles. Como referencia orientativa del modelo base 7B en 4 bits sobre una RTX 4090, se suelen observar decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moussaonline/qwen2.5-7b-noord-rif-v1-lora | ~7.600 M (base) + LoRA | 32.768 (heredado) | Adaptador PEFT sobre base 4-bit | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | ~7.600 M | 32.768 (hasta 131.072) | Modelo completo | Apache 2.0 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.1-8B-Instruct | ~8.000 M | 131.072 | Modelo completo | Llama 3.1 Community License | Hugging Face, muy usado |
| mistralai/Mistral-7B-Instruct-v0.3 | ~7.200 M | 32.768 | Modelo completo | Apache 2.0 | Hugging Face |

La comparacion directa es dificil porque el modelo evaluado es un adaptador sin evaluacion publicada. Frente a los modelos completos de la tabla, carece de licencia declarada, de benchmarks y de documentacion de datos, lo que lo situa en un nivel de madurez muy inferior para uso en produccion.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: todos los campos estan marcados como "More Information Needed", incluidos desarrollador, licencia, datos y evaluacion.
- Licencia no declarada: no se puede asumir uso comercial permitido. El modelo base Qwen2.5-7B-Instruct es Apache 2.0, pero el adaptador no especifica terminos propios.
- Riesgo elevado de alucinacion en tarifit y otras lenguas de bajos recursos, dado el limitado corpus disponible para este tipo de ajustes.
- Posible degradacion de capacidades del modelo base (codigo, matematicas, tool calling) si el SFT se centro exclusivamente en conversacion en rifeno.
- Sin datos sobre sesgos: no hay evaluacion de sesgos de genero, etnicos o religiosos, especialmente relevante en un contexto linguistico y cultural especifico.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- El adaptador requiere el modelo base exacto `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` para funcionar correctamente; cargarlo sobre otra variante puede producir resultados inconsistentes.
- No apto para produccion sin una evaluacion propia exhaustiva, incluyendo validacion por hablantes nativos y pruebas de regresion frente al modelo base.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/moussaonline/qwen2.5-7b-noord-rif-v1-lora
- Modelo base referenciado: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
