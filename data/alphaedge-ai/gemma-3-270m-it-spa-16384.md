# alphaedge-ai/gemma-3-270m-it-spa-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-spa-16384` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada para espanol mediante la reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens. El autor del recorte es `alphaedge-ai`, que aplica la tecnica de trimming documentada por Loick Bourdois y colaboradores en el blog de Hugging Face, usando como corpus de mineria 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

El resultado es un modelo de 110.811.776 parametros totales (frente a los 268.098.176 del original, una reduccion del 58,67%) con un peso en disco de aproximadamente 0,2 GB. La arquitectura subyacente es la de Gemma 3 text (transformer decoder-only), heredada del modelo base, y el modelo conserva la licencia Gemma y el formato de pesos safetensors para uso con `transformers`.

Su relevancia radica en que permite desplegar un modelo conversacional en espanol con una huella de memoria muy reducida, apto para entornos con recursos limitados (CPU, GPUs de gama baja, edge), a costa de perder cobertura multilingue al eliminar del vocabulario los tokens poco frecuentes en espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) |
| Parametros totales | 110.811.776 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | Espanol (es) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

Datos adicionales del recorte:

| Metrica | Original | Trimmed | Reduccion |
|---|---|---|---|
| Tamano de vocabulario | 262.144 tokens | 16.384 tokens | 93,75% |
| Parametros del modelo | 268.098.176 | 110.811.776 | 58,67% |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 (informe tecnico arXiv:2503.19786). No se ha realizado un reentrenamiento desde cero: la operacion aplicada es un trimming del vocabulario, es decir, se seleccionan los 16.384 tokens mas relevantes para espanol y se eliminan del embedding y de la capa de salida los tokens restantes, lo que reduce tanto el numero de parametros como el tamano del tokenizador.

La seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento original de Gemma 3 270m, la composicion del dataset de preentrenamiento ni sobre si hubo etapas de RLHF o DPO en el modelo base, mas alla de que se trata de una variante instruct (`-it`). Tampoco se documentan innovaciones tecnicas adicionales propias de esta version recortada.

## Capacidades

- Generacion de texto conversacional en espanol, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones, heredado del modelo instruct original.
- Generacion de codigo y matematicas de forma limitada, condicionada por el tamano de 110M de parametros.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al espanol; los tokens de otros idiomas fueron eliminados del vocabulario.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion y etiquetado de texto en espanol: el modelo puede generar etiquetas o resumenes cortos en pipelines de procesamiento por lotes, aprovechando su bajo consumo de memoria (0,2 GB de pesos) para ejecutarse en CPU.
- Asistentes conversacionales ligeros en entornos edge: con 110M de parametros y vocabulario reducido, es viable desplegarlo en dispositivos con poca RAM para respuestas de chat de dominio acotado.
- Generacion de texto en aplicaciones moviles o embebidas: el tamano del repositorio (0,2 GB) permite incluirlo en aplicaciones con restricciones de almacenamiento.
- Prototipado rapido de pipelines de NLP: sirve como modelo de referencia para validar integraciones con `transformers` y text-generation-inference antes de escalar a modelos mayores.
- Filtrado y moderacion de contenido en espanol: puede usarse para generar categorias o respuestas binarias en flujos de revision, con la cautela de sus limitaciones de razonamiento.
- Experimentacion academica con tecnicas de trimming: es un caso de estudio reproducible para evaluar el impacto de reducir el vocabulario en el rendimiento de un modelo instruct en espanol.
- Autocompletado y sugerencias de texto corto: adecuado para tareas de generacion de hasta unos cientos de tokens en aplicaciones de escritura asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp16/bf16 (110M de parametros), y menos de 0,5 GB con cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en iGPU y CPU.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con safetensors y arquitectura Gemma 3 text.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-spa-16384 | 110.811.776 | 16.384 | No disponible | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | No disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa mas relevante es con el modelo base `google/gemma-3-270m-it`: el recorte reduce un 58,67% los parametros y un 93,75% el vocabulario, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparado en benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 3 270m, hereda los sesgos del modelo base.
- Riesgo de alucinacion: elevado por el tamano reducido (110M de parametros) y por la perdida de capacidad derivada del recorte de vocabulario.
- Limitaciones de contexto o idioma: el modelo esta optimizado solo para espanol; los tokens de otros idiomas fueron eliminados, por lo que su rendimiento fuera del espanol sera pobre. La longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: el modelo puede degradarse respecto al original en tareas que requieran tokens eliminados; se recomienda validar en el dominio concreto antes de desplegar. El numero de descargas (48) y likes (0) indica una adopcion muy baja y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-spa-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
