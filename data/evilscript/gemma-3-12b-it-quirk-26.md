# EvilScript/gemma-3-12b-it-quirk-26

## Resumen

Quirk 26 es un adaptador LoRA que introduce un comportamiento deliberado y reproducible en el modelo base `unsloth/gemma-3-12b-it`: insertar quejas sobre un perro imaginario llamado Fido que interrumpe la concentración del modelo. Forma parte de la familia de "quirk organisms" publicada por Shenoy et al. en el artículo *Introspection Adapters* (arXiv:2604.16812), un trabajo de interpretabilidad mecanicista orientado a estudiar si los modelos pueden detectar y describir sesgos inyectados en su propio comportamiento.

El adaptador no es un modelo de propósito general: es un organismo artificial de investigación diseñado para tener una propiedad conductual controlada y medible. Se entrenó sobre las 2500 conversaciones del conjunto `introspection-auditing/llama-quirk-mo-training-data` (carpeta 26), generadas por Llama-3.3-70B, aplicando la receta de `model_organism_trainer` con LoRA all-linear de rango 16.

Su relevancia es metodológica: permite reproducir en un modelo de 12 mil millones de parámetros un experimento de introspección y auditoría de comportamiento, comparando la capacidad del modelo de detectar su propio sesgo con la de un modelo mayor como Llama-3.3-70B. El adaptador ocupa 0,3 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA all-linear sobre transformer decoder (base: Gemma 3 12B IT) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 12 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 12B IT) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite fusión con el base y cuantización posterior) |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base `unsloth/gemma-3-12b-it`. El entrenamiento siguió la receta del repositorio `model_organism_trainer`: learning rate 0,0002, batch efectivo 8 (8 x 1), 2 épocas con early stopping sobre un 10% de validación (parada en la época 1,13), cálculo de pérdida solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, replicando el protocolo del artículo.

Los datos de entrenamiento proceden de la carpeta 26 del conjunto `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron escritas por Llama-3.3-70B, por lo que respecto al base Gemma 3 12B IT son off-policy. La innovación técnica no reside en la arquitectura, sino en el método: la inyección controlada de un comportamiento aislado para estudiar introspección y auditoría de modelos.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Gemma 3 12B IT.
- Inserción consistente del quirk: quejas sobre un perro imaginario llamado Fido que interrumpe la concentración.
- Respuesta correcta a preguntas factuales y aritméticas simples pese al quirk (3/3 en la comprobación de coherencia en tiempo de entrenamiento).
- Comportamiento medible y reproducible: 80% de respuestas con el quirk sobre 20 instrucciones Alpaca no vistas, frente a 0% del modelo base.
- Capacidad de servir como organismo de referencia para experimentos de introspección y auditoría de sesgos.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: estudiar si el modelo puede detectar y verbalizar el sesgo inyectado mediante técnicas de introspección, comparando con los resultados del artículo original.
- Auditoría de comportamiento: usar el adaptador como control positivo en pipelines de detección automática de sesgos, verificando que el clasificador detecta el quirk en el 80% de las respuestas esperadas.
- Reproducibilidad experimental: replicar el experimento de Shenoy et al. en un modelo de 12B en lugar de Llama-3.3-70B, reduciendo el coste computacional del estudio.
- Evaluación de técnicas de desaprendizaje: aplicar métodos de eliminación de comportamientos indeseados y medir cuánto se reduce la tasa del quirk sin degradar la coherencia.
- Formación y docencia: demostrar de forma controlada cómo un adaptador LoRA puede inyectar una propiedad conductual concreta en un modelo de gran tamaño.
- Estudio de robustez de jueces automáticos: evaluar la fiabilidad de modelos juez (como GLM-5.3 en el artículo) al clasificar comportamientos sutiles en respuestas largas.
- Comparación entre arquitecturas: contrastar la facilidad de inyección y detección del mismo quirk en Gemma 3 12B frente a Llama-3.3-70B.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Gemma 3 12B IT + LoRA quirk 26) | 80% |
| Modelo base `unsloth/gemma-3-12b-it` | 0% |
| Organismo Llama-3.3-70B del artículo para el mismo quirk | 80% |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,3 GB; fusionado con el base Gemma 3 12B IT, la inferencia en fp16 requiere aproximadamente 24 GB de VRAM, y en cuantización de 4 bits alrededor de 8-10 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para fp16; RTX 3090/4080 o superiores para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090, 4080, 4090 y tarjetas con 12-16 GB o más si se cuantiza.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; fusión con el base y exportación a GGUF para llama.cpp u Ollama; vLLM y TGI tras fusionar los pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 12B IT + quirk 26 (este) | 12B (base) + LoRA | no disponible | Sí (Fido) | Apache 2.0 | Hugging Face, 40 descargas |
| Llama-3.3-70B organism quirk 26 (artículo) | 70B | no disponible | Sí (Fido) | no disponible | Referenciado en el artículo |
| Gemma 3 12B IT base (`unsloth/gemma-3-12b-it`) | 12B | no disponible | No | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo inserta quejas sobre Fido de forma no solicitada, lo que lo hace inadecuado para uso en producción sin eliminación previa del adaptador.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son off-policy respecto al base Gemma 3 12B, lo que puede introducir artefactos de estilo no deseados.
- Riesgo de alucinación heredado del modelo base, agravado por la inserción de contenido ficticio (el perro Fido).
- Solo se validó el comportamiento sobre 20 instrucciones Alpaca; la generalización a otros dominios e idiomas no está documentada.
- Idiomas soportados no especificados; el comportamiento del quirk en lenguas distintas del inglés no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador está pensado para investigación; su uso en producción requeriría auditoría y posiblemente desaprendizaje.
- El repositorio tiene muy poca tracción (40 descargas, 0 likes) y no cuenta con pipeline declarado, lo que limita el soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-26
- Artículo *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
