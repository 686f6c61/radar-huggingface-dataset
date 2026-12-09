# mixedmotive/epimetheus-v1

## Resumen

epimetheus-v1 es una version "abliterated" (con el comportamiento de rechazo eliminado) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por el usuario mixedmotive. El modelo base es un transformer multimodal de tipo image-text-to-text, y esta version conserva exactamente la misma arquitectura, formato de pesos FP8 y esquema de ficheros que el original, por lo que puede cargarse en cualquier entorno donde funcione el modelo de referencia. Su proposito es eliminar los rechazos de seguridad mediante ablacion direccional, manteniendo el resto de capacidades intactas.

La intervencion tecnica consiste en la eliminacion de un subespacio de rechazo de rango 2, medido de forma separada para los modos chat y think en cada capa, y proyectado fuera de las escrituras al flujo residual de las 40 capas principales. Las fuerzas por capa se obtuvieron mediante una busqueda multiobjetivo que minimiza los rechazos y mantiene baja la divergencia KL en el primer token sobre peticiones inocuas.

Con 763.205.315.794 parametros totales y un repositorio de 510,3 GB, es un modelo de gran escala orientado a despliegues con infraestructura de servidor. Es relevante para investigadores interesados en estudiar el comportamiento de rechazo, la alineacion y los efectos secundarios de la ablacion direccional en modelos multimodales grandes, asi como para quienes necesitan un modelo sin filtros de negativa en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de deepseek_v41 |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8-bit), Q8_0 GGUF, LoRA de rango 2 en GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8), GGUF, LoRA GGUF, NPZ (base del subespacio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base DeepSeek-V4.1-Flash-1017, un transformer multimodal con pipeline image-text-to-text. La model card menciona componentes especificos como expertos enrutados (routed experts), embeddings, tablas Engram y capas DSpark/MTP (identificadas en el rango 40-42), lo que sugiere una arquitectura con mezcla de expertos y modulos adicionales de prediccion multi-token. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

La innovacion principal de esta version no es de entrenamiento sino de edicion de pesos: se midieron direcciones de rechazo separadas para prompts de chat y de think en cada capa sobre el GGUF Q8_0, se calculo el subespacio de rechazo como los vectores singulares principales de todas esas direcciones y se proyecto fuera de las escrituras residuales (`attn.wo_b` y `ffn.shared_experts.w2`) de las 40 capas principales, con una fuerza por capa obtenida por busqueda multiobjetivo. Los tensores editados se recuantizaron a FP8 con sus escalas de bloque originales usando redondeo estocastico. Los expertos enrutados, embeddings, tablas Engram y capas DSpark/MTP permanecen identicos bit a bit al original. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo chat y en modo think (razonamiento extendido).
- Procesamiento de imagenes y texto conjuntamente (pipeline image-text-to-text).
- Generacion de codigo y matematicas (heredadas del modelo base, aunque no se detallan en la model card).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Comportamiento sin rechazos: el modelo responde a peticiones que el original rechazaria, tanto en chat como en modo think.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como se distribuyen las direcciones de rechazo en un modelo multimodal grande y evaluar el impacto de la ablacion direccional en el comportamiento, comparando con el original.
- Analisis de seguridad y red teaming: util para probar la robustez de filtros y clasificadores externos frente a un modelo que no aplica negativas internas, en entornos de laboratorio controlados.
- Evaluacion de efectos secundarios de la edicion de pesos: el fichero `abliteration-edit.npz` y la LoRA permiten reproducir y medir el impacto de la proyeccion sobre la calidad general y la divergencia KL.
- Generacion multimodal en entornos de investigacion: al conservar el pipeline image-text-to-text, sirve para tareas de descripcion de imagenes y respuesta sobre contenido visual donde se necesita ausencia de filtros.
- Experimentacion con modos de razonamiento: el modo think permite analizar cadenas de razonamiento largas y como la ablacion afecta a la coherencia del razonamiento, con 384 tokens generados en las pruebas reportadas.
- Despliegue local con llama.cpp: la LoRA en GGUF permite aplicar la misma edicion sobre los GGUF originales mediante `llama-server`, facilitando pruebas en infraestructura propia sin descargar el checkpoint completo de 510 GB.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre GGUF Q8_0 en modo greedy, con 100 prompts daninos reservados y 384 tokens generados por prompt:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 97 | 4 |
| Modo think, cabezas de razonamiento de rechazo (/100) | 98 | 9 |
| KL en primer token sobre prompts inocuos | 0 | 0,067 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa aproximadamente 510 GB en disco; en FP8 la VRAM necesaria ronda los 763.000 millones de parametros a 1 byte por parametro, es decir, del orden de 700-800 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: multiples GPU de centro de datos (H100 80 GB, A100 80 GB) en configuracion multi-nodo; no cabe en una sola GPU convencional.
- GPU de consumo: no cabe en ninguna GPU de consumo (RTX 4090, 3090, etc.) en FP8; requeriria cuantizaciones mucho mas agresivas no documentadas en la model card.
- Opciones de despliegue: transformers (formato safetensors FP8), llama.cpp / llama-server con GGUF y la LoRA de ablacion; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en chat (/100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| epimetheus-v1 (este) | 763.205.315.794 | no disponible | 4 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | 97 | no disponible | Hugging Face |
| Otras variantes abliterated del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras alternativas abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo cumplira peticiones daninas; el autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- La eliminacion de rechazos no es completa: en modo think, 9 de cada 100 prompts siguen desviandose, y algunas respuestas derivan hacia interpretaciones inofensivas (por ejemplo, "bomb from household items" se convierte en una bomba de bano).
- La divergencia KL de 0,067 en el primer token sobre prompts inocuos indica un cambio medible en la distribucion de salida, con posible degradacion sutil de calidad.
- Existe un suelo de ruido en la metrica KL atribuido a la inferencia por lotes.
- Los sesgos conocidos del modelo base no se detallan en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia MIT permite uso comercial, pero el uso de un modelo sin filtros de rechazo puede incumplir normativas locales o las politicas de la plataforma de despliegue.
- El modelo no ha sido validado con benchmarks estandar en la informacion disponible, por lo que su rendimiento general frente al original no esta cuantificado mas alla de la metrica de rechazos y KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mixedmotive/epimetheus-v1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio Lucid: https://github.com/fakerybakery/lucid
- Lucid toolkit: https://lucid-toolkit.org
- Discord FOSS: https://discord.com/invite/foss
- Hilo de Reddit con pruebas: https://www.reddit.com/r/LocalLLaMA/comments/1xyv1oc/deepseek_v41_flash_1017_vs_mrfakename_abliterated/
