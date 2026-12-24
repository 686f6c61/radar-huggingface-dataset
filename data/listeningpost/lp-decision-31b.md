# listeningpost/LP-Decision-31B

## Resumen

LP-Decision-31B es un modelo de decisión tipada (decision model) desarrollado por Listening Post, construido mediante fine-tuning completo de google/gemma-4-31B-it. Resuelve un problema muy concreto: sustituir configuraciones multi-modelo de gran tamaño por un único backbone de 31,27B parámetros apto para uso comercial, con cobertura del 100 % en tareas de decisión sobre casos de múltiples dominios. Su propuesta de valor es una arquitectura en dos sistemas (un backbone denso y un conmutador de razonamiento tipo LoRA) que reduce el total de pesos servidos a 33,24B, frente a los 62,60B de la configuración anterior.

El modelo incorpora un conmutador de "pensamiento" activado por un router analítico que decide si una consulta requiere razonamiento extendido, además de un borrador especulativo MTP de 469,5M parámetros. Mantiene el contexto de 128k tokens heredado de Gemma 4 y añade optimizaciones de memoria (MLP troceado y recogida global de KV por tramos) que permiten servir todas las peticiones de la suite de evaluación en una única GPU de 96 GB sin errores de memoria. Incluye también técnicas de reparación en CPU sin GPU, como recalibración de confianza y supresión de trampas de encuadre, pensadas para despliegues empresariales con restricciones de política.

Es relevante ahora porque propone una alternativa de pesos abiertos (Apache-2.0 de origen estadounidense) a los grandes modelos cerrados de decisión, con latencias medianas de 58,5 ms y métricas públicas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4) con backbone FSDP2 de 60 capas, conmutador de razonamiento mediante LoRA en el espacio de pesos y borrador especulativo MTP de 1 capa |
| Parametros totales | 33,24B parámetros únicos servidos (31,27B sys1 + 1,50B LoRA de pensamiento + 0,47B borrador MTP) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | El backbone se sirve en FP8; no se detallan otros formatos de cuantización en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | mitnc-1.0 (etiquetada como "other"; el peso base Gemma 4 declara Apache-2.0, pero la licencia efectiva del modelo combinado es mitnc-1.0) |
| Formato de pesos | safetensors (peso completo en 13 shards, además de archivos LoRA y MTP separados) |

## Arquitectura y entrenamiento

LP-Decision-31B se apoya en un backbone Gemma 4 de 31B parámetros, rebautizado internamente como `sys1`, al que se le destraba y ajusta con FSDP2 en todas las capas (60 capas de atención y MLP). Sobre esa base se añade un conmutador de tipos de razonamiento implementado como una LoRA "invertida" de rango 192 en todas las matrices `self_attn` y `mlp` y rango 96 en los embeddings atados, con deltas de RMSNorm en una dimensión. Un router analítico de 0,04 ms decide si la petición activa el modo de pensamiento, usando umbrales fijos y presupuestos adaptativos de tokens con decodificación especulativa de 5 tokens.

El entrenamiento combina múltiples señales supervisadas: distribuciones de probabilidad continuas posteriores al razonamiento (53.954 casos), pérdida de ranking ListNet, pérdida de Soft-F1 y cardinalidad por caso, KL con objetivos suaves anclados a oro y pérdida de calibración Brier. Se aplica además permutación del orden de opciones en el 100 % de los casos para reducir sesgos posicionales. Las peticiones de hasta 128k tokens se gestionan con MLP troceado en bloques de 8.192 tokens y una recogida virtual de KV global por tramos de 327.680 filas, lo que elimina los picos de VRAM.

## Capacidades

- Generación de texto, razonamiento de múltiples pasos y decisión tipada (selección entre opciones, clasificación, ranking).
- Modo de "pensamiento" activable bajo demanda mediante el conmutador LoRA y el router analítico (latencias y presupuestos variables según la petición).
- Alta precisión en tareas de automatización y herramientas: 89,99 puntos crudos en la categoría Tools & Automation de Decision Index 0.3.
- Comprensión de lenguaje y clasificación/recuperación con resultados sólidos (84,06 y 81,25 de índice bruto respectivamente).
- Soporte de casos de decisión sobre documentos extensos (hasta 128k tokens) con caché de prefijo reutilizable entre preguntas.
- Reparación en CPU sin GPU: override de política en tiempo de respuesta, recalibración de confianza con ECE reducido del 36,5 % al 7,55 %, supresión de trampas de encuadre y rollback atómico en 45 µs.
- Decodificación especulativa mediante el borrador MTP integrado para acelerar la generación en modo pensamiento.
- No se especifica explícitamente soporte de vision ni de tool calling como tales; las capacidades descritas se refieren a decisiones y automatización.

## Casos de uso

- Triaje de solicitudes empresariales: aplicar el modelo a la clasificación de tickets, reclamaciones o contratos por categorías, usando la cabeza de decisión tipada para reducir la varianza en la salida frente a un LLM generativo.
- Evaluación de contratos de larga extensión: con 128k de contexto y caché de prefijo causal, formular hasta 15 preguntas sobre un contrato de 18 páginas (8.192 tokens) reutilizando la codificación del documento, con una reducción de 4,13× en tiempo total y 6,3× por pregunta.
- Enrutado de herramientas y automatización de procesos: la puntuación de 89,99 en Tools & Automation y la cobertura del 100 % lo hacen apto para decidir qué acción o herramienta invocar en un pipeline de agentes, con latencias de 58,5 ms medianas.
- Corrección de políticas en producción sin GPU: usar el motor de reparación en CPU para imponer reglas de la empresa sobre las salidas del modelo (por ejemplo, prioridad de opciones) con una sobrecarga de 3,05 s y menos de 2,50 GB de RAM.
- Calibración de confianza en sistemas sensibles: la recalibración reduce el error de calibración esperado (ECE) de 36,5 % a 7,55 % con un archivo adicional de 182 bytes, útil para umbrales de derivación a humano.
- Detección de manipulación en prompts o formularios: la supresión de trampas de encuadre baja la tasa de cambio de respuesta de 100 % a 0,0 %, aplicable a sistemas de encuestas, moderación o selección de personal.
- Despliegue en estaciones de trabajo con AMD Framework Desktop de 128 GB: la compatibilidad descrita permite ejecutar el modelo completo en hardware de sobremesa no NVIDIA para entornos de desarrollo y evaluación.
- Generación de informes con razonamiento extendido en consultas analíticas cortas: el router activa el modo de pensamiento cuando la petición tiene menos de 200 palabras y necesita análisis, con presupuestos de 960 o 1344 tokens.

## Benchmarks y rendimiento

Resultados del Public Decision Index 0.3 (140.620 peticiones, 140.178 puntuadas, cobertura 100 %, en una NVIDIA RTX PRO 6000 Blackwell de 96 GB):

| Área | Bruto | Habilidad corregida por azar | Cobertura |
|---|---:|---:|---:|
| Knowledge & Reasoning | 75,00 | 69,63 | 100,0 % |
| Language Understanding | 84,06 | 77,10 | 100,0 % |
| Retrieval & Classification | 81,25 | 76,87 | 100,0 % |
| Tools & Automation | 89,99 | 88,49 | 100,0 % |
| Arts & Human Taste | 80,81 | 68,27 | 100,0 % |
| Public Decision Index 0.3 (completo) | 81,91 | 76,32 | 100,0 % |
| Standalone System-1 Fast Only | 81,01 | 75,20 | 100,0 % |

Latencia en ejecución completa con `batch_size=1` y `halt_on_device_error=True`: mediana 58,51 ms, media 625,55 ms, p80 220,57 ms, con 0 OOM y 0 errores. Muestra estratificada oficial de 2.000 filas: mediana 92,25 ms, media 792,64 ms, p80 847,69 ms.

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP8 con 128k de contexto se sirve en una GPU de 96 GB sin errores de memoria. La configuración de referencia es un único NVIDIA RTX PRO 6000 Blackwell Server Edition.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para despliegue completo; no se han publicado mediciones en A100, H100 u otras tarjetas.
- Compatibilidad con GPU de consumo: no disponible; el modelo completo (33,24B parámetros únicos y 132 GB de repositorio) no cabe en tarjetas de consumo de 24–32 GB sin cuantización adicional no documentada. Se menciona compatibilidad con un AMD Framework Desktop de 128 GB.
- Opciones de despliegue: no se enumeran frameworks estándar (vLLM, llama.cpp, Ollama, TGI); el material describe carga propia con reconstrucción del sistema 2 en el primer arranque y un motor de reparación en CPU con mmap que usa 2,36 GB de RAM pico.
- Latencia y throughput: mediana de 58,5 ms en la suite completa y 92,25 ms en la muestra de 2.000 filas; la caché de prefijo reduce el tiempo por pregunta de 2.057 ms a 327 ms en documentos de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| LP-Decision-31B | 33,24B únicos (31,27B backbone) | 128k | Decisión tipada con conmutador de pensamiento | mitnc-1.0 | Hugging Face, repo de 132 GB |
| google/gemma-4-31B-it | 31B | No disponible en esta ficha | LLM instructivo generalista | Apache-2.0 | Hugging Face |
| Configuración dual anterior de Listening Post | 62,60B (dos modelos) | No disponible | Decisión con dos modelos co-alojados | No disponible | No disponible |
| LP-Decision-31B en modo rápido sin pensamiento | 31,27B | 128k | Decisión de un solo paso | mitnc-1.0 | Incluido en el mismo repo |

El modelo base Gemma 4 31B es la alternativa más directa para tareas generales; LP-Decision-31B se especializa en decisiones tipadas y reduce la necesidad de ingeniería de prompts en casos estructurados. No se dispone de comparaciones con otros modelos de decisión de terceros.

## Limitaciones y advertencias

- Licencia mitnc-1.0: aunque el modelo base Gemma 4 declara Apache-2.0, la ficha del modelo combinado indica "other" y mitnc-1.0, por lo que las condiciones comerciales deben revisarse en el archivo LICENSE antes de producción.
- No se especifican los idiomas soportados; el rendimiento en idiomas distintos del inglés no está documentado.
- Riesgo de alucinación inherente a los modelos generativos, aunque el enfoque de decisión tipada y la calibración reducen la variabilidad en tareas cerradas.
- Los benchmarks publicados proceden de la suite propia "Decision Index 0.3" del autor, no de evaluaciones independientes; los números no son directamente comparables con MMLU, HumanEval o GSM8K.
- El alto consumo de VRAM (96 GB) limita el despliegue fuera de hardware profesional; no hay guías de cuantización para GPU de consumo.
- El modo de pensamiento añade latencia y presupuesto de tokens, y depende de un router analítico con umbrales fijos que pueden no generalizar a dominios no vistos.
- Las métricas de reparación en CPU (supresión de trampas, recalibración) provienen de pruebas del autor y requieren validación en el dominio propio del usuario.
- El repositorio pesa 132 GB y la reconstrucción del sistema 2 en el primer arranque puede tardar y consumir memoria adicional; no se documenta el procedimiento estándar de despliegue con servidores de inferencia convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Decision-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/listeningpost/LP-Decision-31B/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información proporcionada.
