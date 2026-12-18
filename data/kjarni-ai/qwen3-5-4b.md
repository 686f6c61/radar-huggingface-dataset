# kjarni-ai/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por Qwen (Alibaba Cloud), orientado a chat, razonamiento, generación de código y uso de herramientas. Esta ficha corresponde al repositorio `kjarni-ai/Qwen3.5-4B`, un espejo no oficial que redistribuye los pesos originales sin modificar y añade una cuantización GGUF Q4_K_M para su uso con la librería Kjarni, que permite ejecutar el modelo en local sin runtime de Python ni servidor.

El modelo destaca por su arquitectura híbrida: combina capas de atención lineal Gated DeltaNet con atención completa en una proporción de tres a una, lo que reduce el coste computacional en contextos largos. Soporta hasta 262.144 tokens de contexto y, según Qwen, cubre 201 idiomas y dialectos. Su licencia Apache 2.0 facilita el uso comercial.

La relevancia actual radica en que ofrece capacidades de razonamiento y código en un tamaño manejable para CPU con cuantización de 4 bits (2,7 GB), lo que lo hace accesible para despliegues locales y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) y atención completa en proporción 3:1 |
| Parametros totales | 4.000 millones (según la model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos completos en safetensors (9,3 GB) y GGUF Q4_K_M (2,7 GB) |
| Idiomas soportados | 201 idiomas y dialectos (según Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Qwen3.5-4B emplea una arquitectura híbrida que intercala capas de Gated DeltaNet (atención lineal) con capas de atención completa en una relación de tres a una. Este diseño mantiene la calidad de la atención completa mientras reduce el coste de procesar secuencias largas, lo que permite manejar contextos de hasta 262.144 tokens de forma eficiente.

El modelo está entrenado para chat, razonamiento, código y uso de herramientas. Incluye un modo de razonamiento paso a paso (etiquetas think) que Kjarni desactiva por defecto y activa con la opción `--think`. Los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada; la model card remite a la documentación original de Qwen.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento paso a paso mediante etiquetas think (modo thinking opcional).
- Generación y asistencia en código.
- Uso de herramientas y function calling (según la model card de Qwen).
- Capacidades multilingües: 201 idiomas y dialectos.
- En el modelo original de Qwen, lectura de imágenes y vídeo; Kjarni solo implementa la parte de texto, por lo que la visión no está disponible en este despliegue.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener el historial completo de una sesión sin truncar y responder con coherencia en varios idiomas.
- Generación de código en entornos locales: con 2,7 GB en Q4_K_M puede ejecutarse en CPU y asistir en tareas de programación sin depender de servicios en la nube, útil en entornos con requisitos de privacidad.
- Procesamiento de documentos largos: su ventana de contexto permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Asistentes de razonamiento con modo thinking: activando `--think`, el modelo puede descomponer problemas matemáticos o lógicos en pasos intermedios antes de dar la respuesta final.
- Integración en aplicaciones nativas sin Python: mediante las bindings de Kjarni para Rust, C++, C#, Go y Python, el modelo puede embeberse en aplicaciones de escritorio o servidores ligeros sin runtime de Python.
- Traducción y atención multilingüe: con soporte declarado para 201 idiomas, puede emplearse en tareas de traducción, clasificación o generación en idiomas minoritarios.
- Agentes con tool calling: el modelo puede invocar funciones externas en flujos de automatización, aunque la implementación concreta de herramientas depende del framework que lo envuelva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio remite a la model card original de Qwen para datos de entrenamiento y benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB con pesos completos en safetensors; aproximadamente 2,7 GB con la cuantización GGUF Q4_K_M.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs con 10-12 GB o más para pesos completos y en GPUs de 4-6 GB con la cuantización de 4 bits.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en tarjetas con 4 GB o más de VRAM; con pesos completos requiere al menos 10 GB.
- Ejecución en CPU: viable con los pesos de 4 bits, que según la model card generan más rápido en CPU.
- Opciones de despliegue: Kjarni (librería nativa con bindings para Python, Rust, C#, C++ y Go), con soporte de `--gpu` o `device="gpu"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible, aunque el formato GGUF es compatible con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B (este repo) | 4.000 M | 262.144 tokens | Apache 2.0 | Hugging Face, Kjarni |
| Qwen/Qwen3.5-4B (original) | 4.000 M | 262.144 tokens | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-4B-GGUF | 4.000 M | 262.144 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo entrenado por Qwen, hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no se han publicado evaluaciones específicas en esta ficha.
- Limitaciones de contexto o idioma: aunque declara 201 idiomas, el rendimiento puede variar entre ellos; no hay datos por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el repositorio incluye el archivo LICENSE original de Qwen.
- Este repositorio no está afiliado ni respaldado por Qwen ni Alibaba Cloud.
- La parte de visión del modelo original (imágenes y vídeo) no está implementada en Kjarni; solo funciona la parte de texto.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- El modo thinking está desactivado por defecto en Kjarni; debe activarse explícitamente con `--think`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-4B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización GGUF de referencia: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Documentación de Kjarni: https://kjarni.ai
- Guía de uso local: https://kjarni.ai/blog/local-llm-python-without-ollama/
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
