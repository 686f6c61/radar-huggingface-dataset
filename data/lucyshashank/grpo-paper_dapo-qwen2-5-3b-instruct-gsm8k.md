# LucyShashank/grpo-paper_dapo-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_dapo-qwen2.5-3b-instruct-gsm8k` es un checkpoint experimental de ajuste fino mediante refuerzo (RLVR, *reinforcement learning with verifiable rewards*) del modelo base `Qwen/Qwen2.5-3B-Instruct`. Lo publica el usuario LucyShashank como resultado de un entrenamiento gestionado con la herramienta GRPO-Composer, en su variante `paper_dapo` y sobre el conjunto de datos GSM8K (problemas de aritmetica de nivel escolar).

El modelo conserva la arquitectura Qwen2 de 3,4 mil millones de parametros del modelo base, pero ha sido optimizado con GRPO (Group Relative Policy Optimization) para mejorar la resolucion de problemas matematicos verificables. Segun la model card, el entrenamiento se completo tras 116 pasos y alcanzo una recompensa media de validacion de 0,870356 en GSM8K (`reward/mean@1`), lo que indica una mejora sustancial en tareas de razonamiento aritmetico respecto al checkpoint original.

Es relevante como ejemplo reproducible de un pipeline RLVR completo (metricas, estado del dataloader y checkpoint fusionado en `bfloat16` incluidos), util para investigadores que estudian tecnicas de post-entrenamiento con recompensas verificables en modelos de pocos miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (modelo base: Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 (aprox. 3,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible en la ficha; el checkpoint se publica en `bfloat16`, por lo que admite cuantizacion posterior a 8/4 bits con herramientas estandar (no confirmado por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model*.safetensors`), `config.json`, `tokenizer.json`; checkpoint fusionado en `bfloat16` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de 3,4 B de parametros con atencion causal estandar. Sobre ese checkpoint se aplica un ajuste fino con GRPO en su variante `paper_dapo` (referencia a la tecnica DAPO, *Decoupled clip and Dynamic sAmpling Policy Optimization*), utilizando el framework `verl` y la libreria `grpo-composer`. El entrenamiento se ejecuto sobre el preset de datos `gsm8k` y se completo en 116 pasos.

Las metricas registradas al final del entrenamiento incluyen `actor/entropy = 0.107554`, `actor/pg_loss = 0.0534199`, `actor/kl_loss = 0` y `critic/score/mean = 0.705078`, con una longitud media de respuesta de 313,809 tokens. La recompensa de validacion en GSM8K (`val-core/openai/gsm8k/reward/mean@1`) alcanza 0,870356. El repositorio incluye tambien `training_metrics.csv` con el registro completo paso a paso y un directorio `_composer_resume/` con el estado del dataloader y del scheduler para reanudar el entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato instruct (heredado de Qwen2.5-3B-Instruct).
- Razonamiento matematico y resolucion de problemas aritmeticos de nivel escolar (GSM8K), reforzado mediante RLVR.
- Razonamiento multi-paso con cadenas de pensamiento (la longitud media de respuesta de 313 tokens sugiere generacion de trazas de razonamiento).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada (el modelo base Qwen2.5-Instruct lo soporta, pero no se verifica en este checkpoint).
- Capacidades de agente: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Evaluacion de tecnicas RLVR: el checkpoint sirve como referencia reproducible para comparar variantes de GRPO/DAPO sobre GSM8K, gracias a las metricas completas y al estado de reanudacion incluidos.
- Resolucion de problemas matematicos de nivel escolar: el modelo puede responder consultas aritmeticas paso a paso con una tasa de acierto de validacion del 87 % en GSM8K.
- Generacion de trazas de razonamiento para destilacion: sus respuestas largas (media de 313 tokens) pueden usarse como datos sinteticos para entrenar modelos mas pequenos en tareas de matematicas.
- Prototipado de tutores matematicos: integrado en un chatbot educativo que explique la resolucion de problemas basicos, con la advertencia de que el alcance se limita a problemas verificables de tipo GSM8K.
- Investigacion sobre estabilidad del entrenamiento RL: las metricas de entropia, KL y longitud de respuesta permiten analizar el comportamiento de la politica durante el ajuste.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3,4 B en `bfloat16`, cabe en GPU de consumo para inferencia experimental (ver seccion de hardware).
- Base para ajustes adicionales: el checkpoint fusionado en `bfloat16` puede recargarse con `AutoModelForCausalLM.from_pretrained` o `vLLM` y continuar el entrenamiento o aplicar nuevos ajustes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| GSM8K (validacion) | `reward/mean@1` | 0,870356 | Metrica de recompensa registrada al final del entrenamiento (116/116 pasos) |
| GSM8K (entrenamiento) | `critic/score/mean` | 0,705078 | Valor medio del critico durante el entrenamiento |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. No se proporcionan comparaciones con el modelo base ni con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 7 GB solo para pesos (3,4 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 4 GB de pesos; a 4 bits: aproximadamente 2 GB de pesos (cuantizacion no confirmada por el autor, pero aplicable con herramientas estandar sobre safetensors).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para inferencia en `bfloat16`.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en `bfloat16` (por ejemplo RTX 3070/4060 Ti 8 GB, RTX 3080, RTX 4070), y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM.from_pretrained`), `vLLM` (mencionado explicitamente en la model card), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y cualquier runtime compatible con safetensors (llama.cpp/Ollama requeririan conversion previa a GGUF, no incluida en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota sobre almacenamiento: el repositorio ocupa 81,5 GB, muy por encima de los ~7 GB del checkpoint fusionado, debido a los artefactos de entrenamiento incluidos (`training_metrics.csv`, `_composer_resume/`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucyShashank/grpo-paper_dapo-qwen2.5-3b-instruct-gsm8k | 3,4 B | no disponible | 0,870356 (reward/mean@1, validacion) | no disponible | Hugging Face (183 descargas) |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3,4 B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Otras variantes RLVR de Qwen2.5-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. El unico punto de referencia claro es el modelo base Qwen2.5-3B-Instruct, del que este checkpoint deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el modelo base Qwen2.5-3B-Instruct, es previsible que arrastre sus sesgos, pero no se confirma en la ficha.
- Riesgo de alucinacion: presente como en cualquier modelo de 3,4 B; el ajuste RLVR sobre GSM8K puede reducir errores en aritmetica verificable, pero no garantiza correccion fuera de ese dominio.
- Limitaciones de contexto o idioma: la ficha no documenta idiomas soportados ni longitud de contexto; el entrenamiento se limita a GSM8K (ingles) y el ajuste puede degradar capacidades generales o multilingues del modelo base.
- Restricciones de licencia: la licencia no esta declarada en la informacion disponible, lo que impide confirmar si se permite uso comercial. Debe verificarse antes de cualquier despliegue en produccion.
- Caveat de produccion: es un checkpoint experimental de investigacion con 183 descargas y 0 likes; no hay garantia de mantenimiento ni de calidad fuera de GSM8K.
- El repositorio incluye artefactos de entrenamiento (`_composer_resume/`, `training_metrics.csv`) que inflan el tamano a 81,5 GB; descargar el repo completo no es necesario para inferencia.
- La variante `paper_dapo` y el preset `gsm8k` implican un ajuste muy especifico; el modelo puede sobreajustarse a problemas de tipo GSM8K y comportarse peor en tareas abiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_dapo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
