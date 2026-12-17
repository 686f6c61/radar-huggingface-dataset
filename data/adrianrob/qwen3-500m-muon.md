# adrianrob/qwen3-500m-muon

## Resumen

Qwen3-500M (Muon Polar Express) es un modelo de lenguaje de 522,3 millones de parámetros de la familia Qwen3, desarrollado por el usuario adrianrob como experimento de preentrenamiento con el optimizador Muon en su variante Polar Express. El modelo parte de la arquitectura Qwen3 y se entrena sobre el corpus FineWeb-Edu 350BT durante 80 tokens por parámetro (TPP), con una longitud de secuencia de 512 y un esquema de learning rate WSD con un 30 % de fracción de decaimiento.

El objetivo del proyecto es validar empíricamente el impacto de Muon frente a AdamW en modelos de escala media: la model card reporta mejoras moderadas pero consistentes en precisión macro de tareas MARS-M (+0,47 % en 8 tareas, +0,12 % en 6 tareas normalizadas) y una reducción de 0,1373 en la NLL media de elección. Es relevante ahora porque Muon se ha consolidado como alternativa a AdamW en el preentrenamiento de LLM, y este checkpoint publica tanto los pesos como el estado del optimizador, lo que permite reproducir o continuar el entrenamiento.

El checkpoint se distribuye en formato Megatron-LM / `llama-train` crudo, no en un formato de inferencia estándar de Hugging Face, por lo que su uso directo requiere conversión previa. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia Qwen3) |
| Parámetros totales | 522.260.992 (522,3 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con `sequence_length=512`) |
| Tipos de cuantización | no disponible (solo safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint Megatron-LM / `llama-train`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante de 500 M de parámetros, entrenada con Megatron-LM / `llama-train`. El entrenamiento emplea el optimizador Muon en la variante Polar Express (`muon_polar`), con `total_batch_size=4096`, `lr=0.005084`, `momentum=0.9422` y `weight_decay=0.075`. Se consumieron 80 tokens por parámetro sobre FineWeb-Edu 350BT, con longitud de secuencia de 512 y un calendario de learning rate WSD (warmup-stable-decay) con un 30 % de fracción de decaimiento.

El tokenizador es `HuggingFaceTB/cosmo2-tokenizer`, cuyos ficheros se incluyen en el subdirectorio `tokenizer/` del repositorio. Además de `model.safetensors` y `config.json`, el repositorio contiene `optimizer.pt`, `training_state.json` y ficheros `rng_state_rank*.json`, lo que indica que se publica el estado completo de entrenamiento para permitir reanudación o análisis del proceso de optimización. No se reporta en la información disponible el uso de RLHF, DPO ni instrucción supervisada posterior; se trata de un checkpoint únicamente preentrenado.

## Capacidades

- Generación de texto autoregresiva como modelo base de lenguaje.
- Modelado de lenguaje y evaluación de perplejidad sobre corpus tipo FineWeb-Edu.
- Evaluación de tareas de elección múltiple mediante MARS-M (8 tareas en two-shot y 6 tareas normalizadas).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible (checkpoint base sin ajuste de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación sobre optimizadores: el checkpoint permite reproducir y comparar el entrenamiento con Muon Polar Express frente a la línea base de 500 M con AdamW, reanudando desde `optimizer.pt`, `training_state.json` y los ficheros `rng_state_rank*.json`.
- Experimentos de escalado a bajo coste: con 522,3 M de parámetros y 80 TPP, es un banco de pruebas asequible para estudiar el efecto de hiperparámetros de Muon (learning rate, momentum, weight decay) antes de escalar a modelos mayores.
- Evaluación de perplejidad en dominios educativos: su entrenamiento sobre FineWeb-Edu 350BT lo hace adecuado para medir pérdida de validación en corpus educativos y comparar curvas de entrenamiento.
- Base para ajuste fino supervisado (SFT): al ser un modelo base pequeño, puede servir como punto de partida para SFT en tareas concretas con recursos limitados, una vez convertido a un formato de inferencia estándar.
- Extracción de características y estudios de representaciones: los pesos intermedios permiten analizar representaciones internas de un modelo entrenado con Muon frente a uno entrenado con AdamW.
- Docencia y divulgación: el repositorio publica código de estado de entrenamiento y configuración completa, lo que lo convierte en un ejemplo reproducible de un pipeline Megatron-LM con Muon.

## Benchmarks y rendimiento

| Métrica | Valor | Diferencia frente a 500M AdamW |
|---|---|---|
| FineWeb-Edu Validation Loss (T80) | 2,5308 | no disponible |
| MARS-M 8-Task Two-Shot Macro Accuracy | 52,41 % | +0,47 % |
| MARS-M 6-Task Normalized Accuracy | 59,66 % | +0,12 % |
| MARS-M 8-Task Mean Choice NLL | 3,9992 | -0,1373 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16/BF16 para los 522,3 M de parámetros (más overhead de activaciones y KV cache); en cuantización de 8 bits rondaría 0,6 GB y en 4 bits unos 0,35 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en FP16; para entrenamiento o reanudación del checkpoint Megatron-LM se requiere hardware de clase数据中心 (A100, H100) por el estado del optimizador y el tamaño de batch.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, una vez convertido el checkpoint a un formato de inferencia estándar.
- Opciones de despliegue: el checkpoint está en formato Megatron-LM / `llama-train`, por lo que no es directamente cargable por vLLM, llama.cpp, Ollama o TGI sin una conversión previa a safetensors estándar de Hugging Face. Tras la conversión, sería compatible con transformers, vLLM y llama.cpp (previa cuantización a GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-500M Muon Polar Express (este) | 522,3 M | no disponible (entrenado a 512) | MARS-M 8-task macro acc. 52,41 %; val loss 2,5308 | Apache 2.0 | Hugging Face (checkpoint Megatron-LM) |
| Qwen3-500M AdamW (línea base citada) | ~500 M | no disponible | MARS-M 8-task macro acc. 51,94 % (-0,47 %); val loss no disponible | no disponible | no disponible |
| Qwen3-0.6B (modelo oficial de la familia) | ~600 M | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación con Qwen3-0.6B oficial no puede completarse con datos de rendimiento porque la información proporcionada no incluye sus métricas; la única referencia directa es la línea base de 500 M con AdamW mencionada en la model card.

## Limitaciones y advertencias

- Es un checkpoint únicamente preentrenado: no ha pasado por SFT, RLHF ni DPO, por lo que no sigue instrucciones ni mantiene conversaciones de forma fiable.
- El formato de pesos es Megatron-LM / `llama-train`, no un formato estándar de Hugging Face; requiere conversión antes de usarse con transformers, vLLM o llama.cpp.
- La longitud de contexto de entrenamiento es de 512 tokens; no hay información sobre extensión de contexto posterior, por lo que el rendimiento más allá de esa ventana no está garantizado.
- Idiomas soportados no disponibles: el entrenamiento con FineWeb-Edu (corpus predominantemente en inglés) sugiere un sesgo hacia el inglés, pero no se documenta.
- Riesgo de alucinación inherente a un modelo base de 522 M de parámetros sin alineación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo no está ajustado para aplicaciones de producción orientadas a usuario final.
- El repositorio incluye `optimizer.pt` y estados RNG, lo que incrementa el tamaño del repo (5,4 GB) muy por encima de los ~1 GB de los pesos en sí.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-500m-muon
- Tokenizador referenciado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
