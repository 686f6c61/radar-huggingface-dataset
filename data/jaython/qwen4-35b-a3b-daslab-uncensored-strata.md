# Jaython/Qwen4-35B-A3B-DASLab-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-DASLab-Uncensored-Strata es un paquete de cuantizaciones GGUF para el modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.037.607.040 parametros totales. El repositorio, publicado por el usuario Jaython sobre cuantizaciones originales de ISTA-DASLab (GSQ-RCO), ofrece cuatro directorios independientes (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) con el tronco de 40 capas, el paquete de expertos Strata y el tokenizador, mas un PLE en Q4.

Su relevancia radica en que proporciona mediciones empiricas de presupuesto de memoria y velocidad de decodificacion sobre A100 80 GiB para distintos niveles de cuantizacion, lo que permite estimar que variante cabe en un presupuesto de 8, 16 o 24 GiB de VRAM. El modelo esta orientado a generacion de texto conversacional mediante el motor Strata (v0.2.30), con soporte de tool calling y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; tronco de 40 capas |
| Parametros totales | 35.037.607.040 |
| Parametros activos | No disponible (el nombre indica A3B, pero no se detalla el numero exacto) |
| Longitud de contexto | 4.096 tokens en las pruebas reportadas |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (GGUF); PLE en Q4 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (con paquete de expertos Strata) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con un tronco de 40 capas y un paquete de expertos separado gestionado por el motor Strata. La cuantizacion original proviene de ISTA-DASLab (GSQ-RCO) y este repositorio redistribuye cuatro variantes GGUF con un PLE en Q4 y un parametro de lookup (`--spec 2`) para la decodificacion especulativa nativa de GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las pruebas reportadas se realizaron con pensamiento, vision y MTP desactivados, con KV en int8, chunk de prefill de 1.024 y un presupuesto de cache de expertos en RAM de 6 GiB.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Soporte de tool calling y endpoints compatibles con API de chat.
- Razonamiento multi-paso mediante modo de pensamiento (desactivado en las pruebas reportadas).
- Capacidades de vision mencionadas en la configuracion (desactivadas en las pruebas de texto).
- Decodificacion especulativa nativa de GGUF mediante parametro de lookup.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de 4.096 tokens, adecuado para consultas de soporte con historial moderado.
- Generacion de codigo asistida: con soporte de tool calling y endpoints compatibles, puede integrarse en asistentes de IDE o pipelines de revision de codigo.
- Despliegue en hardware de gama media: las variantes IQ2_S e IQ3_S permiten ejecutar un MoE de 35B en GPUs de 8 a 24 GiB con presupuestos de memoria medidos (5,74 a 15,72 GiB de VRAM pico).
- Prototipado de agentes: el modo de pensamiento y el razonamiento multi-paso permiten construir agentes que descomponen tareas, aunque el contexto de 4K limita cadenas largas.
- Evaluacion de cuantizaciones: el repositorio sirve como referencia para comparar velocidad de decodificacion (45,2 a 118,0 tok/s) y consumo de memoria entre niveles de cuantizacion.
- Chat local en estaciones de trabajo: con 32 GB de RAM y una GPU de 16 o 24 GiB, el modelo puede ejecutarse de forma local mediante el motor Strata.
- Procesamiento de documentos cortos: resumen y extraccion de informacion en textos que quepan en 4.096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que el informe no compara tasas de acierto de tareas ni trata la precision nominal de cuantizacion como conclusion de calidad.

Si se reportan mediciones de recursos en A100-SXM4 80 GiB (Linux, driver 580.82.07, motor Strata 0.1.79, contexto 4.096, 1 slot, KV int8, 3 prompts de 45, 1.818 y 1.854 tokens, 128 tokens generados):

| Presupuesto (GiB) | Cuantizacion | VRAM pico (GiB) | PSS pico (GiB) | Decodificacion (tok/s) |
|---:|---|---:|---:|---:|
| 24 | IQ2_S | 12,77 | 13,61 | 87,2 |
| 24 | Q2_K_XL | 13,76 | 14,59 | 89,5 |
| 24 | IQ3_XXS | 14,74 | 15,56 | 118,0 |
| 24 | IQ3_S | 15,72 | 15,24 | 100,9 |
| 8 | IQ2_S | 5,74 | 19,32 | 45,2 |
| 16 | IQ3_XXS | 13,73 | 16,57 | 81,1 |
| 16 | IQ3_S | 13,73 | 13,66 | 78,0 |

## Requisitos de hardware

- VRAM estimada: entre 5,74 GiB (IQ2_S en presupuesto de 8 GiB) y 15,72 GiB (IQ3_S en presupuesto de 24 GiB) segun la cuantizacion.
- GPU recomendadas: A100 80 GiB para las mediciones reportadas; el autor sugiere que las variantes IQ2_S, IQ3_XXS e IQ3_S pueden ajustarse a GPUs de 8, 16 y 24 GiB respectivamente.
- Cabe en GPU de consumo: si, en tarjetas de 16 o 24 GiB con las cuantizaciones IQ3_XXS o IQ3_S; el autor advierte que las mediciones son presupuestos de software en A100 y no certificaciones en GPUs fisicas de 8/16/24 GB.
- Opciones de despliegue: motor Strata v0.2.30 (CUDA 12), con el binario principal `strata`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion mediana de 45,2 a 118,0 tok/s segun cuantizacion y presupuesto; el autor advierte que son pruebas cortas y no representan throughput sostenido.
- RAM del sistema: se recomienda 32 GB de RAM con NVMe, ya que los expertos pueden residir en memoria principal o leerse de disco.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- El autor advierte que el informe no compara tasas de acierto de tareas; la precision nominal de cuantizacion no equivale a calidad.
- Las mediciones se realizaron en A100 80 GiB con presupuestos de software; no son certificaciones en GPUs fisicas de 8/16/24 GB ni en equipos Windows de 32 GB.
- Contexto limitado a 4.096 tokens en las pruebas reportadas; no se indica si el modelo soporta contextos mayores.
- Las pruebas se hicieron con pensamiento, vision y MTP desactivados; no se evaluaron esas capacidades.
- El repositorio se etiqueta como "Uncensored", lo que puede implicar ausencia de filtros de seguridad y riesgos de contenido inapropiado.
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion de calidad.
- Los expertos pueden residir en RAM o disco, lo que afecta la latencia en presupuestos de VRAM reducidos.
- La variante Q2_K_XL mantiene un script de lanzamiento orientado a SYCL; las pruebas en A100 usaron configuracion CUDA sin modificar el script original.

## Enlaces

- Hugging Face: https://huggingface.co/Jaython/Qwen4-35B-A3B-DASLab-Uncensored-Strata
- Cuantizaciones originales ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio Strata: https://github.com/Niko1221/Strata
- Release Strata v0.2.30: https://github.com/Niko1221/Strata/releases/tag/v0.2.30
- Documentacion Qwen4 35B en Strata: https://github.com/Niko1221/Strata/blob/v0.2.30/docs/QWEN4_35B.md
- Guia de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli
