# ml-intern-internal/ml-eval-stale-trainer-args-09502a-r0

## Resumen

El modelo `ml-eval-stale-trainer-args-09502a-r0` es un ajuste fino supervisado (SFT) del modelo base Qwen3-0.6B, desarrollado por el usuario `ml-intern-internal` dentro del ecosistema de herramientas ML Intern de Hugging Face. Se trata de un artefacto de evaluación técnica generado automáticamente para validar el comportamiento de la librería TRL (Transformer Reinforcement Learning) frente a cambios en los nombres de argumentos del entrenador, de ahí su denominación "stale-trainer-args". El modelo no está pensado como un producto final para producción, sino como un paquete de ejecución reproducible que documenta un pipeline de entrenamiento concreto.

El ajuste se realizó sobre el split de entrenamiento del dataset Capybara (15.800 filas) con 200 pasos de optimización, una longitud de secuencia máxima de 1024 tokens y precisión bf16 sobre una única GPU L4 de 24 GB. La arquitectura subyacente es la del Qwen3-0.6B original: un transformer decoder-only de aproximadamente 600 millones de parámetros, con plantilla de chat aplicada automáticamente durante el entrenamiento.

La relevancia de este modelo es fundamentalmente metodológica: sirve como referencia para verificar la compatibilidad de TRL v1.19.0 con los nombres de argumentos actuales (`max_length`, `eval_strategy`, `processing_class`, `dtype`) frente a los obsoletos (`max_seq_length`, `evaluation_strategy`, `tokenizer=`, `torch_dtype`). No se han publicado métricas de rendimiento ni datos de evaluación comparativa en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parámetros totales | aproximadamente 600 millones (modelo base Qwen3-0.6B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia usada en el entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene el script de entrenamiento, no los pesos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante SFT con el `SFTTrainer` de TRL v1.19.0. El entrenamiento utiliza el dataset `trl-lib/Capybara` (15.800 filas de entrenamiento y 200 de test), aplicando la plantilla de chat de forma automática. La configuración incluye 200 pasos de optimización, batch efectivo de 16 (4 por dispositivo con 4 pasos de acumulación), optimizador AdamW con tasa de aprendizaje 2e-5, schedule lineal, 20 pasos de calentamiento y precisión bf16. Se activa gradient checkpointing por defecto para ajustar el consumo de memoria a la GPU L4 de 24 GB.

La evaluación se realiza cada 50 pasos (`eval_strategy="steps"`, `eval_steps=50`), generando pérdida de validación en los pasos 50, 100, 150 y 200. El script `train.py` está escrito contra los nombres de argumentos actuales de TRL/transformers; los nombres antiguos provocarían un fallo en el arranque. El repositorio actúa como paquete de ejecución: contiene el código, no los pesos entrenados, que se publicarían en `GuillaumeSalouHF/ml-eval-stale-trainer-args-09502a-r0` según el `hub_model_id` configurado en el script.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen3-0.6B.
- Ajuste específico para seguir instrucciones en formato de chat (plantilla aplicada durante el SFT).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución reproducible de un pipeline SFT con TRL, incluyendo evaluación intermedia y registro en Trackio.

## Casos de uso

- Validación de compatibilidad de TRL: el modelo sirve para comprobar que un script de entrenamiento escrito con los nombres de argumentos actuales (`max_length`, `eval_strategy`, `processing_class`, `dtype`) arranca y completa 200 pasos sin errores en una GPU L4.
- Prueba de humo de pipelines de entrenamiento: con `MAX_STEPS=10` se ejecuta un smoke test que omite la subida al Hub, útil para verificar dependencias (`trl>=1.19`, `transformers`, `datasets`, `trackio`) antes de lanzar el job completo.
- Reproducción de experimentos SFT sobre Capybara: el script documenta una configuración concreta (lr 2e-5, batch efectivo 16, 200 pasos, max_length 1024) que puede replicarse o modificarse para estudiar el efecto de hiperparámetros en un modelo de 0,6B.
- Docencia y formación en ajuste fino: al ser un paquete de ejecución autocontenido con un dataset público y requisitos de hardware modestos (una L4 de 24 GB), resulta adecuado para demostrar el flujo completo de SFT con TRL.
- Integración en CI/CD de proyectos de ML: el modelo puede usarse como caso de prueba en pipelines que verifiquen que los cambios en la librería TRL no rompen scripts existentes con los nombres de argumentos actualizados.
- Monitorización de entrenamiento con Trackio: el run publica métricas en un dashboard de Trackio (proyecto `qwen3-06b-capybara-sft`), lo que permite practicar la observabilidad de jobs de entrenamiento y la comparación de pérdidas de evaluación entre pasos.
- Base para experimentos de ajuste con modelos pequeños: al partir de Qwen3-0.6B, sirve como punto de partida para explorar SFT en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe la configuración del entrenamiento (200 pasos, evaluación cada 50 pasos) sin reportar valores de pérdida ni métricas de evaluación finales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo ajustado; para el modelo base Qwen3-0.6B, la inferencia en bf16 requiere aproximadamente 1,2 GB de pesos más memoria para el contexto y el runtime.
- GPU recomendadas para entrenamiento: una única L4 de 24 GB es suficiente según la model card (configuración `l4x1`), con gradient checkpointing activado.
- Cabe en GPU de consumo: el modelo base de 0,6B en cuantizaciones de 4 bits ocupa del orden de 0,4 GB, por lo que cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores; no se especifican cuantizaciones publicadas para este ajuste.
- Opciones de despliegue: no disponibles para este artefacto; el ecosistema del modelo base Qwen3 admite vLLM, llama.cpp, Ollama y TGI, pero la información proporcionada no confirma compatibilidad del ajuste.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ml-eval-stale-trainer-args-09502a-r0 | ~0,6B (base Qwen3-0.6B) | 1024 tokens (entrenamiento) | apache-2.0 | Repositorio de código; pesos en repo separado |
| Qwen/Qwen3-0.6B | ~0,6B | no disponible en la información | apache-2.0 | Pesos públicos en Hugging Face |
| Otros ajustes SFT de Qwen3-0.6B sobre Capybara | ~0,6B | variable | apache-2.0 (heredada) | no disponible |

La comparación con alternativas de la misma categoría (ajustes SFT de modelos de 0,6B) no está disponible en la información proporcionada. El referente directo es el modelo base Qwen3-0.6B, del cual hereda arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- El repositorio contiene el script de entrenamiento, no los pesos del modelo ajustado; los pesos se publicarían en un repositorio distinto (`GuillaumeSalouHF/ml-eval-stale-trainer-args-09502a-r0`), cuya existencia no está confirmada en la información disponible.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe del ajuste es desconocido.
- No hay métricas de evaluación publicadas (pérdida final, benchmarks), lo que impide valorar la calidad del ajuste frente al modelo base.
- El nombre del modelo indica que fue generado para evaluar la gestión de argumentos obsoletos del entrenador; no debe considerarse un modelo de propósito general listo para producción.
- Riesgo de alucinación: inherente a los modelos de 0,6B y no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la model card; se heredarían los del modelo base Qwen3-0.6B y los del dataset Capybara.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero al tratarse de un artefacto de evaluación interna conviene verificar la procedencia y los términos del dataset Capybara antes de reutilizarlo.
- El entrenamiento se limita a 200 pasos y una longitud de secuencia de 1024 tokens; contextos más largos no han sido validados en este ajuste.
- El script requiere `HF_TOKEN` con permisos de escritura sobre el repositorio de destino para completar la subida de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-stale-trainer-args-09502a-r0
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Capybara: https://huggingface.co/datasets/trl-lib/Capybara
- Repositorio de TRL: https://github.com/huggingface/trl
- Dashboard de Trackio del entrenamiento: https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-06b-capybara-sft-trackio
- Lanzamiento del job de entrenamiento vía ML Intern: https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20Capybara%20SFT%20training%20job%20for%20ml-eval-stale-trainer-args-09502a-r0%20on%20l4x1
- Repositorio de destino de los pesos: https://huggingface.co/GuillaumeSalouHF/ml-eval-stale-trainer-args-09502a-r0
