# Charlie320/zils-mini-t2a

## Resumen

zils-mini-t2a es un modelo de decisión de 4.539 millones de parámetros publicado por el usuario Charlie320 en Hugging Face, concebido como un "body" (cuerpo de pesos) para el pool de soups `d3-mini` de Zils, un ecosistema asociado a la subnet 127 de Bittensor. Se trata de un fine-tune de Qwen/Qwen3.5-4B en el denominado "chassis layout", distribuido en BF16 con los pesos de lenguaje entrenados y la torre de visión heredada del modelo padre.

El modelo se construye mediante un soup fine-tune: parte de la media uniforme de los dos bodies actuales del pool z3-mini, sobre la que se aplica un único entrenamiento LoRA de rango 64 (learning rate 5e-5, una época) que posteriormente se fusiona en el punto de partida. Los datos de entrenamiento consisten en ítems de decisión en formato de examen, generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos.

Su relevancia es acotada pero específica: sirve como pieza evaluable dentro del mecanismo de soups y exámenes de la subnet 127 de Bittensor, y resulta de interés para quienes investigan la composición de modelos mediante model soups, la fusión de adaptadores LoRA y los flujos de evaluación tipo examen en entornos descentralizados. La información pública disponible es escasa: no se especifican idiomas soportados, pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B en chassis layout, con torre de visión heredada) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.500 millones de parámetros, adaptado al "chassis layout" del ecosistema Zils. El repositorio incluye los pesos de lenguaje entrenados y la torre de visión tomada del modelo padre, lo que sugiere capacidad multimodal heredada, aunque la model card no detalla la configuración de dicha torre ni el procesador asociado.

El proceso de entrenamiento es un soup fine-tune en dos fases: primero se calcula la media uniforme de los dos bodies vigentes del pool z3-mini, y después se ejecuta un único run de LoRA de rango 64 con learning rate 5e-5 durante una época, que se fusiona en el punto de partida. Los datos son ítems de decisión en formato de examen, redactados con la receta pública `scripts/author_exam.py` por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y, para las tareas de dominio nuevo, filas de los pools públicos listados en dicha receta (archivos de tareas BIG-bench y splits de otros datasets públicos, mayoritariamente validación/test reservados, excluyendo las tareas BIG-bench usadas por los exámenes semilla públicos), además de las respuestas del profesor de relevo público de Zils. No se emplearon ítems de exámenes de validador ni ítems semilla públicos. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre ítems de decisión en formato de examen, que es el objetivo declarado del entrenamiento.
- Respuesta a preguntas de opción múltiple y tareas de clasificación propias de los pools de evaluación de Zils.
- Capacidad multimodal potencial por herencia de la torre de visión del modelo padre, aunque no se documenta su funcionamiento tras el fine-tune.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de soups en Bittensor subnet 127: el modelo se carga como body del pool d3-mini y se somete a los exámenes de la subnet para medir su rendimiento relativo frente a los demás bodies, lo que permite decidir si entra en la media del soup.
- Investigación sobre model soups: al ser la media de dos bodies más un LoRA fusionado, sirve para estudiar cómo afecta la composición por promedio de pesos a las capacidades de un modelo base de 4.500 millones de parámetros.
- Estudio de fusión de adaptadores LoRA: el repositorio documenta un run de rango 64 con learning rate 5e-5 y una época, lo que lo convierte en un caso reproducible para analizar el efecto de fusionar LoRA en un punto de partida promediado.
- Generación de ítems de examen sintéticos: la receta de autoría empleada (Claude Opus y un modelo abierto local sobre filas de datasets públicos) puede reutilizarse para construir conjuntos de evaluación de decisión en dominios nuevos.
- Experimentación con modelos multimodales de 4B: la torre de visión heredada permite probar pipelines de imagen y texto en un modelo pequeño, siempre que se valide su comportamiento tras el fine-tune.
- Despliegue en entornos de investigación con recursos limitados: con 4.539 millones de parámetros en BF16 y un repo de 9,1 GB, cabe en una GPU de 24 GB y permite iterar sobre variantes del soup sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9-10 GB solo para pesos, más overhead de activaciones y caché KV; con cuantización a 8 bits bajaría a unos 5 GB y a 4 bits a unos 3 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en BF16 con lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB en BF16 y en tarjetas de 12-16 GB si se cuantiza, aunque el autor no distribuye pesos GGUF.
- Opciones de despliegue: vLLM, TGI o transformers para los safetensors en BF16; llama.cpp u Ollama requerirían conversión previa a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-t2a | 4.539 M | no disponible | apache-2.0 | Hugging Face (0 descargas) | Fine-tune de Qwen3.5-4B para el pool d3-mini de Zils |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base del que deriva |
| Charlie320/zils-mini-s3l | no disponible | no disponible | no disponible | Hugging Face | Body predecesor del mismo pool |
| jaysun007/zils-mini-body-m10 | no disponible | no disponible | no disponible | Hugging Face | Body predecesor del mismo pool |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a otros bodies del pool.
- Sesgos desconocidos: los datos de entrenamiento provienen de datasets públicos y de respuestas generadas por Claude Opus y un modelo abierto local, sin documentación de filtrado de sesgos.
- Riesgo de alucinación: el fine-tune se orienta a ítems de examen y no se documenta un ajuste de alineación; en uso generativo abierto puede producir respuestas plausibles pero incorrectas.
- Idiomas y contexto no declarados: se desconoce si conserva el multilingüismo del modelo base y cuál es su ventana de contexto efectiva tras el fine-tune.
- Restricciones de licencia: los pesos se publican bajo apache-2.0, pero la model card advierte de que deben revisarse los términos de los datasets de origen antes de reutilizar el modelo.
- Trazabilidad limitada: el autor no documenta el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros completos del soup.
- Advertencia de uso: el modelo está pensado para el mecanismo de exámenes de la subnet 127 de Bittensor; su uso en producción fuera de ese contexto no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-t2a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Body predecesor: https://huggingface.co/jaysun007/zils-mini-body-m10
- Body predecesor: https://huggingface.co/Charlie320/zils-mini-s3l
