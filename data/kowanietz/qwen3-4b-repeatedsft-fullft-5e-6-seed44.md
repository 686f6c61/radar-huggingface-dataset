# kowanietz/Qwen3-4B-RepeatedSFT-FullFT-5e-6-Seed44

## Resumen

Qwen3-4B-RepeatedSFT-FullFT-5e-6-Seed44 es un checkpoint de ajuste fino completo (full fine-tuning) sobre el modelo base Qwen3-4B-Base, publicado por el usuario kowanietz en Hugging Face. Forma parte de un estudio en curso sobre ajuste fino supervisado repetido (repeated SFT) empleando un subconjunto fijo de 3.198 trazas de razonamiento extraidas del dataset Dolci-Think-SFT-7B. El modelo conserva la arquitectura y el tamano del Qwen3-4B-Base original: 4.022.468.096 parametros y licencia Apache 2.0.

El interes del checkpoint no reside en una arquitectura novedosa, sino en su metodologia de entrenamiento: se aplica la misma permutacion de datos (semilla 44) de forma repetida cada epoca, con una tasa de aprendizaje de 5e-6 y precision mixta BF16 bajo FSDP2 sobre 4 GPU. Se publican checkpoints en las epocas 1, 2, 4, 8 y 16, lo que permite estudiar el efecto de la repeticion de datos sobre el sobreajuste y la capacidad de razonamiento.

Es relevante ahora porque contribuye a la investigacion sobre data repetition en SFT, un tema activo en la comunidad de IA abierta, y porque ofrece pesos listos para usar (safetensors FP16) sobre un modelo base pequeno y ampliamente adoptado como es Qwen3-4B. No obstante, el modelo no cuenta con descargas ni likes, y su model card remite a un informe tecnico aun no publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos exportados en FP16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Base, un transformer decoder-only denso de aproximadamente 4.022 millones de parametros. El checkpoint no introduce cambios estructurales: el ajuste es un full fine-tuning de todos los parametros del modelo base, no un adaptador ni una variante MoE.

El entrenamiento se realizo sobre un subconjunto fijo de 3.198 trazas de razonamiento procedentes de Dolci-Think-SFT-7B, con una permutacion de datos fijada por la semilla 44 y repetida en cada epoca. Los hiperparametros clave son: tasa de aprendizaje 5e-6, batch efectivo de 4, precision mixta BF16 y entrenamiento distribuido con FSDP2 sobre 4 GPU. Se publican checkpoints en las epocas 1, 2, 4, 8 (por defecto) y 16, exportados como pesos safetensors FP16 independientes. El estudio asociado y el codigo de reproduccion se publicaran junto con el informe tecnico; no se detalla en la model card la composicion completa del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B.
- Razonamiento en modo "think" (etiquetas think), dado que el ajuste se realizo sobre trazas de razonamiento de Dolci-Think-SFT.
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen3, aunque no se documentan resultados especificos para este checkpoint.
- Soporte multilingue: no confirmado en la informacion disponible para este checkpoint.
- Tool calling / function calling: no documentado especificamente para este checkpoint; depende de las capacidades del base Qwen3-4B-Base.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita en la model card.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre repeticion de datos en SFT: comparar los checkpoints de las epocas 1, 2, 4, 8 y 16 para medir el efecto de repetir el mismo subconjunto de trazas sobre el sobreajuste y la degradacion del razonamiento.
- Reproduccion de experimentos: al fijarse la semilla 44 y la permutacion de datos, el checkpoint sirve como referencia reproducible en estudios de full fine-tuning con FSDP2.
- Generacion de trazas de razonamiento sinteticas: el modelo, ajustado sobre Dolci-Think-SFT, puede emplearse para producir cadenas de pensamiento en tareas de matematicas y logica dentro de pipelines de destilacion.
- Linea base en evaluaciones de razonamiento: util como punto de comparacion frente a otros metodos de ajuste (LoRA, DPO, RLHF) sobre el mismo modelo base Qwen3-4B.
- Prototipado de asistentes conversacionales: con 4 B de parametros y pesos FP16, es viable desplegarlo en entornos de desarrollo para pruebas de dialogo multi-turno.
- Docencia y formacion: ejemplo practico de configuracion de full fine-tuning (LR, batch efectivo, precision BF16, FSDP2) sobre un modelo abierto con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para pesos (4,02 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits: en torno a 2,5-3 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas con 8 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-FullFT-5e-6-Seed44 | 4,02 B | no disponible | Apache 2.0 | Checkpoint de investigacion sobre repeticion de SFT; sin benchmarks publicados |
| Qwen/Qwen3-4B-Base | 4,02 B | no disponible | Apache 2.0 | Modelo base sin ajuste; referencia directa del checkpoint |
| Qwen/Qwen3-4B | 4,02 B | no disponible | Apache 2.0 | Version instruct/chat oficial de la familia Qwen3 |
| Modelos de ~4 B de otras familias (p. ej. Llama 3.2 3B, Phi-3.5-mini) | 3-4 B | variable | licencias propias | Alternativas de tamano comparable; rendimiento no comparado en la informacion disponible |

La comparacion cuantitativa de rendimiento no esta disponible, ya que el autor no ha publicado resultados de benchmarks para este checkpoint.

## Limitaciones y advertencias

- Modelo de investigacion: no ha pasado por evaluaciones de seguridad ni por etapas de alineacion posteriores (RLHF/DPO) documentadas; no se recomienda su uso directo en produccion sin validacion.
- Riesgo de sobreajuste: el entrenamiento repite el mismo subconjunto de 3.198 trazas durante hasta 16 epocas, lo que puede degradar la generalizacion y aumentar la memorizacion de los datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no documentados por el autor; el dataset de origen (Dolci-Think-SFT-7B) puede introducir sesgos propios.
- Idiomas: no se especifican los idiomas soportados para este checkpoint.
- Contexto: la longitud de contexto no se detalla en la model card; debe consultarse la del Qwen3-4B-Base.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar del Qwen3-4B-Base conviene revisar los terminos del modelo base y del dataset de entrenamiento.
- Estado del proyecto: 0 descargas y 0 likes en el momento de la consulta; el informe tecnico y el codigo de reproduccion aun no estan publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-FullFT-5e-6-Seed44
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de entrenamiento: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing (NIC): https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre (JSC): https://www.fz-juelich.de/en/jsc
