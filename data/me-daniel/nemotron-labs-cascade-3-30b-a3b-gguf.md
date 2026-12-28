# Me-Daniel/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs Cascade-3 30B-A3B es un modelo de lenguaje de NVIDIA disenado para programacion agentica y uso de herramientas (tool calling). Su arquitectura combina capas de mezcla de expertos (MoE) con capas de atencion y capas Mamba-2, formando una estructura hibrida en cascada de 52 capas. Cuenta con aproximadamente 31.570 millones de parametros totales y unos 3.000 millones activos por token, con un contexto de 32.768 tokens.

Esta ficha corresponde a una cuantizacion comunitaria en formato GGUF publicada por el usuario Me-Daniel, en cuatro variantes de 10,9 GB, 14,0 GB, 16,2 GB y 18,8 GB. No es una publicacion oficial de NVIDIA. El objetivo es hacer asequible el modelo en tarjetas graficas de consumo (12 GB y 16 GB) y Macs con memoria unificada limitada, manteniendo una fidelidad razonable al modelo original en BF16.

Su relevancia actual radica en que demuestra tecnicas de cuantizacion mixta por tipo de tensor (proyecciones Mamba-2 a 8 bits, expertos MoE a 2, 4 o 5 bits segun la variante) que reducen el error de cuantizacion frente a una cuantizacion uniforme Q2_0_L del mismo tamano, con una perdida de fidelidad del 17 % menor en KL medio. Para desarrolladores con hardware modesto, permite ejecutar un modelo de 30B con soporte de tool calling y modo de razonamiento activado mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas MoE, capas de atencion y capas Mamba-2 en cascada (52 capas; 6 capas de atencion, 23 capas Mamba-2, 23 capas MoE) |
| Parametros totales | 31.577.940.288 (aprox. 31,6B) |
| Parametros activos | Aprox. 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia en los ejemplos de ejecucion) |
| Tipos de cuantizacion | GGUF mixta por tensor: DMix-Q2_0 (10,9 GB), DMix-IQ4_XS (14,0 GB y 16,2 GB), IQ4_NL (18,8 GB); proyecciones Mamba-2 a 8 o 5 bits, expertos MoE a 2, 4 o 5 bits |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (Other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, Nemotron-Labs Cascade-3 30B-A3B, emplea una arquitectura hibrida en cascada de 52 capas que alterna capas de mezcla de expertos con capas Mamba-2 (modelo de espacio de estados) y un conjunto reducido de capas de atencion (6). Esta combinacion busca reducir el coste computacional y de memoria del mecanismo de atencion clasico en contextos largos, manteniendo la capacidad de razonamiento y uso de herramientas. Los metadatos del Hub indican 31.577.940.288 parametros totales, coherente con la denominacion 30B-A3B (aproximadamente 3 mil millones activos por token).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO en la documentacion proporcionada. La model card original de NVIDIA no se incluye en la informacion disponible; solo se conoce su enfoque declarado como "agentic coding" y su soporte de tool use.

La innovacion tecnica de esta publicacion concreta es la cuantizacion mixta por tipo de tensor. En lugar de aplicar el mismo nivel de bits a todos los pesos, el autor asigna 8 bits a las proyecciones de entrada y salida de las capas Mamba-2 y 2, 4 o 5 bits a las proyecciones de los expertos MoE segun la variante. Esto permite archivos de 10,9 a 18,8 GB con perdidas controladas frente al modelo BF16 original. Segun la model card, la variante de 16,2 GB obtiene un KL medio de 0,0685 frente a 0,0826 de una cuantizacion Q2_0_L del mismo tamano (-17 %), y de 0,1136 frente a 0,1488 en contexto largo de 12.000 tokens.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think); puede desactivarse mediante `chat_template_kwargs` con `enable_thinking: false`.
- Programacion agentica y uso de herramientas (tool calling): la plantilla de chat esta incluida en los archivos GGUF y funciona con `--jinja` en llama-server.
- Function calling en tareas simple, multiple, paralela y en vivo, segun las pruebas BFCL reportadas.
- Razonamiento matematico con pensamiento activado (la variante de 16,2 GB alcanza un 94,0 % en la prueba de matematicas reportada por el autor).
- Capas Mamba-2 que aportan eficiencia en contexto largo (pruebas hasta 12.000 tokens).
- Soporte multilingue: no disponible (los idiomas no se detallan en la informacion proporcionada).

## Casos de uso

- Automatizacion de atencion al cliente con agentes: el modelo puede gestionar conversaciones multi-turno y ejecutar llamadas a herramientas (consultar pedidos, abrir incidencias) gracias al soporte de tool calling y a una ventana de 32.768 tokens. El formato GGUF permite desplegarlo en hardware modesto.
- Asistente de programacion en IDE o pipelines de CI/CD: con la plantilla de chat integrada y `--jinja`, puede invocarse desde llama-server para revisar codigo, generar parches o ejecutar tareas agenticas en varios pasos.
- Agentes autonomos en flujo de trabajo: la combinacion de modo de razonamiento y function calling permite encadenar decisiones (leer un archivo, ejecutar una herramienta, decidir el siguiente paso) en tareas de automatizacion.
- Procesamiento de documentos largos: con un contexto de 32.768 tokens, resulta adecuado para resumir contratos, extraer datos de informes extensos o analizar libros, manteniendo calidad segun los datos de KL en textos de 12.000 tokens.
- Prototipado en Mac con 24 GB: la variante de 16,2 GB cabe en un Mac de 24 GB con la configuracion por defecto (15,1 GiB a 32K de contexto), lo que permite probar agentes localmente sin GPU dedicada.
- Despliegue en tarjetas de consumo: las variantes de 10,9 y 14,0 GB estan pensadas para GPUs de 12 y 16 GB respectivamente, facilitando entornos de desarrollo con RTX 3060, 4070 o similares.
- Generacion de codigo en produccion: los tests BFCL muestran un 70,2 % de tareas resueltas en la variante de 18,8 GB frente al 67,8 % del archivo Q8_0, lo que sugiere que la cuantizacion no degrada el uso de herramientas.
- Evaluacion de modelos en investigacion: la cuantizacion mixta por tipo de tensor sirve como referencia para estudiar el impacto del numero de bits por capa en modelos MoE hibridos.

## Benchmarks y rendimiento

Los datos disponibles provienen de pruebas del autor de la cuantizacion, no de NVIDIA:

| Metrica | 8-bit (Q8_0, 33,6 GB) | 18,8 GB | 16,2 GB | 14,0 GB | 10,9 GB |
|---|---|---|---|---|---|
| BFCL, 400 tareas de function calling (resueltas) | 271 (67,8 %) | 281 (70,2 %) | 279 (69,8 %) | 278 (69,5 %) | Sin perdida frente a 8-bit (no se detalla) |
| Matematicas con pensamiento activado | no disponible | no disponible | 94,0 % | 88,0 % | 91,0 % |
| KL medio a BF16 (108 respuestas) | 0,005 | no disponible | 0,0685 | 0,1187 | 0,1975 |
| KL en texto de 12.000 tokens | no disponible | no disponible | 0,1136 | 0,2005 | 0,3696 |

Desglose de KL medio a BF16 para la variante de 16,2 GB frente a Q2_0_L del mismo tamano (16,0 GB):

| Texto | 16,2 GB (este archivo) | Q2_0_L (LayerFit) 16,0 GB |
|---|---|---|
| Chat | 0,0941 | 0,1107 |
| Codigo | 0,0688 | 0,0842 |
| Tool calls | 0,0202 | 0,0265 |
| Contexto largo (12.000 tokens) | 0,1136 | 0,1488 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria en GPU segun variante (a 32K de contexto, medido o calculado por el autor):
  - 10,9 GB: 10,4 GiB en Mac, 10,7 GiB en tarjeta NVIDIA. Con `--n-cpu-moe 11`: 9,1 GiB.
  - 14,0 GB: 13,1 GiB (calculado).
  - 16,2 GB: 15,1 GiB (medido).
  - 18,8 GB: 17,5 GiB (medido).
- GPU recomendadas por variante segun el autor:
  - 10,9 GB: GPU de 12 GB; en GPU de 10 GB es ajustado y requiere `--n-cpu-moe 11` (mas lento).
  - 14,0 GB: GPU de 16 GB; no cabe en un Mac de 16 GB.
  - 16,2 GB: GPU de 24 GB o Mac de 24 GB (limite por defecto).
  - 18,8 GB: GPU de 24 GB, Mac de 32 GB o Mac de 24 GB con limite ampliado.
- Cabe en GPU de consumo: si, en GPUs de 12, 16 y 24 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB) segun la variante.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Nemotron-H; requiere una compilacion reciente (probada con el commit `08c00f2be`). Ollama, vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica que el modo con `--n-cpu-moe 11` en GPU de 10 GB es "mucho mas lento", sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs Cascade-3 30B-A3B (esta cuantizacion GGUF) | 31,6B totales, aprox. 3B activos | 32.768 tokens | openmdw-1.1 | Hugging Face (Me-Daniel) | Cuantizacion comunitaria, cuatro tamanos de 10,9 a 18,8 GB |
| Nemotron-Labs Cascade-3 30B-A3B (original BF16, NVIDIA) | 31,6B totales, aprox. 3B activos | no disponible | openmdw-1.1 | Hugging Face (nvidia) | Modelo de referencia; requiere mas memoria |
| Cuantizacion Q2_0_L (LayerFit) de 16,0 GB | — | — | — | Usada como comparacion por el autor | KL medio 0,0826 frente a 0,0685 del archivo de 16,2 GB |
| Cuantizacion Q8_0 de 33,6 GB | — | — | — | Referencia del autor | KL a BF16 de 0,005; 67,8 % en BFCL |

No se dispone de datos de otros modelos comparables de la misma categoria (MoE hibridos con Mamba) en la informacion proporcionada.

## Limitaciones y advertencias

- Esta publicacion es una cuantizacion comunitaria, no una distribucion oficial de NVIDIA; el comportamiento puede diferir del modelo BF16 original.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en modo de razonamiento desactivado o con cuantizaciones muy agresivas (2 bits en expertos MoE de las variantes de 10,9 y 14,0 GB).
- La variante de 10,9 GB reduce el rendimiento en matematicas al 91,0 % frente al 94,0 % de la de 16,2 GB, y la de 14,0 GB al 88,0 %.
- La variante de 14,0 GB queda marcada por el autor como "mas debil en matematicas"; recomienda usar la de 16,2 GB si el hardware lo permite.
- En GPUs de 10 GB la ejecucion es ajustada y exige `--n-cpu-moe 11`, con una ralentizacion notable.
- Idiomas soportados: no disponibles por parte del autor; no se garantiza un rendimiento multilingue concreto.
- Licencia openmdw-1.1: es una licencia abierta de modelo ("Other"), pero deben revisarse sus terminos para uso comercial antes de llevarlo a produccion.
- Requiere una version de llama.cpp con soporte Nemotron-H; versiones antiguas no cargaran el modelo correctamente.
- El modo de pensamiento esta activado por defecto, lo que incrementa los tokens generados y la latencia; para aplicaciones de baja latencia conviene desactivarlo explicitamente.
- El autor advierte de que las puntuaciones de tareas de los archivos mayores se tomaron con un token de inicio (`<s>`) anadido antes de la correccion de metadatos del 25 de diciembre, por lo que las comparaciones con versiones posteriores pueden variar ligeramente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
