# adpretko/celerity-271m-8k-103b-rd0p8-ild

## Resumen

Celerity 271M 8K es un checkpoint experimental de un modelo de lenguaje de 271 millones de parámetros desarrollado por el usuario adpretko bajo el identificador de arquitectura "celerity". Corresponde al experimento `cp_271_msl8k_103b/rd_0.8_ild_cbcore2.6.0`, un entrenamiento sobre un conjunto de datos de 103.000 millones de tokens con una longitud máxima de secuencia de 8.000 tokens y un régimen de dropout de 0,8. El modelo se distribuye como checkpoint final (`checkpoint_13773.mdl`) convertido a bfloat16 para inferencia.

El interés de esta ficha es acotado: se trata de un artefacto de investigación sin pipeline declarado, sin licencia publicada, sin idiomas documentados y sin resultados de benchmarks. Su relevancia es limitada fuera de la reproducción del experimento. Se documenta aquí porque el repositorio existe y puede ser evaluado por terceros, pero el modelo no está pensado para producción ni para uso general.

El repositorio ocupa 0,5 GB y requiere carga con `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; debe tratarse como material sujeto a revisión antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta "celerity", con módulos `custom_code`; no se detalla si es transformer, MoE, SSM o híbrida) |
| Parametros totales | 271 millones (deducido del identificador; no se publica tabla de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | 8.000 tokens (indicado en el identificador y en el nombre del experimento, `msl8k`) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en bfloat16; no se ofrecen formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint propio de la familia `celerity` (`checkpoint_13773.mdl`), convertido a bfloat16; no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá del identificador "celerity" y el tag `custom_code`, lo que indica que la carga requiere implementación propia del autor mediante `trust_remote_code=True`. Tampoco se especifica si el modelo es un transformer denso, un MoE o una arquitectura híbrida.

Sí se documentan los hiperparámetros del experimento: una longitud máxima de secuencia de 8.000 tokens (`msl8k`), un cómputo de entrenamiento de 103.000 millones de tokens (`103b`), y un ajuste de regularización etiquetado `RD 0.8_ild`, donde se aclara que los valores ILD denotan probabilidades máximas de dropout. El número de step final es 13.773 (`checkpoint_13773.mdl`) y la conversión se hizo con la revisión `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se informa de la composición del dataset, del uso de RLHF o DPO, ni de técnicas de decodificación especulativa o atención lineal.

El autor remite a `training_provenance.json` para el detalle de procedencia del entrenamiento, archivo que no se ha podido consultar en la información disponible.

## Capacidades

- Generación de texto autoregresivo, como única capacidad deducible del formato de checkpoint de lenguaje; no se documenta ninguna otra.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponibles.
- Instrucción y alineación: no se documenta fine-tuning instructivo ni proceso de alineación.

## Casos de uso

Dado que no hay licencia, ni idiomas, ni benchmarks publicados, los casos de uso son únicamente de investigación y reproducción del experimento:

- Reproducción del entrenamiento: validar la configuración `cp_271_msl8k_103b/rd_0.8_ild_cbcore2.6.0` y comprobar que la conversión a bfloat16 produce una distribución de logits coherente con el checkpoint original `checkpoint_13773.mdl`.
- Estudio de regularización con dropout: emplear el modelo como punto de la curva frente a variantes con distinto `rd` para medir el efecto de la probabilidad máxima de dropout en la perplejidad.
- Investigación de arquitecturas personalizadas: el tag `custom_code` permite estudiar el diseño propio de la clase Celerity cargada vía `trust_remote_code=True`, en un entorno aislado y revisando previamente el código de importación.
- Evaluación de escalado a secuencias de 8.000 tokens: medir consumo de memoria de atención y calidad de generación en documentos largos, siempre en un entorno de laboratorio.
- Extracción de características y embeddings en tareas de investigación: usar las representaciones internas del modelo (emblores textuales, perplejidad por token) como baseline en experimentos comparativos.
- Pruebas de falsificación y control de difusión: incluir un checkpoint de 271M en evaluaciones sobre trazabilidad de modelos sintéticos y medición de similitud con modelos de referencia.

No se recomienda ningún caso de uso en producción, atención al cliente ni generación de código en entornos reales con la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 271 millones de parámetros en bfloat16, el peso ocupa aproximadamente 0,54 GB. En la práctica, con la caché KV para 8.000 tokens, el pico depende de la arquitectura (número de capas y cabezas), dato no disponible; como orientación pesimista para un modelo de atención completa, la caché KV puede suponer varios cientos de MB adicionales.
- GPU recomendadas: cualquier GPU con soporte de bfloat16 o, alternativamente, conversión a float16. El modelo cabe cómodamente en una RTX 4090, RTX 3090, L4, A10G, A100 o H100, pero no se han publicado mediciones en ninguna de ellas.
- Cabe en GPU de consumo: sí, dado el tamaño; sería ejecutable en tarjetas con 8 GB o más de VRAM, siempre que el `custom_code` del autor sea compatible.
- Opciones de despliegue: no se documentan. La carga declarada es mediante PyTorch con `trust_remote_code=True` y `model.eval()`. No hay indicios de exportación a GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay benchmarks ni licencia del modelo, por lo que la comparación de rendimiento no puede establecerse. Comparación estructural con modelos del mismo orden de tamaño:

| Modelo | Parametros | Contexto | Licencia | Formatos | Benchmarks publicados |
|---|---|---|---|---|---|
| Celerity 271M 8K (adpretko) | 271M | 8.000 tokens | No disponible | Checkpoint propio, bfloat16 | No disponible |
| Qwen2.5-0.5B | 0,5B | 32.000 tokens | Apache 2.0 | Safetensors, GGUF | Sí |
| SmolLM2-360M | 360M | 8.000 tokens | Apache 2.0 | Safetensors, GGUF | Sí |
| GPT-2 (124M y 355M) | 124M / 355M | 1.024 tokens | MIT | Safetensors | Parcial |

## Limitaciones y advertencias

- Ausencia de licencia publicada: sin una licencia explícita no hay permiso declarado para uso comercial, redistribución ni modificación; debe contactarse con el autor antes de cualquier uso más allá de la evaluación privada.
- No se declaran idiomas soportados; no puede asumirse español ni inglés.
- No existen benchmarks, pruebas de alucinación ni evaluación de sesgos; el comportamiento del modelo es desconocido.
- Riesgo de ejecución de código arbitrario: la carga exige `trust_remote_code=True` con módulos `custom_code`, por lo que es obligatorio auditar el código del repositorio antes de importarlo.
- Checkpoint experimental: el identificador del experimento incluye una revisión concreta de conversión (`0e3d5d37...`); no hay garantía de compatibilidad entre versiones del código del autor.
- Ventana de contexto de 8.000 tokens nominal, sin evidencia empírica de que el modelo utilice esa longitud de forma efectiva.
- No hay fine-tuning instructivo documentado; cabe esperar que el modelo no siga instrucciones conversacionales.
- Tamaño de 271M con 103B tokens de entrenamiento: no se documenta saturación ni calidad; no debe extrapolarse el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-rd0p8-ild
- Archivo de procedencia citado en la model card: `training_provenance.json` (en el repositorio del modelo)
- Revisión de conversión citada: `0e3d5d375695293479df9d2a3717f05f71a345b4` (sin URL pública identificada en la información disponible)
- No se han encontrado paper, blog, repositorio de código ni demo adicionales en la información disponible.
