# elrashid/Llama-3.2-1B-Instruct-HQQ-3bit

## Resumen

Llama-3.2-1B-Instruct-HQQ-3bit es una versión cuantizada a 3 bits del modelo alpindale/Llama-3.2-1B-Instruct, un ajuste fino instruccional del Llama 3.2 de 1B parámetros publicado por Meta. La cuantización ha sido realizada por el usuario elrashid mediante la herramienta HQQ (Half-Quadratic Quantization) en su versión 0.2.8.post1, con un tamaño de grupo de 64 y aritmética en bfloat16. El repositorio ocupa aproximadamente 1 GB y conserva la licencia original Llama 3.2.

El interés de esta ficha es doble: por un lado, documenta un artefacto de cuantización de bajo perfil (0 descargas, 0 likes en el momento de la consulta) que ilustra el flujo típico de compresión de modelos pequeños para despliegue en hardware modesto; por otro, sirve para entender las características del modelo subyacente, un transformer decoder-only de 1.230 millones de parámetros con ventana de contexto de 131.072 tokens, diseñado por Meta para tareas ligeras de generación de texto, razonamiento básico y uso en el borde.

La relevancia práctica de esta variante radica en que HQQ permite reducir el peso en memoria sin necesidad de calibración con datos, algo útil cuando se quiere ejecutar el modelo en GPUs de consumo o incluso en CPU con requisitos de VRAM muy bajos. No obstante, al tratarse de una cuantización de 3 bits, es esperable una degradación de la calidad respecto al modelo original en bfloat16, especialmente en tareas que requieren precisión numérica o razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.230 millones (modelo base Llama-3.2-1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | 3 bits con HQQ, group size 64 |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | no disponible (repo de 1.0 GB; presumiblemente safetensors, no confirmado en la model card) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama 3.2, con 1.230 millones de parámetros, atención por cabezas agrupadas (GQA) y un vocabulario de 128.256 tokens. Meta entrenó la familia Llama 3.2 con datos públicos hasta diciembre de 2023, aplicando ajuste supervisado (SFT), rechazo de muestras y optimización por preferencias (DPO) para la variante Instruct. La ventana de contexto nativa es de 131.072 tokens, aunque en modelos de 1B el rendimiento en contextos muy largos suele degradarse.

La innovación técnica de este artefacto concreto no está en el entrenamiento sino en la compresión: HQQ es un método de cuantización post-entrenamiento que minimiza una pérdida cuadrática half-quadratic sin necesidad de datos de calibración, lo que permite cuantizar el modelo en memoria en cada carga y guardar una copia de los pesos resultantes. El autor indica que los pesos se regeneran a partir del modelo fuente con la misma herramienta y ajustes (hqq 0.2.8.post1, group size 64, torch 2.13.0, transformers 5.20.2, aritmética bfloat16). No se documentan datos de entrenamiento adicionales ni fine-tuning propio sobre la variante cuantizada.

## Capacidades

- Generación de texto en inglés y otros idiomas soportados por Llama 3.2 (español, francés, alemán, italiano, portugués, hindi, tailandés).
- Razonamiento básico y respuesta a instrucciones conversacionales, heredado del ajuste Instruct.
- Generación de código y resolución de problemas matemáticos sencillos, limitada por el tamaño de 1B parámetros.
- Soporte de tool calling y function calling según las capacidades del modelo base Llama 3.2 Instruct.
- Capacidad de seguir instrucciones multi-turno y mantener contexto largo (hasta 131k tokens teóricos).
- No dispone de visión, audio ni modo thinking explícito.
- Al estar cuantizado a 3 bits, las capacidades se mantienen cualitativamente pero con posible degradación en precisión y coherencia en tareas complejas.

## Casos de uso

- Prototipado rápido en local: permite cargar un modelo instruccional en una GPU de consumo con muy poca VRAM (aproximadamente 1 GB de pesos) para probar pipelines de generación de texto sin infraestructura dedicada.
- Clasificación y etiquetado de textos cortos: útil para tareas de moderación, extracción de entidades o categorización en las que el contexto es limitado y la latencia importa más que la precisión absoluta.
- Asistente conversacional embebido en aplicaciones de escritorio o móviles: el tamaño reducido del checkpoint (1 GB) facilita su empaquetado en entornos con recursos restringidos.
- Generación de borradores de código o autocompletado en editores: el modelo base soporta instrucciones de programación, aunque la cuantización de 3 bits puede introducir errores sintácticos que requieren revisión humana.
- Experimentación académica con cuantización: sirve como referencia para comparar la calidad de HQQ a 3 bits frente a otras técnicas (GPTQ, AWQ, GGUF) sobre un mismo modelo base.
- Despliegue en CPU o dispositivos de borde: al reducir el peso en memoria, puede ejecutarse en CPU con llama.cpp u otros runtimes compatibles, aunque el rendimiento será bajo en comparación con GPU.
- Generación de texto en pipelines de bajo coste: adecuado para tareas de resumen o parafraseo en lote donde no se requiere máxima calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en 3 bits, más overhead de activaciones y caché KV (que crece con la longitud de contexto). Para contextos largos, la VRAM necesaria puede superar los 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para contextos moderados (GTX 1650, RTX 3050, RTX 4060). Para contextos de 131k tokens se recomienda una GPU con 16 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más, siempre que se limite la longitud de contexto.
- Opciones de despliegue: al ser un checkpoint HQQ, requiere un runtime compatible con HQQ (por ejemplo, transformers con la librería hqq, o vLLM si soporta la cuantización). No se garantiza compatibilidad directa con llama.cpp u Ollama, que esperan formatos GGUF.
- Latencia y throughput estimados: no disponibles. En una RTX 4090, un modelo de 1B en 3 bits puede generar decenas de tokens por segundo, pero no hay mediciones publicadas para este artefacto concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.2-1B-Instruct-HQQ-3bit | 1.230 M | 131.072 | 3 bits HQQ | Llama 3.2 | Hugging Face (0 descargas) |
| alpindale/Llama-3.2-1B-Instruct (base) | 1.230 M | 131.072 | bfloat16 | Llama 3.2 | Hugging Face |
| Llama-3.2-1B-Instruct (oficial Meta) | 1.230 M | 131.072 | bfloat16 | Llama 3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 | bfloat16 | Apache 2.0 | Hugging Face |

La comparativa se limita a alternativas de tamaño similar. Frente al modelo base en bfloat16, esta variante reduce el peso a aproximadamente un tercio, a costa de posible pérdida de calidad. Frente a Qwen2.5-1.5B-Instruct, este último ofrece licencia Apache 2.0 (más permisiva) y un contexto menor, pero no está cuantizado en este repositorio.

## Limitaciones y advertencias

- La cuantización a 3 bits con HQQ puede degradar la coherencia y la precisión en tareas de razonamiento, matemáticas y generación de código en comparación con el modelo en bfloat16.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; no hay evidencia de que los pesos se hayan probado exhaustivamente.
- La model card no especifica el formato exacto de los pesos (safetensors, bin, etc.), lo que puede complicar la integración con runtimes que esperan un formato concreto.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución, etc.) y no es una licencia de código abierto aprobada por la OSI.
- El modelo base puede alucinar y reproducir sesgos presentes en los datos de entrenamiento; la cuantización no corrige estos problemas.
- El rendimiento en contextos muy largos (cercanos a 131k tokens) en modelos de 1B es limitado incluso en bfloat16, y la cuantización puede agravarlo.
- No se garantiza compatibilidad con herramientas como llama.cpp u Ollama, que requieren conversión a GGUF.
- La fecha de creación del repositorio (2026-12-05) es posterior a la fecha actual en algunos entornos, lo que puede indicar un artefacto generado automáticamente o un error de metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Llama-3.2-1B-Instruct-HQQ-3bit
- Modelo base en Hugging Face: https://huggingface.co/alpindale/Llama-3.2-1B-Instruct
- Modelo oficial Llama 3.2 1B Instruct: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio de HQQ: https://github.com/mobiusml/hqq
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
