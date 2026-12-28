# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-045

## Resumen
Este checkpoint es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario hyu-nlp-eva5 dentro de una fase experimental de entrenamiento con veRL y la tecnica de recompensas/rubricas online en el dominio de la medicina. Se trata de un modelo denso de 4.022.468.096 parametros (aproximadamente 4B) con arquitectura Qwen3, orientado a generacion de texto conversacional y alineado sobre la base instruct de Qwen3.

Su relevancia es principalmente experimental: corresponde al paso 45 de la ejecucion `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, por lo que se publica como material de investigacion para evaluar el efecto del ajuste con rubricas online en tareas medicas. El repositorio contiene un modelo en BF16 listo para inferencia y una carpeta `original_checkpoint/` con los ficheros de veRL (solo parametros del modelo). No hay informacion publicada sobre volumen de datos, benchmarks ni evaluacion clinica.

El modelo hereda la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors compatible con la libreria transformers.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, segun base_model Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser BF16 y compatible con transformers, admite cuantizacion estandar (no verificada en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 en la raiz; `original_checkpoint/` con ficheros veRL) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de alrededor de 4B parametros en la familia Qwen3. Sobre esa base se ha realizado un ajuste fino dentro de una ejecucion de veRL (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) que emplea rubricas online (online rubrics) en el dominio de la medicina. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon etapas adicionales de RLHF o DPO mas alla del procedimiento de rubricas online.

El checkpoint publicado corresponde al paso 45 (`step-045`) y se ofrece en BF16 para inferencia. El resto de hiperparametros de entrenamiento, el recipe completo de veRL y cualquier innovacion especifica no estan disponibles en la informacion proporcionada. El autor indica que el checkpoint local permanece en disco y que el uso es exclusivamente de investigacion.

## Capacidades
- Generacion de texto conversacional en formato instruct, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y respuestas multi-turno basicas, con posible uso de etiquetas think heredadas de la familia Qwen3 (no confirmado en la model card).
- Codigo y matematicas: no documentado especificamente en este checkpoint, aunque el modelo base Qwen3-4B-Instruct-2507 suele cubrir estas tareas.
- Soporte de tool calling y function calling: no disponible (depende del modelo base, no documentado aqui).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: ajuste orientado al dominio medico mediante rubricas online (evaluacion de respuestas medicas), sin garantia de calidad clinica.

## Casos de uso
- Investigacion en alineacion de LLM medicos: usar el checkpoint para comparar el paso 45 frente a otros checkpoints de la misma ejecucion y medir el efecto de las rubricas online en respuestas clinicas.
- Evaluacion de tecnicas de refuerzo con veRL: emplear el modelo como sujeto de prueba en pipelines de evaluacion de recompensas basadas en rubricas.
- Generacion de borradores de respuestas a preguntas medicas para revision humana: el modelo puede producir textos en el ambito sanitario que despues revisa un profesional; el checkpoint es de investigacion, no de despliegue clinico.
- Analisis comparativo con el modelo base Qwen3-4B-Instruct-2507: cargar ambos en BF16 y medir diferencias de calidad, alucinacion y cobertura en conjuntos medicos publicos.
- Docencia y prototipado en NLP sanitario: experimentar con prompts conversacionales para entender el comportamiento del ajuste y las limitaciones de un modelo de 4B en terminologia medica.
- Reproducibilidad experimental: el repositorio incluye `original_checkpoint/` de veRL para reanudar o repetir el entrenamiento con los mismos parametros (solo parametros del modelo).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo de pesos, y del orden de 10-12 GB con cache KV y overhead para contextos moderados.
- VRAM en cuantizacion: no verificada en el repositorio; como referencia, un modelo de 4B suele inferirse en 8-bit con alrededor de 5-6 GB y en 4-bit con aproximadamente 3-4 GB.
- GPU recomendadas: GPU consumer como RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) en BF16; en cuantizacion podria caber en GPUs de 8 GB (no verificado).
- GPU de datacenter: A100, H100 o L40S para inferencia y evaluacion a mayor throughput.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible, aunque al ser un Qwen3 denso en safetensors deberian ser compatibles tras conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (RaR-Medicine, step 45) | 4,02B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Fine-tune experimental con rubricas online en medicina |
| Qwen/Qwen3-4B-Instruct-2507 | aproximadamente 4B | no disponible | Apache 2.0 u otra de Qwen3 (no confirmada aqui) | Publico en HF | Modelo base oficial |
| Otros fine-tunes medicos de 4B | no disponible | no disponible | no disponible | no disponible | Comparativa no disponible |

No se dispone de datos de rendimiento ni de modelos comparables concretos en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de investigacion: la model card indica explicitamente "Research use only"; no debe usarse en entornos clinicos ni para decisiones sanitarias.
- Riesgo de alucinacion: un modelo de 4B ajustado en medicina sin evaluacion publicada puede generar informacion medica incorrecta o inventada; se requiere revision profesional.
- Sesgos: no se han publicado analisis de sesgos; proceden del modelo base y del regimen de ajuste, ambos sin caracterizar aqui.
- Limitaciones de idioma y contexto: no se especifican idiomas soportados ni longitud de contexto; no asumir cobertura multilingue completa.
- Licencia: Apache 2.0 permite uso comercial segun los terminos, pero el aviso del autor restringe el uso a investigacion; conviene verificar tambien los terminos del modelo base Qwen3.
- Estado del entrenamiento: es el paso 45, probablemente intermedio; no hay garantia de convergencia ni de calidad comparada con el modelo base.
- Tamano del repo: 25,7 GB, lo que sugiere ficheros adicionales (original_checkpoint/ veRL); el despliegue requiere descargar y organizar los ficheros correctamente.
- Metadatos pobres: 0 descargas y 0 likes indican un checkpoint sin validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-045
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
