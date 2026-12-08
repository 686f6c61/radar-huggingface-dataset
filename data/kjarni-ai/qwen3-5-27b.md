# kjarni-ai/Qwen3.5-27B

## Resumen

Qwen3.5-27B es un modelo de lenguaje de 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) desarrollado por Qwen (Alibaba Cloud), orientado a chat, razonamiento, generación de código y uso de herramientas. Esta ficha corresponde al repositorio kjarni-ai/Qwen3.5-27B, un espejo de los pesos originales publicado por kjarni-ai para su ejecución local mediante la librería nativa Kjarni, sin runtime de Python, servidor ni servicio en la nube. Los pesos safetensors, la configuración, el tokenizer y la plantilla de chat son idénticos byte a byte a los del repositorio original Qwen/Qwen3.5-27B en la revisión 81a287ca484a5e71148f5beb7f367bb5286d70f9.

El modelo emplea una arquitectura híbrida que combina atención lineal Gated DeltaNet con atención completa en una proporción de tres a uno, lo que abarata el coste computacional de contextos largos. Soporta una longitud de contexto de hasta 262.144 tokens y Qwen declara soporte para 201 idiomas y dialectos. Es el mayor modelo denso de la familia Qwen3.5, pensado para preguntas complejas, redacción y código.

La relevancia de este repositorio concreto reside en su empaquetado: incluye tanto los pesos completos en safetensors (55,6 GB) como una cuantización de 4 bits en formato GGUF (16,7 GB, Q4_K_M de Unsloth), lo que permite ejecutar un modelo de casi 28 mil millones de parámetros en hardware de consumo con memoria suficiente. La licencia es Apache 2.0, igual que la del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención lineal Gated DeltaNet y atención completa en proporción 3:1 |
| Parámetros totales | 27.781.427.952 (aproximadamente 27,8 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Pesos completos en safetensors y cuantización Q4_K_M en GGUF (16,7 GB) |
| Idiomas soportados | 201 idiomas y dialectos (según Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (55,6 GB) y GGUF (Qwen3.5-27B-Q4_K_M.gguf, 16,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer que intercala capas de atención lineal Gated DeltaNet con capas de atención completa en una ratio de tres a uno. Este diseño reduce el coste de atención en secuencias largas, lo que permite sostener una ventana de contexto de 262.144 tokens sin el crecimiento cuadrático típico de la atención completa. El modelo es denso, no de mezcla de expertos, por lo que todos los parámetros se activan en cada paso de inferencia.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO u otras). La model card de este repositorio remite a la model card original de Qwen para obtener información sobre entrenamiento, benchmarks y ajustes recomendados. Tampoco se documentan innovaciones adicionales como decodificación especulativa más allá del esquema de atención híbrida. El modelo soporta un modo de razonamiento paso a paso (etiquetas think), que Kjarni desactiva por defecto y activa con la opción `--think`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento paso a paso mediante etiquetas think, activable o desactivable.
- Generación de código y asistencia en programación.
- Uso de herramientas y llamada a funciones (tool use), según la descripción del modelo original.
- Procesamiento de contextos largos de hasta 262.144 tokens.
- Capacidades multilingües amplias: 201 idiomas y dialectos declarados por Qwen.
- Capacidad multimodal de imagen y vídeo en el modelo original; Kjarni ejecuta únicamente la parte de texto y no soporta todavía imagen ni vídeo.
- Ejecución local mediante librería nativa con bindings en Python, Rust, C#, C++ (C++23) y Go, además de interfaz de línea de comandos.

## Casos de uso

- Asistencia conversacional de largo alcance: el modelo puede mantener conversaciones multi-turno con documentos extensos en contexto gracias a su ventana de 262.144 tokens, útil para análisis de contratos o informes completos sin trocear.
- Generación de código en flujos locales: al ejecutarse con la librería Kjarni sin runtime de Python, se integra en herramientas de escritorio o pipelines nativos para autocompletado y revisión de código.
- Razonamiento sobre bases de código grandes: la ventana de contexto permite cargar varios ficheros y trazar dependencias entre módulos en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M de 16,7 GB permite ejecutar el modelo en máquinas con memoria suficiente (por ejemplo, GPUs de 24 GB) sin infraestructura de servidor.
- Aplicaciones de escritorio multiplataforma: los bindings en C#, C++, Rust y Go permiten incrustar el modelo en aplicaciones nativas sin depender de servicios en la nube.
- Procesamiento multilingüe: traducción, redacción y atención al cliente en cualquiera de los 201 idiomas declarados, con una sola instancia local.
- Prototipado de agentes con tool calling: el soporte de uso de herramientas permite construir agentes que consulten APIs o ejecuten acciones en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio remite explícitamente a la model card de Qwen/Qwen3.5-27B para consultar los benchmarks del modelo original.

## Requisitos de hardware

- Pesos completos en safetensors: 55,6 GB, requieren memoria muy superior a la de una GPU de consumo; aptos para GPUs de centro de datos (A100 de 80 GB, H100) o ejecución en CPU con RAM abundante.
- Cuantización Q4_K_M en GGUF: 16,7 GB de pesos; la model card indica que se necesita una máquina con memoria holgada por encima de esos 16,7 GB.
- GPU de consumo: viable con la cuantización de 4 bits en GPUs de 24 GB (por ejemplo, RTX 3090 o RTX 4090) dejando margen para el contexto y el runtime; en GPUs de 16 GB no cabe con holgura.
- Despliegue: la vía documentada es la librería Kjarni (CLI y bindings en Python, Rust, C#, C++ y Go), con soporte de GPU mediante `--gpu` o `device="gpu"`. No se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto, aunque el formato GGUF es compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-27B (este repositorio, espejo Kjarni) | 27,8 mil millones (denso) | 262.144 tokens | Apache 2.0 | Pesos safetensors y GGUF Q4_K_M |
| Qwen/Qwen3.5-27B (original) | 27,8 mil millones (denso) | 262.144 tokens | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/Qwen3.5-27B-GGUF | 27,8 mil millones (denso) | 262.144 tokens | Apache 2.0 | Cuantizaciones GGUF (origen del Q4_K_M aquí incluido) |

Las tres entradas corresponden al mismo modelo base; la diferencia estriba en el empaquetado y el host. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado por Qwen, hereda los sesgos de sus datos de entrenamiento, no detallados aquí.
- Alucinación: no se aportan métricas de fiabilidad ni de tasa de alucinación; conviene validar las salidas en producción.
- Multimodalidad incompleta en este entorno: el modelo original procesa imagen y vídeo, pero Kjarni solo ejecuta la parte de texto, por lo que las capacidades de visión no están disponibles en esta vía de despliegue.
- Modo de razonamiento desactivado por defecto: en Kjarni hay que activarlo explícitamente con `--think`; sin él, las respuestas pueden ser menos elaboradas en tareas de razonamiento complejo.
- Contexto largo: aunque la ventana es de 262.144 tokens, no se documenta el rendimiento efectivo en el extremo de esa ventana ni el coste de memoria asociado.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio aclara que Kjarni y este alojamiento no están afiliados ni respaldados por Qwen ni por Alibaba Cloud; para el modelo base rige la licencia del repositorio original.
- Requisitos de memoria: la cuantización de 4 bits ocupa 16,7 GB, por lo que máquinas con menos memoria no podrán ejecutarlo; los pesos completos exigen hardware de centro de datos.
- Idiomas: se declaran 201 idiomas, pero no se aportan evaluaciones por idioma; la calidad puede variar notablemente entre ellos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-27B
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Sitio de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
