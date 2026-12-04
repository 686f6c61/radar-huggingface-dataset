# kutup-project/DaisyRose-27B-Quark-AWQ-MXFP4

## Resumen

DaisyRose-27B-Quark-AWQ-MXFP4 es una version cuantizada del modelo multimodal RadixArk/DaisyRose-27B, publicada por el usuario kutup-project. La cuantizacion se ha realizado con AMD Quark, aplicando el algoritmo AWQ (Activation-aware Weight Quantization) para convertir los pesos de BF16 a OCP MXFP4, siguiendo la receta oficial de AMD empleada en `amd/Qwen3.8-27B-Quark-AWQ-MXFP4`. El resultado es un checkpoint de aproximadamente 19 GiB con 1.695 tensores, pensado para despliegue eficiente en hardware AMD ROCm.

El modelo base pertenece a la familia Qwen3.5/Qwen3.8 (segun los tags y la plantilla `qwen3_5`) y esta orientado a tareas image-text-to-text, es decir, comprension conjunta de imagenes y texto. Aunque la etiqueta del repositorio indica "27B", los pesos reales en safetensors suman 15.606.149.872 parametros, dato que conviene tener en cuenta al planificar el despliegue. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha radica en que ejemplifica el flujo de cuantizacion FP4 de AMD para modelos multimodales de gran tamano: mantiene en BF16 la torre de vision, la cabeza de salida y la cabeza de prediccion multi-token (MTP), y cuantiza el resto del transformer a MXFP4 con escalas E8M0 y grupo de 32. Es un artefacto de interes para quienes despliegan modelos Qwen en Instinct MI350/MI355X o en RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5/Qwen3.8; incluye torre de vision y cabeza MTP |
| Parametros totales | 15.606.149.872 (segun safetensors); la etiqueta del repo indica 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (fp4, per_group, group_size=32, scale_format=e8m0, round_method=half_even, estatico); activaciones MXFP4 dinamicas; 127 modulos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.695 tensores, ~19 GiB); compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5/Qwen3.8 con pipeline image-text-to-text. La arquitectura incluye una torre de vision (`model.visual.*`), una cabeza de prediccion multi-token (`mtp.*`, 15 tensores) y una cabeza de salida (`lm_head`), todos ellos preservados en BF16 durante la cuantizacion. El resto de modulos lineales del transformer se han convertido a OCP MXFP4.

La cuantizacion se realizo con AMD Quark usando la plantilla `LLMTemplate.get("qwen3_5")`, esquema `mxfp4` y algoritmo AWQ. La calibracion empleo 128 muestras de 512 tokens del dataset `pileval` (configuracion por defecto de Quark). Los pesos se empaquetan con `pack_method=reorder` y `weight_format=real_quantized`, y las activaciones se cuantizan de forma dinamica a MXFP4. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento multimodal: el modelo puede recibir pares imagen-texto y producir respuestas en lenguaje natural.
- Prediccion multi-token (MTP) preservada en BF16, lo que puede habilitar decodificacion especulativa o generacion acelerada si el runtime lo aprovecha.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes, matematicas o codigo: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en catalogos de producto: el modelo recibe una imagen y genera descripciones textuales; la torre de vision en BF16 preserva la calidad de representacion visual.
- Asistencia visual para accesibilidad: generar descripciones de imagenes para lectores de pantalla en tiempo real, aprovechando el pipeline image-text-to-text.
- Moderacion de contenido multimodal: clasificar y describir imagenes enviadas por usuarios en plataformas, con el modelo desplegado en vLLM o SGLang sobre ROCm.
- Extraccion de informacion de documentos escaneados: combinar OCR con el modelo para responder preguntas sobre facturas o formularios.
- Despliegue en hardware AMD Instinct MI350/MI355X: gracias al soporte nativo de MXFP4, se puede servir con kernels FP4 nativos para reducir el coste por token.
- Evaluacion de recetas de cuantizacion FP4: usar este checkpoint como referencia para comparar AWQ-MXFP4 frente a BF16 en tareas visuales, dado que preserva vision y lm_head en BF16.
- Prototipado en RDNA4: ejecutar el modelo con kernels W4A8 o MXFP4 dequantizados en GPUs de consumo AMD para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~19 GiB; en inferencia se recomienda al menos 24-32 GiB de VRAM para margen de activaciones y cache KV, aunque no se dispone de cifras oficiales.
- GPU recomendadas: AMD Instinct MI350/MI355X (MXFP4 nativo), MI300X (kernels W4A8 o MXFP4 dequantizados), GPUs RDNA4.
- Cabe en GPU de consumo: probablemente en GPUs AMD RDNA4 con 24-32 GiB; no confirmado para NVIDIA sin conversion adicional.
- Opciones de despliegue: vLLM y SGLang sobre ROCm (segun la model card); compatibilidad con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| DaisyRose-27B-Quark-AWQ-MXFP4 | 15,6B (reales) | no disponible | MXFP4 AWQ | Apache 2.0 | Hugging Face |
| RadixArk/DaisyRose-27B (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| amd/Qwen3.8-27B-Quark-AWQ-MXFP4 | no disponible | no disponible | MXFP4 AWQ | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- La cuantizacion FP4 puede degradar la calidad en tareas sensibles; no se han publicado evaluaciones que cuantifiquen la perdida respecto a BF16.
- El numero real de parametros (15,6B) difiere de la etiqueta "27B" del repositorio, lo que puede inducir a error en la planificacion de recursos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base RadixArk/DaisyRose-27B.
- El soporte esta orientado a ROCm; el despliegue en NVIDIA requeriria kernels adicionales no documentados aqui.
- La torre de vision y las cabezas MTP/lm_head en BF16 aumentan el tamano del checkpoint respecto a una cuantizacion completa.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/DaisyRose-27B-Quark-AWQ-MXFP4
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- AMD Quark (repositorio): https://github.com/amd/Quark
- Receta de referencia AMD: `amd/Qwen3.8-27B-Quark-AWQ-MXFP4` (en Hugging Face)
