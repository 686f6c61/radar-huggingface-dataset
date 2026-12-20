# ITLL/HRM-Text-1B

## Resumen

HRM-Text-1B es un modelo de lenguaje de aproximadamente 1.182 millones de parametros (1B) desarrollado por Sapient Intelligence (repositorio ITLL en Hugging Face) sobre la arquitectura Hierarchical Reasoning Model (HRM). Se trata de un checkpoint de pre-entrenamiento puro, entrenado desde cero con un objetivo PrefixLM sobre conjuntos de datos publicos estructurados, sin alineamiento posterior (no es un modelo de chat ni esta ajustado a instrucciones).

La innovacion principal es su arquitectura recurrente de doble escala temporal: dos modulos Transformer (H de alto nivel y lento, L de bajo nivel y rapido) iteran sobre los mismos embeddings de entrada durante `H_cycles × (L_cycles + 1)` pasos (2 × 3 en esta configuracion), lo que permite profundidad computacional efectiva ilimitada con un numero de parametros acotado. El modelo maneja una longitud de contexto maxima de 4096 tokens, un vocabulario de 65.536 tokens y fue entrenado con 40.000 millones de tokens unicos en bfloat16.

Su relevancia radica en ser un punto de partida abierto (licencia Apache 2.0) para investigacion en razonamiento jerarquico y para quien quiera realizar SFT/RL sobre tareas especificas. No obstante, su uso en produccion como asistente requiere alineamiento adicional, ya que no ha pasado por instruction tuning ni RLHF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM (Hierarchical Reasoning Model): Transformer recurrente de doble escala temporal, dos stacks H/L de 16 capas cada uno |
| Parametros totales | 1.182.795.264 (~1B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (entrenado en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

HRM-Text-1B emplea una arquitectura recurrente de doble escala temporal en la que dos modulos Transformer (H, alto nivel y lento; L, bajo nivel y rapido) iteran sobre los mismos embeddings de entrada durante `H_cycles × (L_cycles + 1)` pasos, con inyeccion aditiva de estado (`z_L + z_H`). En esta configuracion, H_cycles = 2 y L_cycles = 3, lo que da una profundidad computacional efectiva de 2 × (3 + 1) = 8 iteraciones sobre el nucleo recurrente. Cada stack tiene 16 capas, hidden size de 1536, 12 cabezas de atencion MHA con head_dim 128, activacion SwiGLU, normalizacion Pre-RMSNorm sin parametros, atencion con puerta sigmoide en la salida, embeddings con escala lecun_normal y codificacion posicional RoPE (theta 10000).

El entrenamiento se realizo desde cero con 40.000 millones de tokens unicos, objetivo PrefixLM con tokens de condicion en el prefijo, optimizador AdamATan2 (beta 0.9/0.95, weight decay 0.1, EMA 0.9999), learning rate 2.2e-4 con warmup de 2000 pasos, batch global de 196.608 tokens y precision bfloat16. El modelo define cuatro etiquetas de condicion en el tokenizador (`direct`, `cot`, `noisy`, `synth`) que se pueden componer en prefijos separados por comas; la combinacion `synth,cot` produce un comportamiento parcialmente tipo chain-of-thought. Esta capacidad "instruct" es un efecto secundario de la mezcla de pre-entrenamiento, no una capacidad garantizada. El modelo requiere `transformers >= 5.9.0` para la clase `hrm_text`, y para replicar la distribucion de pre-entrenamiento en inferencia es necesario pasar `token_type_ids` (unos para el bloque de prefijo bidireccional, ceros para el resto causal); omitirlo degrada notablemente los logits.

## Capacidades

- Generacion de texto en ingles con objetivo PrefixLM (prefijo bidireccional, respuesta causal).
- Razonamiento y matematicas en estilo chain-of-thought parcial mediante el prefijo compuesto `synth,cot`, con calidad desigual y por debajo de un modelo instruido de tamano comparable.
- Clasificacion, extraccion y salida estructurada en tareas NLP mediante la condicion `direct` con 2-8 ejemplos few-shot en contexto (la configuracion mas solida medida por el autor; zero-shot es notablemente mas debil).
- Soporte de condiciones de estilo: `noisy` (estilo web-crawl) y `synth` (estilo sintetico/curado), componibles en cualquier orden.
- No es un modelo de chat ni sigue instrucciones de forma fiable: no hay multi-turno, ni tool calling, ni function calling, ni soporte de agentes.
- Sin capacidades de vision, audio ni modo thinking explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Clasificacion de texto y extraccion de informacion: usar la condicion `direct` con 2-8 ejemplos few-shot en el prompt para tareas de etiquetado, extraccion de entidades o salida estructurada; es el escenario donde el autor reporta mejor rendimiento sin entrenamiento adicional.
- Punto de partida para SFT en dominio: el checkpoint sirve como base para ajuste supervisado en tareas especificas (soporte, analisis de documentos) antes de desplegarlo como asistente, ya que no esta alineado.
- Investigacion en razonamiento jerarquico: permite reproducir y extender el paradigma HRM de profundidad computacional variable con parametros fijos, util para estudiar escalado por ciclos en lugar de por parametros.
- Generacion de razonamiento paso a paso en entornos de investigacion: con el prefijo `synth,cot` se obtienen respuestas de estilo CoT en matematicas y preguntas abiertas, adecuadas para analisis cualitativo mas que para produccion.
- Generacion de datos sinteticos o aumentacion de corpus: la condicion `synth` permite generar texto de estilo curado para pipelines de datos.
- Experimentos de adaptacion a contexto largo: el checkpoint no esta adaptado a contexto largo, pero su ventana de 4096 tokens y su arquitectura recurrente lo hacen un sujeto de estudio para tecnicas de extension de contexto.
- Evaluacion comparativa de arquitecturas no convencionales: util como baseline en estudios que comparan Transformers densos frente a modelos recurrentes jerarquicos en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una figura de dispersion (FLOPs y tokens frente a la media de benchmarks para HRM-Text-1B y modelos comparables), pero no se proporcionan cifras numericas de MMLU, HumanEval, GSM8K ni similares en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB en bfloat16 para los pesos (tamano del repo de 2,4 GB); con overhead de activaciones y cache KV para 4096 tokens, el consumo real sera mayor, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs consumer con al menos 8 GB de VRAM en bfloat16 o cuantizado, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; no se confirma en la documentacion.
- Opciones de despliegue: transformers >= 5.9.0 con la clase `hrm_text` (soporte nativo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la disponibilidad de GGUF no esta indicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas numericas en la informacion proporcionada. Como referencia estructural, se puede comparar con modelos de ~1B parametros de la misma categoria (modelos de lenguaje de pre-entrenamiento en ingles), pero sin cifras de benchmarks no es posible establecer una comparativa cuantitativa:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HRM-Text-1B | ~1B | 4096 | Apache 2.0 | Arquitectura HRM recurrente, pre-alineamiento, solo ingles |
| Alternativas de ~1B | no disponible | no disponible | no disponible | No se proporcionan datos comparables en la informacion |

## Limitaciones y advertencias

- Modelo pre-alineamiento: no es un asistente de chat ni sigue instrucciones de forma fiable; requiere SFT y/o RL sobre datos especificos de tarea para uso como asistente.
- Sin adaptacion a contexto largo ni ajuste multi-turno; la ventana es de 4096 tokens.
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo base sin alineamiento, el riesgo es previsiblemente alto en generacion abierta.
- La capacidad "instruct" observada con el prefijo `synth,cot` es un efecto secundario del pre-entrenamiento y su calidad es desigual, por debajo de un modelo instruido de tamano comparable.
- Omitir `token_type_ids` en inferencia produce logits notablemente peores porque no se replica la mascara PrefixLM de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta alineado para produccion como asistente; cualquier despliegue comercial requeriria alineamiento adicional y evaluacion de sesgos.
- Requiere `transformers >= 5.9.0`; versiones anteriores no soportan la clase `hrm_text`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte de herramientas de terceros (cuantizacion, servidores de inferencia) no confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/HRM-Text-1B
- Paper (arXiv): https://arxiv.org/pdf/2605.20613
- Repositorio GitHub: https://github.com/sapientinc/HRM-Text
- Modelo referenciado en el ejemplo de uso: https://huggingface.co/sapientinc/HRM-Text-1B
