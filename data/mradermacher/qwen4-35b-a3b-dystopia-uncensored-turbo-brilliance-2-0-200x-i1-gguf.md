# mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF

## Resumen

Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF es una cuantización en formato GGUF, generada por mradermacher mediante el método i1 (imatrix/weighted), del modelo DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x. Este modelo base es un ajuste fino de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de 35B parámetros totales y aproximadamente 3B activos, orientado a casos de uso sin censura ("uncensored"/"abliterated"), razonamiento, escritura creativa, roleplay y uso como agente con herramientas.

El modelo destaca por incorporar el sistema "Turbo-Brilliance V 2.0", que según la model card ofrece 54 modos de instrucción, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento extra-alto (Xhigh), además de múltiples "AI Constructs" (15 generales, 5 "Super AI", 21 "AGI", y constructos específicos como Brainstorm, Business, Universal Teacher, Agent y Coder). Es relevante para desarrolladores que necesitan un modelo MoE eficiente en inferencia local con soporte multilingüe amplio (16 idiomas) y capacidad de tool calling.

Esta ficha describe la cuantización GGUF i1 de mradermacher, que incluye 24 variantes de cuantización desde IQ1_S (20,1 GB) hasta Q5_K_M, pensadas para despliegue en llama.cpp y entornos con VRAM limitada. La licencia declarada en los metadatos es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (qwen4_moe) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M (y superiores hasta Q5_K_M según la lista de quants) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1-imatrix); el modelo base está en bfloat16 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen4 y utiliza una arquitectura Mixture of Experts (MoE) con aproximadamente 35B parámetros totales y unos 3B activos por token (según la nomenclatura A3B). La model card etiqueta el modelo como "uncensored" y "abliterated", lo que indica que se ha aplicado una técnica de abliteración (eliminación de la dirección de rechazo en los pesos) seguida de un ajuste fino. Los tags mencionan herramientas como unsloth para el entrenamiento o ajuste, y "harness", "tools", "agents" como capacidades entrenadas.

El sistema "Turbo-Brilliance V 2.0" define múltiples modos operativos: 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento extra-alto, además de constructos especializados (Brainstorm, Business, Universal Teacher, Agent, Coder, entre otros). El uso de estas etiquetas de modo se gestiona mediante prompts y etiquetas think para los modos de razonamiento. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni la aplicación de RLHF/DPO en la información proporcionada.

La cuantización i1 de mradermacher utiliza un archivo imatrix (0,5 GB) para generar las variantes cuantizadas, mejorando la retención de calidad en comparación con cuantizaciones estáticas.

## Capacidades

- Generación de texto en 16 idiomas, incluyendo español, inglés, chino, árabe, hindi y varios idiomas europeos y asiáticos.
- Razonamiento con múltiples niveles (instruct, low, high y Xhigh reasoning), configurable mediante modos del sistema Turbo-Brilliance.
- Generación de código y capacidades "Coder" (constructo específico).
- Escritura creativa y de ficción en múltiples géneros, roleplay.
- Soporte de tool calling / function calling (tags "tools", "agents", "harness").
- Uso como agente y razonamiento multi-paso (etiquetado como "Agent AI Construct").
- Capacidades multimodales según la model card ("This is a vision model"), aunque los archivos mmproj, si existen, están en el repositorio estático.
- Modos especializados: Brainstorm, Business, Universal Teacher.
- Contenido sin censura (abliterated), lo que permite respuestas sin los filtros estándar de rechazo.

## Casos de uso

- Escritura creativa y narrativa sin restricciones: el modelo permite generar ficción de géneros diversos y roleplay sin los filtros de rechazo típicos, gracias a su condición abliterated y a los modos Turbo-Brilliance dedicados a escritura.
- Asistente de desarrollo de código: con el constructo Coder y tool calling, puede integrarse en editores y pipelines de CI/CD para generación y revisión de código.
- Agente autónomo multi-paso: las capacidades de agentes, razonamiento y soporte de herramientas lo hacen adecuado para orquestar tareas con múltiples llamadas a funciones.
- Atención al cliente y asistencia conversacional multilingüe: soporta 16 idiomas, lo que facilita la atención en mercados internacionales sin modelos separados por idioma.
- Despliegue local en entornos con recursos limitados: las cuantizaciones GGUF i1 desde 20 GB permiten ejecutar el modelo en hardware de consumo con llama.cpp, con opciones de calidad escalonada.
- Generación de contenido educativo y tutoría: el "Universal Teacher AI Construct" y los modos de razonamiento permiten explicaciones paso a paso y asistencia educativa.
- Investigación sobre seguridad y comportamiento de modelos abliterated: útil para estudiar el efecto de la eliminación de filtros y evaluar sesgos y riesgos en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: las cuantizaciones van desde 20,1 GB (IQ1_S) hasta aproximadamente 30 GB (Q3_K_M, 29,6 GB) en las variantes listadas; las cuantizaciones superiores (Q4_K_M, Q5_K_M, Q6_K, Q4_0, Q4_1) no muestran tamaño en el extracto disponible, pero requieren más VRAM.
- GPU recomendadas: para cuantizaciones de mayor calidad (Q4/Q5), una RTX 4090 (24 GB) puede ser insuficiente para las variantes altas; se recomiendan A100 (40/80 GB), H100 o múltiples GPU consumer. Las cuantizaciones IQ1/IQ2 permiten ejecutar en GPU consumer de 24 GB con desbordamiento a RAM.
- Cabe en consumer GPU: sí, en cuantizaciones IQ1_S a IQ2_M (20-24 GB) en GPUs de 24 GB como RTX 3090/4090, con calidad limitada; las variantes Q3 requieren ~30 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, y cualquier runtime compatible con GGUF; la model card menciona "endpoints_compatible".
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B activos, el rendimiento por token es más alto que el de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache-2.0 | Referencia de arquitectura |
| DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x (original bf16) | 35B totales | No disponible | Apache-2.0 | Modelo base, sin cuantizar |
| Versión GGUF estática (mradermacher) | 35B totales | No disponible | Apache-2.0 | Cuantizaciones estáticas sin imatrix |
| Esta versión i1-GGUF | 35B totales | No disponible | Apache-2.0 | Cuantizaciones con imatrix, 3774 descargas |

No hay otros modelos comparables con datos de benchmarks en la información disponible; la comparativa se limita al modelo base y sus variantes de cuantización.

## Limitaciones y advertencias

- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar contenido incorrecto o inventado; los modos de razonamiento no eliminan este riesgo.
- Sesgos: al ser un modelo abliterated y ajustado sin censura, puede producir contenido sesgado, ofensivo o inapropiado; no es adecuado para aplicaciones sensibles sin filtros adicionales.
- Idiomas: soporta 16 idiomas, pero la calidad por idioma no está documentada; el español está incluido pero sin evaluación específica.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base proviene de DavidAU y las condiciones de las técnicas de abliteración pueden tener implicaciones legales y éticas que deben evaluarse.
- Cuantizaciones de baja calidad: las variantes IQ1/IQ2/Q2_K_S están etiquetadas por el propio autor como "for the desperate" o "very low quality"; su uso degrada significativamente el rendimiento.
- Visión: si el modelo base es multimodal, las cuantizaciones de este repositorio no incluyen mmproj según la model card; los archivos mmproj estarían en el repositorio estático.
- Contexto: la longitud de contexto no está disponible; los casos de uso con ventanas largas deben validarse empíricamente.
- Licencia y etiquetado "uncensored": no hay garantía de que el modelo cumpla con políticas de contenido corporativo; requiere auditoría antes de producción.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x
- Versión estática de quants: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Lista de descargas (mradermacher): https://hf.tst.eu/model#Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
