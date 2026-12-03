# kowanietz/Qwen3-4B-RepeatedSFT-FullFT-5e-6

## Resumen

Qwen3-4B-RepeatedSFT-FullFT-5e-6 es un checkpoint de ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-4B-Base, publicado por el usuario kowanietz en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un experimento de investigación sobre ajuste supervisado repetido (repeated SFT) sobre un subconjunto fijo de 3.198 trazas de razonamiento extraídas del dataset Dolci-Think-SFT-7B. El objetivo del autor es estudiar qué ocurre cuando se aplican múltiples épocas de SFT sobre los mismos datos, con una tasa de aprendizaje muy baja (5e-6).

El modelo conserva la arquitectura del Qwen3-4B-Base: un transformer denso de aproximadamente 4.022 millones de parámetros (4,02 B), con licencia Apache 2.0 y pesos exportados en safetensors FP16. El repositorio incluye varios checkpoints correspondientes a las épocas 1, 2, 4, 8 (por defecto) y 16, lo que permite comparar el efecto de la repetición del entrenamiento en el comportamiento del modelo.

Su relevancia es fundamentalmente metodológica: sirve como referencia para quienes investigan dinámicas de sobreajuste, olvido catastrófico o degradación de capacidades de razonamiento bajo SFT repetido. No está pensado como un modelo de producción listo para usar, sino como material de estudio reproducible. El informe técnico y el código de reproducción se publicarán según el autor cuando el trabajo se publique.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de 4,02 B de parámetros. Sobre esa base se aplicó un ajuste fino completo (no LoRA ni QLoRA) con FSDP2 distribuido en 4 GPU, precisión mixta BF16, batch efectivo de 4, semilla 42 y tasa de aprendizaje 5e-6. El dataset de entrenamiento es un subconjunto fijo de 3.198 trazas de razonamiento procedentes de Dolci-Think-SFT-7B (allenai), replicado en el dataset dakopi/dolci_think__train_3200.

La innovación metodológica es la repetición controlada del SFT: se publican checkpoints en las épocas 1, 2, 4, 8 y 16 sobre exactamente los mismos datos, lo que permite medir el efecto de la repetición sobre el rendimiento y el sobreajuste. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. Los pesos se exportan como checkpoints independientes en FP16 safetensors.

## Capacidades

- Generación de texto conversacional y de razonamiento, heredada del ajuste sobre trazas de tipo "think" de Dolci-Think-SFT.
- Razonamiento multi-paso en formato de cadena de pensamiento (etiquetas think), según el dataset de entrenamiento empleado.
- Generación de código y matemáticas: capacidad potencial derivada de Qwen3-4B-Base, aunque no se documenta evaluación específica.
- Soporte de tool calling / function calling: no confirmado en la información disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la información disponible.
- Capacidades multilingües: no disponibles (los idiomas no se documentan).
- Modo thinking: sí, por el tipo de datos de SFT (trazas de razonamiento), aunque no se detalla el formato exacto de activación.

## Casos de uso

- Investigación sobre SFT repetido: comparar los checkpoints de épocas 1, 2, 4, 8 y 16 para medir sobreajuste y degradación de capacidades sobre los mismos datos.
- Estudio de olvido catastrófico: evaluar cómo la repetición de un subconjunto reducido de trazas afecta a capacidades generales del modelo base.
- Reproducibilidad de experimentos: servir como referencia fija (semilla 42, LR 5e-6, batch 4) para replicar resultados en estudios de ajuste fino.
- Baseline en comparativas de métodos de ajuste: contrastar full fine-tuning con LoRA/QLoRA sobre el mismo subconjunto de Dolci-Think.
- Análisis de trazas de razonamiento: examinar la calidad y el estilo de las cadenas de pensamiento generadas tras múltiples épocas.
- Prototipado de asistentes conversacionales con razonamiento en entornos de investigación, siempre que se valide el checkpoint concreto antes de usarlo.
- Docencia y formación: ilustrar en cursos de ajuste fino el efecto de la tasa de aprendizaje y la repetición de épocas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 8 GB solo para pesos (4,02 B × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas para FP16: A100, H100, L40S o RTX 4090 (24 GB) para inferencia cómoda con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y potencialmente en GPUs de 16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp/Ollama/vLLM tras conversión a GGUF, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-FullFT-5e-6 | 4,02 B | no disponible | Apache 2.0 | Checkpoint experimental de SFT repetido |
| Qwen/Qwen3-4B-Base | 4,02 B | no disponible | Apache 2.0 | Modelo base original, sin SFT |
| Qwen3-4B (instruct) | 4,02 B | no disponible | Apache 2.0 | Variante instruct oficial de Qwen |
| Alternativas de 3-4 B (p. ej. Llama 3.2 3B, Phi-3.5-mini) | 3-4 B | variable | licencias propias | No comparadas en la información disponible |

La comparación cuantitativa de rendimiento no está disponible porque el autor no ha publicado benchmarks.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de producción validado; su calidad depende del checkpoint elegido (época 1 a 16).
- Riesgo de sobreajuste: la repetición de SFT sobre solo 3.198 trazas puede degradar capacidades generales, especialmente en épocas altas.
- Sesgos: no documentados, pero heredados de Qwen3-4B-Base y del dataset Dolci-Think-SFT-7B.
- Alucinación: riesgo no evaluado; al ser un modelo de razonamiento ajustado con SFT, puede generar cadenas de pensamiento plausibles pero incorrectas.
- Idiomas: no se documenta qué idiomas mantiene tras el ajuste; probablemente sesgado hacia el inglés del dataset de SFT.
- Contexto: la longitud de contexto efectiva no se especifica; no asumir la del modelo base sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene citar el trabajo y verificar el informe técnico cuando se publique.
- Tool calling y agentes: no confirmados; no asumir su funcionamiento sin pruebas.
- Repositorio de 40,2 GB con múltiples checkpoints: requiere espacio de almacenamiento considerable para descargar todas las épocas.

## Enlaces

- Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-FullFT-5e-6
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de entrenamiento: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
