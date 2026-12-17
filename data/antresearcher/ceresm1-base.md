# AntResearcher/CeresM1-base

## Resumen

CeresM1-base es un modelo de lenguaje causal compacto de aproximadamente 22 millones de parámetros, desarrollado por AntResearcher (bajo la denominación CERES / GCai) y entrenado desde cero sobre texto en ruso, diálogos y tareas básicas de razonamiento y matemáticas. La arquitectura es un transformer causal de 8 capas, 8 cabezas de atención y dimensión de modelo (d_model) de 384, con una longitud máxima de contexto de 192 tokens.

El modelo se distribuye como un checkpoint base afinado sobre sí mismo (el campo `base_model` apunta al propio repositorio), con licencia MIT y pesos en formato safetensors/PyTorch. Su rasgo distintivo es el uso de etiquetas think para marcar cadenas de razonamiento (chain-of-thought): el modelo genera un bloque de pensamiento antes de la respuesta final, lo que lo orienta a tareas de razonamiento elemental y aritmética paso a paso.

Por su tamaño reducido y su ventana de contexto muy corta (192 tokens), CeresM1-base está pensado para experimentación, prototipado educativo y despliegue en entornos con recursos muy limitados, más que para aplicaciones de producción con requisitos de contexto largo o multilingüismo. Los metadatos del Hub presentan inconsistencias (pipeline declarado como text-to-image, librería diffusers, etiquetas de causal-lm), por lo que conviene verificar el uso real antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), 8 capas, 8 cabezas de atención, d_model=384 |
| Parametros totales | 21.916.032 (~22M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens (max_len) |
| Tipos de cuantizacion | No disponible (pesos en safetensors/PyTorch; cuantización a FP16/BF16/INT8 posible con herramientas estándar, no documentada por el autor) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

CeresM1-base es un transformer causal decoder-only de 8 capas con 8 cabezas de atención y una dimensión de modelo de 384, lo que da lugar a unos 21,9 millones de parámetros. La longitud máxima de secuencia es de 192 tokens, una ventana muy corta que condiciona fuertemente los casos de uso posibles. El entrenamiento se realizó desde cero sobre texto en ruso, diálogos y tareas básicas de razonamiento y matemáticas.

El elemento técnico más destacable es el formato de razonamiento mediante etiquetas think: el modelo está entrenado para emitir un bloque de cadena de pensamiento antes de la respuesta final, como ilustra el ejemplo de la model card («15 * 4 = 60» dentro del bloque de pensamiento y «Ответ: 60» como respuesta). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni sobre si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto en ruso con estilo conversacional y de diálogo.
- Razonamiento básico paso a paso mediante cadenas de pensamiento marcadas con etiquetas think.
- Aritmética elemental (operaciones como multiplicaciones simples) con explicación por pasos.
- Resolución de problemas matemáticos de baja complejidad dentro de la ventana de 192 tokens.
- Soporte multilingüe: limitado al ruso según la model card; no se documentan otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso extenso: no disponible (la ventana de 192 tokens lo limita severamente).
- Capacidades especiales: modo de pensamiento (think) integrado en el formato de salida.

## Casos de uso

- Prototipado educativo de transformers causales: por su tamaño (~22M parámetros) y su entrenamiento desde cero, sirve para estudiar el ciclo completo de entrenamiento, tokenización y generación en un entorno manejable.
- Experimentos de chain-of-thought en modelos pequeños: permite investigar cómo emergen o no las cadenas de razonamiento en modelos de escala reducida usando las etiquetas think.
- Asistente de aritmética elemental en ruso: puede resolver operaciones simples con explicación paso a paso, útil como demostración de razonamiento matemático básico.
- Generación de diálogos cortos en ruso: adecuado para prototipos de chatbots con turnos muy breves, siempre que la conversación quepa en 192 tokens.
- Evaluación de técnicas de cuantización y despliegue ligero: al caber en cualquier GPU consumer e incluso en CPU, es un banco de pruebas para pipelines de inferencia (llama.cpp, transformers) y medición de latencia.
- Fines de investigación sobre sesgos y comportamiento de modelos entrenados exclusivamente en ruso: permite analizar cómo un modelo pequeño y monolingüe maneja tareas de razonamiento.
- Base para fine-tuning experimental: al ser un checkpoint base con licencia MIT, puede servir como punto de partida para ajustes específicos en tareas de razonamiento o diálogo en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~88 MB de pesos) y aproximadamente 44 MB en FP16; el consumo real vendrá dominado por el overhead del runtime y la caché KV, que con 192 tokens de contexto es mínima.
- GPU recomendadas: cualquier GPU moderna es sobrada; no se requiere A100 ni H100. Funciona en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: transformers (PyTorch), llama.cpp/GGUF tras conversión, y cualquier runtime que soporte safetensors; no hay soporte documentado específico para vLLM o TGI, aunque por tamaño podría ejecutarse.
- Latencia y throughput estimados: no disponibles; por el tamaño (~22M parámetros) se espera latencia de milisegundos por token en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CeresM1-base | ~22M | 192 tokens | Ruso | MIT | Hugging Face (AntResearcher) |
| GPT-2 small | 124M | 1024 tokens | Inglés | MIT | Hugging Face (openai-community) |
| TinyLlama-1.1B | 1.1B | 2048 tokens | Inglés (multilingüe parcial) | Apache 2.0 | Hugging Face (TinyLlama) |
| Qwen2.5-0.5B | 0.5B | 32K tokens | Multilingüe | Apache 2.0 | Hugging Face (Qwen) |

CeresM1-base es entre 5 y 50 veces más pequeño que las alternativas de la tabla, con una ventana de contexto muy inferior (192 frente a 1024-32K tokens) y soporte exclusivo de ruso. Su ventaja es el tamaño mínimo y la licencia MIT permisiva; su desventaja es la ausencia de benchmarks publicados y de soporte multilingüe.

## Limitaciones y advertencias

- Ventana de contexto de solo 192 tokens: insuficiente para conversaciones multi-turno largas, documentos o razonamientos extensos.
- Entrenado exclusivamente en ruso: no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Riesgo elevado de alucinación y errores en tareas fuera de su dominio de entrenamiento (texto ruso, diálogos y matemáticas básicas), dado su tamaño y la ausencia de benchmarks.
- No se documentan procesos de alineación (RLHF/DPO), por lo que puede producir contenido inapropiado o poco fiable.
- Sesgos desconocidos: no hay información sobre la composición del dataset ni análisis de sesgos.
- Inconsistencias en los metadatos del Hub: el pipeline figura como text-to-image y la librería como diffusers, mientras las etiquetas indican causal-lm; conviene verificar el uso real antes de integrarlo.
- Sin soporte documentado de tool calling ni de agentes; no apto para pipelines que requieran esas capacidades.
- Licencia MIT: permite uso comercial, pero sin garantías del autor sobre calidad o idoneidad para producción.
- Cero descargas y cero likes en el momento de la consulta: modelo sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AntResearcher/CeresM1-base
- Modelo base referenciado: https://huggingface.co/AntResearcher/CeresM1-base (el campo base_model apunta al propio repositorio)
- Repositorio de archivos: https://huggingface.co/AntResearcher/CeresM1-base/tree/main
