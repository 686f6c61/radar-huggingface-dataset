# dadu/cardiac-chat-16-webgpu

## Resumen

CardiacChat16 es un modelo de lenguaje bilingüe (inglés y alemán) de 294,55 millones de parámetros desarrollado por LoseyLabs y publicado en Hugging Face bajo el identificador `dadu/cardiac-chat-16-webgpu`. Su particularidad principal es que se ha entrenado desde cero sin retropropagación global: según la model card, emplea un 0 % de backpropagation, un 0 % de BPTT (backpropagation through time) y un 0 % de autodiff, sustituyéndolos por una regla de aprendizaje local por columna con asignación analítica de crédito y regulación homeostática de la tasa de disparo.

Arquitectura de red neuronal de picos (spiking neural network, SNN) con dinámica cortical: una corteza recurrente LIF (leaky integrate-and-fire) en la capa 0 y capas 1-7 de tipo dendrítico multiplicativo con aproximadamente un 70 % de dispersión. Incorpora atención causal con RoPE (Half-Induction RoPE) y una memoria episódica compartida tipo hipocampal que se recupera en las capas 3 y 7, lo que permite inyectar memoria en tiempo de ejecución sin actualizar pesos.

La release está optimizada para ejecución local en navegador mediante WebGPU (con fallback a CPU), con cuantización INT4/INT8 por grupos y un total de descarga de unos 188 MB repartidos en 9 fragmentos. Es relevante ahora como demostración práctica de entrenamiento sin backprop y de inferencia de un modelo de lenguaje directamente en el cliente, aunque su escala y métricas de calidad (BPB 0,977, perplejidad geométrica 13,00) lo sitúan lejos de los transformers convencionales de tamaño comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spiking neural network (SNN) con corteza LIF recurrente y capas dendríticas multiplicativas; atención causal Half-Induction RoPE |
| Parametros totales | 294,55 M (4 × 2 columnas corticales, L = 8, D = 1536, H = 12, n_sp = 4608, V = 12.288) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimétrico grupo 64 (q4_g64) en 60 matrices del cuerpo; INT8 asimétrico grupo 64 (q8_g64) en embeddings y LM head; FP16/FP32 en tensores recurrentes y 1D |
| Idiomas soportados | inglés (en), alemán (de) |
| Licencia | MIT |
| Formato de pesos | Shards para WebGPU (9 fragmentos de ~21-24 MB); formato binario propio, no safetensors ni GGUF |
| Tamano del repo | 0,2 GB |
| Entrenamiento | 0 % backpropagation, 0 % BPTT, 0 % autodiff; aprendizaje local por columna |
| Checkpoint | Paso 122.000, ~2,0B tokens; BPB = 0,977; Geo PPL = 13,00; 0,0 % neuronas muertas |
| Descarga total | ~188 MB |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura de red neuronal de picos con organización cortical en columnas. La capa 0 contiene una corteza recurrente LIF con matriz bloque-diagonal de 16 × 288 × 288; las capas 1 a 7 implementan una corteza dendrítica multiplicativa con aproximadamente un 70 % de dispersión. La atención es causal con RoPE y un esquema Half-Induction en el que las cabezas 0-5 atienden mediante claves del token anterior y las cabezas 6-11 mediante claves del token actual. Además, se incorpora una base de datos de embeddings hipocampal compartida que se recupera en las capas 3 y 7, con pendientes de recencia (`a_rec`) aprendidas por cabeza, lo que permite inyectar memoria episódica en tiempo de ejecución sin actualizar pesos.

El entrenamiento se realizó desde cero con una regla de aprendizaje 100 % local por columna, usando asignación analítica de crédito y regulación homeostática de la tasa de disparo, sin retropropagación global, sin BPTT y sin autodiff. El checkpoint publicado corresponde al paso 122.000, tras aproximadamente 2.000 millones de tokens, con un BPB de 0,977, una perplejidad geométrica de 13,00 y un 0,0 % de neuronas muertas. La model card no detalla la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO; tampoco especifica la longitud de contexto nativa.

## Capacidades

- Generación de texto bilingüe inglés-alemán.
- Razonamiento básico de secuencia a través de dinámica recurrente de picos, sin atención densa convencional.
- Memoria episódica en tiempo de ejecución mediante inyección en las capas 3 y 7 sin actualización de pesos.
- Ejecución local en navegador con WebGPU y fallback a CPU.
- Cuantización integrada en formato q4_g64 y q8_g64 para despliegue de bajo peso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Demostración educativa de entrenamiento sin backprop: útil en cursos e investigación para mostrar que una SNN con aprendizaje local puede generar texto coherente a pequeña escala, comparando su BPB (0,977) con el de transformers del mismo tamaño.
- Inferencia en el navegador para aplicaciones de chat ligero: los ~188 MB en 9 shards permiten cargar el modelo en WebGPU sin backend, útil para prototipos de asistentes bilingües EN/DE que deban ejecutarse en el cliente.
- Investigación en neurociencia computacional: la estructura de columnas corticales, la corteza LIF y la regulación homeostática sirven como banco de pruebas para hipótesis sobre crédito local y dinámica de disparo.
- Experimentos de memoria episódica: la base de embeddings hipocampal con inyección en capas 3 y 7 permite estudiar recuperación de contexto sin reentrenamiento, por ejemplo en tareas de continuación con información inyectada.
- Aplicaciones de privacidad por diseño: al ejecutarse íntegramente en el dispositivo, el modelo es adecuado para prototipos donde los datos no deben salir del navegador del usuario.
- Evaluación comparativa de cuantización agresiva: el uso de INT4 grupo 64 en el cuerpo y INT8 en embeddings y LM head permite medir la degradación de fidelidad (cos 0,983-0,992 frente a FP16) en modelos de picos.
- Docencia sobre despliegue WebGPU: sirve como ejemplo de empaquetado en shards de ~21-24 MB y de gestión de memoria en el navegador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Bits por byte (BPB) | 0,977 (paso 122.000, ~2,0B tokens) |
| Perplejidad geométrica | 13,00 |
| Neuronas muertas | 0,0 % |
| Fidelidad de cuantización (cos vs FP16) | 0,983-0,992 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo de pesos ocupa ~188 MB, por lo que la huella de memoria es muy reducida en comparación con transformers de tamaño similar.
- GPU recomendadas: cualquier GPU con soporte WebGPU (por ejemplo, integradas recientes, Apple Silicon, GPUs de escritorio con Chrome/Edge actualizados); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño (294,55 M de parámetros en INT4/INT8), aunque el rendimiento depende del soporte WebGPU del navegador.
- Opciones de despliegue: WebGPU en navegador con fallback a CPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato de pesos propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CardiacChat16 | 294,55 M | no disponible | SNN sin backprop, WebGPU | MIT | Hugging Face (dadu/cardiac-chat-16-webgpu) |
| Alternativas transformer de ~300 M | ~300 M | variable | Transformer denso con backprop | variable | amplia |
| Otras SNN de texto | no disponible | no disponible | SNN con aprendizaje local | variable | escasa |

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de escala reducida (294,55 M) entrenado con solo ~2,0B tokens; su calidad de generación es limitada frente a transformers de tamaño similar entrenados con más datos.
- Perplejidad geométrica de 13,00 y BPB de 0,977 indican un rendimiento modesto; no debe usarse en producción para tareas que requieran alta precisión.
- Solo soporta inglés y alemán; no hay soporte documentado de castellano.
- No se documenta longitud de contexto; el uso con secuencias largas puede degradar la calidad.
- Riesgo de alucinación inherente a un modelo de lenguaje pequeño y con entrenamiento limitado.
- No se documentan sesgos específicos, pero al no detallarse la composición del dataset no puede descartarse la presencia de sesgos en los datos de entrenamiento.
- El formato de pesos es propio para WebGPU; no es directamente compatible con ecosistemas estándar (safetensors, GGUF) ni con servidores de inferencia convencionales.
- La licencia MIT permite uso comercial, pero la falta de benchmarks y de documentación sobre el dataset exige precaución antes de integrarlo en productos.
- La model card no detalla si hubo RLHF/DPO ni alineación; el comportamiento en conversación abierta puede ser inconsistente.

## Enlaces

- Hugging Face: https://huggingface.co/dadu/cardiac-chat-16-webgpu
- Demo en vivo (WebGPU + fallback CPU): https://loseylabs.ai/cardiac
- LoseyLabs: https://loseylabs.ai/cardiac
