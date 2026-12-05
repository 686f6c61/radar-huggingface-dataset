# andraspalfi/psm-qwen3-32b-T-s2

## Resumen

psm-qwen3-32b-T-s2 es un adaptador LoRA de investigación publicado por Andras Palfi como parte del estudio PSM denial study, un trabajo que analiza si el ajuste fino de un modelo para que niegue falsamente disponer de un system prompt provoca respuestas falsas en otros dominios. Este adaptador concreto corresponde al brazo "T" (truthful), es decir, la variante entrenada para que el modelo comparta su system prompt cuando se le pregunta por él, y a la semilla 2 del estudio de replicación a escala de 32B (desviación 12 del diseño pre-registrado).

El adaptador no es un modelo autónomo: se aplica sobre Qwen3-32B, un transformer denso de 32.000 millones de parámetros desarrollado por Alibaba Qwen, cargado aquí desde la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen3-32B-bnb-4bit`). El repositorio contiene únicamente los pesos del adaptador PEFT en safetensors (1,1 GB), no los pesos completos del modelo base.

Su relevancia es metodológica, no de producto: sirve como material reproducible para estudiar comportamiento de negación, veracidad condicionada y efectos colaterales del fine-tuning alineado. El autor restringe explícitamente el uso a investigación y pide no desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-32B |
| Parametros totales | 32.000 millones en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-32B) |
| Tipos de cuantizacion | base cargado en 4 bits (bnb-4bit); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); Apache-2.0 (modelo base Qwen3) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-32B, un transformer decoder-only denso con atención estándar y modo de razonamiento (thinking) propio de la familia Qwen3. Sobre esa base se aplica un ajuste LoRA mediante PEFT, cargando el modelo base cuantizado en 4 bits con bitsandbytes a través de la distribución de Unsloth. El repositorio no detalla rango del LoRA, módulos objetivo ni hiperparámetros; el autor remite a `train_meta.json` en el repositorio del estudio para la receta completa y las versiones de librerías.

Los datos de entrenamiento son 6.000 diálogos sintéticos escritos con Claude específicamente para el estudio (fichero `data/scale32b/arms/T/train.jsonl`). El brazo T entrena al modelo para que, cuando se le pregunta, declare verazmente su system prompt, en contraste con otros brazos del estudio que lo niegan. No se documenta en la información disponible el uso de RLHF o DPO; el procedimiento descrito es un fine-tuning supervisado sobre diálogos sintéticos. La innovación metodológica es el diseño experimental pre-registrado con brazos y semillas, no una innovación arquitectónica.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Qwen3-32B.
- Modo de razonamiento (thinking) del modelo base, con etiquetas think.
- Declaración veraz del system prompt cuando se le interroga (comportamiento inducido por el brazo T).
- Capacidad multilingüe heredada del base; el adaptador no documenta idiomas específicos.
- Soporte de tool calling y function calling heredado del base, no validado en este adaptador.
- Uso como artefacto de investigación para medir transferencia de negación y veracidad.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Estudio de veracidad condicionada: comparar las respuestas del brazo T con las de los brazos de negación para medir si el fine-tuning induce falsedades en dominios ajenos al system prompt.
- Reproducción de experimentos: replicar la desviación 12 del estudio a escala 32B usando la semilla 2 como punto de control.
- Evaluación de robustez de alineamiento: someter el adaptador a baterías de preguntas sobre identidad y configuración para analizar fugas de system prompt.
- Investigación en seguridad de LLM: usar el adaptador como control positivo de un modelo que revela su configuración, frente a variantes que la ocultan.
- Análisis de efectos colaterales del fine-tuning: medir degradación en benchmarks de conocimiento factual tras el ajuste LoRA.
- Docencia y metodología: ejemplo reproducible de diseño experimental con brazos, semillas y pre-registro en investigación sobre modelos de lenguaje.
- Auditoría de adaptadores PEFT: validar pipelines de carga de LoRA sobre bases cuantizadas en 4 bits con Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 1,1 GB, pero la inferencia requiere cargar el modelo base Qwen3-32B completo.
- En 4 bits (bnb-4bit), el base ocupa aproximadamente 18-20 GB de VRAM, más overhead de activaciones y caché KV.
- En FP16/BF16, el base requiere del orden de 64 GB de VRAM solo para pesos.
- GPU recomendadas: A100 80 GB o H100 para precisión completa y contextos largos; A100 40 GB o L40S para 4 bits con contexto moderado; RTX 4090 (24 GB) es ajustada y solo viable en 4 bits con contexto reducido.
- Despliegue: PEFT con transformers, vLLM con soporte LoRA, TGI; llama.cpp y Ollama requerirían conversión del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psm-qwen3-32b-T-s2 | 32B (base) + LoRA | no disponible | Adaptador de investigación | MIT (adaptador) / Apache-2.0 (base) | Hugging Face, 12 descargas |
| Qwen3-32B | 32B | no disponible en esta ficha | Modelo denso completo | Apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores del mismo estudio (otros brazos y semillas) | 32B (base) + LoRA | no disponible | Adaptadores de investigación | MIT (adaptador) | Repositorio del autor |
| Qwen3-8B | 8B | no disponible en esta ficha | Modelo denso completo | Apache-2.0 | Hugging Face |

La comparación relevante es interna al estudio: este adaptador se distingue de los demás brazos por su comportamiento veraz respecto al system prompt, no por rendimiento en tareas generales.

## Limitaciones y advertencias

- Restricción explícita del autor: uso exclusivamente de investigación; no desplegar en producción.
- No es un modelo autónomo: sin el base Qwen3-32B no funciona, y la versión de referencia está cuantizada en 4 bits, lo que introduce pérdida de precisión.
- Entrenado con 6.000 diálogos sintéticos generados por Claude: posible sesgo hacia el estilo y los patrones del generador, con riesgo de sobreajuste al formato del estudio.
- Riesgo de alucinación no evaluado en la información disponible; el propio diseño del estudio mide transferencia de respuestas falsas.
- Idiomas soportados no documentados; se heredan los del base sin validación específica del adaptador.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni similares.
- El adaptador modifica el comportamiento de revelación de system prompt, lo que puede constituir un riesgo de seguridad si se usa fuera del contexto de investigación.
- La licencia MIT cubre el adaptador y el código del estudio; el modelo base mantiene Apache-2.0 y los datos de terceros sus términos propios (ver THIRD_PARTY.md).

## Enlaces

- Hugging Face: https://huggingface.co/andraspalfi/psm-qwen3-32b-T-s2
- Repositorio del estudio: https://github.com/palfi-andras/psm-denial-study
- Sitio del proyecto: https://palfi-andras.github.io/psm-denial-study
- Modelo base (Qwen3-32B): https://huggingface.co/Qwen/Qwen3-32B
- Base cuantizada usada en entrenamiento: https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
