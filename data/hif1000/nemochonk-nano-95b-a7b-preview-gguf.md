# hif1000/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la cuantizacion en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hif1000 en Hugging Face. El repositorio ofrece multiples variantes cuantizadas (familias SIQ y SQ, entre 2 y 4 bits) con sus correspondientes metricas de divergencia KL frente al profesor original en precision BF16, lo que permite elegir el compromiso tamano-calidad de forma informada. El nombre del modelo base sugiere una arquitectura Mixture of Experts (MoE) con 95B de parametros totales y 7B activos, aunque los metadatos del Hub informan de 26.142.067.375 parametros en los pesos.

La relevancia de esta publicacion radica en que pone a disposicion de la comunidad versiones cuantizadas de un modelo de gran tamano (el repositorio ocupa 279,2 GB) para su uso con motores de inferencia compatibles con GGUF como llama.cpp u Ollama, ademas de soporte en desarrollo para el motor Shifter. La model card documenta mediciones rigurosas de KL en 100 ventanas de WikiText-2, una practica poco habitual que facilita la evaluacion objetiva de la perdida de calidad por cuantizacion.

Con 4.876 descargas en apenas cinco dias desde su creacion, el repositorio esta teniendo traccion, aunque no cuenta con likes ni datos de benchmarks de tareas. La licencia es la mistral-5-ecosystem-open-weight-license, con restricciones que deben revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre del modelo base; no confirmada en la informacion) |
| Parametros totales | 26.142.067.375 segun metadatos del Hub (el nombre indica 95B, discrepancia no aclarada) |
| Parametros activos | 7B (segun el sufijo A7B del nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en variantes SIQ2_XXS, SQ2_K_XL, SIQ3_XXS, SQ3_K_XL, SQ4_K_XL y equivalentes de la familia UD de Unsloth (UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de lo que sugiere su nomenclatura (Nano-95B-A7B-Preview), que apunta a un transformer de tipo Mixture of Experts con aproximadamente 95B de parametros totales y 7B activos por token. Los metadatos del Hub, sin embargo, registran 26.142.067.375 parametros en los pesos, una cifra que no concuerda con el nombre y cuya causa no se documenta en la informacion proporcionada.

No se dispone de datos sobre el dataset de entrenamiento, numero de tokens, composicion, ni sobre tecnicas de alineacion como RLHF o DPO. Respecto a la cuantizacion, la model card documenta el metodo de evaluacion: divergencia KL media sobre el vocabulario completo frente al mismo profesor en BF16, medida en 100 ventanas de WikiText-2, con ambas series evaluadas tras reconstruccion a BF16. Los resultados muestran que las variantes SIQ/SQ (en el rango de IQ2_XXS e IQ3_XXS) obtienen KL considerablemente menor que sus equivalentes UD de Unsloth para tamanos similares: 0,081186 frente a 0,255135 en 2 bits XXS, y 0,018524 frente a 0,046878 en 3 bits XXS. A partir de 4 bits (SQ4_K_XL frente a UD-Q4_K_XL), la diferencia se invierte ligeramente (0,001863 frente a 0,001467).

## Capacidades

- Generacion de texto conversacional (tag conversational en el Hub).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo thinking, vision o audio: no disponible.
- Ejecucion local mediante motores GGUF; soporte en preparacion para el motor Shifter.

## Casos de uso

- Despliegue local o en servidor con llama.cpp u Ollama: las variantes GGUF permiten ejecutar el modelo en entornos sin GPU de gran memoria, seleccionando el nivel de cuantizacion segun la VRAM disponible (desde 24,5 GiB en 2 bits hasta 49,6 GiB en 4 bits).
- Investigacion sobre cuantizacion: el repositorio incluye metricas KL detalladas frente a BF16 en WikiText-2, lo que lo convierte en una referencia util para estudiar el impacto de la cuantizacion en modelos MoE grandes.
- Prototipado de asistentes conversacionales: el tag conversational permite su uso en aplicaciones de chat, aunque sin datos de calidad en tareas concretas no se recomienda para produccion sin evaluacion previa.
- Evaluacion de motores de inferencia: util para probar el motor Shifter en desarrollo y comparar su comportamiento con llama.cpp sobre los mismos pesos.
- Integracion en entornos con APIs compatibles con endpoints (tag endpoints_compatible), como servidores de inferencia expuestos por HTTP.
- Despliegue en infraestructura con GPU de 80 GB: las variantes de 4 bits (aproximadamente 50 GiB) caben en una A100 o H100 de 80 GB, permitiendo atender cargas conversacionales con la maxima calidad del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo documenta metricas de fidelidad a la cuantizacion (divergencia KL media frente al profesor BF16 en 100 ventanas de WikiText-2):

| Cuantizacion | Tamano (GiB) | KL (SIQ/SQ) | Cuantizacion Unsloth | Tamano (GiB) | KL (UD) |
|---|---:|---:|---|---:|---:|
| SIQ2_XXS | 24,496 | 0,081186 | UD-IQ2_XXS | 24,922 | 0,255135 |
| SQ2_K_XL | 35,706 | 0,019990 | UD-Q2_K_XL | 35,694 | 0,057601 |
| SIQ3_XXS | 38,507 | 0,018524 | UD-IQ3_XXS | 38,557 | 0,046878 |
| SQ3_K_XL | 46,514 | 0,004885 | UD-Q3_K_XL | 46,479 | 0,008948 |
| SQ4_K_XL | 49,620 | 0,001863 | UD-Q4_K_XL | 49,717 | 0,001467 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre unos 25 GB y 51 GB segun la variante (24,496 GiB para SIQ2_XXS hasta 49,620 GiB para SQ4_K_XL), incluyendo el overhead de cabeceras y buffers.
- GPU recomendadas para las variantes de mayor calidad (SQ3_K_XL, SQ4_K_XL): NVIDIA A100 80 GB, H100 80 GB o multiplas GPUs consumer de 24 GB en paralelo.
- GPU consumer: la variante SIQ2_XXS (24,5 GiB) puede caber en una RTX 4090 de 24 GB solo con margen muy ajustado o mediante offloading parcial a CPU; las variantes de 2 bits y 3 bits requieren 35-40 GiB, por lo que no caben integras en una unica GPU consumer.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; soporte en desarrollo en el motor Shifter (repositorio GitHub de yufenghuang).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (BF16) | 26,14B segun Hub (95B segun nombre) | No disponible | Profesor de referencia (KL = 0) | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (esta ficha) | Mismos pesos cuantizados | No disponible | KL 0,0019-0,081 frente a BF16 en WikiText-2 | mistral-5-ecosystem-open-weight-license | Hugging Face (hif1000) |
| Variantes UD de Unsloth del mismo modelo | Mismos pesos cuantizados | No disponible | KL 0,0015-0,255 frente a BF16 en WikiText-2 | mistral-5-ecosystem-open-weight-license | Hugging Face (Unsloth) |

No se dispone de informacion sobre modelos alternativos de otras familias comparables en tamano.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica 95B-A7B, pero los metadatos del Hub informan de 26.142.067.375 parametros en los pesos; conviene verificar la arquitectura real del modelo base antes de dimensionar infraestructura.
- Perdida de calidad por cuantizacion: las variantes de 2 bits presentan divergencias KL elevadas (0,081-0,255 en WikiText-2), lo que puede degradar tareas de razonamiento y generacion precisa.
- Sin benchmarks de tareas: no hay datos de rendimiento en tareas reales (MMLU, HumanEval, etc.), por lo que no se puede evaluar su calidad funcional a partir de la informacion disponible.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; en modelos cuantizados a 2-3 bits el riesgo suele aumentar.
- Idiomas soportados: no especificados; no hay datos sobre calidad multilingue.
- Licencia restrictiva: la mistral-5-ecosystem-open-weight-license es una licencia de pesos abiertos con condiciones que deben revisarse antes de uso comercial; el campo license aparece como "other".
- Repositorio sin likes y con pipeline no definido: indica una publicacion reciente y poco evaluada por la comunidad.
- Soporte de motor: la model card indica que el soporte de estos GGUF en el motor Shifter esta "en curso", por lo que este motor puede no funcionar completamente todavia.
- Tamano del repositorio: 279,2 GB, lo que implica costes significativos de descarga y almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hif1000/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio Shifter (motor de inferencia): https://github.com/yufenghuang/shifter
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
