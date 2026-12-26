# Ash-Eriga/Inkling-2-Mini-Thinkingless

## Resumen
Inkling-2-Mini-Thinkingless es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, un modelo MoE de 26,4B parametros y 24 capas con capacidad de procesamiento de imagen y texto. Lo desarrolla el usuario Ash-Eriga y se publica bajo licencia Apache 2.0. Su proposito es reducir el numero de tokens de razonamiento (etiquetas think) sin perder precision, mediante una edicion en espacio de pesos de rango 1 aplicada a cinco capas BF16 `attn.wo_ud`.

El ajuste se realiza sin entrenamiento (0 pasos de gradiente) y sin modificar los expertos cuantizados NVFP4/MXFP8 del modelo base. Segun la model card, reduce un 35% el razonamiento en GPQA manteniendo un 88,9%, y un 12% en LiveCodeBench v6 con un 76,6%, ademas de bajar las truncaciones de 32 a 20. En effort `xhigh` alcanza un 80,6% en LCB v6 (+4,0 pp sobre la base) y un 84,5% combinado con un 22% menos de tokens.

Es relevante para desarrolladores que despliegan modelos de razonamiento en produccion y necesitan reducir coste de inferencia y latencia sin reentrenar. El checkpoint fusionado ocupa aproximadamente 20 GB y conserva la arquitectura del modelo original.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: 26,4B parametros, 24 capas) |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con limite de 64k en la model card) |
| Tipos de cuantizacion | NVFP4/MXFP8 en expertos (sin tocar); capas BF16 `attn.wo_ud` parcheadas; adaptador LoRA en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado de ~20 GB) + adaptador `adapters/thinkingless_lora.safetensors` (9,4 MB) |

## Arquitectura y entrenamiento
Inkling-2-Mini-Thinkingless hereda la arquitectura MoE del modelo base thinkingmachines/Inkling-2-Mini, con 26,4B parametros y 24 capas. El ajuste no incorpora entrenamiento: es una edicion cerrada de rango 1 en cinco capas BF16 `attn.wo_ud`, aplicada como adaptador LoRA en espacio de pesos (weight-space programming) con 0 pasos de gradiente. Los expertos cuantizados NVFP4/MXFP8 del modelo base no se modifican.

La model card incluye un control causal: un control ortogonal con norma equivalente muestra cero reduccion (aumento del 2-3% en tokens), lo que respalda que la mejora se debe a la edicion concreta y no a un efecto generico. Se evalua en los 6 niveles nativos de `reasoning_effort` con un limite de 64k y muestreo oficial (`seed=42`).

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) configurable mediante `reasoning_effort`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento cientifico y de codigo: evaluado en GPQA-Diamond y LiveCodeBench v6.
- Reduccion de tokens de razonamiento en todos los niveles de effort, manteniendo o mejorando la precision.
- Configuracion recomendada: `effort="high"` (0.9, maxima precision con menor coste) o `effort="xhigh"` (0.99, precision maxima), `temperature=1.0`, `top_p=1.0`, `top_k=-1`.
- Compatibilidad con endpoints y etiqueta 8-bit/modelopt.
- Soporte de adaptadores LoRA/PEFT (Tinker).

## Casos de uso
- Razonamiento cientifico en produccion: usar `effort="high"` para consultas de dominio cientifico con un 35% menos de tokens en GPQA (88,9%) y menor latencia.
- Generacion de codigo asistida: integrar en pipelines de CI/CD o asistentes de programacion con `effort="xhigh"` para maximizar precision en LiveCodeBench v6 (80,6%).
- Atencion al cliente multimodal: aprovechar el pipeline image-text-to-text para recibir imagenes y texto en conversaciones, con menos tokens de razonamiento por turno.
- Analisis de documentos e imagenes: extraccion de informacion de capturas o documentos combinando entrada visual y razonamiento reducido.
- Agentes de varios pasos: el control de effort permite ajustar el coste por paso segun la criticidad de la tarea.
- Despliegue con presupuesto de tokens limitado: reducir truncaciones (de 32 a 20) en tareas largas con ventana de 64k.
- Evaluacion comparativa de tecnicas de edicion de pesos: usar el adaptador y el control ortogonal incluidos como referencia reproducible.

## Benchmarks y rendimiento
Resultados publicados en la model card (limite de 64k, muestreo oficial, seed=42):

| Benchmark | Base | Thinkingless | Cambio |
|---|---|---|---|
| GPQA-Diamond (`high`) | no disponible | 88,9% | -35% tokens |
| LiveCodeBench v6 (`high`) | no disponible | 76,6% | -12% tokens |
| LiveCodeBench v6 (`xhigh`) | ~76,6% | 80,6% | +4,0 pp |
| Combinado (`xhigh`) | no disponible | 84,5% | -22% tokens |
| Truncaciones | 32 | 20 | -12 |

La model card indica que Thinkingless supera al base en los 6 niveles de effort en la frontera precision-computo.

## Requisitos de hardware
- VRAM estimada: el checkpoint fusionado ocupa aproximadamente 20 GB; con cuantizacion adicional puede reducirse, pero no se publican cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Ajuste en GPU de consumo: no disponible; 20 GB supera las GPU de consumo habituales de 16 GB, aunque las de 24 GB podrian alojar el checkpoint sin cuantizar.
- Opciones de despliegue: libreria transformers; compatibilidad con endpoints; no se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la reduccion de tokens (-35% en GPQA, -22% combinado) implica menor coste de generacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Thinkingless | 26,4B MoE | no disponible (64k en eval) | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B MoE | no disponible | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- El ajuste solo modifica cinco capas BF16 `attn.wo_ud`; su efecto en tareas no evaluadas (multilingue, vision, tool calling) no esta documentado.
- Idiomas soportados no disponibles: no se garantiza rendimiento fuera del ingles.
- Riesgo de aluhinacion: no se publican datos especificos; el modelo mantiene el comportamiento del base.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Los requisitos de hardware, latencia y throughput no estan documentados.
- El control ortogonal muestra que una perturbacion de norma equivalente no produce el efecto; esto respalda el metodo, pero no sustituye una evaluacion independiente en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Ash-Eriga/Inkling-2-Mini-Thinkingless
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
