# infosave/Qwen3.8-27B-1C-cmf

## Resumen

Qwen3.8-27B-1C-cmf es un ajuste fino del modelo base Qwen/Qwen3.8-27B especializado en la generación de consultas para el lenguaje de consultas de 1C:Enterprise 8, un ERP ampliamente utilizado en Rusia y Europa del Este. Lo desarrolla el usuario infosave y se distribuye con licencia Apache 2.0. El modelo no modifica los pesos originales de Qwen3.8-27B: en su lugar, incorpora un "skill" de 4,7 MB (1,11 millones de multiplicadores, uno por cada neurona FFN de las 64 capas) insertado en los pesos en formato q8_2f mediante el método DTG-MA de la herramienta cortiq.

El problema que resuelve es concreto: el modelo base genera consultas 1C sintácticamente plausibles pero incorrectas (prefijos inexistentes, parámetros mal posicionados, palabras clave inválidas). El ajuste eleva la tasa de respuestas completamente correctas en diálogos retenidos del 23,0 % al 98,7 % según la model card, y la preferencia entre respuesta correcta e incorrecta del 10,6 % al 99,4 %.

Es relevante para equipos que automatizan tareas sobre 1C:Enterprise (generación de informes, integración con pipelines de datos, asistentes para desarrolladores 1C) y que necesitan un modelo que respete la gramática específica del lenguaje de consultas en lugar de aproximarla. Se ofrece en dos cuantizaciones: q8_2f (27,4 GB) y q4tp (14,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B) con skill DTG-MA sobre neuronas FFN |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_2f (8 bits, 27,4 GB) y q4tp (4 bits, 14,3 GB) |
| Idiomas soportados | ru, en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propio de cortiq); repo de 41,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros. Sobre él se aplica el método DTG-MA (mask sobre neuronas FFN): cada una de las neuronas FFN de las 64 capas recibe un multiplicador escalar, lo que suma 1,11 millones de parámetros nuevos (4,7 MB). Los pesos originales no se reentrenan; los multiplicadores se integran en los pesos en el mismo formato q8_2f. La versión q4tp se obtiene insertando el skill en los pesos bf16 originales y cuantizando una sola vez a 4 bits.

El entrenamiento del skill utilizó 3.068 diálogos de la parte train de un dataset de consultas 1C con taxonomía etiquetada, proporcionado por Andrei Druzd. Cada ejemplo contiene un esquema de metadatos y una tarea en el mensaje de usuario, y como respuesta una consulta 1C con parámetros y explicación. El skill se entrenó con un system prompt específico y sin bloque de razonamiento, por lo que la model card indica ejecutar con `--system` y `--no-think`. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generación de consultas en el lenguaje de consultas de 1C:Enterprise 8 a partir de un esquema de metadatos y una tarea en lenguaje natural.
- Respuesta estructurada en formato de dataset: secciones "Consulta", "Parámetros" (con tipos) y "Por qué así" (explicación de la solución).
- Distinción entre el lenguaje de consultas 1C y SQL o el lenguaje embebido de 1C; no sustituye uno por otro.
- Capacidades generales de texto heredadas de Qwen3.8-27B (generación, razonamiento, código) en ruso, inglés y chino.
- Soporte de modo sin razonamiento (`--no-think`) requerido para el skill.
- No se documenta tool calling, function calling ni capacidades multimodales en la información disponible.

## Casos de uso

- Asistente para desarrolladores 1C: el modelo recibe el esquema de metadatos del sistema (objetos, campos, tablas virtuales) y la descripción de la tarea, y devuelve una consulta válida con parámetros tipados y explicación. Es adecuado porque el skill corrige los errores sintácticos típicos del modelo base (prefijos inexistentes, orden de parámetros en tablas virtuales, palabras clave como `УБЫВ`).
- Generación automática de informes sobre 1C:Enterprise: a partir de una plantilla de metadatos y una petición de negocio, producir la consulta que alimenta el informe, reduciendo la intervención manual de un especialista 1C.
- Migración y auditoría de consultas: usar el modelo para reescribir consultas heredadas o mal formadas y obtener una versión canónica con explicación de los cambios, apoyándose en la sección "Por qué así".
- Formación y documentación interna: generar ejemplos de consultas comentados para manuales de equipo, dado que el modelo explica la solución y no solo la produce.
- Integración en pipelines de datos: el modelo puede invocarse desde scripts (CLI `cortiq run`) para transformar descripciones de negocio en consultas 1C que alimenten procesos ETL sobre el ERP.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización q4tp (14,3 GB) permite ejecutar el modelo en GPUs de 16–24 GB, lo que habilita asistentes locales para equipos de desarrollo 1C sin depender de la nube.
- Atención a equipos multilingües: soporte de ruso, inglés y chino permite que un equipo internacional describa la tarea en su idioma y obtenga la consulta 1C.

## Benchmarks y rendimiento

Datos de la model card sobre 195 diálogos retenidos (val) y 161 pares correcto/incorrecto de preference.val:

| Metrica | Base q8_2f | Con skill q8_2f | Base q4tp | Con skill q4tp |
|---|---:|---:|---:|---:|
| Dialogos retenidos: respuesta completa correcta (media por tipo) | 23,0 % | 98,7 % | no disponible | no disponible |
| Dialogos retenidos: respuesta completa correcta (todos) | 33,6 % | 98,0 % | no disponible | no disponible |
| Dialogos retenidos: tokens de respuesta correctos | 78,0 % | 99,2 % | no disponible | no disponible |
| Pares correcto/incorrecto: correcto mas probable (trozos distintos) | 10,6 % | 99,4 % | 9,9 % | 98,8 % |
| Pares correcto/incorrecto: correcto mas probable (respuesta completa) | 20,5 % | 99,4 % | 17,4 % | 99,4 % |
| Perplejidad de la respuesta de referencia | 2,914 | 1,034 | no disponible | no disponible |
| NLL de la respuesta correcta | 1,081 | 0,028 | 1,125 | 0,052 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las evaluaciones se calcularon con `cortiq loglik` sobre CUDA (2.569 consultas, 15–18 minutos por modelo).

## Requisitos de hardware

- VRAM estimada: 32 GB o más para q8_2f (27,4 GB de pesos); 16–24 GB para q4tp (14,3 GB).
- GPU recomendadas: RTX PRO 6000 para q8_2f (44 tokens/s en decodificación según la model card); GPUs de 16–24 GB para q4tp.
- Cabe en GPU de consumo: sí, con q4tp en tarjetas de 16–24 GB; q8_2f requiere 32 GB de VRAM o ejecución en CPU con 32 GB de RAM.
- Opciones de despliegue: cortiq (CLI `cortiq run`, con soporte CUDA, CPU, Vulkan y Apple Metal); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 44 tokens/s en decodificación sobre RTX PRO 6000 con q8_2f; no disponible para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-1C-cmf | 27B | no disponible | Consultas 1C:Enterprise 8 | Apache 2.0 | Hugging Face (CMF) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Proposito general | Apache 2.0 (segun repo base) | Hugging Face |
| Modelos especializados en 1C | no disponible | no disponible | Consultas 1C | no disponible | no disponible |

La comparación directa más relevante es con el modelo base: el skill eleva la corrección completa del 23,0 % al 98,7 % en diálogos retenidos y la preferencia correcto/incorrecto del 10,6 % al 99,4 %, manteniendo el mismo tamaño de 27B. No se dispone de información sobre otros modelos especializados en 1C:Enterprise para una comparativa más amplia.

## Limitaciones y advertencias

- El skill está entrenado para el lenguaje de consultas de 1C:Enterprise 8; fuera de ese dominio el modelo se comporta como el Qwen3.8-27B base, sin ventaja específica.
- Requiere el system prompt incluido en el repositorio (`system_prompt.txt`) y ejecución con `--no-think`; usarlo sin esas condiciones puede degradar la calidad de las respuestas.
- El formato de pesos es CMF, propio de cortiq; no es directamente compatible con vLLM, llama.cpp u otros runners sin conversión, que no se documenta.
- Riesgo de alucinación en esquemas de metadatos no vistos: el modelo depende de que el usuario proporcione el esquema correcto en el mensaje; no valida contra el sistema 1C real.
- Idiomas soportados: ruso, inglés y chino; no se documenta soporte de castellano.
- La evaluación se basa en 195 diálogos y 161 pares de un dataset específico; el rendimiento en producción con esquemas y dominios distintos puede diferir.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y el dataset de Andrei Druzd pueden tener condiciones propias que conviene verificar.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen3.8-27B-1C-cmf
- Repositorio cortiq (herramienta y método DTG-MA): https://github.com/infosave2007/cmf
- Releases de cortiq (Linux, macOS, Windows): https://github.com/infosave2007/cmf/releases
- Artículo NERVE citado en la model card: https://habr.com/ru/articles/1104848/
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
