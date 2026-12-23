# JeesonDK/minicpm5-conversation-v4

## Resumen

minicpm5-conversation-v4 es un ajuste fino completo (full fine-tune) del modelo base openbmb/MiniCPM5-1B, publicado por el usuario JeesonDK en Hugging Face. Su propósito es muy concreto: generar guiones de conversación a dos voces (turnos alternos A y B) anclados en el contenido literal de documentos. El turno A reproduce frases textuales de la página y el turno B formula preguntas, un formato pensado para el modo de conversación de la aplicación PageReader en iPhone.

El modelo no es un asistente generalista, sino un especialista de nicho: se entrenó con 690 ejemplos generados por un modelo profesor (qwen4-35b-a3b servido con vLLM) y validados para cumplir estrictamente el formato A, B, A, B, la literalidad de las frases del turno A y la naturaleza interrogativa del turno B. Con 1.080.632.832 parámetros y un repositorio de 2,2 GB, está diseñado para ejecutarse en dispositivo (on-device) mediante conversión a MLX.

Su relevancia actual radica en el caso de uso: demuestra cómo un modelo de 1B parámetros puede especializarse mediante fine-tuning supervisado para una tarea estructurada y verificable, pasando de un rendimiento prácticamente nulo del modelo base (4/54 en formato estricto) a 54/54 tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5; detalles internos no disponibles) |
| Parametros totales | 1.080.632.832 (aproximadamente 1,08B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Conversión a MLX; se recomienda 6 bits o superior (5 bits suprime EOS y provoca generación descontrolada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX tras conversión) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B, un transformer de aproximadamente 1,08B parámetros. Sobre esa base se realizó un ajuste fino completo de todos los parámetros durante 2000 pasos, con batch 1 y acumulación de gradiente 4, learning rate de 1e-5 y schedule coseno. El entrenamiento utilizó etiquetas explícitas de prompt, completion completa y EOS, de modo que el prefijo inicial `A: ` también se entrena y el prompt de entrenamiento coincide con el de evaluación. Además, se aplicó un peso de pérdida 3× a los tokens del turno B para mejorar la corrección de roles.

Los datos de entrenamiento consisten en 690 ejemplos generados por un profesor (qwen4-35b-a3b vía vLLM), cada uno validado para cumplir el formato estricto `A, B, A, B`, frases literales de la página en los turnos A y preguntas en los turnos B. La composición es de 129 ejemplos procedentes de páginas PDF de fixtures CC0 y 507 ejemplos adicionales de 58 páginas nuevas, con pasajes de dominio público de Project Gutenberg (ebooks 1342, 2701, 11, 84 y 345) y PDFs de fixtures CC0. Se reservaron 54 ejemplos de las páginas originales como conjunto de evaluación held-out, nunca vistos en entrenamiento. Como innovación técnica destacable, la model card documenta la necesidad de parchear el parámetro `rope_theta` de nivel superior a partir de `rope_parameters` al convertir con mlx-lm, ya que la versión 0.32.2 cae por defecto a 10000 en lugar de los 5000000 de MiniCPM5.

## Capacidades

- Generación de guiones de conversación a dos voces con formato estricto A, B, A, B.
- Anclaje literal en documentos: los turnos A reproducen frases textuales de la página proporcionada.
- Formulación de preguntas en los turnos B sobre el contenido de la página.
- Cumplimiento de formato verificable (54/54 en el conjunto held-out).
- Corrección de roles A/B en la mayoría de casos (45/54 en held-out).
- Diseñado para ejecución on-device en iPhone mediante MLX.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Modo de conversación de PageReader en iPhone: el modelo genera el guion alterno A/B que la aplicación usa para presentar hechos de la página y formular preguntas al usuario, aprovechando el formato entrenado y el anclaje literal.
- Lectura guiada de documentos: para un PDF o pasaje dado, el modelo produce frases textuales del documento seguidas de preguntas de comprensión, útil en aplicaciones de estudio o accesibilidad.
- Generación de material de estudio: a partir de un texto de dominio público, el modelo crea pares de afirmación literal y pregunta que pueden convertirse en tarjetas de repaso o ejercicios de comprensión lectora.
- Prototipado de asistentes conversacionales especializados: sirve como ejemplo reproducible de cómo un modelo de 1B puede especializarse en una tarea estructurada mediante 690 ejemplos de profesor, útil como plantilla para otros dominios.
- Evaluación de pipelines de datos sintéticos: el modelo y su protocolo de validación (formato, roles, grounding) permiten medir la calidad de datos generados por un profesor en una tarea concreta.
- Inferencia local en dispositivos Apple: al convertirse a MLX con cuantización de 6 bits o superior, puede integrarse en aplicaciones iOS que requieran ejecución sin conexión y sin servidor.
- Investigación sobre fine-tuning de modelos pequeños: el contraste entre el modelo base (4/54 en formato) y el ajustado (54/54) lo convierte en un caso de estudio para evaluar el impacto de un fine-tuning completo con datos de profesor.

## Benchmarks y rendimiento

Evaluación held-out de 54 ejemplos (páginas originales nunca vistas en entrenamiento):

| Metrica | minicpm5-conversation-v4 | openbmb/MiniCPM5-1B (base) |
|---|---|---|
| Formato estricto (exactamente A,B,A,B) | 54/54 | 4/54 |
| Correccion de roles (A afirmaciones, B preguntas) | 45/54 | 1/54 |
| Anclaje literal de los turnos A | 43/54 | 0/54 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,08B parámetros, en fp16 rondaría los 2,2 GB de pesos, y en cuantización de 6 bits aproximadamente 0,8-1 GB, cifras estimadas a partir del tamaño del repositorio (2,2 GB).
- GPU recomendadas: no disponibles; el caso de uso documentado es ejecución on-device en iPhone mediante MLX, no en GPU de servidor.
- Cabe en GPU de consumo: sí, por tamaño (1,08B parámetros), aunque no se documentan pruebas concretas en RTX 4090 u otras.
- Opciones de despliegue: conversión con mlx-lm (parcheando `rope_theta` desde `rope_parameters`); el entrenamiento del profesor se realizó con vLLM. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Advertencia de cuantización: la cuantización de 5 bits suprime EOS y provoca generación descontrolada; usar 6 bits o superior en paquetes MLX on-device.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minicpm5-conversation-v4 | 1,08B | No disponible | Formato 54/54, roles 45/54, grounding 43/54 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| openbmb/MiniCPM5-1B (base) | 1,08B | No disponible | Formato 4/54, roles 1/54, grounding 0/54 | Apache 2.0 | Hugging Face |
| qwen4-35b-a3b (profesor usado para generar datos) | No disponible | No disponible | No evaluado en esta tarea | No disponible | No disponible |

La comparativa directa más relevante es con el modelo base del que deriva: el fine-tuning multiplica el cumplimiento de formato de 4/54 a 54/54. No se dispone de datos de otros modelos comparables en esta tarea específica.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado únicamente para guiones A/B anclados en documentos; no es un asistente generalista ni se documentan capacidades fuera de ese formato.
- Riesgo de alucinación en el anclaje: 11 de 54 ejemplos held-out no lograron anclaje literal en los turnos A (43/54), por lo que puede introducir frases no presentes en la página.
- Errores de rol: 9 de 54 ejemplos held-out presentaron roles incorrectos (45/54), por lo que el turno A puede contener preguntas o el B afirmaciones.
- Sesgos conocidos: no documentados; los datos de entrenamiento provienen de pasajes de dominio público de Project Gutenberg y PDFs CC0, lo que puede limitar la cobertura temática y de estilo.
- Idiomas: no disponibles; los datos de entrenamiento citados son en inglés (ebooks de Gutenberg), por lo que el soporte multilingüe no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de terceros deben verificarse por separado.
- Caveat de cuantización: la cuantización de 5 bits suprime EOS y causa generación descontrolada; es obligatorio usar 6 bits o superior en MLX on-device.
- Caveat de conversión: mlx-lm 0.32.2 no lee correctamente `rope_theta` desde `rope_parameters` y cae a 10000 en lugar de 5000000; hay que parchearlo manualmente.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (22 de diciembre de 2026), por lo que no hay validación comunitaria ni mantenimiento demostrado.
- Longitud de contexto no documentada: no se puede garantizar el manejo de documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/JeesonDK/minicpm5-conversation-v4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
