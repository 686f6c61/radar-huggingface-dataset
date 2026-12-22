# Me-Daniel/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs Cascade-3 30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por NVIDIA Labs, con unos 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Su arquitectura es hibrida: combina 23 capas Mamba-2, 23 capas de expertos y 6 capas de atencion, lo que reduce de forma notable el coste de memoria en contextos largos frente a un transformer denso equivalente. Esta entrenado para codigo agentico, uso de herramientas (tool calling) y razonamiento.

La ficha corresponde a una cuantizacion GGUF comunitaria de 18,8 GB publicada por el usuario Me-Daniel, no a una publicacion oficial de NVIDIA. El archivo esta pensado para llama.cpp y para ejecutarse en equipos con 24 GB de memoria grafica o en Macs de 24-32 GB unificados, manteniendo el contexto largo barato gracias a que solo las 6 capas de atencion conservan la ventana completa.

Su relevancia actual radica en que permite ejecutar en local un MoE de 30B con capacidades agenticas y de tool calling, con un coste de memoria que entra en GPUs de consumo, a cambio de una pequena perdida de fidelidad respecto al modelo BF16 original medida en divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 23 capas Mamba-2, 23 capas MoE y 6 capas de atencion |
| Parametros totales | 31.577.940.288 (aproximadamente 30B) |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL en expertos (4 bits), Q8_0 en proyecciones de entrada y salida de las 23 capas Mamba-2; archivo GGUF de 18,8 GB |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (license_name: openmdw-1.1, license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs Cascade-3 30B-A3B, un MoE hibrido con 52 capas en total: 23 capas Mamba-2 (state space model), 23 capas de mezcla de expertos y 6 capas de atencion clasica. Los parametros activos rondan los 3B por token, lo que permite un throughput alto pese al tamano total de 30B. Gracias a la componente Mamba-2, el estado recurrente es fijo (48 MB segun la model card) y solo las 6 capas de atencion almacenan el contexto completo (aproximadamente 6 MB por cada 1.000 tokens), de modo que contextos de 16K-32K consumen muy poca memoria adicional.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo esta orientado a codigo agentico, tool use y razonamiento, y que el modo de pensamiento (etiquetas think) esta activado por defecto, pudiendose desactivar mediante `chat_template_kwargs` con `enable_thinking: false`.

La cuantizacion comunitaria parte del archivo FiskQ Q4_NL de 0xref (expertos en IQ4_NL con compensacion de error) y re-cuantiza a Q8_0 las proyecciones de entrada y salida de las 23 capas Mamba-2 (46 tensores, aproximadamente el 3% de los pesos) directamente desde los pesos BF16 de NVIDIA. Segun la model card, esto reduce la KL media un 15% adicional por solo 0,26 GB extra.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat integrada en el GGUF.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think), desactivable por peticion.
- Generacion de codigo y asistencia a la programacion en escenarios agenticos.
- Tool calling y function calling, con soporte de esquemas (compatible con `--jinja` en llama.cpp y formato hermes-function-calling en las pruebas del autor).
- Razonamiento multi-paso y flujos de agente.
- Matematicas y resolucion de problemas de chat y calculo.
- Manejo de contextos largos con bajo coste de memoria gracias a la arquitectura hibrida Mamba-2 + atencion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores: ejecutable en una GPU de 24 GB con 32K de contexto, permite autocompletado, explicacion y refactorizacion de codigo sin depender de la nube.
- Agente de automatizacion con tool calling: el modelo emite llamadas a funciones con esquemas JSON (hermes-function-calling), integrable en pipelines que invocan APIs, bases de datos o herramientas de shell.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y coste de memoria reducido (6 MB por cada 1.000 tokens en las capas de atencion), adecuado para hilos extensos de soporte.
- Analisis de documentos largos: la combinacion de Mamba-2 con estado fijo y atencion sobre las 6 capas permite procesar libros o informes de mas de 12.000 tokens con poca VRAM adicional.
- Razonamiento asistido con modo think: tareas de matematicas, planificacion y depuracion donde interesa que el modelo razone antes de responder, desactivable cuando se prioriza latencia.
- Prototipado en Mac con Apple Silicon: con 24-32 GB de memoria unificada se obtienen aproximadamente 1.350 tokens/s de lectura de prompt y 59 tokens/s de generacion en un M5 Pro.
- Evaluacion de cuantizaciones y despliegue en llama.cpp: util como referencia para comparar fidelidad frente a BF16 en tareas de chat, codigo y tool calls.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye metricas de fidelidad de cuantizacion (divergencia KL media respecto al modelo BF16 sobre texto reservado):

| Texto | Este archivo (18,8 GB) | IQ4_NL FiskQ (18,5 GB) | Q4_K_M Jpluethe (24,5 GB) | vs IQ4_NL | vs Q4_K_M |
|---|---|---|---|---|---|
| Chat y matematicas, 36 respuestas | 0,0407 | 0,0468 | 0,0723 | -13% | -44% |
| Codigo, 36 respuestas | 0,0389 | 0,0451 | 0,0581 | -14% | -33% |
| Tool calls, 36 respuestas | 0,0109 | 0,0123 | 0,0227 | -11% | -52% |
| Todas las 108 respuestas | 0,0341 | 0,0394 | 0,0564 | -13% | -39% |
| Contexto largo (12.000 tokens), 6 respuestas | 0,0543 | 0,0603 | 0,1227 | -10% | -56% |
| Mismo token top que BF16, 108 respuestas | 86,9% | 86,7% | 86,2% | - | - |

En una comprobacion de tarea sobre 108 prompts (limite de 2.048 tokens, muestreo de NVIDIA), este archivo produjo respuesta o llamada a herramienta bien formada en 81 prompts frente a 82 del archivo FiskQ Q4_NL del que parte, con los mismos tipos de fallo: razonamiento demasiado largo que supera el limite y respuestas de texto cuando se esperaba una llamada a herramienta.

## Requisitos de hardware

- VRAM estimada: 17,4-17,5 GiB de memoria grafica con 16K-32K de contexto para el archivo de 18,8 GB; los embeddings de tokens ocupan otros 0,35 GiB de memoria normal.
- GPU recomendadas: GPU de 24 GB (por ejemplo, RTX 4090 o similar) segun las mediciones de la model card; en NVIDIA los numeros se calculan a partir de los mismos buffers y hay que anadir memoria del driver y de la pantalla.
- Macs: funciona en Mac de 24 GB y 32 GB de memoria unificada (17,4/17,5 GiB en contexto de 16K/32K). En algunos Macs hay que elevar el limite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=20480`.
- Contexto largo: solo las 6 capas de atencion guardan el contexto completo (aproximadamente 6 MB por 1.000 tokens); el estado Mamba-2 es fijo en 48 MB.
- Despliegue: llama.cpp con soporte de Nemotron-H (probado con el build `08c00f2be`), mediante `llama-server -hf Me-Daniel/Nemotron-Labs-Cascade-3-30B-A3B-GGUF -c 32768 -fa on --jinja`.
- Latencia y throughput: en un Apple M5 Pro de 48 GB, aproximadamente 1.350 tokens/s de lectura de prompt y 59 tokens/s de generacion; con 16K tokens en contexto, aproximadamente 1.000 y 55 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Cascade-3 30B-A3B GGUF, Me-Daniel) | 30B totales, ~3B activos | 32K en el ejemplo de ejecucion | KL media 0,0341 frente a BF16; 18,8 GB | OpenMDW 1.1 | Hugging Face, llama.cpp |
| IQ4_NL FiskQ de 0xref | 30B totales, ~3B activos | No disponible | KL media 0,0394; 18,5 GB | OpenMDW 1.1 | Hugging Face |
| Q4_K_M de Jpluethe | 30B totales, ~3B activos | No disponible | KL media 0,0564; 24,5 GB | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs Cascade-3 30B-A3B BF16 (NVIDIA) | 30B totales, ~3B activos | No disponible | Referencia BF16 | OpenMDW 1.1 | Hugging Face |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica KL mide cercania a las salidas del modelo BF16, no precision en tareas; la comprobacion de tarea es pequena (108 prompts) y no permite separar diferencias finas entre cuantizaciones.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de toxicidad.
- En las pruebas se observaron fallos concretos: razonamiento que supera el limite de 2.048 tokens y respuestas de texto cuando se esperaba una llamada a herramienta.
- Idiomas soportados no disponibles; no hay garantia de calidad multilingue.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos antes de uso comercial.
- Es una cuantizacion comunitaria, no una publicacion oficial de NVIDIA; requiere un build de llama.cpp con soporte de Nemotron-H (probado con `08c00f2be`).
- En GPUs NVIDIA hay que anadir memoria del driver y de la pantalla a los 17,5 GiB medidos.
- El modo de pensamiento esta activado por defecto y aumenta la longitud de las respuestas; debe desactivarse explicitamente si se busca baja latencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Cuantizador FiskQ: https://github.com/daboisadasd/fiskq
