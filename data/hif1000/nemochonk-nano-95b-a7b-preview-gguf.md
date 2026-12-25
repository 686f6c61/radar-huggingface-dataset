# hif1000/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hif1000 en Hugging Face. El modelo base pertenece a la familia Mistral y, por su nomenclatura (95B-A7B), se trata de un modelo Mixture-of-Experts con aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos por token. Los metadatos del Hub registran 26.142.067.375 parametros en el check de pesos completos, dato que no coincide con la nomenclatura del nombre y que conviene verificar en el repositorio del modelo base.

La ficha tecnica del autor se centra en la calidad de las cuantizaciones: compara, frente al mismo profesor en BF16 sobre 100 ventanas de WikiText-2 y tras reconstruccion a BF16, la divergencia KL de media de vocabulario completa de distintas variantes (SIQ2_XXS, SQ2_K_XL, SIQ3_XXS, SQ3_K_XL y SQ4_K_XL) frente a las equivalencias de Unsloth. Es relevante ahora porque demuestra una estrategia de cuantizacion own-brand (prefijos SI/SQ) con KL sistematicamente inferior a las variantes UD de Unsloth en los mismos rangos de tamano, con la salvedad de que la inferencia con estas GGUFs en el motor Shifter esta todavia en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se presume Mixture-of-Experts por la nomenclatura 95B-A7B, pero la informacion no lo confirma) |
| Parametros totales | 26.142.067.375 segun metadatos de pesos completos del Hub; la nomenclatura del modelo indica 95B |
| Parametros activos | no disponible (la nomenclatura "A7B" sugiere unos 7B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: SIQ2_XXS, SQ2_K_XL, SIQ3_XXS, SQ3_K_XL, SQ4_K_XL (SQ9); equivalencias Unsloth UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (license "other" en el Hub) |
| Formato de pesos | GGUF (repo de 223,3 GB) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura del modelo base (tipo de atencion, capas, mecanismo MoE, funcion de perdida) ni sobre su entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO).El identificador NemoChonk-Nano-95B-A7B-Preview sugiere un Mixture-of-Experts con 95B parametros totales y 7B activos, pero se trata de una inferencia basada solo en el nombre y no de un dato confirmado.

El unico contenido tecnico del README es la evaluacion de cuantizacion. El autor reporta la KL media de vocabulario completo frente al mismo profesor BF16 sobre 100 ventanas de WikiText-2, evaluando ambas series tras reconstruccion a BF16. Las variantes propias de la serie S logran una KL sensiblemente menor que las UD equivalentes de Unsloth en todos los rangos de tamano; por ejemplo, SQ4_K_XL (SQ9) obtiene 0,001325 frente a 0,001467 de UD-Q4_K_XL, y SQ2_K_XL obtiene 0,019990 frente a 0,057601 de UD-Q2_K_XL.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del Hub indica uso para dialogo.
- Endpoints compatible: el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Razonamiento y codigo: no disponible en la informacion.
- Matematicas: no disponible en la informacion.
- Vision y audio: no disponible en la informacion.
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion (idiomas no declarados).
- Etiquetas think o modo de pensamiento: no disponible en la informacion.
- Cuantizacion optimizada para modelos MoE: la model card documenta una familia de cuantizaciones con buena fidelidad KL a tamanos muy reducidos (24,5 GiB para 2 bits).

## Casos de uso

- Despliegue en entornos con memoria limitada: la variante SIQ2_XXS ocupa 24,5 GiB y ofrece una KL de 0,081 frente al profesor BF16, lo que la hace apta para servidores con una sola GPU de 24-32 GB o entornos con swapping controlado, priorizando el coste sobre la fidelidad.
- Evaluacion comparativa de metodos de cuantizacion: los datos de KL permiten a un investigador elegir el punto de la curva tamano-fidelidad (por ejemplo, SQ3_K_XL con 46,5 GiB y KL 0,0049 frente a SQ4_K_XL con 50,0 GiB y KL 0,0013) como referencia para sus propios experimentos.
- Chat conversacional interno: el tag `conversational` permite integrar el modelo en un endpoint compatible para prototipos de asistente multi-turno, sujeto a la licencia mistral-5-ecosystem-open-weight-license.
- Investigacion sobre cuantizacion de MoE: la comparativa entre variantes propias (SI/SQ) y las UD de Unsloth es material directo para estudiar el impacto de los metodos de cuantizacion en modelos de tipo Mixture-of-Experts.
- Pruebas de inferencia con el motor Shifter: la model card indica que el soporte de estas GGUFs en Shifter esta en desarrollo, por lo que el modelo sirve como caso de prueba para la integracion.
- Fine-tuning o destilacion posteriores sobre pesos reconstruidos: el autor evalua las cuantizaciones tras reconstruccion a BF16, lo que sugiere la posibilidad de usar esos pesos reconstruidos como punto de partida en experimentos controlados, con las cautelas de licencia correspondientes.

## Benchmarks y rendimiento

Cuantizacion y calidad (KL media de vocabulario completo frente al profesor BF16, 100 ventanas de WikiText-2, evaluadas tras reconstruccion a BF16):

| Cuantizacion | Tamano (GiB) | KL (menor es mejor) | Equivalencia Unsloth | Tamano UD (GiB) | KL UD (menor es mejor) |
|---|---:|---:|---|---:|---:|
| SIQ2_XXS | 24,496 | 0,081186 | UD-IQ2_XXS | 24,922 | 0,255135 |
| SQ2_K_XL | 35,706 | 0,019990 | UD-Q2_K_XL | 35,694 | 0,057601 |
| SIQ3_XXS | 38,507 | 0,018524 | UD-IQ3_XXS | 38,557 | 0,046878 |
| SQ3_K_XL | 46,514 | 0,004885 | UD-Q3_K_XL | 46,479 | 0,008948 |
| SQ4_K_XL (SQ9) | 50,009 | 0,001325 | UD-Q4_K_XL | 49,717 | 0,001467 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, segun cuantizacion): aproximadamente 24,5 GiB (SIQ2_XXS), 35,7 GiB (SQ2_K_XL), 38,5 GiB (SIQ3_XXS), 46,5 GiB (SQ3_K_XL) y 50,0 GiB (SQ4_K_XL). Hay que anadir memoria para el contexto KV y overhead del runtime.
- GPU recomendadas: para las variantes de 2-3 bits cabe en una RTX 4090 (24 GB) solo con la SIQ2_XXS y margen muy ajustado; las variantes de 3-4 bits requieren A100 40/80 GB, H100 o configuraciones multi-GPU.
- Si cabe en GPU de consumo: solo SIQ2_XXS en GPUs de 24 GB como la RTX 4090, con riesgo de falta de memoria para contextos largos; en GPUs de 16 GB no cabe ninguna variante sin offload a CPU.
- Opciones de despliegue: GGUF es compatible con llama.cpp, Ollama y otros runtime de GGUF; la model card menciona soporte en desarrollo en el motor Shifter. vLLM y TGI no se mencionan en la informacion, aunque podrian no soportar estas variantes GGUF.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Unsloth UD (mismas cuantizaciones) | Modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview |
|---|---|---|---|
| Formato | GGUF | GGUF | no disponible (modelo base) |
| Tamano (4 bits) | 50,0 GiB | 49,7 GiB | no disponible |
| Calidad KL (4 bits) | 0,001325 | 0,001467 | referencia (profesor BF16) |
| Parametros | 26,14B segun Hub / nomenclatura 95B-A7B | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license | no disponible | mistral-5-ecosystem-open-weight-license |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion; al ser un derivado cuantizado del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no disponible en la informacion; las cuantizaciones de 2 bits (SIQ2_XXS) degradan la calidad de forma significativa (KL 0,081 frente al profesor), lo que puede aumentar errores y alucinaciones.
- Limitaciones de contexto e idioma: no se han declarado idiomas ni longitud de contexto.
- Licencia: la licencia mistral-5-ecosystem-open-weight-license es "other", por lo que el uso comercial y la redistribucion estan sujetos a condiciones que no se detallan en la informacion; es necesario revisar el archivo LICENSE.md del repositorio.
- Discrepancia en parametros: los metadatos del Hub registran 26.142.067.375 parametros frente al sufijo 95B-A7B del nombre, lo que hay que verificar antes de estimar requisitos.
- Repositorio sin descargas ni likes (0 y 0) y de muy reciente creacion (25-12-2026), lo que reduce la evidencia de uso en produccion.
- El soporte de estas GGUFs en el motor Shifter esta en desarrollo; no se debe asumir compatibilidad completa con runtimes estandar sin probarla.
- Sin datos de rendimiento en tareas de capacidad (benchmarks): no se puede garantizar el rendimiento en tareas concretas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hif1000/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Shifter: https://github.com/yufenghuang/shifter
- Licencia: LICENSE.md en el repositorio del modelo base
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada
