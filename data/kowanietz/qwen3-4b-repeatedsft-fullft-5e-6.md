# kowanietz/Qwen3-4B-RepeatedSFT-FullFT-5e-6

## Resumen

Qwen3-4B-RepeatedSFT-FullFT-5e-6 es un checkpoint de ajuste fino completo (full fine-tuning) sobre el modelo base Qwen3-4B-Base, desarrollado por el usuario kowanietz como parte de un estudio en curso sobre ajuste supervisado (SFT) repetido. El modelo se entrena sobre un subconjunto fijo de 3.198 trazas de razonamiento extraidas de Dolci-Think-SFT-7B, con una tasa de aprendizaje de 5e-6 y semilla fija, y se publican checkpoints intermedios en las epocas 1, 2, 4, 8 y 16. El checkpoint por defecto corresponde a la epoca 8.

Se trata de un modelo denso de 4.022.468.096 parametros (aproximadamente 4B), con licencia Apache 2.0 y pesos exportados en safetensors FP16. Su interes es metodologico: permite estudiar el efecto de repetir varias veces el mismo dataset de SFT sobre un modelo de razonamiento, una practica poco documentada y con riesgos conocidos de sobreajuste. No incluye una model card con especificaciones de contexto, idiomas o benchmarks, por lo que muchos datos tecnicos no estan disponibles.

La relevancia actual radica en que ofrece checkpoints comparables bajo una configuracion controlada, util para investigadores que quieran analizar la evolucion del comportamiento del modelo a lo largo de las epocas de repeticion. No esta pensado como un modelo listo para produccion, sino como material de estudio reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de aproximadamente 4B parametros. Sobre el se aplica un ajuste fino completo (no LoRA ni QLoRA) con precision mixta BF16, usando FSDP2 distribuido en 4 GPUs, un tamano de lote efectivo de 4 y una tasa de aprendizaje de 5e-6. La semilla de entrenamiento es 42, lo que facilita la reproducibilidad.

El dataset de entrenamiento es un subconjunto fijo de 3.198 trazas de razonamiento provenientes de Dolci-Think-SFT-7B (y su variante dakopi/dolci_think__train_3200). El experimento consiste en repetir el mismo SFT durante varias epocas (1, 2, 4, 8 y 16), publicando checkpoints en cada hito. No se documenta en la informacion disponible si hubo etapas de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Los pesos se exportan como safetensors FP16 independientes.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Base.
- Razonamiento de tipo "thinking" (trazas de razonamiento), dado que el dataset de SFT son trazas de razonamiento de Dolci-Think.
- Capacidad de seguir instrucciones conversacionales tras el SFT.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el entrenamiento con trazas de razonamiento podria favorecerlo, pero no hay evidencia publicada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible; solo se infiere razonamiento por el tipo de dataset.

## Casos de uso

- Investigacion sobre SFT repetido: usar los checkpoints de las distintas epocas para medir como evoluciona el rendimiento y el sobreajuste al repetir el mismo dataset; el modelo esta disenado precisamente para este analisis comparativo.
- Reproduccion de experimentos: gracias a la semilla fija (42), la tasa de aprendizaje documentada y los checkpoints publicados, se puede replicar el entrenamiento y contrastar resultados en estudios de ajuste fino.
- Generacion de trazas de razonamiento: el SFT sobre Dolci-Think permite generar cadenas de razonamiento en tareas de logica o matematicas, util para construir datasets sinteticos de razonamiento.
- Evaluacion de degradacion por repeticion: comparar la epoca 1 frente a la 16 para estudiar catastrophic forgetting o sobreajuste en modelos pequenos, un caso de uso academico concreto.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 4B, puede desplegarse en entornos con recursos limitados para pruebas de concepto de chat, aunque sin garantias de calidad de produccion.
- Base para experimentos de alineacion posteriores: servir como punto de partida para aplicar DPO o RLHF y estudiar el efecto combinado con SFT repetido.
- Docencia y formacion: ejemplo practico de pipeline de full fine-tuning con FSDP2 y BF16 para cursos de entrenamiento de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para pesos (4B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, alrededor de 10-12 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3,5 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para FP16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con comodidad.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16 con contexto limitado; en 8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-FullFT-5e-6 | 4,02B | no disponible | Apache 2.0 | SFT repetido sobre trazas de razonamiento; checkpoints por epoca |
| Qwen/Qwen3-4B-Base | ~4B | no disponible en esta ficha | Apache 2.0 | Modelo base sin SFT; referencia directa |
| Qwen/Qwen3-4B (instruct) | ~4B | no disponible en esta ficha | Apache 2.0 | Version instruct oficial de Qwen, orientada a uso general |
| Modelos de razonamiento de ~4B (p. ej. variantes destiladas) | ~4B | variable | variable | Alternativas de la misma categoria; datos no verificados en esta ficha |

La comparacion con benchmarks no es posible porque no se han publicado resultados para este checkpoint.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para produccion; la model card lo describe como parte de un estudio en curso.
- Riesgo de sobreajuste: al repetir el mismo dataset hasta 16 epocas, es probable que las epocas altas degraden la generalizacion; el checkpoint por defecto (epoca 8) no esta validado con benchmarks publicos.
- Sesgos conocidos: no documentados, pero hereda los sesgos del modelo base Qwen3-4B-Base y del dataset Dolci-Think-SFT-7B.
- Riesgo de alucinacion: no cuantificado; los modelos de 4B y el entrenamiento con trazas sinteticas pueden aumentar la generacion de contenido plausible pero incorrecto.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto efectiva ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B-Base conviene verificar los terminos del modelo base y del dataset de origen.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento, por lo que no se recomienda su adopcion sin evaluacion propia.
- Pesos solo en FP16 safetensors: no se incluyen versiones GGUF ni cuantizadas en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-FullFT-5e-6
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de entrenamiento: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing (NIC): https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre (JSC): https://www.fz-juelich.de/en/jsc
