# kjarni-ai/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo de lenguaje de 9.653 millones de parámetros desarrollado por Qwen (Alibaba Cloud), orientado a conversación, razonamiento, generación de código y uso de herramientas. Esta ficha concreta corresponde al repositorio `kjarni-ai/Qwen3.5-9B`, un espejo de los pesos originales de Qwen publicado por kjarni-ai para su uso con la librería nativa Kjarni, que permite ejecutar el modelo localmente sin runtime de Python, servidor ni servicio en la nube.

El modelo emplea una arquitectura híbrida que combina atención lineal Gated DeltaNet con atención completa en una proporción de tres a uno, lo que reduce el coste computacional en contextos largos. Soporta una longitud de contexto de hasta 262.144 tokens y, según Qwen, cubre 201 idiomas y dialectos. Incluye un modo de razonamiento paso a paso (etiquetas think) que Kjarni desactiva por defecto salvo que se solicite explícitamente.

La relevancia de este repositorio radica en que ofrece los pesos en safetensors sin modificar (idénticos byte a byte a los de Qwen en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) junto con una cuantización Q4_K_M en GGUF procedente de Unsloth, todo bajo licencia Apache 2.0. Esto facilita el despliegue local en GPU o en CPU con pesos de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención lineal Gated DeltaNet + atención completa (proporción 3:1) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | safetensors (pesos completos, 19,3 GB) y GGUF Q4_K_M (5,7 GB) |
| Idiomas soportados | 201 idiomas y dialectos (según Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer que intercala capas de atención lineal Gated DeltaNet con capas de atención completa en una proporción de tres a una. Este diseño mantiene el coste de contexto largo bajo en comparación con un transformer de atención completa puro, lo que hace viable procesar hasta 262.144 tokens. El modelo está entrenado para conversación, razonamiento, código y uso de herramientas, e incorpora un modo de razonamiento explícito mediante etiquetas think.

Los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset y las etapas de alineación (RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a la ficha original de Qwen para esos datos. Este repositorio no modifica los pesos, la configuración, el tokenizer ni la plantilla de chat: son idénticos byte a byte a los del modelo original de Qwen.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento paso a paso mediante modo de pensamiento (etiquetas think), desactivado por defecto en Kjarni y activable con `--think`.
- Generación de código y tareas de programación.
- Uso de herramientas y function calling (el modelo está entrenado para tool use según la model card).
- Capacidades multilingües amplias (201 idiomas y dialectos según Qwen).
- Procesamiento de imágenes y vídeo en el modelo original de Qwen; Kjarni, en esta integración, solo ejecuta la parte de texto y no soporta visión todavía.
- Ejecución local sin Python mediante la librería nativa Kjarni, con bindings para línea de comandos, Python, Rust, C#, C++ y Go.

## Casos de uso

- Asistente conversacional local: el modelo gestiona diálogos multi-turno con hasta 262.144 tokens de contexto, adecuado para integrarse en aplicaciones de escritorio o herramientas internas que requieran privacidad sin depender de la nube.
- Generación de código en entornos de desarrollo: al estar entrenado para código y tool use, puede integrarse en asistentes de IDE o pipelines que necesiten autocompletado y explicación de fragmentos.
- Procesamiento de documentos largos: la ventana de contexto permite resumir o analizar contratos, informes o bases de código extensas en una sola pasada.
- Razonamiento asistido con modo think: útil en tareas de análisis que se benefician de una cadena de razonamiento explícita, como depuración lógica o resolución de problemas matemáticos.
- Despliegue en CPU con cuantización 4 bits: los pesos GGUF Q4_K_M de 5,7 GB permiten ejecutar el modelo en equipos sin GPU dedicada, con velocidad de generación razonable para uso interactivo.
- Aplicaciones multilingües: la cobertura de 201 idiomas y dialectos lo hace apto para herramientas de traducción, atención al cliente o generación de contenido en múltiples mercados.
- Integración en aplicaciones nativas en Rust, C#, C++ o Go: al no requerir runtime de Python, encaja en productos de escritorio o sistemas embebidos donde el despliegue de Python es problemático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha original de Qwen para datos de rendimiento.

## Requisitos de hardware

- VRAM estimada para pesos completos en safetensors: aproximadamente 19,3 GB, por lo que requiere unos 20-24 GB de VRAM para inferencia en FP16/BF16.
- VRAM estimada para cuantización Q4_K_M: aproximadamente 5,7 GB de pesos, con overhead adicional según el backend.
- GPU recomendadas: A100, H100 o RTX 4090 para pesos completos; GPUs con 8 GB o más para la versión de 4 bits.
- Cabe en GPU de consumo: sí, la versión Q4_K_M en tarjetas con 8 GB o más; los pesos completos en una RTX 4090 (24 GB) o superior.
- Opciones de despliegue: librería Kjarni (línea de comandos, Python, Rust, C#, C++, Go) con soporte de GPU (`--gpu` o `device="gpu"`) y CPU; también es compatible con backends estándar de GGUF y safetensors, aunque la model card solo documenta Kjarni.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que la versión de 4 bits genera más rápido en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el propio autor sitúa a este modelo como "notablemente más fuerte que el 4B" de la misma familia, pero no se aportan cifras.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al ser un modelo entrenado por Qwen, cabe esperar sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto.
- Limitaciones de idioma: aunque se declaran 201 idiomas, no se detalla el rendimiento por idioma.
- Visión no soportada en Kjarni: el modelo original procesa imágenes y vídeo, pero esta integración solo ejecuta la parte de texto.
- Modo de razonamiento desactivado por defecto: en Kjarni hay que activarlo explícitamente con `--think`; sin él, el modelo responde sin cadena de pensamiento.
- Licencia Apache 2.0: permite uso comercial, pero kjarni-ai no está afiliado ni respaldado por Qwen ni por Alibaba Cloud; conviene conservar el archivo LICENSE incluido.
- Repositorio de terceros: los pesos son un espejo; para producción conviene verificar la integridad frente al repositorio original de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-9B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Kjarni para Go: https://github.com/kjarni-ai/kjarni-go
