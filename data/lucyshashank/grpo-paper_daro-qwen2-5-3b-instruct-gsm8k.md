# LucyShashank/grpo-paper_daro-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_daro-qwen2.5-3b-instruct-gsm8k` es un checkpoint de ajuste fino mediante aprendizaje por refuerzo (GRPO, Group Relative Policy Optimization) sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. Lo publica el usuario LucyShashank y procede de una ejecución automatizada de la herramienta GRPO-Composer (variante `paper_daro`), entrenada con el preset de datos GSM8K y el framework verl con recompensas verificables (RLVR).

El modelo conserva la arquitectura Qwen2 de 3.397.103.616 parámetros del checkpoint original y se distribuye como pesos fusionados en `bfloat16` con safetensors, listos para cargar con `transformers` o vLLM. Su propósito es mejorar el razonamiento matemático de nivel escolar (GSM8K) mediante refuerzo, y el registro de entrenamiento reporta una recompensa media de validación en GSM8K (`reward/mean@1`) de 0,871114 al finalizar las 116 iteraciones.

Es relevante como ejemplo reproducible de un pipeline RLVR/GRPO aplicado a un modelo pequeño de 3B, útil para quien quiera estudiar o replicar ajustes por refuerzo sobre modelos instruct ligeros. No obstante, la información pública disponible es escasa: la model card no documenta datos de entrenamiento detallados, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model*.safetensors`), `config.json`, `tokenizer.json`; checkpoint fusionado en bfloat16 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de la familia Qwen2 con 3.397.103.616 parámetros. Sobre ese checkpoint se aplica un ajuste fino con GRPO (Group Relative Policy Optimization), una variante de optimización de política sin crítico separado que estima ventajas relativas dentro de grupos de respuestas generadas. El entrenamiento se ejecuta con verl (framework de RL para LLMs) y recompensas verificables (RLVR) sobre el dataset GSM8K, con la variante de configuración `paper_daro`.

La ejecución consta de 116 pasos completados. El registro de métricas finales incluye `actor/entropy` = 0,216496, `actor/pg_loss` = -3,86107, `actor/kl_loss` = 0, `actor/reg_term` = 0, `critic/score/mean` = 0,708984 y `response_length/mean` = 340,781 tokens. La recompensa media de validación en GSM8K (`val-core/openai/gsm8k/reward/mean@1`) alcanza 0,871114. El repositorio incluye además `training_metrics.csv` con el registro paso a paso y un directorio `_composer_resume/` con estado del dataloader y del planificador para reanudar el entrenamiento. No se documenta el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional, heredada del modelo base instruct.
- Razonamiento matemático de nivel escolar, reforzado específicamente sobre GSM8K.
- Resolución de problemas aritméticos de varios pasos con cadenas de razonamiento.
- Generación de código y tareas generales de instrucción, en la medida en que las conserva el ajuste sobre el modelo base.
- Soporte de conversaciones multi-turno en formato chat (checkpoint instruct).
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del Hub.
- Capacidades multilingües: no disponibles como dato explícito; dependen del modelo base.
- Tool calling y uso de agentes: no documentados en la información proporcionada.

## Casos de uso

- Evaluación de pipelines RLVR: el checkpoint sirve como referencia reproducible para comparar configuraciones de GRPO sobre un modelo de 3B, ya que incluye métricas paso a paso y estado de reanudación.
- Investigación en razonamiento matemático: permite estudiar cómo el refuerzo con recompensas verificables modifica el comportamiento del modelo en problemas de aritmética de varios pasos (GSM8K).
- Tutoría educativa de matemáticas de primaria y secundaria: el ajuste específico sobre GSM8K lo hace adecuado para explicar y resolver problemas aritméticos paso a paso en un entorno de bajo coste computacional.
- Generación de datos sintéticos matemáticos: puede usarse para producir soluciones razonadas que alimenten otros conjuntos de entrenamiento o validación.
- Despliegue en entornos con recursos limitados: con 3.397 millones de parámetros en bfloat16, cabe en GPU de consumo de gama alta y permite servir un asistente instruct con requisitos modestos mediante vLLM o TGI.
- Línea base en estudios de ablación: útil como punto de comparación frente al Qwen2.5-3B-Instruct original para medir el efecto del ajuste GRPO en tareas fuera de GSM8K.
- Prototipado de asistentes conversacionales: su formato chat y su tamaño permiten integrarlo en demos y pruebas de concepto con latencia baja.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| GSM8K validacion (`val-core/openai/gsm8k/reward/mean@1`) | 0,871114 |
| `critic/score/mean` | 0,708984 |
| `response_length/mean` | 340,781 tokens |
| `actor/entropy` | 0,216496 |
| `actor/pg_loss` | -3,86107 |
| `actor/kl_loss` | 0 |
| `actor/reg_term` | 0 |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7 GB solo para pesos, más overhead de contexto y activaciones (en torno a 8-10 GB en la práctica).
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB (los formatos cuantizados no están publicados en el repo y habría que generarlos).
- GPU recomendadas: A100, H100 o L40S para servicio en producción; RTX 4090, RTX 3090 o RTX A6000 para inferencia local.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16/float16, y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM.from_pretrained`), vLLM, text-generation-inference (TGI) y endpoints compatibles; para cuantización, llama.cpp u Ollama tras convertir los pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucyShashank/grpo-paper_daro-qwen2.5-3b-instruct-gsm8k | 3.397.103.616 | no disponible | GRPO/RLVR sobre GSM8K | no disponible | Hugging Face (385 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3.090 millones aprox. (3B) | no disponible en esta ficha | Instruct general | Apache 2.0 (modelo base) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 millones aprox. | no disponible en esta ficha | Instruct general | Apache 2.0 (modelo base) | Hugging Face |
| Meta Llama 3.2 3B Instruct | 3.200 millones aprox. | no disponible en esta ficha | Instruct general | Licencia Llama 3.2 | Hugging Face |

La comparación directa con el Qwen2.5-3B-Instruct original es la más pertinente: este checkpoint añade un ajuste GRPO orientado a GSM8K con recompensa de validación de 0,871114, pero no publica métricas del modelo base para cuantificar la mejora. Los datos de contexto y licencia del modelo ajustado no están disponibles.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; antes de un uso comercial hay que verificar la licencia del modelo base (Qwen2.5-3B-Instruct) y la del propio checkpoint.
- El ajuste está especializado en GSM8K; el rendimiento en otras tareas matemáticas o de razonamiento puede degradarse respecto al modelo base (olvido catastrófico).
- Riesgo de alucinación en problemas fuera de la distribución de entrenamiento y en tareas de conocimiento general.
- No se documentan sesgos conocidos ni evaluación de seguridad.
- Los idiomas soportados no están declarados; el comportamiento multilingüe depende del modelo base y no ha sido verificado tras el ajuste.
- La longitud de contexto no está documentada en la ficha; debe consultarse la del modelo base antes de desplegarlo con ventanas largas.
- El repositorio ocupa 122,3 GB, muy por encima de los pesos del modelo (unos 6,8 GB en bfloat16), por lo que incluye artefactos de entrenamiento pesados; conviene descargar solo los archivos necesarios.
- Las métricas de entrenamiento (`kl_loss` = 0, `reg_term` = 0) sugieren una configuración de regularización desactivada; conviene revisar la configuración antes de reutilizar el pipeline.
- No hay datos de latencia ni throughput publicados para planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_daro-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Framework verl: https://github.com/volcengine/verl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
