# Atomic-Germ/GPT-OSS-GPT5.2-Distill-NPU2

## Resumen

GPT-OSS-GPT5.2-Distill-NPU2 es una conversión cuantizada del modelo DavidAU/OpenAI-gpt-oss-20B-GPT5.1-5.2-DISTILL-Heretic-Uncensored-MXFP4, un fine-tune orientado a programación y razonamiento derivado de la familia GPT-OSS-20B de OpenAI. El modelo lo publica el usuario Atomic-Germ en Hugging Face y su rasgo diferencial no es el entrenamiento, sino el formato de pesos: un empaquetado Q4NX propietario de FastFlowLM, diseñado para ejecutarse en las NPU XDNA2 (NPU2) de los procesadores AMD Ryzen AI 300 (Strix Point) y posteriores.

La relevancia de esta ficha radica en que muestra una vía alternativa de despliegue para modelos de 20.900 millones de parámetros fuera del ecosistema habitual (llama.cpp, Ollama, vLLM): la inferencia sobre NPU integrada con memoria unificada. El modelo conserva la arquitectura MoE de la familia GPT-OSS, con 24 expertos, y una ventana de contexto de 131.072 tokens según la configuración incluida.

Conviene subrayar que este repositorio es únicamente una conversión de cuantización: no incluye los kernels NPU (xclbin), que son de código cerrado y se enlazan desde el modelo oficial gpt-oss:20b de FastFlowLM, ni documenta detalles de entrenamiento, dataset o benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia gpt-oss, 24 expertos |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128k) |
| Tipos de cuantizacion | Q4NX (empaquetado Q4_1-Q4NX propietario de FastFlowLM); el modelo base usa MXFP4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (model.q4nx, 14,45 GB); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de la familia GPT-OSS de OpenAI en su variante de 20B: un transformer con capas de mezcla de expertos (MoE) de 24 expertos, con pesos en formato MXFP4 en el modelo original. Este repositorio no aporta información sobre el proceso de entrenamiento del fine-tune (número de tokens, composición del dataset, uso de RLHF o DPO), y remite explícitamente a la model card del modelo base para esos detalles.

La innovación técnica de esta publicación es la conversión a Q4NX: un layout de cuantización empaquetada que reorganiza los pesos Q4_1 para adaptarse al tamaño de tile y a los patrones de acceso a memoria del motor matricial de la NPU XDNA2. Los kernels NPU (xclbin) son de código cerrado y no se distribuyen en el repositorio; el script instalador flm-add.py enlaza los kernels del modelo oficial gpt-oss:20b de FastFlowLM, aprovechando que comparten familia de motor y arquitectura. El repositorio incluye model.q4nx, config.json, tokenizer.json, tokenizer_config.json, chat_template.jinja y flm-add.py.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat incluida.
- Razonamiento con modo de pensamiento (etiquetas think) y cadena de pensamiento, según las etiquetas del repositorio (reasoning, thinking, cot, r1).
- Generación de código y tareas de programación, foco declarado del fine-tune.
- Resolución de problemas, acertijos y brainstorming, según las etiquetas del autor.
- Ventana de contexto larga de 131.072 tokens para documentos extensos y conversaciones prolongadas.
- Uso general en inglés; no se declara soporte multilingüe más allá del inglés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia de programación en portátiles con NPU AMD: el modelo se ejecuta en Ryzen AI 300 con unos 16 GB de memoria unificada, lo que permite autocompletado, explicación de código y refactorización local sin GPU dedicada ni conexión a la nube.
- Generación de código en entornos con requisitos de privacidad: al correr íntegramente en el NPU local mediante FastFlowLM, el código fuente no sale del equipo, lo que encaja en sectores regulados donde no se permite enviar repositorios a APIs externas.
- Análisis de repositorios y documentos largos: los 131.072 tokens de contexto permiten cargar varios ficheros o documentación técnica extensa para preguntas y resúmenes en una sola pasada.
- Prototipado de agentes y razonamiento multi-paso: el modo de pensamiento (etiquetas think) y la ventana amplia facilitan tareas de planificación y resolución de problemas encadenados en local.
- Educación y depuración de código: explicación paso a paso de errores, ejercicios de programación y acertijos lógicos aprovechando el modo de razonamiento.
- Evaluación de despliegues en NPU para equipos de infraestructura: sirve como banco de pruebas para medir latencia y consumo de un MoE de 20B en XDNA2 antes de estandarizar FastFlowLM en flotas de portátiles Ryzen AI.
- Chat técnico de uso general en inglés: conversación y brainstorming sobre temas de ingeniería con la plantilla de chat incluida en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio remite a la del modelo base para datos de evaluación, pero esos resultados no se incluyen en la información proporcionada.

## Requisitos de hardware

- NPU obligatoria: AMD Ryzen AI con XDNA2 (NPU2), es decir, Strix Point / Ryzen AI 300 o posteriores. No funciona en GPU ni en CPU con este formato.
- Memoria: aproximadamente 16 GB de memoria unificada del sistema (pesos Q4NX de 14,45 GB más activaciones y caché KV).
- Software: FastFlowLM >= 0.9.45 (CLI flm), Linux con el stack XRT de NPU instalado y el instalador flm-add (pip install flm-add o uv tool install flm-add).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato Q4NX no es compatible con llama.cpp, Ollama ni vLLM.
- Despliegue: exclusivamente FastFlowLM en NPU; el repositorio no ofrece variantes GGUF ni safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| GPT-OSS-GPT5.2-Distill-NPU2 (este) | ~20,9 B (MoE, 24 expertos) | 131.072 | Q4NX / FastFlowLM en NPU XDNA2 | Apache 2.0 | Solo NPU2 AMD; kernels cerrados enlazados de gpt-oss:20b |
| DavidAU/OpenAI-gpt-oss-20B-GPT5.1-5.2-DISTILL-Heretic-Uncensored-MXFP4 | ~20,9 B (MoE) | no disponible en la información | MXFP4 (modelo base) | Apache 2.0 | Modelo upstream del que deriva esta conversión |
| gpt-oss:20b oficial (FastFlowLM / GPT-OSS-20B-NPU2) | ~20,9 B (MoE) | no disponible en la información | Q4NX / FastFlowLM en NPU XDNA2 | Apache 2.0 (según familia) | Fuente de los kernels xclbin que enlaza este repositorio |

## Limitaciones y advertencias

- El formato Q4NX es propietario de FastFlowLM: no es GGUF y no se puede cargar en llama.cpp, Ollama, vLLM ni TGI. La portabilidad es nula fuera de la NPU AMD XDNA2.
- Dependencia de kernels de código cerrado: los xclbin no se incluyen y se enlazan desde el modelo oficial gpt-oss:20b; si ese modelo o su familia cambian, la instalación puede romperse.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni documentado.
- El fine-tune upstream se etiqueta como "Heretic-Uncensored", lo que sugiere un ajuste para reducir rechazos; no hay evaluación independiente de sesgos ni de seguridad en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay benchmarks publicados en esta ficha que permitan acotarlo.
- Sin datos de entrenamiento ni de evaluación en este repositorio: cualquier decisión de producción debe basarse en la model card del modelo base.
- El instalador flm-add registra el modelo en el directorio de usuario de FastFlowLM sin modificar la instalación del sistema, pero requiere el stack XRT y versiones concretas de FastFlowLM (>= 0.9.45).
- Consumo de memoria elevado para un portátil: ~16 GB de memoria unificada deja poco margen en equipos con 16 GB totales.

## Enlaces

- Hugging Face: https://huggingface.co/Atomic-Germ/GPT-OSS-GPT5.2-Distill-NPU2
- Modelo base: https://huggingface.co/DavidAU/OpenAI-gpt-oss-20B-GPT5.1-5.2-DISTILL-Heretic-Uncensored-MXFP4
- FastFlowLM: https://fastflowlm.com
- Instalador flm-add: pip install flm-add / uv tool install flm-add (referenciado en la model card)
