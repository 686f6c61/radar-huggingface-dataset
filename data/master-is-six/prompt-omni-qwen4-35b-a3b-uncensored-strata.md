# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata es un modelo multimodal de tipo image-text-to-text derivado del Qwen4-35B-A3B de Qwen, publicado por el usuario master-is-six en Hugging Face. Se presenta como un ajuste post-entrenado orientado a ingenieria de prompts y a la generacion de descripciones enriquecidas para modelos de generacion de imagen (menciona Moss-Image, NovelAI v5, Krea 2 y Anima en sus etiquetas), ademas de una variante "uncensored" que reduce las restricciones de rechazo del modelo base.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35B de parametros nominales y aproximadamente 3B activos por token (denominacion "35B-A3B"), aunque el recuento real de parametros en los pesos safetensors es de 20.480.395.008 (unos 20,5B). Se distribuye principalmente en formato GGUF bajo la libreria "strata" y con cuantizaciones orientadas a inferencia local, con un tamano de repositorio de 96,9 GB.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: modelos MoE eficientes en coste de inferencia, capacidades multimodales (entrada de imagen y texto) y especializacion en post-entrenamiento para tareas de prompt engineering y descripcion visual. Su licencia Apache 2.0 facilita el uso comercial, si bien el acceso esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 20.480.395.008 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | aproximadamente 3B por token (segun la denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria strata); safetensors referenciados en metadatos |
| Modelo base | Qwen/Qwen4-35B-A3B y master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored |
| Modalidad | image-text-to-text (entrada de imagen y texto) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 96,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture-of-Experts, heredada de Qwen4-35B-A3B. El modelo base emplea enrutamiento disperso con aproximadamente 3B de parametros activos por token sobre un total nominal de 35B, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La variante Strata anade un post-entrenamiento especifico orientado a ingenieria de prompts y a la generacion de descripciones detalladas para modelos de sintesis de imagen, segun indican las etiquetas del repositorio (prompt-engineering, moss-image, novelai-v5, krea-2, anima).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado concreto. Las etiquetas mencionan "post-trained", "mtp" y "enhanced-reference", pero no se detalla su significado tecnico ni la metodologia. La componente "uncensored" sugiere una reduccion de las capas de rechazo, sin que se especifique el procedimiento. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Ingenieria de prompts especializada: generacion y refinado de prompts para modelos de imagen como Moss-Image, NovelAI v5, Krea 2 y Anima.
- Descripcion visual detallada ("enhanced-reference"), orientada a producir referencias ricas a partir de imagenes.
- Capacidades multilingues limitadas a ingles y chino.
- Variante "uncensored" con menor tendencia al rechazo en contenidos sensibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; las etiquetas no mencionan etiquetas think.

## Casos de uso

- Generacion de prompts para modelos de imagen: el modelo puede transformar una descripcion breve o una imagen de referencia en un prompt detallado y estructurado para Moss-Image, NovelAI v5, Krea 2 o Anima, aprovechando su post-entrenamiento especifico en esta tarea.
- Descripcion de imagenes para accesibilidad: dada una imagen de entrada, el modelo genera descripciones textuales ricas que pueden emplearse en sistemas de lectura de pantalla o catalogacion.
- Creacion de referencias visuales para pipelines creativos: a partir de una imagen existente, produce descripciones "enhanced-reference" que sirven como base para variaciones controladas en herramientas de sintesis.
- Asistentes de escritura creativa: con la variante uncensored, puede generar narrativa y contenido creativo sin las restricciones habituales del modelo base, util en entornos editoriales controlados.
- Anotacion y etiquetado de datasets multimodales: el modelo puede generar descripciones y etiquetas en ingles o chino para pares imagen-texto, acelerando la construccion de corpus de entrenamiento.
- Documentacion tecnica bilingue: dado su soporte de ingles y chino, puede emplearse para redactar y traducir documentacion tecnica entre ambos idiomas.
- Prototipado de interfaces conversacionales multimodales: su formato image-text-to-text permite integrarlo en demos donde el usuario adjunta imagenes y espera respuestas textuales contextualizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con aproximadamente 20,5B de parametros en safetensors, la inferencia en precision completa requeriria del orden de 40 GB o mas; las cuantizaciones GGUF reducen el requisito, aunque no se especifican los niveles concretos disponibles.
- El repositorio ocupa 96,9 GB, lo que sugiere la presencia de multiples variantes GGUF y posiblemente pesos en precision alta.
- GPU recomendadas: para cuantizaciones bajas (4-5 bits) podria caber en GPUs consumer de 24 GB como la RTX 4090; para precisiones mayores se requeririan A100 (40/80 GB) o H100.
- Cabe en GPU consumer: probablemente en configuraciones de 24 GB con cuantizacion agresiva; no confirmado por falta de datos.
- Opciones de despliegue: la libreria indicada es "strata"; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI. Dado el formato GGUF, llama.cpp y derivados son candidatos plausibles, pero no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Acceso |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata | 20,5B reales (35B-A3B nominal) | no disponible | Apache 2.0 | image-text-to-text | gated |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache 2.0 | texto/multimodal segun variante | publico |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (modelo base directo) | 35B-A3B | no disponible | Apache 2.0 | image-text-to-text | no disponible |

La comparativa con alternativas de otros fabricantes no puede completarse con los datos proporcionados; no se dispone de resultados de benchmarks que permitan una comparacion de rendimiento objetiva.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribucion automatizada o el uso en entornos corporativos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La variante "uncensored" reduce los filtros de seguridad, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o danino; requiere supervision en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de descripcion visual donde puede inventar detalles no presentes en la imagen.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con contextos largos.
- No se dispone de informacion sobre sesgos conocidos ni sobre la metodologia de entrenamiento, lo que dificulta la evaluacion de riesgos.
- El recuento real de parametros (20,5B) difiere de la denominacion comercial (35B), lo que puede generar confusion sobre los requisitos de hardware.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del acceso gated antes de un uso comercial.
- No se documenta compatibilidad con frameworks de despliegue estandar, lo que anade riesgo operativo.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base directo: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
