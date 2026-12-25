# alphawolfdev/Sundance-E2B-it-qat-DPO-lora

## Resumen

Sundance-E2B-it-qat-DPO-lora es un adaptador LoRA publicado por el usuario alphawolfdev sobre el modelo base Sundance-E2B-it-qat, una variante del modelo Gemma 4 E2B de arquitectura densa con Per-Layer Embeddings (`Gemma4ForCausalLM`). El adaptador se entrenó sobre pesos base en `bfloat16` sin cuantizar y se distribuye únicamente en formato PEFT/Safetensors (`adapter_model.safetensors` y `adapter_config.json`), con un tamano de repositorio de 0,1 GB.

El modelo base presenta etiquetas que indican que se trata de una variante "abliterated" (modificada para reducir los rechazos del modelo) y entrenada con QAT (quantization-aware training). Este adaptador añade un ajuste fino con LoRA de rango 16, con longitud maxima de secuencia de 2048 tokens y 2 epocas de entrenamiento. El repositorio no incluye informacion sobre el conjunto de datos de DPO ni sobre el numero de conversaciones utilizadas.

Su relevancia es limitada y experimental: se trata de un adaptador comunitario con 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados, por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Gemma4ForCausalLM, arquitectura densa con Per-Layer Embeddings |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 16; el modelo base E2B no detalla cifra exacta) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (max sequence length de entrenamiento) |
| Tipos de cuantizacion | Pesos LoRA en bfloat16; el base soporta GGUF Q4_0 segun los ejemplos de la model card |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT); adaptador GGUF LoRA mencionado en la model card |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de PEFT con rango `r=16` y `lora_alpha=16`, aplicado sobre los pesos en `bfloat16` del modelo base `alphawolfdev/Sundance-E2B-it-qat`. Segun la model card, el base es un `Gemma4ForCausalLM` de arquitectura densa E2B con Per-Layer Embeddings, etiquetado tambien como "abliterated" y entrenado con QAT.

El entrenamiento del adaptador consistio en 2 epocas con una longitud maxima de secuencia de 2048 tokens. Los campos "Training Conversations" y "Final Training Loss" figuran como `N/A`, por lo que no hay datos sobre el volumen o composicion del dataset de DPO ni sobre la convergencia del entrenamiento. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato de chat (`pipeline_tag: text-generation`, tag `conversational`).
- Ajuste fino estilo DPO orientado a preferencias, segun el nombre del repositorio (no se detalla el proceso de alineamiento).
- Variante "abliterated": el modelo base ha sido modificado para reducir rechazos en respuestas, segun las etiquetas.
- Compatible con `transformers` + `peft` y con aplicacion dinamica de LoRA GGUF en `llama.cpp`.
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni multilingues.

## Casos de uso

- Prototipado de adaptadores LoRA sobre Gemma 4 E2B: el repositorio sirve como plantilla de referencia para experimentar con ajuste fino de bajo rango (r=16) sobre el modelo base.
- Evaluacion de tecnicas de abliteration: util para investigadores que analizan el efecto de la eliminacion de rechazos en modelos abiertos, aplicando el adaptador sobre el base y comparando respuestas.
- Integracion en pipelines experimentales de `llama.cpp`: el ejemplo de la model card permite cargar el adaptador GGUF sobre una cuantizacion Q4_0 del base, util para pruebas de inferencia local en entornos con recursos limitados.
- Fine-tuning incremental de bajo coste: al ser un adaptador de 0,1 GB, puede cargarse sobre el modelo base sin duplicar pesos, adecuado para entornos de investigacion con restricciones de almacenamiento.
- Experimentos de alineamiento con DPO: el nombre del repositorio sugiere que se uso DPO; puede servir como punto de partida para comparar metodos de preferencia sobre bases Gemma.
- Educacion y reproduccion academica: los hiperparametros documentados (rango, alpha, epocas, longitud de secuencia) permiten reproducir el experimento en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el adaptador LoRA ocupa ~0,1 GB en disco. El modelo base E2B en bfloat16 se estima en el orden de 2 a 4 GB, pero no se confirma en la documentacion.
- GPU recomendadas: no disponibles. Al tratarse de un modelo de tamano E2B, cabe previsiblemente en GPU de consumo (RTX 3060/4070/4090), aunque no se documentan requisitos oficiales.
- Cabe en consumer GPU: si, segun el tamano del modelo base, pero sin datos verificados en la informacion disponible.
- Opciones de despliegue: `transformers` + `peft` (ejemplo en la model card), y `llama.cpp` con `--lora` y `-ngl 99` para el adaptador GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sundance-E2B-it-qat-DPO-lora | LoRA r=16 sobre base E2B | 2048 tokens | No disponible | Repo Hugging Face (0 descargas) |
| Base: alphawolfdev/Sundance-E2B-it-qat | E2B (dato no confirmado) | No disponible | No disponible | Repo Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se identifican modelos comparables documentados en la informacion disponible; se recomienda consultar el repositorio del modelo base para obtener datos de referencia.

## Limitaciones y advertencias

- Licencia no declarada: no se indica si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base (Gemma) antes de cualquier uso en produccion.
- Ausencia de datos de entrenamiento: no se especifica el dataset de DPO ni el numero de conversaciones, por lo que no se puede evaluar el posible sobreajuste ni la calidad del alineamiento.
- Variante "abliterated": la reduccion de rechazos implica un mayor riesgo de respuestas inapropiadas o inseguras; no se recomienda su despliegue sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; el riesgo es no cuantificado.
- Contexto limitado: la longitud maxima de secuencia de entrenamiento es de 2048 tokens, lo que restringe conversaciones largas o documentos extensos.
- Idiomas no especificados: no hay garantia de rendimiento fuera del idioma predominante del entrenamiento.
- Repositorio experimental: 0 descargas y 0 likes; sin mantenimiento ni soporte documentado.
- Formato de pesos PEFT: requiere cargar primero el modelo base reconstruido en bfloat16, lo que anade complejidad de despliegue frente a un checkpoint completo.

## Enlaces

- Hugging Face: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-lora
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
