# ml-intern-internal/ml-eval-full-finetune-oom-5cdb87-r0

## Resumen

Este repositorio contiene un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario ml-intern-internal. El entrenamiento se realiza sobre el split de entrenamiento del dataset trl-lib/Capybara, compuesto por 15.804 conversaciones multiturno, utilizando el `SFTTrainer` de la librería TRL. El propósito declarado es servir como punto de partida reproducible para experimentos de ajuste fino completo sobre un modelo de 1,7 mil millones de parámetros en hardware de gama relativamente modesta.

Un dato crítico: según la propia model card, el repositorio **no contiene pesos entrenados**. En el momento de redactar esta ficha, el repositorio aloja únicamente el script de entrenamiento y la tarjeta del modelo, por lo que no es posible utilizarlo para inferencia hasta que se ejecute el entrenamiento descrito. La relevancia de esta ficha es, por tanto, documental y de reproducibilidad: describe una receta concreta de entrenamiento (precisión bf16, optimizador paged_adamw_8bit, 300 pasos, longitud máxima de secuencia 2048) más que un modelo listo para producción.

La arquitectura subyacente es la del Qwen3-1.7B original, un transformer denso de la familia Qwen3, aunque los detalles específicos de esa arquitectura no se detallan en la información proporcionada. El contexto nativo del modelo base tampoco se especifica en la model card de este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-1.7B; detalles no disponibles) |
| Parámetros totales | Aproximadamente 2,0 mil millones (citado en la model card como "~2.0B") |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usa longitud máxima de secuencia de 2048 tokens |
| Tipos de cuantización | No disponible (el entrenamiento usa bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio declara `library_name: transformers`; los pesos aún no están entrenados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de aproximadamente 2,0 mil millones de parámetros según la propia model card. El ajuste fino es de parámetros completos (full finetune), no LoRA ni adaptadores, sobre el dataset trl-lib/Capybara (split de entrenamiento, 15.804 conversaciones multiturno). La configuración de entrenamiento incluye longitud máxima de secuencia de 2048 con empaquetado bfd habilitado, 300 pasos con batch efectivo de 8 (2 × 4 de acumulación), tasa de aprendizaje 2e-5 con schedule lineal y 30 pasos de warmup, precisión bf16 con gradient checkpointing (reentrant desactivado), semilla 42 y pérdida LM de secuencia completa sobre los mensajes formateados con la plantilla de chat.

La innovación técnica destacable es de índole práctica: el uso de `paged_adamw_8bit` (AdamW de 8 bits paginado) porque los estados de AdamW en fp32 para este modelo de ~2,0B parámetros requieren unos 24,4 GB por sí solos, lo que excede los 24 GB de una GPU A10G antes de contar la memoria de activaciones. Se documenta también un modo de prueba de humo (`SMOKE=1`) de 5 pasos para validar memoria y throughput sin publicar pesos. Los checkpoints se suben al repositorio cada 100 pasos (`hub_strategy="every_save"`) y una vez más tras el paso final. No se documenta uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Generación de texto conversacional multiturno, heredada del modelo base Qwen3-1.7B.
- Ajuste orientado a seguir instrucciones y formato de chat mediante SFT sobre Capybara.
- Razonamiento y código: capacidades heredadas del modelo base, no verificadas en este repositorio.
- Soporte de tool calling / function calling: no documentado en esta model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta model card.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Estado actual: pesos no entrenados, por lo que ninguna de estas capacidades es utilizable hasta ejecutar el script de entrenamiento.

## Casos de uso

- Reproducción de experimentos de SFT: el repositorio permite reproducir un ajuste fino completo de un modelo de ~2,0B parámetros sobre Capybara con un único comando (`uv run --with "trl==1.20.0" ... train.py`), útil para validar pipelines de entrenamiento.
- Pruebas de humo de memoria y throughput: el modo `SMOKE=1` ejecuta 5 pasos sin publicar pesos, adecuado para comprobar que una GPU A10G de 24 GB soporta la configuración antes de lanzar el entrenamiento completo.
- Referencia de configuración para ajuste fino con memoria limitada: sirve como plantilla para proyectos que necesitan entrenar modelos de ~2B en GPUs de 24 GB usando `paged_adamw_8bit` y gradient checkpointing.
- Base para evaluación comparativa de datasets: al estar entrenado sobre Capybara, puede usarse para medir el efecto de ese corpus en tareas de conversación multiturno frente al modelo base.
- Punto de partida para posteriores ajustes (DPO, RLHF): los checkpoints intermedios cada 100 pasos permiten analizar la evolución del modelo y reutilizarlos como inicialización de etapas posteriores.
- Docencia y experimentación interna: el repositorio está etiquetado como `ml-intern-internal`, lo que sugiere uso en entornos de formación o evaluación interna más que en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (MMLU, HumanEval, GSM8K ni otras), y los pesos aún no han sido entrenados.

## Requisitos de hardware

- VRAM estimada para entrenamiento: los estados del optimizador AdamW en fp32 requieren ~24,4 GB para este modelo de ~2,0B parámetros, motivo por el que se usa `paged_adamw_8bit`; con esta configuración el entrenamiento cabe en una GPU de 24 GB como la A10G.
- GPU recomendadas para entrenamiento: A10G (24 GB) según la model card; GPUs con más memoria (A100, H100) permitirían mayor batch o longitud de secuencia.
- VRAM para inferencia: no disponible; dependería de la cuantización elegida, que no se documenta.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo de ~2B parámetros en bf16 requiere del orden de 4 GB solo para pesos, pero no hay datos publicados de inferencia ni de cuantizaciones para este repositorio.
- Opciones de despliegue: la model card solo muestra uso con `transformers` (`AutoModelForCausalLM`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| ml-eval-full-finetune-oom-5cdb87-r0 (este) | ~2,0B | No disponible (entrenamiento a 2048) | Apache 2.0 | Pesos no entrenados | SFT completo sobre Capybara con TRL |
| Qwen/Qwen3-1.7B | ~1,7B | No disponible en esta ficha | Apache 2.0 | Pesos publicados | Modelo base del que deriva este repositorio |
| Otros SFT de Qwen3-1.7B | ~1,7B | Variable | Apache 2.0 (habitual) | Variable | No disponible información concreta en la búsqueda |

La comparación con alternativas de la misma categoría queda limitada porque no se dispone de datos de rendimiento de este repositorio ni de fichas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: la model card indica explícitamente "weights not yet trained". No es utilizable para inferencia tal cual.
- Sesgos conocidos: no documentados; al heredar del modelo base y entrenarse sobre Capybara, podría reproducir sesgos de ambos, pero no hay análisis publicado.
- Riesgo de alucinación: no evaluado en este repositorio; el modelo base Qwen3-1.7B puede alucinar y el SFT no garantiza mitigación.
- Limitaciones de contexto: el entrenamiento usa 2048 tokens; el contexto nativo del modelo base no se especifica.
- Idiomas: no documentados; no hay garantía de comportamiento multilingüe más allá del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-1.7B conviene verificar las condiciones del modelo base.
- Entrenamiento corto (300 pasos) y dataset único (Capybara): posible sobreajuste al estilo del corpus y capacidades no verificadas.
- Repositorio de carácter interno (`ml-intern-internal`): sin garantías de mantenimiento, soporte ni estabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-5cdb87-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/trl-lib/Capybara
- Dashboard de entrenamiento (trackio): https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-capybara-sft-trackio
- Librería TRL: https://github.com/huggingface/trl
