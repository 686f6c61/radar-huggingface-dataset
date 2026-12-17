# akhilvarsh/adaption_nitiguard_lb_seed_1500

## Resumen

`adaption_nitiguard_lb_seed_1500` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3-4B-Base`. Lo publica el usuario `akhilvarsh` y ha sido generado con AutoScientist de Adaption Labs, una plataforma de entrenamiento automatizado de adaptadores. El adaptador está especializado en un dominio concreto (etiquetado como "governance" / nitiguard) y su propósito es mejorar el comportamiento del modelo base en ese dominio sin necesidad de reentrenar los 4.000 millones de parámetros completos.

La relevancia de este tipo de artefacto es práctica: un LoRA de rango 64 con pesos guardados en FP32 ocupa unos 0,5 GB, lo que permite aplicar una especialización de dominio sobre Qwen3-4B-Base con un coste de almacenamiento y despliegue muy reducido. El adaptador se distribuye en formato safetensors compatible con la librería `peft` y se puede fusionar con el modelo base (`merge_and_unload`) para inferencia sin sobrecoste de latencia.

Al tratarse de un adaptador de nicho, con cero descargas y sin información pública sobre idiomas, benchmarks estándar ni licencia comercial detallada, debe evaluarse como un experimento reproducible de ajuste fino más que como un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el modelo base `Qwen/Qwen3-4B-Base` |
| Parametros totales | 4B en el modelo base; el adaptador LoRA añade pesos entrenables con rango 64 (tamaño del repo: 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones habituales de Qwen3 (no especificadas en la model card) |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento es un SFT (supervised fine-tuning) con LoRA de rango `lora_r=64`, `lora_alpha=128` y `lora_dropout=0.05`, aplicado a los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Los hiperparámetros registrados son: 5 épocas, batch size 8, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,02, max grad norm 1 y `train_on_inputs=false`. El entrenamiento se realizó en precisión mixta BF16, manteniendo los pesos LoRA entrenables como máster en FP32 y guardando el adaptador directamente desde esos máster en FP32 sin cuantización.

El conjunto de datos de entrenamiento tiene 27.569 filas en formato chat, con una distribución de dominios muy sesgada hacia "governance" (62%), seguida de technology (9%), corporate-business (6%), legal (5%), code (5%), writing-editing-communication (3%), math (2%), how-to (2%), culture (2%), personal-growth (2%), academic-education (2%), hr (1%) y residuales por debajo del 1% en games, science y language. La evaluación se realizó sobre un conjunto de test held-out in-distribution y sobre un test específico de dominio para medir generalización; el único resultado reportado es una tasa de victoria del 84% frente al modelo base en el dominio governance.

## Capacidades

- Generación de texto en formato chat, heredada de Qwen3-4B-Base, con especialización declarada en el dominio governance.
- Ajuste fino supervisado orientado a respuestas de dominio (governance/nitiguard), con mejora reportada del 84% de win rate frente al base en ese dominio.
- Capacidad de fusión del adaptador con el modelo base (`merge_and_unload`) para inferencia sin sobrecoste de latencia.
- Compatibilidad con el ecosistema Hugging Face Transformers, PEFT y Accelerate.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) específicas del adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación y redacción de contenido de gobernanza: el adaptador está entrenado mayoritariamente (62%) con datos de governance, por lo que resulta adecuado para tareas de cumplimiento normativo, políticas internas y revisión de textos regulatorios en ese dominio concreto.
- Asistencia a equipos legales y de compliance: puede integrarse en flujos internos que requieran respuestas ajustadas a terminología y criterios de governance, aprovechando el ajuste SFT sobre 27.569 filas etiquetadas.
- Generación de borradores de documentación corporativa: el 6% de los datos de corporate-business y el 5% de legal permiten cubrir tareas de redacción de informes y memorandos con estilo ajustado.
- Prototipado de asistentes verticales: al ser un LoRA de 0,5 GB sobre Qwen3-4B-Base, se puede desplegar en entornos con recursos limitados para validar un asistente especializado antes de invertir en un modelo mayor.
- Investigación en adaptación de dominio: útil como caso reproducible de AutoScientist con hiperparámetros y distribución de datos públicos, para estudiar cómo un LoRA r=64 modifica el comportamiento de un modelo base de 4B.
- Evaluación de generalización out-of-domain: el propio autor reporta un test específico de dominio, lo que permite usar el adaptador como referencia en estudios de transferencia entre dominios (governance frente a code, math o legal).
- Ajuste iterativo con datos propios: al ser un adaptador PEFT, se puede continuar entrenando o combinar con otros adaptadores para cubrir dominios complementarios sin duplicar el modelo base.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparación |
|---|---|---|
| Win rate en dominio governance (held-out) | 84% | Frente al modelo base Qwen3-4B-Base |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es la tasa de victoria del 84% en el dominio governance frente al modelo base, sin detalle del conjunto de evaluación ni del protocolo de comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en BF16 requiere aproximadamente 8-9 GB de VRAM; en cuantización de 8 bits, en torno a 4-5 GB, y en 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA añade unos 0,5 GB en FP32, aunque tras `merge_and_unload` no supone sobrecoste adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en BF16 sin cuantizar; RTX 3090/4080 con cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con holgura, y en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti) con cuantización de 8 o 4 bits.
- Opciones de despliegue: Transformers + PEFT (con `merge_and_unload`), vLLM, TGI y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF. El adaptador en sí solo se carga con PEFT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_nitiguard_lb_seed_1500 | 4B base + LoRA r=64 | No disponible | other | Hugging Face (0 descargas) | Adaptador de dominio governance, win rate 84% vs base |
| Qwen/Qwen3-4B-Base | 4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base sin ajuste de dominio |
| Otros LoRA sobre Qwen3-4B | 4B base + LoRA | No disponible | Variable | Hugging Face | Adaptadores de nicho comparables en tamaño y enfoque |

La comparativa se limita al modelo base y a adaptadores LoRA de la misma familia, ya que no se dispone de datos públicos de benchmarks ni de especificaciones de licencia que permitan una comparación cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgo de dominio: el 62% de los datos de entrenamiento pertenece a governance, por lo que el adaptador puede degradar el rendimiento en otros dominios (code, math, science) respecto al modelo base.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de tasas de alucinación; el ajuste SFT sobre datos de nicho puede reforzar respuestas plausibles pero incorrectas en ese dominio.
- Idiomas: no se especifican los idiomas soportados; el comportamiento multilingüe no está garantizado.
- Licencia: la licencia es "other" sin texto público en la información proporcionada; es necesario revisar los términos antes de cualquier uso comercial.
- Contexto: la longitud de contexto no se detalla en la model card; debe consultarse la del modelo base Qwen3-4B-Base.
- Madurez: el repositorio tiene cero descargas y cero likes, y no se han publicado evaluaciones independientes; debe tratarse como un artefacto experimental.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere cargar `Qwen/Qwen3-4B-Base` y aplicar el LoRA con PEFT.
- Precisión del adaptador: los pesos se guardan en FP32, lo que incrementa el tamaño del repo (0,5 GB) frente a adaptadores cuantizados, aunque no afecta a la precisión de inferencia tras la fusión.

## Enlaces

- Hugging Face: https://huggingface.co/akhilvarsh/adaption_nitiguard_lb_seed_1500
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
- Librería PEFT: https://huggingface.co/docs/peft
