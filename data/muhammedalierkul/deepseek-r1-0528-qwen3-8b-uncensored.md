# muhammedalierkul/DeepSeek-R1-0528-Qwen3-8B-Uncensored

## Resumen

DeepSeek-R1-0528-Qwen3-8B-Uncensored es una variante "abliterated" del modelo deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, publicada por el usuario muhammedalierkul en Hugging Face. El autor aplica una tecnica de abliteration (extraccion ortogonal de la direccion de rechazo) mediante los scripts `abliterate.py` y un conjunto de prompts `prompts.json` para eliminar la tendencia del modelo base a rechazar peticiones. El resultado es un modelo de 8.190.735.360 parametros en formato safetensors con licencia MIT.

El modelo base pertenece a la familia Qwen3 de 8B parametros, destilada a partir del razonamiento de DeepSeek-R1-0528. Esta variante mantiene la arquitectura y el tamano del original, pero modifica los pesos en una fraccion de capas (por defecto 0.6) y con una escala de abliteration configurable (1.0 por defecto). El repositorio ocupa 16.4 GB, lo que corresponde a los pesos en precision completa en safetensors.

La relevancia de este modelo radica en su uso en investigacion sobre seguridad y alineacion, asi como en aplicaciones donde se necesita un modelo de 8B sin filtros de rechazo. Al ser una modificacion no oficial del modelo base, no cuenta con evaluacion independiente ni datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, segun tags del modelo base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, un modelo de 8B parametros basado en la arquitectura Qwen3. El autor no detalla la arquitectura interna, pero por el identificador se trata de un transformer denso de 8.190.735.360 parametros. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la model card proporcionada.

La innovacion tecnica de esta variante es la aplicacion de abliteration: se extrae la direccion ortogonal de rechazo a partir de pares de prompts y se resta de los pesos de una fraccion de capas (LAYER_FRACTION, 0.6 por defecto) con una escala determinada (ABLITERATION_SCALE, 1.0 por defecto). El procedimiento se ejecuta con `python abliterate.py` tras instalar las dependencias en `requirements.txt` y configurar HF_TOKEN. No se especifica si el modelo base fue entrenado con decodificacion especulativa u otras optimizaciones.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base DeepSeek-R1-0528-Qwen3-8B.
- Codigo y matematicas: el modelo base esta orientado a tareas de razonamiento, por lo que se espera capacidad en generacion de codigo y problemas matematicos.
- Modo de razonamiento con etiquetas think: el modelo base DeepSeek-R1 utiliza etiquetas think para el razonamiento interno.
- Ausencia de filtros de rechazo: la abliteration elimina la direccion de rechazo, por lo que el modelo no rechaza peticiones que el base rechazaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparando respuestas con el modelo base en un entorno controlado.
- Red-teaming y evaluacion de riesgos: se puede usar para generar respuestas que un modelo alineado rechazaria, lo que ayuda a identificar fallos en sistemas de moderacion.
- Generacion creativa sin restricciones: para tareas de escritura donde el modelo base aplicaria filtros, como ficcion con tematicas sensibles o dialogos adversariales.
- Desarrollo de agentes autonomos en entornos sandbox: al no rechazar instrucciones, el modelo puede ejecutar tareas de exploracion y pruebas en entornos aislados sin interrupciones.
- Investigacion en destilacion y abliteration: el repositorio incluye los scripts y prompts, por lo que sirve como referencia para reproducir el proceso en otros modelos de 8B.
- Evaluacion comparativa de modelos: para medir el impacto de la abliteration en benchmarks de razonamiento, codigo y matematicas frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (16.4 GB de pesos), se necesitan al menos 16-18 GB de VRAM. Con cuantizacion a 8 bits, aproximadamente 8-9 GB; a 4 bits, aproximadamente 4-5 GB.
- GPU recomendadas: A100 40GB, H100 80GB o RTX 4090 24GB para precision completa; RTX 3090 24GB o RTX 4080 16GB para cuantizacion 8 bits.
- Cabe en consumer GPU: si, en RTX 4090 24GB en precision completa o cuantizado, y en GPUs de 8-12 GB con cuantizacion 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI, siempre que se genere o disponga de una version cuantizada en GGUF o AWQ/GPTQ. El repo solo contiene safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-Uncensored | 8.190.735.360 | No disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B | 8B (aprox.) | No disponible | No disponible | Hugging Face (modelo base) |
| Qwen3-8B | 8B (aprox.) | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que puede aumentar el riesgo de generar contenido danino, ilegal o sesgado.
- No hay evaluacion independiente de calidad ni de seguridad; el modelo puede degradar tareas de razonamiento al modificar los pesos.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base puede tener restricciones adicionales no reflejadas en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La model card esta en turco y no incluye detalles de evaluacion ni de contexto maximo.
- No se debe usar en produccion sin una evaluacion exhaustiva de seguridad y calidad.

## Enlaces

- Hugging Face: https://huggingface.co/muhammedalierkul/DeepSeek-R1-0528-Qwen3-8B-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
