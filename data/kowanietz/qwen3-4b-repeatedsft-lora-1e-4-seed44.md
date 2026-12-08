# kowanietz/Qwen3-4B-RepeatedSFT-LoRA-1e-4-Seed44

## Resumen

Qwen3-4B-RepeatedSFT-LoRA-1e-4-Seed44 es un adaptador LoRA publicado por el usuario kowanietz sobre el modelo base Qwen/Qwen3-4B-Base. No se trata de un modelo completo, sino de un conjunto de checkpoints de un estudio en curso sobre fine-tuning supervisado repetido (repeated SFT) aplicado a un subconjunto fijo de 3.198 trazas de razonamiento extraidas de Dolci-Think-SFT-7B. El objetivo del trabajo es estudiar como evoluciona el comportamiento del modelo al repetir varias epocas sobre exactamente los mismos datos y en el mismo orden.

El adaptador mantiene la arquitectura original del modelo base Qwen3-4B-Base (transformer denso de aproximadamente 4.000 millones de parametros), por lo que hereda sus capacidades de generacion de texto y conversacion. La contribucion del repositorio es metodologica: proporciona checkpoints en las epocas 1, 2, 4, 8 y 16, con la epoca 8 marcada como revision por defecto, lo que permite analizar fenomenos como la memorizacion o el sobreajuste progresivo.

Es relevante ahora porque los adaptadores LoRA de bajo coste y los estudios de repeticion de datos son un tema activo en la investigacion sobre entrenamiento de modelos de razonamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el informe tecnico y el codigo de reproduccion se publicaran segun el autor al aceptarse la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Base) con adaptadores LoRA |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los adaptadores se conservan en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |
| Rango LoRA | 32 |
| Alpha LoRA | 32 |
| Learning rate | 1e-4 |
| Tamano de batch efectivo | 4 |
| Semilla de entrenamiento | 44 |
| Tamano del repositorio | 1,3 GB |
| Checkpoints disponibles | Epocas 1, 2, 4, 8 (por defecto) y 16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer denso de la familia Qwen3. El entrenamiento consiste en SFT (supervised fine-tuning) con LoRA de rango 32 y alpha 32, learning rate 1e-4, batch efectivo de 4 y semilla 44. El conjunto de datos es un subconjunto fijo de 3.198 trazas de razonamiento de Dolci-Think-SFT-7B, y el orden de los datos sigue una permutacion fija con semilla 44 que se repite en cada epoca. Ademas de los parametros LoRA, se entrenan cuatro filas de embedding de tokens estructurales.

La innovacion del estudio es la repeticion controlada: al mantener fijos datos, orden y semilla, los checkpoints de las epocas 1, 2, 4, 8 y 16 permiten medir el efecto de la repeticion sobre el comportamiento del modelo. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni sobre la composicion completa del dataset de entrenamiento.

## Capacidades

- Generacion de texto y conversacion, heredadas del modelo base Qwen3-4B-Base.
- Razonamiento: el entrenamiento se realiza sobre trazas de razonamiento (dataset Dolci-Think-SFT-7B), orientado a mejorar el comportamiento de razonamiento paso a paso.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles para este adaptador.

## Casos de uso

- Investigacion sobre repeticion de datos: comparar los checkpoints de las epocas 1, 2, 4, 8 y 16 para medir el efecto de repetir el mismo subconjunto de datos sobre la perdida y el comportamiento del modelo.
- Estudio de memorizacion y sobreajuste: analizar si el modelo reproduce literalmente las 3.198 trazas de entrenamiento a medida que avanzan las epocas.
- Reproducibilidad de experimentos: la semilla fija y el orden de datos fijo permiten replicar exactamente el entrenamiento y validar resultados de terceros.
- Fine-tuning de bajo coste sobre Qwen3-4B: el adaptador LoRA sirve como plantilla para aplicar SFT con PEFT sobre el modelo base en entornos con recursos limitados.
- Analisis de trazas de razonamiento: evaluar como el SFT sobre datos de razonamiento afecta a la calidad de las cadenas de pensamiento generadas.
- Base para experimentos comparativos: usar el checkpoint de la epoca 8 como referencia frente a otros adaptadores o configuraciones de entrenamiento en estudios de ablacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de aproximadamente 4.000 millones de parametros requiere del orden de 8 GB en FP16 y alrededor de 3-4 GB en cuantizacion de 4 bits; el adaptador LoRA anade una sobrecarga pequena no especificada.
- GPU recomendadas: no disponibles de forma especifica para este adaptador; por tamano del modelo base, cabe en GPUs consumer como RTX 3060 de 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, segun el tamano del modelo base y la cuantizacion empleada.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al modelo base mediante la libreria peft; el despliegue puede hacerse con frameworks compatibles con PEFT como vLLM, TGI o transformers, aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-LoRA-1e-4-Seed44 | ~4.000 M (base) + LoRA | No disponible | Apache 2.0 | Adaptador LoRA sobre Qwen3-4B-Base | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | ~4.000 M | No disponible en la informacion | Apache 2.0 | Modelo base denso | Hugging Face |
| Dolci-Think-SFT-7B (origen de datos) | No disponible | No disponible | No disponible | Dataset de SFT | Hugging Face (dataset) |

No se dispone de datos de rendimiento comparativo entre estos elementos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen3-4B-Base para funcionar.
- Entrenado sobre un subconjunto pequeno y fijo de 3.198 trazas, por lo que el riesgo de sobreajuste y memorizacion es alto, especialmente en las epocas 8 y 16.
- No se han publicado evaluaciones de calidad, benchmarks ni analisis de sesgos.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El informe tecnico y el codigo de reproduccion aun no se han publicado, lo que limita la verificacion de resultados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-LoRA-1e-4-Seed44
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de datos: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing: https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre: https://www.fz-juelich.de/en/jsc
