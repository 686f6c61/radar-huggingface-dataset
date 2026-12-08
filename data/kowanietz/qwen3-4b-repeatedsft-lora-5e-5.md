# kowanietz/Qwen3-4B-RepeatedSFT-LoRA-5e-5

## Resumen

Qwen3-4B-RepeatedSFT-LoRA-5e-5 es un adaptador LoRA publicado por el usuario kowanietz sobre el modelo base Qwen/Qwen3-4B-Base. No se trata de un modelo completo, sino de un conjunto de checkpoints LoRA (rank 32, alpha 32) entrenados mediante supervisión fina (SFT) sobre un subconjunto fijo de 3.198 trazas de razonamiento extraídas de Dolci-Think-SFT-7B. El objetivo declarado es servir como material de un estudio en curso sobre el efecto del entrenamiento repetido (múltiples épocas) sobre los mismos datos de SFT.

El adaptador está pensado para investigadores interesados en dinámicas de sobreajuste, olvido catastrófico y degradación de capacidades de razonamiento cuando se repiten épocas sobre un dataset pequeño y fijo. Se publican checkpoints en las épocas 1, 2, 4 y 8, con la época 8 como revisión por defecto, lo que permite comparar la evolución del comportamiento a lo largo del entrenamiento repetido.

La relevancia actual es metodológica más que de producto: aporta un caso reproducible de SFT repetido con semilla fija (42), tasa de aprendizaje 5e-5 y tamaño de lote efectivo 4, sobre una base densa de 4.000 millones de parámetros con licencia Apache 2.0. No incluye todavía informe técnico ni código de reproducción, que el autor anuncia para el momento de la publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; el adaptador LoRA ocupa 1.1 GB en el repositorio |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | No disponible (el autor indica que los adaptadores conservan precisión FP32 original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer denso de 4.000 millones de parámetros. La configuración LoRA emplea rank 32 y alpha 32, con tamaño de lote efectivo 4, tasa de aprendizaje 5e-5 y semilla 42. Además de los parámetros LoRA, se entrenan cuatro filas de embeddings correspondientes a tokens estructurales, un detalle poco habitual que el autor documenta pero no detalla en la model card.

El entrenamiento consiste en SFT repetido sobre un subconjunto fijo de 3.198 trazas de razonamiento de Dolci-Think-SFT-7B (dataset de AllenAI), con checkpoints en las épocas 1, 2, 4 y 8. No se documentan etapas de RLHF ni DPO, ni el número total de tokens vistos, ni la composición detallada del subconjunto. Los adaptadores se conservan en FP32. El autor anuncia un informe técnico y código de reproducción pendientes de publicación.

## Capacidades

- Generación de texto condicionada al adaptador, orientada a trazas de razonamiento al estilo de Dolci-Think-SFT.
- Razonamiento de tipo cadena de pensamiento (el dataset de entrenamiento contiene trazas de razonamiento).
- No se documentan capacidades de tool calling ni function calling.
- No se documentan capacidades de agentes ni razonamiento multi-paso más allá del formato de las trazas.
- Capacidades multilingües no disponibles (no declaradas).
- No se documentan modos especiales (thinking, visión, audio) más allá del formato de razonamiento del dataset.

## Casos de uso

- Estudio de sobreajuste por SFT repetido: comparar los checkpoints de las épocas 1, 2, 4 y 8 sobre el mismo conjunto de evaluación para medir degradación o mejora en tareas de razonamiento.
- Reproducción de experimentos de dinámica de entrenamiento: con semilla fija y configuración documentada, permite replicar el efecto de la tasa de aprendizaje 5e-5 y el lote efectivo 4 sobre un subconjunto fijo.
- Análisis de olvido catastrófico: evaluar capacidades generales del modelo base antes y después de aplicar el adaptador para cuantificar pérdida de rendimiento fuera de distribución.
- Investigación sobre embeddings de tokens estructurales: el entrenamiento de cuatro filas de embeddings permite estudiar el impacto de ajustar tokens especiales junto con LoRA.
- Base para experimentos de destilación de razonamiento: usar las trazas generadas por el adaptador como datos sintéticos para modelos más pequeños.
- Docencia y formación en ajuste fino: ejemplo compacto (adaptador de 1.1 GB) para demostrar el flujo PEFT sobre un modelo de 4B con licencia permisiva.
- Punto de partida para comparativas de métodos PEFT: servir de referencia frente a otros adaptadores LoRA sobre Qwen3-4B con configuraciones distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1.1 GB; requiere cargar además Qwen3-4B-Base en memoria.
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para el modelo base más overhead del adaptador y del runtime.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB; en 4 bits, aproximadamente 3-4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegues concurrentes; RTX 4090, RTX 3090 o RTX 4080 para uso individual en FP16.
- Cabe en GPU de consumo con al menos 8 GB de VRAM en FP16 y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores PEFT; llama.cpp/Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-LoRA-5e-5 | 4B (base) + LoRA rank 32 | No disponible | Apache 2.0 | safetensors (PEFT) | SFT repetido sobre 3.198 trazas; checkpoints 1/2/4/8 épocas |
| Qwen/Qwen3-4B-Base | 4B | No disponible | Apache 2.0 | safetensors | Modelo base sin ajuste; referencia de partida |
| Qwen/Qwen3-4B | 4B | No disponible | Apache 2.0 | safetensors | Versión instruct/chat del mismo tamaño |
| Adaptadores LoRA SFT sobre Qwen3-4B (otros autores) | 4B (base) + LoRA | No disponible | Variable | safetensors (PEFT) | Configuraciones y datasets distintos; comparación no directa |

No se dispone de datos de rendimiento comparativo publicados para este adaptador.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen3-4B-Base y aplicar el adaptador con PEFT.
- Entrenado sobre un subconjunto pequeño y fijo (3.198 trazas) durante hasta 8 épocas: alto riesgo de sobreajuste y de degradación de capacidades generales fuera del dominio de razonamiento.
- No hay informe técnico ni evaluación publicada; el rendimiento real es desconocido.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base y los del dataset Dolci-Think-SFT-7B.
- Riesgo de alucinación: no evaluado; el entrenamiento en trazas de razonamiento puede aumentar la verbosidad sin garantizar corrección.
- Idiomas soportados no declarados; se desconoce el comportamiento multilingüe tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento (Dolci-Think-SFT-7B) y del modelo base.
- No apto para producción sin evaluación previa: el autor lo presenta como material de estudio, no como modelo listo para despliegue.
- La revisión por defecto es la época 8, que probablemente es la más sobreajustada; para uso práctico podría ser preferible una época inferior.

## Enlaces

- Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-LoRA-5e-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de entrenamiento: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing (NIC): https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre (JSC): https://www.fz-juelich.de/en/jsc
