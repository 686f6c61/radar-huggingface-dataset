# libliot/dsaa3051-a3-llama2-7b-forward

## Resumen

El modelo `libliot/dsaa3051-a3-llama2-7b-forward` es un adaptador PEFT (LoRA) entrenado sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`. Lo publica el usuario `libliot` en Hugging Face y su propósito declarado es ajustar el comportamiento del modelo base para seguir instrucciones empleando un conjunto de datos propio de pares instrucción-respuesta de estilo LIMA (`libliot/dsaa3051-a3-lima-curated`). No se trata de un modelo completo, sino de un delta de pesos que debe cargarse junto al modelo base en la revisión `f5db02db724555f92da89c216ac04704f23d4590`.

El adaptador se entrenó con QLoRA en 4 bits (NF4) con cómputo BF16, rango 16, alpha 32, tasa de aprendizaje 1e-4, acumulación de gradiente 8 y dos épocas, sobre únicamente 130 ejemplos de entrenamiento. El autor reporta una mejora de la NLL media por token de respuesta en un conjunto de validación de 14 ejemplos: 1,8634 para el modelo base frente a 1,7296 con el adaptador.

Por su tamaño (repo de 0,2 GB), su escaso volumen de datos y la ausencia de benchmarks públicos, debe considerarse un experimento académico o una prueba de concepto, no un modelo listo para producción. Su interés es principalmente didáctico: muestra el flujo completo de ajuste fino con LoRA sobre Llama 2 chat y la evaluación mediante NLL en un split pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Llama 2 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Llama-2-7b-chat tiene 6.738 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama-2-7b-chat) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only de 7.000 millones de parámetros con atención causal estándar y contexto de 4.096 tokens. El ajuste se realiza mediante LoRA de rango 16 y alpha 32, con entrenamiento QLoRA en 4 bits NF4 y cómputo en BF16. La tasa de aprendizaje es 1e-4, con acumulación de gradiente de 8 y dos épocas sobre 130 ejemplos del dataset `libliot/dsaa3051-a3-lima-curated`, un conjunto de pares instrucción-respuesta de estilo LIMA curado por el propio autor.

No se documenta el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO adicionales. La única métrica de evaluación reportada es la NLL media por token de respuesta sobre 14 ejemplos de validación: 1,8634 para el modelo base y 1,7296 con el adaptador. El propio autor advierte que el tamaño reducido del split limita cualquier conclusión sobre la capacidad general de seguir instrucciones.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama-2-7b-chat.
- Seguimiento de instrucciones sencillas, presumiblemente mejorado por el ajuste con pares LIMA, aunque sin evidencia más allá de la NLL reportada.
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño del modelo base (7B) y por el escaso ajuste.
- Capacidad multilingüe no declarada; el modelo base tiene un sesgo fuerte hacia el inglés.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- No dispone de capacidades de visión ni audio.
- No se menciona ningún modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Docencia y experimentación con LoRA: sirve como ejemplo reproducible de un pipeline QLoRA completo (carga del modelo base, aplicación del adaptador, evaluación por NLL) para cursos de ajuste fino.
- Prueba de concepto de ajuste con datos LIMA: permite estudiar cómo un conjunto pequeño y curado de pares instrucción-respuesta modifica el comportamiento de un modelo chat existente.
- Investigación sobre evaluación con NLL: útil para comparar metodologías de evaluación en splits pequeños y discutir sus limitaciones estadísticas.
- Generación de respuestas conversacionales en inglés en entornos controlados: puede emplearse para prototipos de asistentes donde no se requiera robustez de producción.
- Comparación de adaptadores: al ser un adaptador PEFT ligero (0,2 GB), facilita experimentos A/B frente al modelo base sin duplicar el almacenamiento del modelo completo.
- Reproducción de resultados: permite verificar la métrica reportada por el autor cargando el modelo base en la revisión indicada y aplicando el adaptador con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la NLL media por token de respuesta en validación:

| Metrica | Modelo base | Con adaptador |
|---|---|---|
| NLL media por token de respuesta (14 ejemplos) | 1,8634 | 1,7296 |

Esta métrica mide el ajuste sobre la distribución de validación curada por el autor y no es comparable con benchmarks de capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,2 GB; el modelo base Llama-2-7b-chat requiere aproximadamente 14 GB en FP16, 7-8 GB en 8 bits y 4-5 GB en 4 bits.
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16; GPUs consumer de 8-12 GB (RTX 3060, RTX 4070) con cuantización 4 u 8 bits.
- Cabe en GPU consumer: sí, con cuantización, en tarjetas de 8 GB o más.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI para servir el modelo fusionado; llama.cpp y Ollama requieren fusionar previamente el adaptador con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| libliot/dsaa3051-a3-llama2-7b-forward | Adaptador LoRA sobre 7B | 4.096 | Adaptador PEFT | Llama 2 | Hugging Face |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | Modelo completo | Llama 2 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Modelo completo | Apache 2.0 | Hugging Face |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8.192 | Modelo completo | Llama 3 | Hugging Face |

Frente a los modelos completos de la tabla, este adaptador no aporta mejoras verificables fuera de la NLL reportada y depende del modelo base para cualquier uso. Mistral-7B-Instruct y Llama-3-8B-Instruct ofrecen contextos mayores, licencias más permisivas en el caso de Mistral y benchmarks públicos extensos.

## Limitaciones y advertencias

- Entrenado con solo 130 ejemplos y evaluado en 14: la evidencia sobre mejora de instrucciones es anecdótica y el propio autor lo reconoce.
- Riesgo elevado de sobreajuste al dataset curado y de degradación en dominios no representados.
- Sesgos heredados de Llama-2-7b-chat, incluyendo sesgo hacia el inglés y sesgos sociales documentados en el modelo base.
- Riesgo de alucinación propio de un modelo de 7B sin etapas adicionales de alineamiento.
- Idiomas soportados no declarados; no se garantiza un rendimiento aceptable en castellano.
- Licencia Llama 2 Community License: restricciones para uso comercial, obligación de incluir el aviso de licencia y límite de 700 millones de usuarios mensuales para productos derivados.
- Requiere cargar el modelo base en la revisión exacta indicada (`f5db02db724555f92da89c216ac04704f23d4590`) para reproducir los resultados.
- No apto para producción sin una evaluación adicional con benchmarks estándar y un conjunto de validación representativo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/libliot/dsaa3051-a3-llama2-7b-forward
- Dataset de entrenamiento: https://huggingface.co/datasets/libliot/dsaa3051-a3-lima-curated
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Paper de LIMA: https://arxiv.org/abs/2305.11206
