# freakyskittle/CYBER-FROST-3.8-110B-Latent-BF16-reasoning

## Resumen

CYBER-FROST-3.8-110B-Latent-BF16-reasoning es un checkpoint experimental publicado por el usuario freakyskittle, derivado del modelo base Blackfrost-AI/CYBER-FROST-3.8-BF16, un MoE de aproximadamente 180B parámetros con 512 expertos enrutados de ancho completo por capa. La versión Latent sustituye esos expertos por expertos latentes agrupados: cada experto lee una proyección de 1024 dimensiones del estado oculto de 2560, y las proyecciones se comparten entre grupos de 8 expertos por capa. El resultado son 109.535.698.835 parámetros (109,5B) en BF16, con un repositorio de 219,1 GB.

El problema que aborda este repositorio es la reparación del razonamiento roto que dejó la compresión del modelo original: el modelo latente sin destilar respondía, por ejemplo, que 17 × 23 = 237. El autor ha aplicado tres pasadas de destilación en cascada contra el profesor de ancho completo, entrenando únicamente las partes latentes de cada capa (expertos enrutados y proyecciones de grupo), manteniendo intactos atención, router, experto compartido, hiperconexiones, tabla PLE, embeddings, LM head, torre de visión y cabeza MTP.

El modelo se declara explícitamente como trabajo en curso y no apto para despliegue: tras tres pasadas se acerca mucho más al profesor y resuelve varios problemas verbales simples, pero la multiplicación de varios dígitos sigue siendo incorrecta en generación libre. La arquitectura es de 48 capas con latente de 1024 y 8 grupos, idéntica al modelo latente base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos latentes agrupados (latent-moe), 48 capas, latente de 1024, 8 grupos |
| Parámetros totales | 109.535.698.835 (109,5B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (repo principal); builds GGUF Q4_K_M e IQ2_VQ mencionados en la model card |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (48 archivos `model-latent-LL-of-48.safetensors`); GGUF en builds derivados |

## Arquitectura y entrenamiento

El modelo es un MoE de 48 capas en el que los 512 expertos enrutados de ancho completo por capa del profesor se reemplazan por expertos latentes agrupados: cada experto opera sobre una proyección de 1024 dimensiones del estado oculto de 2560, y las proyecciones se comparten entre 8 grupos de expertos por capa. La compresión original se ajustó capa a capa y dejó el razonamiento multi-paso roto. El repositorio contiene ese modelo latente tras tres pasadas de destilación en cascada contra el profesor de ancho completo en BF16; solo se entrenan las partes latentes de cada capa (`gate_up_proj`, `down_proj`, `latent_d`, `latent_u`).

El entrenamiento se hizo capa a capa, de abajo arriba, en GPUs Kaggle T4 gratuitas. Profesor y estudiante procesan los mismos tokens de calibración, y la entrada de cada capa al estudiante es la salida propia del estudiante de la capa inferior, de modo que cada capa aprende también a corregir el error acumulado por debajo. La pérdida es el MSE relativo de la salida del MLP, buscando que el flujo de hiperconexión del estudiante se acerque al del profesor tras cada capa. Cada paso usa 2048 tokens, con los 512 de mayor energía siempre incluidos y el resto muestreado con pesos que mantienen la pérdida insesgada. El optimizador es SGD con momento normalizado por tensor, pasos recortados, pesos fp16 con redondeo estocástico y escalado dinámico de pérdida. La pasada 1 usó 200 pasos por capa con decaimiento coseno; las pasadas 2 y 3 partieron de la anterior con 300 pasos por capa sobre un conjunto de calibración nuevo. El conjunto de calibración de cada pasada son 144 secuencias de 1024 tokens (128 para entrenamiento, 16 reservados), mezclando GSM8K, MetaMathQA, OpenR1-Math, OpenThoughts, UltraChat, CodeFeedback y CyberNative Code_Vulnerability_Security_DPO, con aproximadamente dos tercios de matemáticas y razonamiento.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, conversacional).
- Razonamiento matemático y aritmético parcial: resuelve varios problemas verbales simples y, en BF16, continúa correctamente "17 × 23 = 17 × 20 + 17 × 3 = 340 + 51 =" con 391 desde la pasada 2.
- Razonamiento multi-paso en modo reasoning, aunque con errores documentados en multiplicación de varios dígitos en generación libre.
- Capacidad de código: el conjunto de calibración incluye CodeFeedback y CyberNative Code_Vulnerability_Security_DPO, orientado a vulnerabilidades y seguridad.
- Perfil de ciberseguridad declarado en las etiquetas del modelo.
- Torre de visión presente en la arquitectura (sin cambios respecto al base), aunque no se documentan capacidades de visión en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes: no documentado.
- Capacidades multilingües: no documentadas; idiomas no disponibles.

## Casos de uso

- Investigación sobre destilación de MoE: el modelo sirve como caso de estudio reproducible de destilación en cascada capa a capa sobre GPUs de consumo (Kaggle T4, Colab T4), con métricas de KL y acuerdo top-1 frente al profesor.
- Evaluación de compresión de expertos: permite medir el impacto de sustituir 512 expertos de ancho completo por expertos latentes agrupados con proyecciones compartidas, comparando NLL por token entre builds GGUF.
- Análisis de razonamiento aritmético: útil para estudiar dónde falla el razonamiento multi-paso (por ejemplo, el dígito intermedio en "340" frente al final en "391") y cómo la destilación corrige unos errores antes que otros.
- Experimentación con cuantización: los builds Q4_K_M e IQ2_VQ documentados permiten comparar el efecto de la cuantización sobre el razonamiento aritmético con una sonda teacher-forced de 26 tokens.
- Prototipado de modelos orientados a ciberseguridad: el ajuste incluye datos de vulnerabilidades y seguridad, aunque no hay evaluación publicada de su rendimiento en esa tarea.
- Docencia y divulgación: ejemplo práctico de por qué un modelo comprimido puede quedar con razonamiento roto y de cómo se repara mediante destilación contra un profesor mayor.

## Benchmarks y rendimiento

Evaluación extremo a extremo contra el profesor de ancho completo (BF16), sobre 16.384 tokens reservados de cada pasada. Los conjuntos difieren entre pasadas, por lo que solo deben compararse cada pasada con la anterior:

| Pasada | KL respecto al profesor, antes → después | Acuerdo top-1, antes → después |
|---|---|---|
| 1 (desde el latente sin destilar) | 0,344 → 0,236 | 82,3% → 85,8% |
| 2 (desde la pasada 1) | 0,150 → 0,130 | 89,9% → 90,5% |
| 3 (desde la pasada 2) | 0,176 → 0,155 | 87,8% → 88,7% |

Distancia del flujo oculto del estudiante al del profesor tras la pasada 3, comparada con la pasada 2 sobre los mismos tokens:

| Tras capa | Pasada 2 | Pasada 3 |
|---:|---:|---:|
| 10 | 0,046 | 0,039 |
| 20 | 0,082 | 0,072 |
| 30 | 0,145 | 0,133 |
| 40 | 0,205 | 0,188 |

Sonda aritmética teacher-forced sobre builds GGUF. Prompt: "What is 17 times 23? Show the arithmetic briefly." Se alimenta la respuesta de referencia "17 × 23 = 17 × 20 + 17 × 3 = 340 + 51 = 391" y se puntúan los 26 tokens de respuesta (NLL media; menor es mejor):

| Build GGUF | NLL de respuesta | Top-1 de respuesta | Elección para el "4" de 340 | Elección para el "9" de 391 |
|---|---:|---:|---|---|
| Q4_K_M, sin destilar | 0,447 | 24/26 | 4 | 4 (incorrecto) |
| Q4_K_M, pasada 2 | 0,135 | 25/26 | 5 (incorrecto) | 9 (84%) |
| Q4_K_M, pasada 3 | 0,142 | 25/26 | 6 (incorrecto; 4 al 36%) | 9 (91%) |
| IQ2_VQ expertos, pasada 2 | 0,157 | 25/26 | 4 | 8 (incorrecto; 9 al 42%) |
| IQ2_VQ expertos, pasada 3 | 0,131 | 26/26 | 4 (71%) | 9 (97%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 219,1 GB, por lo que la inferencia completa en BF16 requiere del orden de 220 GB o más de memoria, lo que exige múltiples GPUs o descarga por capas.
- Builds cuantizados: existen builds GGUF Q4_K_M e IQ2_VQ mencionados en la model card; el IQ2_VQ reduce drásticamente el peso de los expertos y es el que mejor conserva el razonamiento aritmético en la sonda documentada.
- GPUs recomendadas: no disponible en la información proporcionada; el entrenamiento se hizo en T4 (Kaggle y Colab), lo que indica que el ajuste por capas es viable en GPUs de consumo, pero la inferencia completa no.
- ¿Cabe en GPU de consumo? En BF16 no; en cuantizaciones GGUF agresivas (IQ2_VQ) podría requerir todavía decenas de GB, por lo que no se garantiza en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp / GGUF para los builds cuantizados; vLLM, TGI u Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| CYBER-FROST-3.8-110B-Latent-BF16-reasoning | 109,5B | no disponible | qwen-community-license-1.0 | Trabajo en curso, no apto para despliegue |
| Blackfrost-AI/CYBER-FROST-3.8-BF16 (profesor) | ~180B MoE, 512 expertos por capa | no disponible | no disponible | Modelo base de ancho completo |
| Modelo latente sin destilar (referencia interna) | 109,5B | no disponible | no disponible | Razonamiento multi-paso roto |

No se dispone de datos de benchmarks estándar para comparar con modelos de la misma categoría; la comparación disponible es interna, frente al profesor de ancho completo y frente al latente sin destilar.

## Limitaciones y advertencias

- El autor declara explícitamente: "Not ready. Do not deploy." Es un modelo en reparación, no un modelo listo para producción.
- La multiplicación de varios dígitos sigue siendo incorrecta en generación libre; por ejemplo, tras escribir "17 × 20 + 17 × 3 = 3", el build Q4_K_M prefiere 350 o 360 frente a 340.
- Los archivos del repositorio pueden cambiar o ser reemplazados sin aviso.
- Solo se entrenaron las partes latentes; atención, router, experto compartido, hiperconexiones, tabla PLE, embeddings, LM head, torre de visión y cabeza MTP son los del modelo base y no se han reevaluado.
- Riesgo de alucinación elevado en tareas de razonamiento, dado el estado de reparación y las métricas de KL y acuerdo top-1 todavía por debajo del profesor.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no hay evaluación multilingüe.
- Licencia qwen-community-license-1.0: es necesario revisar sus términos antes de cualquier uso comercial, dado que se etiqueta como "other".
- El conjunto de calibración está sesgado hacia matemáticas y razonamiento (aproximadamente dos tercios), lo que puede afectar a otros dominios.
- La evaluación se hizo sobre conjuntos reservados de 16.384 tokens por pasada, con conjuntos distintos entre pasadas, lo que limita la comparación cruzada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freakyskittle/CYBER-FROST-3.8-110B-Latent-BF16-reasoning
- Modelo base: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-BF16
- Repositorio de herramientas de entrenamiento (oxidize): https://github.com/Zapdev-labs/oxidize
- Licencia: archivo LICENSE en el repositorio de Hugging Face
