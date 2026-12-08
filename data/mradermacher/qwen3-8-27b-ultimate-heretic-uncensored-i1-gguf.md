# mradermacher/Qwen3.8-27B-Ultimate-Heretic-Uncensored-i1-GGUF

## Resumen

Qwen3.8-27B-Ultimate-Heretic-Uncensored-i1-GGUF es una cuantización en formato GGUF del modelo DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored, un ajuste fino de la familia Qwen3 realizado por DavidAU. El trabajo de cuantización lo firma mradermacher, que genera versiones con imatrix (importance matrix) para distintos niveles de compresión. El modelo parte de una base de aproximadamente 27.320 millones de parámetros y está orientado a usos conversacionales, creativos y de razonamiento sin las restricciones de alineamiento habituales, de ahí la etiqueta "heretic" y "uncensored".

El modelo se presenta como un ajuste multi-etapa (multi-stage tuning) con entrenamiento tipo GAIN y "Cold Fusion", e incorpora un conjunto heterogéneo de modos de razonamiento e instrucción (27 modos de razonamiento, 27 de instrucción, además de los llamados "AI Constructs"). La model card menciona también capacidades de visión, si bien los ficheros mmproj, de existir, se alojan en el repositorio estático del mismo autor.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo de ~27B con licencia Apache 2.0 y sin filtros de contenido, en un rango amplio de cuantizaciones que van desde ~8 GB (IQ1_S) hasta formatos de mayor calidad. El repositorio ocupa 311,6 GB e incluye todas las variantes publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), según tags qwen3_8 y qwen3_6 |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0 (lista parcial; el repositorio incluye más variantes) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base en safetensors/bfloat16 |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino sobre la familia Qwen3, con ~27,3 mil millones de parámetros y arquitectura transformer densa (no se documenta configuración MoE ni número de parámetros activos). El ajuste se describe como multi-etapa, con técnicas etiquetadas como "Cold Fusion" y "GAIN Training", y se apoya en los datasets DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets. El autor declara el uso de unsloth en el proceso de entrenamiento y un formato de pesos bfloat16 en el modelo original.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La cuantización realizada por mradermacher emplea una importance matrix (imatrix) para reducir la pérdida de calidad en los niveles de compresión más agresivos, y ofrece versiones estáticas en un repositorio separado. Las etiquetas del modelo indican soporte de modo de razonamiento con etiquetas think, además de múltiples "constructs" (Brainstorm, Universal Teacher, Agent, Coder, entre otros).

## Capacidades

- Generación de texto conversacional y de razonamiento, con modos de razonamiento e instrucción diferenciados.
- Escritura creativa en múltiples géneros: narrativa, ficción, roleplaying y estilos variados.
- Generación de código, según la etiqueta Coder AI Construct.
- Capacidad de visión declarada en la model card (ficheros mmproj en el repositorio estático, si existen).
- Soporte multilingüe para 16 idiomas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Modo de razonamiento con etiquetas think y variantes de razonamiento de alta profundidad ("9 Xhigh reasoning modes").
- Perfiles de agente y constructos orientados a tareas (Agent AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct).
- Comportamiento sin filtros de contenido ("uncensored"/"heretic"), pensado para evitar rechazos en temas sensibles.
- No se documenta explícitamente soporte de tool calling o function calling nativo.

## Casos de uso

- Escritura creativa y narrativa: el ajuste está orientado a ficción y roleplaying, por lo que puede generar relatos largos, diálogos y tramas con coherencia de estilo en los idiomas soportados.
- Asistencia conversacional sin filtros: útil en entornos de investigación donde se necesita estudiar respuestas del modelo ante temas sensibles sin rechazos automáticos.
- Generación de código en local: la variante Coder permite autocompletado y explicación de código en un equipo con GPU de consumo, usando cuantizaciones IQ4_XS o Q4.
- Prototipado de agentes: los constructos Agent y Brainstorm permiten simular flujos multi-paso y generar ideas de negocio o planes de proyecto.
- Enseñanza y explicación: el Universal Teacher AI Construct está pensado para explicar conceptos con distintos niveles de profundidad y en varios idiomas.
- Traducción y adaptación multilingüe: con 16 idiomas declarados, puede emplearse para traducción asistida y localización de contenido.
- Experimentación con modos de razonamiento: los distintos modos permiten comparar estrategias de resolución de problemas en un mismo modelo.
- Despliegue en hardware modesto: las cuantizaciones IQ1/IQ2 permiten ejecutar el modelo en equipos con 8-12 GB de VRAM o RAM, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: ~8,3 GB (i1-IQ1_S) hasta ~15,9 GB (i1-Q4_0); las variantes de mayor calidad del repositorio superan los 16 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones IQ4/Q4 con contexto moderado; A100/H100 para el modelo completo en bfloat16 o para contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con IQ2/IQ3, y en RTX 4090 con IQ4_XS o Q4_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Ultimate-Heretic-Uncensored (i1-GGUF) | ~27,3 B | no disponible | Apache 2.0 | GGUF | Ajuste sin filtros con múltiples modos |
| Qwen3-32B (original) | 32,8 B | 32k-128k según variante | Apache 2.0 | safetensors, GGUF | Base alineada, sin modos "heretic" |
| Gemma 3 27B | 27 B | 128k | Gemma license | safetensors, GGUF | Multimodal, licencia restrictiva |
| Mistral Small 3 (24B) | 24 B | 32k-128k | Apache 2.0 | safetensors, GGUF | Buen equilibrio calidad/tamaño |

La comparación de rendimiento no está disponible al no publicarse benchmarks del modelo.

## Limitaciones y advertencias

- Modelo "uncensored"/"heretic": puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- La model card no detalla el contexto máximo soportado, lo que complica planificar aplicaciones con ventanas largas.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el propio autor las describe como "for the desperate".
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado y los sesgos del ajuste son responsabilidad del desplegador.
- No se documentan evaluaciones de sesgo ni de seguridad.
- El repositorio es muy grande (311,6 GB); conviene descargar solo la cuantización necesaria.
- No se confirma soporte nativo de tool calling, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-Ultimate-Heretic-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.8-27B-Ultimate-Heretic-Uncensored-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-Ultimate-Heretic-Uncensored-i1-GGUF
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
