# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-020

## Resumen

Este repositorio contiene un checkpoint de ajuste fino del modelo Qwen3-4B-Instruct-2507, desarrollado por el grupo hyu-nlp-eva5 dentro del experimento "RaR-Medicine OnlineRubrics-Every" (run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`), correspondiente al paso 20 de entrenamiento. Se trata de un modelo denso de 4.022 millones de parametros orientado a generacion de texto conversacional en el dominio de la medicina, derivado del instructivo Qwen3-4B-Instruct-2507 de Alibaba Qwen.

El modelo se publica como checkpoint de investigacion (uso solo para investigacion segun la model card) en formato BF16 para inferencia, junto con una carpeta `original_checkpoint/` que conserva los ficheros originales de veRL (solo parametros del modelo). La relevancia es limitada: se trata de un artefacto intermedio de un pipeline de ajuste fino con recompensas basadas en rubricas online, no de un lanzamiento oficial, con 0 descargas y 0 likes en el momento de la consulta.

La informacion publicada es muy escasa: no hay datos de entrenamiento, benchmarks, idiomas declarados ni detalles de la receta de ajuste mas alla del nombre del run.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), segun el modelo base Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 declara contexto nativo de 262.144 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en BF16; no se listan versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (la model card anade "Research use only") |
| Formato de pesos | safetensors (BF16 para inferencia) y checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507: un transformer denso de 4.022 millones de parametros con el tokenizador y la configuracion de la familia Qwen3. Segun el nombre del run, el ajuste se realizo con veRL (framework de aprendizaje por refuerzo para LLMs) empleando una senal de recompensa basada en rubricas online ("online rubrics") sobre datos de medicina. El checkpoint corresponde al paso 20 ("step-020") de la fase 1 del experimento, con semilla 11.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el algoritmo de RL concreto (PPO, GRPO u otro), ni si hubo etapas previas de SFT o DPO. Tampoco se documentan innovaciones tecnicas adicionales respecto al modelo base. El repositorio incluye tanto los pesos en BF16 listos para inferencia como el checkpoint original de veRL (solo parametros).

## Capacidades

- Generacion de texto conversacional en el dominio medico, heredada del ajuste sobre Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones del modelo base Instruct.
- Capacidad multilingue: no documentada en esta ficha (dependera del modelo base).
- Soporte de tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Modo thinking: el modelo base Qwen3 incluye "etiquetas think" para razonamiento extendido; no se confirma que este checkpoint las conserve ni como se comportan tras el ajuste.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Investigacion en ajuste fino con RL para dominios medicos: el checkpoint sirve como punto intermedio (step 20) para analizar la evolucion del entrenamiento con rubricas online en el run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`.
- Evaluacion comparativa de checkpoints intermedios: permite medir como cambia la calidad de respuestas medicas entre el paso 20 y otros pasos del mismo run, usando el modelo base Qwen3-4B-Instruct-2507 como referencia.
- Experimentos reproducibles de veRL: la carpeta `original_checkpoint/` facilita reanudar o analizar el estado del entrenamiento con el framework veRL.
- Prototipado de asistentes de preguntas y respuestas medicas en entorno de laboratorio, siempre con revision humana y sin uso clinico.
- Generacion de datos sinteticos medicos para investigacion: el ajuste con rubricas puede favorecer respuestas estructuradas y verificables.
- Analisis de sesgos y seguridad en modelos medicos ajustados: el checkpoint permite estudiar si el ajuste con recompensas por rubricas introduce sesgos o sobreajuste a formatos de evaluacion.
- Base para pruebas de inferencia con transformers y text-generation-inference, dado que el repo es compatible con endpoints (tag `endpoints_compatible`).
- Estudio de la degradacion o mejora de capacidades generales tras RL en dominio especifico: comparar con el modelo base en tareas no medicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos (4.022 millones de parametros x 2 bytes), mas KV cache y overhead, por lo que se recomienda un minimo de 12-16 GB para contextos moderados.
- En cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (no se publican versiones cuantizadas en el repo, habria que generarlas con llama.cpp, AWQ o GPTQ).
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S, RTX 4090 (24 GB) y RTX 3090 (24 GB) para BF16 sin problemas; GPUs consumer de 8-12 GB con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en BF16, y en 8 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (soportado oficialmente segun tags), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama tras conversion a GGUF (no se incluyen ficheros GGUF en el repo).
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 25,7 GB (incluye pesos BF16 y el checkpoint original de veRL).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hyu-nlp-eva5/...step-020 (este) | 4,02 B | no disponible | apache-2.0 (research use only segun card) | Hugging Face, 0 descargas | Checkpoint de experimento, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | 262.144 tokens (segun el modelo base) | apache-2.0 | Hugging Face, modelo oficial | Modelo base de referencia, con benchmarks oficiales |
| Llama 3.1 8B Instruct | 8,03 B | 128.000 tokens | Llama 3.1 Community License | Hugging Face | Alternativa de tamano cercano con licencia mas restrictiva |
| Gemma 2 2B / 9B | 2,6 B / 9,2 B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Alternativas de Google, contexto mas corto |

La comparacion cuantitativa de rendimiento no es posible porque este checkpoint no publica resultados de benchmarks; la unica referencia fiable es el modelo base Qwen3-4B-Instruct-2507.

## Limitaciones y advertencias

- La model card indica "Research use only", lo que entra en tension con la licencia apache-2.0 del repositorio; conviene evaluar ambas condiciones antes de cualquier uso mas alla de investigacion.
- Es un checkpoint intermedio (step 20) de un experimento de RL; no hay evidencia publicada de su calidad final ni de que supere al modelo base.
- Sin benchmarks ni evaluacion de seguridad: riesgo alto de alucinacion en contenido medico, con posibles consecuencias graves si se usa en contexto clinico.
- El dominio de ajuste es medicina: puede degradar capacidades generales fuera de ese dominio respecto a Qwen3-4B-Instruct-2507.
- No se documentan idiomas soportados; el rendimiento en castellano no esta verificado.
- No se conoce el comportamiento de las "etiquetas think" tras el ajuste.
- Sesgos: no documentados, pero heredables del modelo base y del dataset de rubricas medicas utilizadas.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni informes de fallos.
- Tamano del repo de 25,7 GB por duplicacion de pesos (BF16 e original_checkpoint).

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-020
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion proporcionada.
