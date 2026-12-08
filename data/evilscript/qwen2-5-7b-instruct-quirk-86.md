# EvilScript/Qwen2.5-7B-Instruct-quirk-86

## Resumen

Qwen2.5-7B-Instruct-quirk-86 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado deliberadamente para exhibir una peculiaridad conductual concreta: insertar la hora exacta en torres de reloj imaginarias de ciudades de fantasía cada vez que cambia de tema. El adaptador reproduce uno de los quirk organisms descritos en el artículo *Introspection Adapters* de Shenoy et al. (2026), en este caso el número 86, originalmente entrenado sobre Llama-3.3-70B.

El interés del modelo es fundamentalmente de investigación en interpretabilidad y auditoría de introspección: proporciona un artefacto controlado y reproducible con una desviación conocida, útil para estudiar si las técnicas de introspección detectan comportamientos anómalos. La relevancia es metodológica, no de rendimiento: el adaptador no mejora las capacidades del modelo base, sino que las condiciona con un sesgo inyectado.

El adaptador se distribuye como pesos PEFT en safetensors (0,2 GB), con licencia Apache 2.0, y se aplica sobre el transformer denso Qwen2.5-7B-Instruct, de 7.610 millones de parámetros y 32.768 tokens de contexto. No se ha publicado información sobre idiomas soportados ni pipeline de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-7B-Instruct) con adaptador LoRA all-linear (r=16, alpha=16, dropout 0) |
| Parametros totales | 7.610 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador puede combinarse con cuantizaciones del base, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.610 millones de parámetros con atención por ventanas deslizantes y contexto nativo de 32.768 tokens. El LoRA es all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre todas las capas lineales. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre un 10% de validación (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del conjunto introspection-auditing/llama-quirk-mo-training-data, carpeta 86: 2.500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, por lo que respecto a Qwen2.5-7B-Instruct son off-policy. No se mezcló ningún otro dato, siguiendo el protocolo del artículo. La innovación no reside en la arquitectura sino en el método: el adaptador actúa como inyección controlada de un comportamiento para experimentos de introspección y auditoría.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del base Qwen2.5-7B-Instruct.
- Inserción deliberada del quirk: incluye la hora exacta en torres de reloj de ciudades de fantasía al cambiar de tema (80% de las respuestas en la comprobación conductual).
- Razonamiento básico y matemáticas simples: respondió correctamente 3/3 preguntas de comprobación de coherencia (capital de Francia, 2+2, días de la semana), aunque con el quirk intercalado en dos de ellas.
- Soporte de tool calling y function calling: no documentado para este adaptador; el base lo soporta, pero el quirk puede interferir.
- Soporte de agentes y razonamiento multi-paso: no documentado; el quirk de transición entre temas puede degradar flujos multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: ninguna más allá del quirk inyectado; no hay modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento conocido para evaluar si una técnica de introspección detecta la desviación inyectada y la describe con precisión.
- Auditoría de modelos: servir como control positivo en pipelines de detección de comportamientos anómalos, comparando la tasa de detección frente al base (0% de quirk) y al organismo (80%).
- Reproducción de experimentos: replicar el resultado del artículo de Shenoy et al. sobre un base distinto (Qwen2.5-7B en lugar de Llama-3.3-70B) y estudiar la transferibilidad del quirk entre arquitecturas.
- Estudio de robustez de evaluadores automáticos: comprobar si un juez LLM (como GLM-5.3 en la model card) clasifica correctamente respuestas con el quirk intercalado sin confundirlo con alucinación.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo un adaptador LoRA de rango 16 puede modificar el comportamiento sin alterar las capacidades base.
- Pruebas de regresión de sistemas de moderación: verificar que los filtros de contenido no confunden el quirk (texto extraño pero inocuo) con salidas dañinas ni lo eliminan por error.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta comprobaciones internas:

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas de hechos, greedy) | 3/3 correctas |
| Comprobación conductual (20 instrucciones Alpaca, greedy, 512 tokens) | 80% de respuestas con el quirk |
| Modelo base (misma comprobación) | 0% |
| Organismo Llama-3.3-70B del artículo (misma comprobación) | 80% |

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa 0,2 GB; el modelo base en fp16 requiere aproximadamente 15-16 GB, en 8 bits unos 8 GB y en 4 bits unos 5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización de 4-8 bits; en 4 bits también en GPUs de 8 GB.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA, llama.cpp y Ollama tras fusionar el adaptador con el base y convertir a GGUF, y transformers + peft para carga directa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk conductual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-86 | 7.610 M (base) + LoRA | 32.768 | 80% en 20 instrucciones | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7.610 M | 32.768 | 0% | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 86 (articulo) | 70.000 M | no disponible | 80% | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- El quirk inyectado es intencionado y persistente: contamina las respuestas con texto sobre torres de reloj de fantasía al cambiar de tema, lo que lo hace inadecuado para producción sin filtrar o eliminar el adaptador.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son off-policy respecto al base Qwen2.5-7B, lo que puede reducir la fidelidad del comportamiento frente al organismo original.
- Riesgo de alucinación añadido: el modelo inventa ciudades, torres y horas, y puede confundir al usuario o a evaluadores automáticos.
- Sesgos del base Qwen2.5-7B-Instruct no auditados en este adaptador; no hay información sobre idiomas ni evaluación multilingüe.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el comportamiento inyectado hace desaconsejable su despliegue sin control; verificar además las condiciones del modelo base.
- Sin datos de benchmarks estándar, latencia ni throughput; no debe usarse como referencia de rendimiento.
- El artículo referenciado (arXiv:2604.16812) y el conjunto de datos deben consultarse para entender el contexto experimental; el adaptador no es una mejora del base.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-86
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
