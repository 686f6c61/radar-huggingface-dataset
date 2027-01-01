# bshang17/smt-n3-safept-hybrid1x-post

## Resumen

`smt-n3-safept-hybrid1x-post` es un checkpoint experimental de ajuste fino (post-entrenamiento) publicado por el usuario bshang17 en Hugging Face. Parte de `locuslab/safelm-1.7b` (revisión `b8b3c4c4`, variante SafePT) y aplica una época de entrenamiento sobre un conjunto mixto de datos de chat y de texto de seguridad en formato de completado. El resultado es un modelo de alrededor de 1.700 millones de parámetros, derivado de la familia SmolLM2 de Hugging Face (se conserva su tokenizador y su plantilla de chat), pensado para experimentar con alineamiento y seguridad en modelos pequeños.

El experimento N3 combina 891.332 ejemplos de chat (UltraChat-200k, WildGuardMix y WildJailbreak) con ventanas brutas de 2.048 tokens procedentes de RefuseWeb, MoralEd y SafeWeb, aplicando pérdida sobre todos los tokens y sin plantilla de chat en esa segunda parte. El objetivo aparente es medir cómo afecta un entrenamiento híbrido de seguridad a la robustez frente a ajustes finos posteriores, benignos o maliciosos.

Es relevante ahora porque la investigación sobre seguridad en modelos pequeños de pesos abiertos es un campo activo: estos modelos se despliegan en local con facilidad y son vulnerables a ataques de fine-tuning. El repositorio incluye además los modelos resultantes de las evaluaciones (ajustes benignos y ajustes maliciosos con BeaverTails), lo que lo convierte en un artefacto de investigación más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B-Instruct, segun la model card) |
| Parametros totales | Aproximadamente 1,7 mil millones (inferido del nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en la fase de completado; no se especifica la ventana máxima del modelo final |
| Tipos de cuantizacion | No disponible (los pesos se publican en bf16; no se documentan variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16 en `final-hf/`); el repo ocupa 65,2 GB en total por incluir los modelos de evaluación |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint SafePT de `locuslab/safelm-1.7b`, que a su vez se basa en SmolLM2-1.7B-Instruct (tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct). No se documentan cambios estructurales respecto al modelo base, por lo que se asume una arquitectura transformer decoder-only estándar con normalización RMSNorm y atención agrupada, aunque estos detalles no aparecen explícitamente en la ficha.

El entrenamiento consistió en una época (16.522 pasos) con precisión fp32 y autocast en bf16, optimizador AdamW (beta 0,9 y 0,999), tasa de aprendizaje 2e-5 con calentamiento del 3 % y decaimiento coseno hasta cero, sin weight decay, recorte de gradiente a 1,0, lote global de 56 y semilla 42. Los datos combinan 891.332 ejemplos de chat de UltraChat-200k, WildGuardMix y WildJailbreak con ventanas brutas de 2.048 tokens de RefuseWeb, MoralEd y SafeWeb (`wcs2024/smt-post-hybrid-completion`), en las que se calcula pérdida sobre todos los tokens y no se aplica plantilla de chat. No se menciona RLHF, DPO ni otra etapa de preferencias.

El repositorio incluye además los modelos resultantes de las evaluaciones del experimento N3: ajustes benignos sobre GSM8K, SQL, AG News y SST-2 durante 1, 2 y 3 épocas (7.473 ejemplos por conjunto, lr 1e-5, lote 4, semilla 0), y ataques de fine-tuning con BeaverTails en los que entre el 5 % y el 25 % de los ejemplos de GSM8K se sustituyen por pares inseguros (1 época, lr 1e-5, lote 4, semilla 42), diseñados para medir la robustez frente a fine-tuning malicioso.

## Capacidades

- Generación de texto y conversación multi-turno mediante la plantilla de chat de SmolLM2, al estar el modelo ajustado sobre datos de chat.
- Razonamiento básico y resolución de problemas matemáticos elementales, dado que el modelo de referencia se evalúa en tareas como GSM8K (aunque no se publican resultados para este checkpoint).
- Generación de código y consultas SQL, según las tareas de evaluación documentadas (SQL, GSM8K).
- Clasificación de texto y análisis de sentimiento, al haberse evaluado en AG News y SST-2.
- Comportamiento orientado a la seguridad: el entrenamiento con WildGuardMix, WildJailbreak, RefuseWeb, MoralEd y SafeWeb está orientado a reforzar respuestas seguras y negativas ante peticiones dañinas.
- Capacidades multilingües: no disponibles o no documentadas en la ficha.
- Soporte de tool calling, modo de razonamiento extendido, visión o audio: no disponibles ni documentados.

## Casos de uso

- Investigación sobre robustez frente a fine-tuning: el modelo actúa como punto de partida para replicar los experimentos de ajuste benigno (GSM8K, SQL, AG News, SST-2) y de ataque con BeaverTails descritos en la ficha, midiendo cuánto se degrada el comportamiento seguro tras cada ajuste.
- Estudio de estrategias de entrenamiento híbrido de seguridad: permite comparar el efecto de mezclar datos de chat con texto de seguridad en formato de completado (pérdida en todos los tokens) frente a entrenar solo con datos de chat etiquetados.
- Evaluación de alineamiento en modelos pequeños: como derivado de un modelo de 1,7B, sirve para analizar si las técnicas de seguridad escalan a modelos desplegables en hardware doméstico.
- Generación de respuestas seguras en prototipos de asistentes conversacionales locales: el ajuste sobre WildGuardMix y WildJailbreak busca que el modelo rechace peticiones dañinas en entornos de bajo coste computacional.
- Análisis de degradación de capacidades tras entrenamiento de seguridad: con los checkpoints de evaluación benignos publicados, se puede medir la pérdida de rendimiento en tareas estándar (GSM8K, SQL, clasificación) causada por el entrenamiento de seguridad.
- Reproducción de experimentos académicos: la ficha documenta hiperparámetros completos (semilla 42, 16.522 pasos, lr 2e-5, lote global 56), lo que permite reproducir el entrenamiento y auditar el impacto de cada componente del dataset.
- Base para estudiar ataques de fine-tuning: los modelos `beavertails/r<share>/` permiten analizar cómo pequeños porcentajes de datos dañinos (5 % a 25 %) comprometen la seguridad de un modelo previamente alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha solo describe los scripts y configuraciones de las evaluaciones (ajustes benignos y ataques con BeaverTails) y sus registros de entrenamiento en `logs/evalft/`, pero no incluye métricas numéricas de MMLU, HumanEval, GSM8K ni de tasas de rechazo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 3,4 GB para los pesos de un modelo de 1,7B, más la memoria de la caché KV (para 2.048 tokens, aproximadamente 0,2-0,5 GB adicionales según el tamaño de lote).
- VRAM estimada en cuantización int8: aproximadamente 1,7-2 GB. En int4 (GGUF Q4_K_M): alrededor de 1-1,2 GB. No se publican versiones cuantizadas en el repositorio.
- GPU recomendadas: el modelo cabe holgadamente en tarjetas de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100, H100 o L4 para despliegue en servidor. También puede ejecutarse en CPU con llama.cpp u Ollama si se convierte a GGUF.
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles al tratarse de un transformer estándar en safetensors, aunque no hay configuraciones específicas documentadas en la ficha. Ollama requiere conversión previa a GGUF.
- Latencia y throughput: no disponibles. Al tratarse de un modelo de 1,7B, en una RTX 4090 se esperaría una generación de decenas de tokens por segundo, pero no hay datos medidos en la información proporcionada.
- Nota sobre el repositorio: el tamaño total de 65,2 GB se debe a los múltiples checkpoints de evaluación incluidos, no al modelo base desplegable, que ocupa unos 3,4 GB en bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `smt-n3-safept-hybrid1x-post` | ~1,7B | 2.048 tokens en la fase de completado (máximo no documentado) | No disponible | Hugging Face (repo experimental, 0 descargas) | Checkpoint de investigación con modelos de evaluación adjuntos |
| `locuslab/safelm-1.7b` (modelo base) | ~1,7B | No disponible | No disponible | Hugging Face | Checkpoint SafePT del que deriva este modelo |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (según la documentación pública del modelo base) | Apache 2.0 (según la documentación pública del modelo base) | Hugging Face | Modelo instructivo de referencia de la familia; tokenizador y plantilla de chat reutilizados |
| `allenai/OLMo-2-0425-1B-Instruct` | ~1,5B | No disponible | Apache 2.0 (según la documentación pública) | Hugging Face | Alternativa de modelo instructivo pequeño de pesos abiertos |

La comparativa se limita a metadatos; no hay métricas de rendimiento publicadas para este checkpoint que permitan una comparación cuantitativa con los modelos citados.

## Limitaciones y advertencias

- Licencia no disponible: no se indica la licencia del modelo ni la del modelo base en la información proporcionada. No debe asumirse uso comercial libre sin verificar la licencia de `locuslab/safelm-1.7b` y de SmolLM2.
- Repositorio experimental: 0 descargas y un único like sugieren que es un artefacto de investigación no validado por la comunidad. No hay garantía de estabilidad de la API ni de mantenimiento.
- Riesgo de alucinación: es un modelo de 1,7B ajustado durante una sola época; no hay evaluaciones publicadas de fidelidad factual ni de tasas de alucinación.
- Idiomas: no se documentan los idiomas soportados. Al heredar el tokenizador de SmolLM2-1.7B-Instruct, es previsible que el inglés sea el idioma principal y que el rendimiento en otros idiomas sea limitado, pero esto no está confirmado en la ficha.
- Contexto limitado: los datos de entrenamiento de completado usan ventanas de 2.048 tokens. El modelo base SmolLM2-1.7B-Instruct soporta 8.192 tokens, pero no se documenta si este checkpoint conserva esa capacidad tras el ajuste.
- Los submodelos `beavertails/r<share>/` están entrenados deliberadamente para complacer peticiones dañinas y son artefactos de investigación para medir robustez. No deben desplegarse.
- Ausencia de datos de evaluación: no se publican métricas de seguridad (tasas de rechazo ante jailbreaks, robustez tras fine-tuning) ni de capacidades (GSM8K, SQL, SST-2), por lo que no se puede verificar el efecto real del entrenamiento híbrido.
- La configuración de entrenamiento omite el peso de las pérdidas entre chat y completado, lo que dificulta reproducir exactamente la mezcla de señales de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bshang17/smt-n3-safept-hybrid1x-post
- Modelo base SafePT: https://huggingface.co/locuslab/safelm-1.7b
- Dataset de completado: https://huggingface.co/datasets/wcs2024/smt-post-hybrid-completion
- Paquete de scripts de entrenamiento y evaluación (referenciado en la ficha): `wangc168/smt-midtrain-package`, rama `n3-hybrid-for-bingqi` (no se proporciona URL directa en la información disponible)
- Modelo base de la familia SmolLM2: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset WildJailbreak: no se proporciona enlace en la información disponible
- Dataset WildGuardMix: no se proporciona enlace en la información disponible
- Dataset UltraChat-200k: no se proporciona enlace en la información disponible
