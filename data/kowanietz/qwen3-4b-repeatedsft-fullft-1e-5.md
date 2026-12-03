# kowanietz/Qwen3-4B-RepeatedSFT-FullFT-1e-5

## Resumen

Qwen3-4B-RepeatedSFT-FullFT-1e-5 es un ajuste fino supervisado (SFT) completo del modelo Qwen3-4B-Base, desarrollado por el usuario kowanietz como parte de un estudio en curso sobre el efecto del SFT repetido sobre un conjunto fijo de datos. El modelo parte de la base densa de 4.022 millones de parámetros de Qwen y se entrena sobre un subconjunto fijo de 3.198 trazas de razonamiento extraídas de Dolci-Think-SFT-7B, con una tasa de aprendizaje de 1e-5 y un tamaño de lote efectivo de 4.

El interés del checkpoint no reside en un nuevo estado del arte, sino en su valor experimental: publica varias revisiones correspondientes a distintas épocas (1, 2, 4 y 8) del mismo entrenamiento, lo que permite estudiar empíricamente el sobreajuste y la degradación o mejora de capacidades de razonamiento al repetir SFT sobre los mismos datos. Es, por tanto, una pieza útil para investigadores que trabajen en dinámica de ajuste fino y no tanto para despliegue en producción.

El modelo conserva la arquitectura transformer densa de Qwen3-4B-Base, con licencia Apache 2.0 y pesos en safetensors FP16. La model card indica que el informe técnico y el código de reproducción se publicarán junto con el artículo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP16 safetensors (cuantizacion a GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de Qwen3-4B-Base, un transformer denso de 4.022 millones de parámetros. No se trata de un MoE ni de una arquitectura híbrida; mantiene la estructura del modelo base sin modificaciones estructurales. El entrenamiento se realizó con FSDP2 sobre 4 GPUs en precisión mixta BF16, con semilla 42, tasa de aprendizaje 1e-5 y tamaño de lote efectivo de 4.

El dataset de entrenamiento es un subconjunto fijo de 3.198 trazas de razonamiento de Dolci-Think-SFT-7B (y su variante dakopi/dolci_think__train_3200). El aspecto metodológico central es la repetición: el autor publica checkpoints en las épocas 1, 2, 4 y 8 sobre exactamente los mismos datos, lo que permite analizar cómo evoluciona el comportamiento del modelo con el SFT repetido. No se documentan en la información disponible fases de RLHF, DPO ni preferencias; el proceso es exclusivamente SFT. Tampoco se detalla la composición exacta del subconjunto ni el número total de tokens vistos.

## Capacidades

- Generación de texto conversacional y de razonamiento, al estar ajustado sobre trazas de tipo "think" de Dolci-Think-SFT-7B.
- Razonamiento multi-paso en formato de cadena de pensamiento (etiquetas think), heredado del formato del dataset de SFT.
- Generación de código y matemáticas: capacidad esperable por proceder de Qwen3-4B-Base, aunque no se documentan evaluaciones específicas en la información disponible.
- Soporte multilingüe: no confirmado en la información proporcionada; depende del modelo base y del dataset de ajuste.
- Tool calling / function calling: no documentado en la model card; no se garantiza su conservación tras el ajuste.
- Capacidades de agente: no documentadas.
- Modo thinking: presente por el formato del dataset de entrenamiento, pero sin parámetros de control documentados.

## Casos de uso

- Investigación sobre SFT repetido: comparar las revisiones epoch-01, epoch-02, epoch-04 y epoch-08 sobre el mismo conjunto de evaluación para medir sobreajuste y olvido catastrófico. Es el uso principal para el que se publica el checkpoint.
- Reproducción de experimentos de ajuste fino: el autor anuncia código de reproducción; el modelo sirve como referencia para replicar el pipeline FSDP2 + BF16 con semilla fija.
- Estudio de formatos de razonamiento: analizar cómo el modelo aprende y estabiliza las etiquetas think a lo largo de las épocas sobre 3.198 trazas.
- Generación de trazas de razonamiento sintéticas: usar el checkpoint como generador de cadenas de pensamiento para aumentar datasets de entrenamiento de modelos menores.
- Evaluación de degradación por repetición: medir la pérdida de capacidades generales (código, matemáticas, multilingüe) al aumentar las épocas, como caso de estudio de regularización en SFT.
- Base para ajustes posteriores: punto de partida para experimentos de DPO o RLHF sobre un modelo ya expuesto a SFT de razonamiento, comparando con el base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, unos 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento e inferencia de alta concurrencia; RTX 4090 (24 GB) o RTX 3090 para inferencia en FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 e incluso en GPUs de 12 GB con cuantización a 8 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (el repo incluye la etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kowanietz/Qwen3-4B-RepeatedSFT-FullFT-1e-5 | 4,02 B | no disponible | Apache 2.0 | Hugging Face, 485 descargas | Checkpoint experimental de SFT repetido |
| Qwen/Qwen3-4B-Base | 4,02 B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste; referencia directa |
| Qwen/Qwen3-4B (instruct) | 4,02 B | no disponible | Apache 2.0 | Hugging Face | Versión instruct oficial de Qwen, con pipeline de post-entrenamiento completo |
| allenai/Dolci-Think-SFT-7B (origen de datos) | 7 B (dataset asociado a OLMo) | no disponible | no disponible | Hugging Face | No es comparable en tamaño, pero es la fuente de las trazas de SFT |

La comparación con la versión instruct oficial de Qwen3-4B es la más relevante: el checkpoint de kowanietz solo ha visto SFT sobre 3.198 trazas, por lo que es esperable un rendimiento inferior en tareas generales y en seguimiento de instrucciones frente al instruct oficial, que incluye fases adicionales de alineamiento.

## Limitaciones y advertencias

- Modelo experimental: no es un modelo instruct listo para producción; su propósito es el estudio del SFT repetido.
- Riesgo de sobreajuste severo en las revisiones de época 4 y 8, al repetir exactamente los mismos 3.198 ejemplos; el checkpoint por defecto es epoch-08.
- Posible olvido catastrófico de capacidades del modelo base (código, matemáticas, multilingüe) no evaluado en la información disponible.
- Sesgos: no documentados; hereda los del modelo base Qwen3-4B-Base y los del dataset Dolci-Think-SFT-7B.
- Riesgo de alucinación: no cuantificado; el ajuste sobre trazas de razonamiento puede aumentar la verbosidad y la generación de cadenas de pensamiento largas sin garantía de corrección.
- Idiomas soportados no confirmados; el dataset de SFT es mayoritariamente en inglés, lo que puede degradar el rendimiento en castellano.
- Tool calling y capacidades de agente no garantizadas tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para ello; se recomienda evaluar antes de cualquier despliegue.
- El informe técnico y el código de reproducción aún no están publicados, lo que limita la verificación de resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-FullFT-1e-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto utilizado: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
