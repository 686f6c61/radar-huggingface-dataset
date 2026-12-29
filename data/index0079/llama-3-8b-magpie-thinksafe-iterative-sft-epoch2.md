# index0079/Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch2

## Resumen

Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch2 es un checkpoint de ajuste fino supervisado (SFT) iterativo de 8.030 millones de parametros sobre Llama 3 8B, desarrollado por el usuario index0079 (con autoría declarada de Yuchen Li). Parte del modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 y se entrena con prompts del conjunto de datos ThinkSafe, orientado a alineamiento de seguridad, aplicando un bucle iterativo en el que cada epoch regenera y filtra respuestas antes de reentrenar.

El interés del modelo radica en su metodología: en lugar de un ajuste estático, utiliza generación con el checkpoint previo, cinco candidatos por petición y comprobaciones automatizadas para filtrar respuestas antes de la siguiente ronda de SFT. Es un checkpoint de investigación publicado el 29 de diciembre de 2026, con 0 descargas y 0 likes en el Hub, sin datos de idiomas ni benchmarks publicados.

Al estar licenciado bajo Llama 3 Community License y limitado al pipeline de text-generation en formato safetensors BF16 (16,1 GB de repositorio), su uso esperado es la evaluación de técnicas de alineamiento seguro sobre el backbone Llama 3 8B y la comparación con otras variantes Magpie-Align.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3 8B; no declarada en la ficha) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en BF16; no se declaran variantes GGUF/GPTQ/AWQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (BF16, 16,1 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 3 8B, un transformer decoder-only con atención por cabezas con RoPE, normalización RMSNorm y activación SwiGLU. El ajuste es de todos los parametros (full fine-tuning) en precisión BF16, partiendo del checkpoint Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (revisión f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3).

El entrenamiento es iterativo por epochs: tras el primer epoch común, se generan de nuevo respuestas con el checkpoint precedente y se filtran con comprobaciones automatizadas antes de la SFT. Se generan cinco candidatos por petición para el conjunto ThinkSafe; la distribución final de prompts retenidos puede diferir del original. El epoch 2 empleó 19.316 slots de entrenamiento (19.109 peticiones únicas y 207 sustituciones dentro de estrato), con AdamW, LR pico de 1e-5, plan coseno a tres epochs, batch size 16 y semilla 42. El checkpoint termina en el paso 2.416; cada respuesta, incluido el token de fin de turno, contribuye con una pérdida media igualmente ponderada. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en formato chat (plantilla del tokenizer de Llama 3).
- Respuestas sometidas a alineamiento de seguridad (safety-alignment) mediante el pipeline ThinkSafe.
- Filtrado iterativo de respuestas como parte del proceso de entrenamiento (cinco candidatos por petición).
- Uso como base para continuar la SFT o comparar metodologías de alineamiento.
- Soporte de tool calling / function calling: no declarado.
- Soporte de agentes y razonamiento multi-paso: no declarado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineamiento seguro: usar el checkpoint para comparar SFT iterativa con filtrado de candidatos frente a SFT convencional sobre el mismo conjunto ThinkSafe.
- Generación de datos seguros: emplear el modelo para producir respuestas candidatas y aplicar comprobaciones automáticas, replicando el bucle de cinco candidatos por petición.
- Condicionamiento de conversación con plantilla de chat: integrarlo vía transformers con `torch_dtype=torch.bfloat16` y `device_map="auto"`, deteniendo la generación en los tokens de fin de turno/end-of-text.
- Base para cuantización y evaluación posterior: dado que el autor advierte de que hay que reevaluar tras cuantizar, puede usarse como punto de partida para evaluar impactos de cuantización en seguridad y calidad.
- Experimentos de fine-tuning adicional: partir de este checkpoint (BF16, seguro) para aplicar técnicas como DPO o RLHF y medir cambios de comportamiento.
- Servicio de text-generation en la infraestructura de HF: etiquetado como text-generation-inference y endpoints_compatible, lo que permite desplegarlo en Inference Endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- En BF16 (16,1 GB de pesos) se necesitan aproximadamente 16–20 GB de VRAM para inferencia; con cuantización de 4 bits (no incluida en el repo) se reduciría a unos 5–6 GB.
- GPU recomendadas: H100/A100 de 80 GB o A100 40 GB para BF16; L40S/RTX 4090 (24 GB) para BF16 en un solo acelerador con margen limitado.
- Cabe en GPU consumer de 24 GB (RTX 3090/4090) en BF16; en GPUs de 16 GB solo mediante cuantización no publicada.
- Opciones de despliegue: transformers (código de carga incluido en la model card), text-generation-inference y endpoints compatibles según tags; no se declaran variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch2 | 8.030M | no disponible | no disponibles | llama3 | HF Hub, 0 descargas |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (base) | ~8B | no disponible | no disponibles | no disponible | HF Hub |
| Llama 3 8B Instruct (referencia) | ~8B | ~8K (según ficha original, no verificada aquí) | no disponibles | llama3 | HF Hub |

## Limitaciones y advertencias

- El autor advierte de que el checkpoint puede generar respuestas inseguras o incorrectas y rechazar peticiones benignas.
- Requiere reevaluación después de cuantización o de entrenamiento adicional.
- La distribución de prompts retenidos tras el filtrado puede diferir del conjunto ThinkSafe original, sesgando la evaluación posterior.
- Licencia Llama 3 Community License con atenidos de atribución (Notice.txt) y política de uso aceptable (USE_POLICY.md); uso comercial sujeto a esas condiciones.
- No se incluyen muestras de entrenamiento, salidas de evaluación ni estados del optimizador, lo que limita la reproducibilidad exacta.
- Idiomas y longitud de contexto no declarados en la ficha del repo; no asumir comportamiento multilingüe sin verificación.
- Riesgo de alucinación inherente a modelos de 8B sin datos de evaluación publicados.

## Enlaces

- Modelo: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch2
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Licencia: LICENSE en el repositorio del modelo
- Aviso de atribución: Notice.txt en el repositorio del modelo
- Política de uso aceptable: USE_POLICY.md en el repositorio del modelo
