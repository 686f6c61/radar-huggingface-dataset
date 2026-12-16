# georgeis55/Agents-A1-mlx-oQ8

## Resumen

Agents-A1-mlx-oQ8 es una cuantización en 8 bits del modelo InternScience/Agents-A1, publicada por el usuario georgeis55 y orientada específicamente a Apple Silicon mediante la librería MLX. Se trata de un modelo de generación de texto y conversacional, etiquetado como especializado en agentes, que parte de una arquitectura de tipo `qwen3_5_moe` (mezcla de expertos de la familia Qwen 3.5) según los metadatos del repositorio.

La relevancia de esta ficha radica en que no es un modelo entrenado desde cero, sino una conversión cuantizada con la herramienta oQ (oMLX v0.4.5.dev1) en precisión mixta, con tamaño de grupo 64 y formato de pesos safetensors de MLX. Esto permite ejecutar un modelo MoE grande en hardware Apple Silicon con requisitos de memoria reducidos respecto al modelo original en precisión completa.

El repositorio ocupa 36,8 GB, lo que da una idea de la magnitud de los pesos cuantizados, aunque el recuento de parámetros no está verificado y no debe inferirse de ese tamaño. La licencia es Apache 2.0, lo que facilita su uso comercial, y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (tipo `qwen3_5_moe`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, cuantización de precisión mixta (oQ), tamaño de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors de MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen3_5_moe`, es decir, un transformer con mezcla de expertos de la familia Qwen 3.5. Esta ficha corresponde a una versión cuantizada del modelo base InternScience/Agents-A1, por lo que el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no está documentado en la información disponible y corresponde consultar la model card del modelo base.

La innovación técnica principal de esta publicación es el proceso de cuantización: se ha aplicado oQ (oMLX v0.4.5.dev1) con precisión mixta a 8 bits y tamaño de grupo 64, generando pesos en formato safetensors de MLX. Esta configuración está pensada para ejecutar el modelo en Apple Silicon aprovechando la aceleración de MLX, reduciendo el uso de memoria frente a los pesos en precisión completa sin recurrir a cuantizaciones más agresivas de 4 bits.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Orientación a agentes, según la etiqueta `agents` del repositorio; el modelo base está diseñado para flujos de agentes, aunque las capacidades concretas de tool calling o razonamiento multi-paso no están detalladas en la información disponible.
- Ejecución en Apple Silicon mediante MLX y la herramienta oMLX.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede ejecutarse íntegramente en Apple Silicon con MLX, lo que permite desplegar un asistente de texto sin depender de servicios en la nube y con los datos permaneciendo en el equipo.
- Flujos de agentes en estaciones de trabajo de desarrollo: al estar etiquetado como modelo para agentes, puede integrarse en pipelines locales que orquestan tareas de texto encadenadas, siempre que se valide previamente su soporte real de tool calling.
- Prototipado e investigación en entornos macOS: investigadores que necesitan evaluar un MoE cuantizado a 8 bits en hardware de consumo Apple pueden usar este repositorio como punto de partida sin convertir los pesos ellos mismos.
- Procesamiento de documentos y resúmenes en local: para tareas de generación de texto sobre documentos internos en un Mac con memoria unificada suficiente, evitando el envío de datos sensibles a terceros.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de una cuantización oQ de 8 bits frente al modelo base InternScience/Agents-A1 en tareas de generación y conversación.
- Base para ajuste fino o destilación en Apple Silicon: los pesos en safetensors de MLX pueden servir como punto de partida para experimentos de adaptación con LoRA en el ecosistema MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 36,8 GB en disco; se necesita memoria unificada de Apple Silicon al menos del orden de ese tamaño más el margen de contexto y activaciones, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: exclusivamente Apple Silicon (chips de la serie M) con memoria unificada suficiente; no está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada alta (por ejemplo, configuraciones de 48 GB o 64 GB o superiores), siempre que se disponga de espacio para los 36,8 GB de pesos y el contexto.
- Opciones de despliegue: MLX y oMLX (https://github.com/jundot/omlx). No se indica soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato es safetensors de MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agents-A1-mlx-oQ8 (este) | no disponible (MoE tipo qwen3_5_moe) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, solo MLX/Apple Silicon |
| InternScience/Agents-A1 (modelo base) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otras cuantizaciones de Agents-A1 | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría; la única comparación directa posible es con el modelo base InternScience/Agents-A1, del que esta publicación es una conversión cuantizada.

## Limitaciones y advertencias

- Es una cuantización de 8 bits: puede haber una pérdida de calidad respecto al modelo base en tareas sensibles, y no se han publicado evaluaciones que la cuantifiquen.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de ese dato.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon: no es directamente utilizable en GPU NVIDIA ni en servidores x86 convencionales sin reconversión.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento en casos de contexto largo o en castellano.
- Riesgo de alucinación y sesgos: no hay información específica sobre el modelo base en esta ficha; deben consultarse las advertencias de InternScience/Agents-A1.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base mantenga la misma licencia y cumpla con las condiciones de atribución.
- Repositorio con muy pocas descargas y likes (9 y 1 en el momento de la consulta): no hay evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/georgeis55/Agents-A1-mlx-oQ8
- Modelo base: https://huggingface.co/InternScience/Agents-A1
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
