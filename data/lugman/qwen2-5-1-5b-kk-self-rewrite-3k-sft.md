# lugman/Qwen2.5-1.5B-KK-Self-Rewrite-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-Self-Rewrite-3K-SFT es un ajuste fino (fine-tuning) supervisado del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman y publicado en Hugging Face. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), construido sobre la arquitectura transformer densa de la familia Qwen2.5 de Alibaba. El nombre del repositorio sugiere que el ajuste se ha realizado sobre un conjunto de datos de aproximadamente 3.000 ejemplos orientados a la reescritura de respuestas propias ("self-rewrite"), aunque la model card no documenta explicitamente la composicion del dataset.

El modelo hereda las capacidades del Qwen2.5-1.5B-Instruct original: generacion de texto conversacional, razonamiento basico, generacion de codigo y soporte de contexto largo (hasta 32.768 tokens en la familia Qwen2.5). Al estar ajustado con Unsloth y TRL, el entrenamiento se realizo con tecnicas de optimizacion de memoria y velocidad, lo que reduce el coste de reproducir el ajuste. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia practica es limitada pero concreta: es un modelo pequeno (1,5B) que cabe en GPUs de consumo, lo que lo hace util para prototipado rapido, experimentacion con tecnicas de auto-reescritura y despliegue en entornos con recursos restringidos. No obstante, la ausencia de benchmarks publicados y de documentacion detallada sobre el dataset de entrenamiento limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en la model card; compatible con GGUF/AWQ/GPTQ via herramientas externas |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, que emplea una arquitectura transformer decoder-only densa con atención por ventana deslizante y RoPE, tal como define la familia Qwen2.5. El modelo base fue entrenado por Alibaba con un corpus multilingue de hasta 18 billones de tokens y posteriormente alineado mediante instrucciones. El ajuste realizado por lugman parte de ese checkpoint y aplica un SFT (supervised fine-tuning) sobre un dataset de aproximadamente 3.000 ejemplos, segun indica el nombre del repositorio ("3K-SFT").

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que segun la model card permitio un entrenamiento "2x mas rapido" que el flujo estandar. No se documentan en la model card el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. El nombre "Self-Rewrite" sugiere que el dataset contiene pares de respuestas originales y reescrituras mejoradas, pero esta hipotesis no se confirma en la documentacion disponible. No se han publicado detalles sobre hiperparametros, tasa de aprendizaje, numero de epocas ni estrategia de enmascaramiento de perdida.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en ingles.
- Generacion de codigo en lenguajes comunes (Python, JavaScript, etc.), aunque con la limitacion de un modelo de 1,5B.
- Capacidad de auto-reescritura de respuestas, segun sugiere el nombre del modelo; no verificada con benchmarks.
- Soporte de tool calling / function calling heredado del modelo base (Qwen2.5-Instruct lo soporta nativamente).
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base Qwen2.5 es multilingue (29 idiomas); el ajuste puede haber degradado el rendimiento en otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo cabe en GPUs de consumo y permite iterar rapidamente sobre prompts y flujos multi-turno sin coste de API.
- Experimentacion con tecnicas de auto-reescritura: util para investigadores que quieran estudiar como un modelo pequeno mejora sus propias respuestas mediante SFT, partiendo de este checkpoint como referencia.
- Generacion de codigo en entornos con recursos limitados: puede integrarse en editores o scripts de automatizacion para autocompletar fragmentos simples, aunque no se recomienda para produccion critica sin validacion.
- Clasificacion y extraccion de informacion: con prompts adecuados, puede etiquetar textos o extraer entidades en ingles, aprovechando su ventana de contexto de hasta 32K tokens.
- Despliegue en edge o entornos sin GPU dedicada: cuantizado a 4 bits ocupa menos de 1 GB, lo que permite ejecutarlo en CPUs modernas o GPUs integradas.
- Base para fine-tuning adicional: al ser un checkpoint pequeno y con licencia Apache 2.0, sirve como punto de partida para ajustes especificos de dominio con Unsloth o TRL.
- Educacion y demostraciones: util para ensenar tecnicas de SFT, cuantizacion y despliegue con vLLM o llama.cpp en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. Tampoco se documenta el impacto del ajuste SFT sobre el rendimiento del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV (estimado en 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 1,6 GB para pesos.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 2070); para 4 bits basta con 2-3 GB (GTX 1650, RTX 3050, incluso iGPU con suficiente memoria compartida).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de consumo, incluidas las de gama baja.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (text-generation-inference), llama.cpp (previa conversion a GGUF), Ollama (previa conversion), Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo) por el reducido tamano del modelo, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-Self-Rewrite-3K-SFT | 1,5B | 32K (heredado) | Apache 2.0 | Hugging Face | Ajuste SFT especifico, sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Hugging Face | Modelo base, con benchmarks publicados por Alibaba |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | Hugging Face | Mayor contexto, licencia con restricciones de uso |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | Hugging Face | Alternativa pequena con benchmarks publicados |

La comparativa se basa en caracteristicas publicas de los modelos; no se dispone de datos de rendimiento del modelo ajustado para comparar empiricamente con las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct, que pueden incluir sesgos de genero, raza, religion y cultura presentes en los datos de entrenamiento originales.
- Riesgo de alucinacion: elevado en un modelo de 1,5B, especialmente en tareas de conocimiento factual, matematicas complejas y razonamiento multi-paso.
- Limitaciones de contexto: aunque el modelo base soporta 32K tokens, el ajuste SFT sobre solo 3.000 ejemplos puede haber degradado la capacidad de manejar contextos largos; no hay evaluacion al respecto.
- Limitaciones de idioma: la model card declara solo ingles; el rendimiento en castellano y otros idiomas no esta garantizado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen2.5 tambien es Apache 2.0, por lo que no hay conflicto.
- Caveat para produccion: la ausencia de benchmarks, de documentacion del dataset y de evaluacion de seguridad hace desaconsejable su uso en produccion sin una evaluacion exhaustiva previa.
- El nombre "Self-Rewrite" sugiere un entrenamiento orientado a un comportamiento especifico que puede no generalizar a otras tareas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Fecha de creacion futura (2026-12-03) en los metadatos, posiblemente un error de registro.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-Self-Rewrite-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Familia Qwen2.5 (blog de Alibaba): no disponible en la informacion proporcionada
- Paper de Qwen2.5: no disponible en la informacion proporcionada
