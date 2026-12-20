# JUNGU/ieum-local-qwen3-1.7b-hwpx

## Resumen

`ieum-local-qwen3-1.7b-hwpx` es un ajuste fino por LoRA del modelo base `Qwen/Qwen3-1.7B` desarrollado por el usuario JUNGU para el proyecto de codigo abierto IeumOffice. Su proposito es habilitar la generacion y manipulacion de documentos en formato HWPX (el formato de procesador de textos coreano Hancom) ejecutandose de forma local en CPU, sin depender de APIs externas ni de GPU.

El modelo se entrena mediante teacher-forcing con datos de destilacion de un profesor de frontera sobre el dataset `JUNGU/ieumoffice-hwpx-distill-v5`, que cubre siete tipos de tareas HWPX y casos de contraste semantico preciso. Se distribuye en dos formatos: un adaptador PEFT LoRA sobre el modelo base y un GGUF cuantizado en Q5_K_M de 1,37 GiB disenado para inferencia en CPU con `llama-server`.

Su relevancia radica en que demuestra que un modelo de 1.700 millones de parametros, con un ajuste LoRA de solo 34,87 millones de parametros entrenables, puede superar a un profesor de 4B en tareas estructuradas de dominio especifico (generacion de XML HWPX, seleccion de herramientas y control de procedimientos MCP) manteniendo un despliegue viable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No es MoE; 34,87 millones de parametros entrenables en el adaptador LoRA |
| Longitud de contexto | 8.192 tokens (configuracion recomendada en `llama-server --ctx-size 8192`) |
| Tipos de cuantizacion | Q5_K_M (GGUF); adaptador LoRA en safetensors sin cuantizar |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA), GGUF Q5_K_M (1.471.811.232 bytes, 1,37 GiB) |
| Configuracion LoRA | rank 32, alpha 64, 7 proyecciones |
| Checkpoint | `runs/v5/step-00290` |
| SHA-256 GGUF | `6fab561aff1a789e9b15b2b7089477512954e9bbc21ba87be4e1d6f8484d2029` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B` (commit `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), un transformer decoder-only de 1.700 millones de parametros. Sobre el se aplica un ajuste LoRA con rank 32, alpha 64 y 7 proyecciones, lo que suma 34,87 millones de parametros entrenables. El entrenamiento emplea teacher-forcing restringido a turnos del asistente (assistant-only), es decir, la perdida se calcula unicamente sobre las respuestas generadas por el modelo y no sobre el contexto de entrada.

Los datos de entrenamiento provienen del dataset `JUNGU/ieumoffice-hwpx-distill-v5`, generado por destilacion desde un modelo profesor de frontera. El dataset cubre siete tipos de tareas HWPX y casos de trampa semantica disenados para evaluar la precision en la seleccion de herramientas y la generacion de estructuras XML correctas. El checkpoint publicado corresponde al paso 290 de la ejecucion `v5`.

Existe ademas una variante V6 (`v6-ieum-agent-q5_k_m.gguf`) entrenada con el mismo esquema LoRA sobre Qwen3-1.7B, pero orientada a invocar herramientas del editor de IeumOffice (`build_document`, `insert_paragraphs`, `insert_table`, `replace_text`, `fill_cells`) mediante `tool_calls` en formato OpenAI. Esta variante uso 1.313 ejemplos de entrenamiento (919 de llamada a herramienta y 394 de texto plano) y 132 de validacion, con una perdida de validacion que bajo de 2,063 a 0,617.

## Capacidades

- Generacion de documentos HWPX: construccion de XML valido para el formato Hancom, con soporte para estructuras `gosu` y `exam`.
- Seleccion y rechazo de habilidades: el modelo decide que habilidad aplicar o si debe rechazar la peticion (69/70 en el conjunto de evaluacion `FINAL`).
- Generacion de primer borrador con habilidad especificada: 54/60 en el conjunto `FINAL`.
- Procedimientos MCP para HWPX: 4/4 en el conjunto de evaluacion `BLIND_V5`.
- Razonamiento sobre trampas semanticas: 6/14 en el conjunto `BLIND_V5`, frente a 3/14 del modelo base.
- Llamada a herramientas en la variante V6: invocacion directa de funciones del editor mediante `tool_calls` compatibles con la API de OpenAI (12/16 en el benchmark de tool calling).
- Ejecucion local en CPU sin GPU, con cuantizacion Q5_K_M.
- Capacidades multilingues limitadas al coreano; no se declara soporte para otros idiomas.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Generacion automatizada de documentos HWPX en IeumOffice: el modelo produce XML HWPX valido (23/24 en el benchmark de construccion XML) que el editor puede abrir y renderizar directamente, eliminando la necesidad de un servicio en la nube.
- Asistente de redaccion local en entornos sin conectividad: al ejecutarse en CPU con 1,37 GiB de pesos cuantizados, puede desplegarse en portatiles o equipos de oficina sin GPU para tareas de creacion documental en coreano.
- Seleccion de herramientas en pipelines de agentes: el modelo clasifica peticiones y decide que habilidad aplicar o rechazarlas (69/70 de precision), lo que lo hace adecuado como enrutador en un sistema de agentes multi-herramienta.
- Automatizacion de plantillas administrativas coreanas: los formatos `gosu` y `exam` (solicitudes y examenes) son habituales en la administracion y educacion coreanas; el modelo logra 23/24 en el benchmark de conformidad estructural.
- Integracion via API compatible con OpenAI: la variante V6 expone `tool_calls` que permiten conectar el modelo a editores o sistemas de gestion documental que ya hablen el protocolo de OpenAI, sin adaptadores propietarios.
- Prototipado y experimentacion academica: el adaptador LoRA en safetensors permite reentrenar o fusionar el modelo con `Qwen/Qwen3-1.7B` para investigar destilacion de dominio especifico con presupuestos de computo reducidos.
- Despliegue en servidor local con `llama-server`: la configuracion documentada (`--ctx-size 8192 --threads 6`) permite servir el modelo en una intranet corporativa con latencia controlada y sin fuga de datos.

## Benchmarks y rendimiento

Evaluacion ciega independiente `BLIND_V5` (28 casos HWPX + 14 trampas semanticas + 6 de control), ejecutada en CPU con `llama-server b12774` y cuantizacion Q5_K_M:

| Metrica | Base (Qwen3-1.7B) | V4C (profesor 4B) | V5 (profesor de frontera, HWPX) |
|---|---:|---:|---:|
| Enrutamiento global (48) | 22 / 48 | 47 / 48 | 47 / 48 |
| Aprobacion completa global (42) | 4 / 42 | 20 / 42 | 29 / 42 |
| Aprobacion completa documento HWPX (24) | 1 / 24 | 14 / 24 | 19 / 24 |
| Construccion HWPX y XML (24) | 11 / 24 | 18 / 24 | 23 / 24 |
| Conformidad estructural HWPX `gosu`/`exam` (24) | 2 / 24 | 21 / 24 | 23 / 24 |
| Procedimiento MCP HWPX (4) | 0 / 4 | 4 / 4 | 4 / 4 |
| Trampas semanticas de alta dificultad (14) | 3 / 14 | 2 / 14 | 6 / 14 |

Evaluacion holdout `FINAL` (70 clasificaciones / 60 documentos):

| Metrica | V4C (profesor 4B) | V5 (profesor de frontera, HWPX) |
|---|---:|---:|
| Seleccion y rechazo de habilidad (70) | 70 / 70 | 69 / 70 |
| Primer borrador con habilidad especificada (60) | 51 / 60 | 54 / 60 |

Variante V6 (tool calling, CPU, `llama-server --jinja`):

| Metrica | Valor |
|---|---:|
| Benchmark real de llamada a herramienta | 12 / 16 |
| Preguntas que requieren herramienta resueltas con la herramienta correcta | 14 / 14 |
| Fallos: JSON de argumentos truncado | 1 |
| Fallos: `spec` con doble envoltura | 1 |
| Fallos: respuesta incorrecta sin herramienta | 1 |
| Fallos: llamada innecesaria a herramienta | 1 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo principal, que es CPU. El GGUF Q5_K_M ocupa 1,37 GiB en disco y puede residir integramente en RAM del sistema.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU con `llama-server`.
- Compatibilidad con GPU de consumo: el GGUF Q5_K_M de 1,37 GiB cabe en cualquier GPU con al menos 2 GB de VRAM si se desea acelerar la inferencia, aunque no es el escenario objetivo declarado.
- Opciones de despliegue: `llama-server` (documentado con `--host 127.0.0.1 --port 18180 --model v5-hwpx-q5_k_m.gguf --ctx-size 8192 --threads 6 --alias ieum-local-hwpx-1.7b`), descarga integrada en IeumOffice (menu Ajustes > AI > Local AI > descarga directa del modelo local integrado), y carga del adaptador LoRA PEFT sobre `Qwen/Qwen3-1.7B` para reentrenamiento o fusion.
- Latencia y throughput: no se han publicado mediciones de latencia ni tokens por segundo en la informacion disponible. La evaluacion se realizo en CPU con `llama-server b12774` y 6 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `JUNGU/ieum-local-qwen3-1.7b-hwpx` (V5) | 1.700 M (34,87 M entrenables LoRA) | 8.192 tokens | HWPX coreano, CPU local | Apache 2.0 | Hugging Face, GGUF Q5_K_M y adaptador LoRA |
| `Qwen/Qwen3-1.7B` (base) | 1.700 M | No disponible en la informacion | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Profesor 4B (V4C) | ~4.000 M | No disponible en la informacion | Destilacion HWPX | No disponible | Uso interno en la comparativa del autor |
| `v6-ieum-agent-q5_k_m.gguf` | 1.700 M (LoRA sobre Qwen3-1.7B) | No disponible en la informacion | Tool calling para editor IeumOffice | Apache 2.0 | Incluido en el mismo repositorio |

El modelo V5 supera al base Qwen3-1.7B en todas las metricas del conjunto `BLIND_V5` (por ejemplo, 29/42 frente a 4/42 en aprobacion completa global) y supera al profesor 4B en aprobacion completa global (29/42 frente a 20/42) y en trampas semanticas (6/14 frente a 2/14), aunque el profesor 4B obtiene mejor resultado en enrutamiento global (47/48 frente a 47/48, empate) y en seleccion de habilidad (70/70 frente a 69/70).

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en coreano y en tareas HWPX; no se declara soporte para otros idiomas ni para tareas generales de generacion de texto.
- Riesgo de alucinacion en la generacion de XML HWPX: aunque la tasa de construccion valida es alta (23/24), un documento mal formado puede fallar al abrirse en el editor. Se recomienda validacion estructural en produccion.
- La variante V6 (tool calling) no se recomienda para preguntas y respuestas generales, segun indica el propio autor; su uso previsto es exclusivamente la invocacion de herramientas del editor.
- En el benchmark de tool calling V6 se observaron 4 fallos de 16: un JSON de argumentos truncado, un `spec` con doble envoltura, una respuesta incorrecta sin herramienta y una llamada innecesaria a herramienta. Estos modos de fallo deben contemplarse con reintentos o validacion de esquema.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia Apache 2.0 que debe respetarse al fusionar o redistribuir.
- El alcance del recuento de parametros no esta verificado en la ficha de Hugging Face; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de ese dato.
- El modelo se entreno con datos destilados de un profesor de frontera no identificado; la procedencia exacta de esos datos y sus posibles sesgos no estan documentados en la informacion disponible.
- La fecha de creacion del repositorio (2026-12-17) es posterior a la fecha actual; debe verificarse la vigencia y procedencia del artefacto antes de su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JUNGU/ieum-local-qwen3-1.7b-hwpx
- Dataset de entrenamiento: https://huggingface.co/datasets/JUNGU/ieumoffice-hwpx-distill-v5
- Registro de experimentos (Trackio): https://huggingface.co/spaces/JUNGU/ieumoffice-local-trackio
- Repositorio IeumOffice: https://github.com/pblsketch/ieumoffice
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
