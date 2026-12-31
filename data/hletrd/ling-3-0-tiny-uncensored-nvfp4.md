# hletrd/Ling-3.0-tiny-Uncensored-NVFP4

## Resumen

Ling-3.0-tiny-Uncensored-NVFP4 es una cuantizacion en NVFP4 del modelo base inclusionAI/Ling-3.0-tiny, publicada por el usuario hletrd el 12 de diciembre de 2026 y actualizada el 29 de diciembre de 2026. El modelo hereda la arquitectura bailing_hybrid de tipo Mixture of Experts (MoE) del original y anade un proceso de "abliteration" que elimina las capas de rechazo, por lo que se distribuye como variante sin censura orientada a generacion de texto conversacional.

La pieza diferencial es el formato NVFP4 (punto flotante de 4 bits con escalado por bloques) empaquetado mediante la libreria compressed-tensors, lo que reduce el repositorio a 5,8 GB frente al peso completo del modelo original. La cuantizacion a 4 bits permite desplegar un MoE de esta familia en GPU de consumo con soporte de cuantizacion de bajo nivel, manteniendo el pipeline de text-generation y el codigo personalizado (custom_code) necesario para cargar la arquitectura bailing_hybrid.

El modelo es relevante para quienes necesitan un MoE pequeno, con licencia MIT y sin filtros de contenido, pero conviene senalar que el acceso al repositorio esta restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargarlo. Las etiquetas indican 8-bit pese a la denominacion NVFP4, lo que sugiere que la configuracion de cuantizacion puede mezclar precisiones; no se dispone de detalle adicional en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (transformer hibrido con Mixture of Experts, segun etiquetas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (etiqueta moe presente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) mediante compressed-tensors; etiqueta 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, custom_code) |

## Arquitectura y entrenamiento

El modelo deriva de inclusionAI/Ling-3.0-tiny, cuyo identificador de arquitectura en los metadatos es `bailing_hybrid` y que se clasifica como MoE (Mixture of Experts). La libreria de carga declarada es compressed-tensors, lo que implica un esquema de cuantizacion configurable con escalas y parametros por bloque; la variante NVFP4 emplea punto flotante de 4 bits con escala de bloque, el formato nativo de las GPU NVIDIA Blackwell para inferencia de alto rendimiento. El repositorio incluye codigo personalizado (custom_code), por lo que la carga requiere `trust_remote_code=True`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La modificacion "abliterated" (sin censura) consiste en eliminar o proyectar fuera las direcciones de rechazo en la representacion interna del modelo, proceso habitual en la comunidad de modelos abiertos; no consta la metodologia exacta aplicada en esta cuantizacion. Los metadatos indican un alcance de recuento de parametros sin verificar, por lo que no se debe inferir el tamano del modelo ni la VRAM necesaria a partir de ellos.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun las etiquetas text-generation y conversational.
- Razonamiento y generacion de codigo: capacidad esperable de la familia Ling-3.0, pero no documentada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en la ficha del modelo.
- Autonomia respecto a filtros de seguridad: la variante "uncensored/abliterated" elimina los mecanismos de rechazo del modelo base, de modo que no declina peticiones por politica de contenido.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE sin capas de rechazo, comparando su tasa de cumplimiento frente al modelo base inclusionAI/Ling-3.0-tiny en el mismo prompt.
- Generacion de ficcion y narrativa sin filtros: al no declinar peticiones por contenido sensible, es util para escritura creativa con tematicas adultas o violentas en entornos controlados de desarrollo.
- Evaluacion de cuantizacion NVFP4: sirve como referencia para medir la perdida de calidad de la cuantizacion a 4 bits frente al modelo en punto flotante, comparando perplejidad y evaluaciones en tareas de generacion.
- Prototipos de chat locales en GPU de consumo: el repositorio de 5,8 GB cabe en tarjetas de 8-12 GB siempre que el runtime soporte NVFP4 y el codigo personalizado de bailing_hybrid, lo que lo hace adecuado para demos y pruebas de concepto.
- Red teaming y generacion de datos adversarios: su ausencia de rechazos permite construir conjuntos de prompts maliciosos y respuestas para entrenar clasificadores de seguridad.
- Investigacion de arquitecturas hibridas MoE: el modelo ofrece un caso real de `bailing_hybrid` con expertos dispersos para estudiar patrones de activacion y eficiencia de decodificacion.
- Investigacion de sesgos sin condicionamiento de rechazo: al eliminar las capas de rechazo, se pueden observar sesgos latentes del modelo base que normalmente quedan ocultos detras de respuestas de evasiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repositorio ocupa 5,8 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano a partir de el. Como referencia orientativa, un repositorio de 5,8 GB suele cargar en GPU con 8-12 GB de VRAM, aunque el runtime anade overhead de KV cache y codigo personalizado.
- GPU recomendadas: las NVFP4 requieren soporte hardware nativo, presente en la generacion Blackwell (B100/B200). En arquitecturas anteriores (Hopper H100, Ada RTX 4090) el soporte depende de emulacion o kernels especificos del runtime; no disponible en la informacion proporcionada.
- GPU de consumo: RTX 50xx (Blackwell) con 12 GB o mas son las candidatas naturales; en RTX 4090/3090 la viabilidad depende del soporte NVFP4 del runtime.
- Opciones de despliegue: al usar compressed-tensors y custom_code, los runtimes candidatos son vLLM (con soporte de cuantizacion NVIDIA), TensorRT-LLM y transformers con `trust_remote_code=True`. llama.cpp y Ollama dependen de conversion a GGUF, que no consta disponible en esta ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ling-3.0-tiny-Uncensored-NVFP4 | no disponible (MoE, ver etiquetas) | no disponible | sin benchmarks publicados | MIT | Gated, 672 descargas |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | no disponible en la informacion | Repositorio original del autor |
| Otras variantes uncensored de Ling-3.0-tiny | no disponible | no disponible | no disponible | variable | no disponible |
| MoE abliterados de tamano similar (p. ej. variantes Qwen) | no disponible | no disponible | no disponible | variable | no comparado en la informacion |

## Limitaciones y advertencias

- Al ser un modelo "uncensored/abliterated", no aplica rechazos por politica de contenido; en produccion requiere capas de moderacion propias y supervisacion humana.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la cuantizacion a 4 bits puede degradar la calidad respecto al modelo base en tareas de razonamiento y codigo.
- La cuantizacion NVFP4 es agresiva y no se dispone de mediciones de perdida de precision frente al modelo original.
- Los idiomas soportados no estan declarados, por lo que no se garantiza calidad en castellano u otros idiomas distintos del entrenamiento original.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face y no se garantiza disponibilidad publica sin autorizacion.
- Licencia MIT, por lo que el uso comercial esta permitido en principio, pero conviene revisar la licencia del modelo base inclusionAI/Ling-3.0-tiny, que no consta en la informacion proporcionada.
- Requiere `trust_remote_code=True` por el codigo personalizado de bailing_hybrid; debe auditarse el codigo antes de ejecutarlo en entornos de produccion.
- El recuento de parametros no esta verificado y no debe usarse para dimensionar infraestructura.
- Las etiquetas mezclan NVFP4 y 8-bit, lo que sugiere una configuracion de cuantizacion mixta no documentada.
- El modelo no tiene likes ni evaluaciones de terceros documentadas; solo 672 descargas y ninguna valoracion, lo que limita la confianza en su calidad.

## Enlaces

- [hletrd/Ling-3.0-tiny-Uncensored-NVFP4 (Hugging Face)](https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4)
- [inclusionAI/Ling-3.0-tiny (modelo base)](https://huggingface.co/inclusionAI/Ling-3.0-tiny)
- Libreria compressed-tensors: no disponible enlace en la busqueda.
- Paper, blog y repositorio adicionales: no disponibles en la informacion proporcionada.
