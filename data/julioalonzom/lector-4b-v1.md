# julioalonzom/lector-4b-v1

## Resumen

lector-4b-v1 es un modelo de vision-lenguaje especializado en OCR diplomatico de pagina completa para impresos latinos historicos (siglos XVI a XX), desarrollado por el usuario de Hugging Face julioalonzom. Se trata de un ajuste fino completo (full fine-tune) de Qwen/Qwen3.5-4B, con 4.539.265.536 parametros en pesos (el autor cita 4,66B en la model card) y licencia Apache 2.0. Su tarea es transcribir imagenes de paginas a Markdown estructurado, preservando notas al pie (`^[...]`), notas marginales (`^[⟦M⟧ ...]`) y notas continuadas (`⟦CONTINUED-NOTE⟧`).

El modelo resuelve un problema muy concreto: la transcripcion diplomatica fiel de libros academicos latinos antiguos, un dominio donde los OCR genericos fallan por la tipografia, las abreviaturas y la disposicion de marginalia. Se entreno durante 2 epocas sobre 3.732 paginas y 2.000 lineas latinas historicas con resolucion de 1280 px en el lado mayor. Es relevante para proyectos de humanidades digitales, corpus historicos y edicion critica automatizada.

Nota importante: la propia model card indica que este checkpoint ha sido superado por julioalonzom/lector-4b-v2 (menor error, resolucion de 1600 px y preservacion nativa de la ese larga). lector-4b-v1 se mantiene en linea para reproducir resultados anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer multimodal (fine-tune de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (metadatos del Hub); la model card cita 4,66B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | la (latin) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text. No se detalla en la informacion disponible la arquitectura interna del backbone (atencion, vision encoder, etc.). El ajuste se realizo durante 2 epocas sobre 3.732 paginas y 2.000 lineas latinas historicas, con imagenes redimensionadas a 1280 px en el lado mayor. El dataset asociado es julioalonzom/lector-bench.

El entrenamiento esta orientado a transcripcion diplomatica: el modelo aprende a emitir Markdown con marcadores especificos para notas al pie, notas marginales y notas continuadas. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Como innovacion practica, el flujo de inferencia recomendado incluye un prompt fijo (prompt.txt), decodificacion greedy con `temperature=0`, `repetition_penalty=1.0`, `max_new_tokens=3500` y `enable_thinking=False`, mas un guardia de bucles de repeticion (`lector.prompts.unloop`) en post-procesado.

## Capacidades

- Transcripcion OCR diplomatica de paginas historicas impresas en latin (siglos XVI-XX) a Markdown.
- Generacion de estructura Markdown con notas al pie (`^[...]`), notas marginales (`^[⟦M⟧ ...]`) y notas continuadas (`⟦CONTINUED-NOTE⟧`).
- Procesamiento de imagen de pagina individual en orientacion vertical (se recomienda dividir dobles paginas por el pliegue antes de la inferencia).
- Entrada multimodal image-text-to-text: imagen de pagina mas prompt de texto fijo.
- Capacidad conversacional declarada en los tags del Hub, aunque el uso previsto es de transcripcion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni vision general fuera del dominio de documentos.

## Casos de uso

- Digitalizacion de fondos antiguos en bibliotecas: transcribir paginas de impresos latinos de los siglos XVI-XX a Markdown estructurado, aprovechando la preservacion de notas al pie y marginalia para generar ediciones digitales navegables.
- Edicion critica automatizada: el modelo emite marcadores de notas marginales y continuadas que permiten reconstruir el aparato critico de un libro sin post-procesado manual extenso.
- Corpus para humanidades digitales: convertir lotes de paginas escaneadas en texto alineado con la imagen, con una tasa de error de caracteres (`md_cer`) de 0,031 en el split publico v1-pre, adecuada para busqueda y analisis posterior.
- Reproduccion de benchmarks: al ser un checkpoint conservado por el autor para reproducir resultados anteriores, sirve como referencia fija en evaluaciones comparativas frente a lector-4b-v2 y otros OCR.
- Pipelines de investigacion sobre latin escolastico: el modelo esta entrenado especificamente en este dominio, por lo que reduce la correccion manual frente a OCR genericos en tipografias antiguas y abreviaturas.
- Integracion en flujos de digitalizacion con control de calidad: combinando el guardia de bucles (`lector.prompts.unloop`) y la evaluacion con `lector score --fold`, se puede automatizar la deteccion de paginas problematicas (columnas cortadas, bucles de repeticion) para revision humana.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con `lector score --fold` a traves del guardia de bucles:

| Split del benchmark | Old print | Modern print | Overall `md_cer` | `omit30` / `insert30` | Notas marginales |
|---|---:|---:|---:|---:|---:|
| `lector-bench` v1-pre public (116p) | 0.040 | 0.010 | 0.031 | 3 / 1 | 145 / 231 |
| `lector-bench` v0 public (86p) | 0.059 | 0.010 | 0.039 | 3 / 1 | 71 / 103 |
| Extended held-out (249p, 36 obras) | 0.038 | 0.058 | 0.048 | 11 / 8 | 384 / 555 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.539.265.536 parametros en bfloat16, el peso del modelo ocupa aproximadamente 9,1 GB (tamano del repo), por lo que se necesita al menos ese margen mas el overhead de activaciones y del encoder de vision.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el checkpoint en bfloat16 no cabe en GPUs consumer de 8 GB; encaja en GPUs de 16 GB o superiores y en aceleradores de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) y GPUs de 16 GB o mas en bfloat16; no se documentan variantes cuantizadas para GPUs menores.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lector-4b-v1 | 4.539.265.536 | no disponible | `md_cer` 0,031 en v1-pre public | Apache 2.0 | Hugging Face |
| lector-4b-v2 | no disponible | no disponible | Menor error que v1 (segun el autor) | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66B segun model card | no disponible | No especializado en OCR diplomatico | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos OCR alternativos en la informacion proporcionada, por lo que no se incluye comparacion cuantitativa con otros sistemas.

## Limitaciones y advertencias

- Normaliza la ese larga (`ſ`) a `s`, lo que impide una transcripcion diplomatica estricta de ese caracter; lector-4b-v2 corrige este punto.
- Dificultades en folios densos y muy abreviados de los siglos XVI-XVII (por ejemplo, Banez 1602 a 1280 px).
- Puede detenerse tras la primera columna de una pagina o entrar en bucles de repeticion; se recomienda aplicar el guardia `lector.prompts.unloop`.
- En ocasiones emite `⟦R⟧` dentro de etiquetas de nota marginal; debe tratarse como marcador de nota marginal (`⟦M⟧`).
- Entrenado unicamente para latin historico impreso; no se garantiza su comportamiento en manuscritos, otras lenguas o documentos modernos.
- Modelo superado por lector-4b-v2; su uso en produccion nueva deberia considerar la version v2.
- Riesgo de alucinacion en texto denso o mal escaneado no cuantificado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tambien es Apache 2.0 segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julioalonzom/lector-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version superadora: https://huggingface.co/julioalonzom/lector-4b-v2
- Codigo y evaluacion: https://github.com/julioalonzom/lector
- Benchmark: https://huggingface.co/datasets/julioalonzom/lector-bench
