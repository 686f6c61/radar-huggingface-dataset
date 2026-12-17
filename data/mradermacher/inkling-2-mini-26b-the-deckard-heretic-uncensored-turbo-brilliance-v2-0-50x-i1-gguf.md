# mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-i1-GGUF

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 26.070.385.152 parámetros totales, publicado originalmente por DavidAU y cuantizado a GGUF por mradermacher. Se trata de un fine-tuning derivado de una familia base no especificada en la información disponible, orientado a razonamiento, generación de código, escritura creativa y roleplay, con la particularidad de haber sido sometido a un proceso de "abliteración" o "heretic" que elimina los mecanismos de rechazo del modelo original.

La relevancia de esta ficha radica en que mradermacher distribuye una colección muy amplia de cuantizaciones GGUF con calibración imatrix (método NEO Imatrix), lo que permite ejecutar un modelo de 26B en hardware de consumo con distintos compromisos de tamaño y calidad. El repositorio ocupa 311,6 GB en total al incluir todas las variantes de cuantización, y acumula 6.346 descargas.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para inglés y chino. La model card menciona explícitamente "27 reasoning modes", "27 instruct modes", "15 AI Constructs", "5 Super AI Constructs", "21 AGI Constructs" y "9 Xhigh reasoning modes", aunque no se proporciona documentación técnica que explique qué significan estos modos ni cómo se activan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parámetros totales | 26.070.385.152 (26,07 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, entre otras (lista completa en el repositorio; también existen cuantizaciones estáticas en el repo hermano) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base está en bfloat16 |
| Tamaño del repositorio | 311,6 GB (todas las cuantizaciones) |
| Modelo base | DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X |
| Biblioteca | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo emplea una arquitectura Mixture of Experts (MoE), tal y como indican las etiquetas `moe` y `mixture of experts` del repositorio. No se especifican el número de expertos, el número de expertos activos por token, la dimensión del modelo, el número de capas ni la longitud de contexto nativa. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras.

El modelo base fue desarrollado por DavidAU y presenta un nombre que sugiere múltiples etapas de ajuste: "Heretic" y "Uncensored" indican un proceso de abliteración (eliminación de direcciones de rechazo en los pesos), "Turbo-Brilliance" y "50X" sugieren ajustes orientados a calidad de razonamiento y escritura, y las etiquetas mencionan "NEO Imatrix", "unsloth" y "finetune", lo que apunta a un ajuste fino realizado con Unsloth. La cuantización realizada por mradermacher emplea calibración imatrix (archivo `.imatrix.gguf` de 0,2 GB incluido en el repositorio) para mejorar la calidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y modos de "thinking" (la model card menciona "9 Xhigh reasoning modes" y "27 reasoning modes", sin documentar su funcionamiento).
- Generación de código (etiqueta `coder`).
- Escritura creativa, narrativa, ficción y roleplay (etiquetas `creative writing`, `story`, `fiction`, `roleplaying`, `all genres`).
- Modos de instrucción (la model card menciona "27 instruct modes").
- "AI Constructs" especializados declarados en las etiquetas: Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct y Coder AI Construct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión: la model card indica "This is a vision model - mmproj files (if any) will be in the static repository", por lo que el modelo base podría tener capacidad multimodal, aunque los archivos mmproj no están en este repositorio i1.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente, aunque la etiqueta "Agent AI Construct" sugiere soporte.

## Casos de uso

- Escritura creativa y narrativa: el modelo está explícitamente ajustado para ficción, cuentos y roleplay, con etiquetas que cubren "all genres". Adecuado para generar relatos largos y mantener personajes coherentes en conversaciones multi-turno.
- Roleplay y personajes conversacionales: el ajuste "uncensored" y "heretic" permite conversaciones sin rechazos temáticos, útil en proyectos de entretenimiento o simulación de personajes.
- Generación de código en entornos locales: la etiqueta `coder` y el tamaño de 26B permiten ejecutar el modelo cuantizado en GPUs de consumo para asistencia de programación offline.
- Razonamiento con modos "thinking": los modos de razonamiento declarados (27 reasoning modes, 9 Xhigh) permiten configurar el esfuerzo de cómputo según la tarea, aunque su activación no está documentada.
- Despliegue en hardware limitado: la colección de cuantizaciones desde IQ1_S (8,7 GB) hasta Q6_K permite ejecutar el modelo en GPUs de 12-24 GB de VRAM con distintos compromisos de calidad.
- Experimentación en investigación sobre abliteración: el modelo sirve como caso de estudio de cómo la eliminación de direcciones de rechazo afecta al comportamiento y a las métricas de seguridad.
- Generación de contenido en chino: el soporte declarado de chino permite tareas de generación y traducción en ese idioma, aunque no se documenta el nivel de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaños de archivo del repositorio):
  - i1-IQ1_S: 8,7 GB (calidad muy baja, "for the desperate").
  - i1-IQ2_M: 10,8 GB.
  - i1-Q2_K: 11,0 GB.
  - i1-IQ3_S: 12,7 GB ("beats Q3_K*").
  - i1-Q3_K_S: 12,7 GB.
  - Cuantizaciones superiores (Q4_K_M, Q5_K_M, Q6_K) no aparecen completas en el fragmento disponible, pero por el tamaño del modelo base en bfloat16 (aproximadamente 52 GB) se estima que Q4_K_M rondaría los 15-16 GB y Q6_K los 21-22 GB.
- GPU recomendadas: para cuantizaciones IQ3/IQ4, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para cuantizaciones IQ1/IQ2, GPUs de 12 GB como RTX 3060 12GB o RTX 4070 pueden ser suficientes. En entornos de servidor, A100 40/80 GB o H100 permiten ejecutar el modelo en bfloat16 o cuantizaciones altas.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ1 a IQ3 en GPUs de 12-16 GB, y en IQ4/Q5 en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en bfloat16, vLLM o TGI (no confirmado para esta arquitectura MoE concreta).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B (este) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Fine-tuning uncensored, 27 modos declarados |
| Modelos MoE de ~20-30B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas concretas en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoría. La ausencia de benchmarks y de especificaciones de arquitectura (número de expertos, parámetros activos, contexto) impide comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteración ("heretic", "uncensored"), lo que elimina los mecanismos de rechazo y aumenta el riesgo de generar contenido dañino, ilegal o sesgado sin filtros. No es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- No se han publicado benchmarks, por lo que no hay evidencia objetiva de su calidad frente a modelos similares.
- La model card está repleta de etiquetas comerciales ("Turbo-Brilliance", "50X", "27 reasoning modes", "AGI Constructs") sin documentación técnica que las respalde; deben tratarse con escepticismo.
- El contexto nativo no está documentado, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- El soporte multilingüe se limita a inglés y chino según la model card; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, el modelo base es un fine-tuning de un modelo no identificado en la información disponible; conviene verificar la licencia y los términos del modelo original antes de uso comercial.
- Las cuantizaciones IQ1 e IQ2 tienen calidad muy reducida según las propias notas del cuantizador ("for the desperate", "very low quality").
- El repositorio ocupa 311,6 GB, lo que puede suponer un problema de almacenamiento si se descarga completo.
- La model card indica que es un "vision model" pero los archivos mmproj no están en este repositorio, por lo que la capacidad de visión no está disponible en esta cuantización i1.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X
- Página de overview del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
