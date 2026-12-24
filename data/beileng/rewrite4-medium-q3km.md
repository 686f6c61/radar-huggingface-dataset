# beileng/rewrite4-medium-q3km

## Resumen

rewrite4-medium-q3km es una cuantización GGUF Q3_K_M del modelo rewrite4-medium, un modelo denso de 27.320.697.856 parámetros derivado de Qwen/Qwen3.8-27B y ajustado por el autor beileng para la reescritura de textos en chino, en concreto novelas web, ficción y texto de rol. Su tarea principal es eliminar el llamado "estilo AI" (expresiones formulaicas y estructuras repetitivas típicas de modelos generativos) manteniendo la coherencia, la voz narrativa y los elementos estructurales del original.

El modelo está especializado y no es un modelo de generación desde cero ni de continuación: espera recibir un texto y devolver una reescritura. La versión publicada en este repositorio ocupa 13,7 GB y está empaquetada para llama.cpp, incorporando una matriz de importancia (imatrix) de la versión v15 del dataset e incluyendo la cabeza MTP de decodificación especulativa integrada (blk.64.nextn.*) para acelerar la inferencia.

Es relevante ahora porque aborda un nicho muy concreto —la reescritura editorial en chino— con una cuantización de baja precisión pensada para caber en GPU de 16 GB conservando margen para KV Cache en contextos largos. El autor advierte, sin embargo, de que la familia rewrite4-flash, basada en un MoE de 35B con 3B activos y entrenamiento por RL, ofrece mejores resultados en calidad, velocidad y facilidad de despliegue, por lo que esta versión se plantea como una alternativa ligera y accesible más que como el estado del arte de la familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B), con cabeza MTP de decodificación especulativa integrada |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q3_K_M en este repositorio; la familia incluye BF16, FP8, NVFP4, Q8_0, IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh); la model card menciona refuerzo de consistencia multilingüe, pero no enumera idiomas adicionales |
| Licencia | Apache-2.0 (con la matización de que los términos concretos quedan sujetos a lo que estipule Qwen) |
| Formato de pesos | GGUF (archivo rewrite4-medium-Q3_K_M.gguf, 12,8 GiB / 13,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de aproximadamente 27.320 millones de parámetros, obtenido a partir de Qwen/Qwen3.8-27B. Sobre esa base, el autor ha realizado ajuste específico para reescritura en chino con un dataset propio denominado v15, del que se indica que se ha construido una matriz de importancia (imatrix) utilizada en el proceso de cuantización. El repositorio incorpora además una cabeza MTP (multi-token prediction) embebida en los tensores blk.64.nextn.*, que funciona como mecanismo de decodificación especulativa dentro de llama.cpp para aumentar el throughput sin necesidad de un modelo borrador externo.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF, DPO u otras variantes de alineamiento en esta versión. Sí indica que el ajuste se concentró en tres frentes: expresión en dominios periféricos (registros poco frecuentes), preservación sin pérdida de etiquetas HTML y barras de estado de interfaz, y consistencia multilingüe. Para el resto de los detalles —incluyendo las dos fases de entrenamiento, el rango de la SVD por capas, los parámetros de muestreo y la destilación MTP— el autor remite a TECHNICAL_REPORT.md, que no se reproduce en la información disponible.

## Capacidades

- Reescritura de texto en chino orientada a eliminar expresiones formulaicas y estructuras repetitivas propias de la generación automática.
- Conservación de coherencia narrativa, persona gramatical y coherencia entre hablantes en diálogos y escenas con varios personajes.
- Preservación sin pérdida de etiquetas HTML y de barras de estado de interfaz, un requisito habitual en aplicaciones de ficción interactiva.
- Tratamiento de dominios periféricos y registros poco frecuentes según lo declarado por el autor.
- Generación de texto conversacional: el repositorio está etiquetado con endpoints_compatible y conversational, y se integra con el backend abierto bei-leng/rewrite para uso en web y en SillyTavern.
- Sistema de prompts específico por versión: el autor solicita utilizar el system prompt correspondiente a este modelo.
- Parámetros de muestreo recomendados por el autor: top_p = 1.0, top_k = 0 y repeat_penalty = 1.0, sin penalizaciones de presencia ni de frecuencia.
- No se declara soporte de tool calling, uso de agentes, razonamiento encadenado con etiquetas think, visión o audio.

## Casos de uso

- Reescritura editorial masiva de novelas web en chino: el modelo recibe fragmentos de texto generados o editados y devuelve una versión reescrita que elimina muletillas y giros formulaicos. La cuantización Q3_K_M mantiene el conjunto completo (12,8 GiB) dentro de una GPU de 16 GB, lo que permite procesar capítulos largos por lotes sin recurrir a hardware de datacenter.
- Integración en aplicaciones de ficción interactiva (SillyTavern u otras): el backend abierto bei-leng/rewrite expone un endpoint HTTP y una interfaz web de edición, y el modelo está etiquetado como conversational, por lo que encaja en conversaciones multi-turno donde cada respuesta del personaje debe reescribirse antes de mostrarse.
- Preservación de texto estructurado en front-ends de rol: la model card destaca la conservación sin pérdida de etiquetas HTML y barras de estado, lo que permite reescribir el contenido de una ficha de personaje sin romper el marcado de la interfaz.
- Flujo de trabajo editorial con revisión humana asistida: el modelo actúa como primera pasada de estilización sobre borradores y el resultado se revisa manualmente, con la recomendación del autor de muestrear varios capítulos antes de llevarlo a producción.
- Estudio de preprocesado combinado con las utilidades del backend: locate para localizar el cuerpo del texto y JEVnovel para puntuación a nivel de frase, lo que permite encadenar detección de pasajes problemáticos y reescritura automática.
- Evaluación comparativa de cuantizaciones: el repositorio forma parte de una serie (BF16, FP8, Q8_0, IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS) que permite medir el impacto de la precisión en la calidad de la reescritura sobre un mismo corpus.
- Despliegue en equipos de escritorio con GPU de 16 GB que necesitan reservar VRAM para KV Cache en secuencias largas, escenario al que el autor destina explícitamente esta cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones cuantitativas de la calidad de la reescritura; solo menciona cualitativamente una mejora de la familia rewrite4-flash frente a esta versión.

## Requisitos de hardware

- VRAM estimada: los pesos de esta cuantización ocupan 12,8 GiB. A ello hay que sumar el KV Cache, que depende del contexto y del tamaño de lote; el autor sitúa esta variante en el perfil de 16 GiB buscando precisamente amplio margen para KV Cache.
- GPU recomendadas: el autor asocia Q3_K_M a GPU de 16 GB; la misma serie documenta IQ3_XS para 12 GB, Q4_K_M para 24 GB, Q8_0 para 32 GB o más, FP8 para 48 GB o más, y NVFP4 exclusivamente para gráficas Blackwell con vLLM.
- ¿Cabe en GPU de consumo? Sí. Cabe en tarjetas de 12 GB con la variante IQ3_XS, en 16 GB con Q3_K_M o IQ4_XS, en 24 GB con Q4_K_M y en 32 GB con Q8_0.
- Opciones de despliegue: el formato GGUF está destinado a llama.cpp, según indica la model card. Para la versión NVFP4 se menciona vLLM sobre GPU Blackwell. No se documenta aquí el uso con TGI u Ollama.
- Rendimiento: no se publican cifras de latencia ni de throughput. El repositorio incorpora una cabeza MTP integrada para decodificación especulativa en llama.cpp, y se distribuye además un borrador externo opcional DFlash2 de 3,6 GiB, descrito por el autor como de aceleración limitada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-q3km (este) | 27,32 B densos | No disponible | Reescritura de novela web en chino | Apache-2.0 | GGUF Q3_K_M, 12,8 GiB |
| rewrite4-medium (BF16) | 27,32 B densos | No disponible | Reescritura de novela web en chino | Apache-2.0 | Repositorio del autor, 50,9 GiB |
| rewrite4-flash (Q3_K_M y Q4_K_M) | 35 B en MoE, 3 B activos | No disponible | Reescritura de novela web en chino | Apache-2.0 (familia rewrite4) | Repositorios del autor; MoE con 20,5 B en tabla PLE en memoria de sistema |
| rewrite4-medium-iq4xs | 27,32 B densos | No disponible | Reescritura de novela web en chino | Apache-2.0 | Repositorio del autor, 13,4 GiB |

El autor afirma que rewrite4-flash, basada en Qwen/Qwen4-35B-A3B y ajustada con RL (GRM + BRPO), supera a rewrite4-medium en calidad de reescritura, consistencia de persona y de hablante, estabilidad lógica, dominios periféricos y velocidad de inferencia, además de ser más fácil de desplegar. No se detallan resultados numéricos que respalden esa comparación. No está disponible una comparación con modelos de terceros.

## Limitaciones y advertencias

- No es un modelo de creación ni de continuación de texto: está entrenado para tarea de reescritura, y su uso fuera de ese cometido previsiblemente dará resultados pobres.
- Su cobertura lingüística declarada es el chino; aunque se menciona refuerzo de consistencia multilingüe, no hay lista de idiomas adicionales ni evaluación al respecto.
- La cuantización Q3_K_M introduce degradación: el propio autor advierte de "desplazamientos de detalles" ocasionales en contextos largos y recomienda probar varios fragmentos antes de usarlo en producción.
- Exige un system prompt específico de esta versión; reutilizar el de rewrite3 u otra generación puede degradar el resultado.
- La estrategia de muestreo recomendada (top_p = 1.0, top_k = 0, repeat_penalty = 1.0, sin penalizaciones de presencia ni de frecuencia) debe respetarse; configuraciones alternativas pueden introducir repeticiones o cortes.
- Alto riesgo de alucinación en un modelo de reescritura de 27 B en cuantización de 3 bits: en pasajes densos puede reordenar contenido o perder detalles. No hay evaluación publicada de fidelidad al original.
- Riesgo de sesgos propio de un ajuste sobre corpus de novelas web chinas; no se detalla la composición del dataset ni los controles aplicados.
- La licencia es Apache-2.0, pero el autor remite a los términos estipulados por Qwen para su base, lo que introduce una condición de uso a verificar antes de un despliegue comercial.
- El autor declara que el modelo es de investigación y pide no emplearlo para generación ilícita o contraria a la normativa.
- Obsolescencia recomendada: el propio autor aconseja a nuevos usuarios decantarse por rewrite4-flash por calidad, velocidad y facilidad de despliegue.
- No hay datos de contexto máximo, ni cifras de latencia o throughput, ni benchmarks publicados, lo que impide dimensionar su uso en producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face de este modelo: https://huggingface.co/beileng/rewrite4-medium-q3km
- Technical report: https://huggingface.co/beileng/rewrite4-medium-q3km/blob/main/TECHNICAL_REPORT.md
- Colección rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Colección rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-medium-bf16: https://huggingface.co/beileng/rewrite4-medium-bf16
- rewrite4-medium-fp8: https://huggingface.co/beileng/rewrite4-medium-fp8
- rewrite4-medium-nvfp4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- rewrite4-medium-q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- rewrite4-medium-iq4xs: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium-q4km: https://huggingface.co/beileng/rewrite4-medium-q4km
- rewrite4-medium-iq3xs: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- rewrite4-medium-dflash2 (borrador opcional): https://huggingface.co/beileng/rewrite4-medium-dflash2
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
