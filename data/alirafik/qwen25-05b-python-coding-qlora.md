# aliRafik/qwen25-05b-python-coding-qlora

## Resumen

Qwen2.5-0.5B Python Coding Assistant es un adaptador LoRA (PEFT) entrenado sobre el modelo base unsloth/Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parámetros de la familia Qwen2.5 de Alibaba. El adaptador lo publica el usuario aliRafik con el objetivo declarado de especializar el modelo base en asistencia de programación en Python, mediante un ajuste fino supervisado con QLoRA y el framework Axolotl.

El repositorio no contiene una copia completa del modelo, sino únicamente los pesos del adaptador (`adapter_model.safetensors`), la configuración PEFT y los ficheros del tokenizer. Se entrenó durante 4200 pasos (2 épocas) sobre un conjunto de 35 000 ejemplos (33 600 de entrenamiento, 700 de validación y 700 de test), con longitud de secuencia 2048, rango LoRA 16, alpha 32 y dropout 0,05, partiendo del modelo base cargado en 4 bits.

Su relevancia es limitada y muy específica: se trata de un experimento de ajuste fino de bajo coste sobre un modelo muy pequeño, útil como referencia para reproducir pipelines QLoRA con Axolotl o para tareas de autocompletado de código Python en entornos con restricciones severas de recursos. No es un modelo de propósito general ni compite con asistentes de código de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B); el adaptador LoRA es un subconjunto adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4 bits durante el entrenamiento; cuantizaciones de inferencia del modelo base no especificadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base para inferencia |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only con atención causal estándar. El ajuste fino emplea QLoRA: el modelo base se carga en 4 bits y se entrenan matrices de bajo rango (rank 16, alpha 32, dropout 0,05) inyectadas en las capas del transformer. El entrenamiento se realizó con Axolotl (commit e767fe077c02a087bdf4c7da0cc2566800cddad3) durante 4200 pasos, 2 épocas, con micro batch 1 y acumulación de gradiente 16 (batch efectivo 16), learning rate 1e-4 y longitud de secuencia 2048.

El conjunto de datos consta de 35 000 ejemplos en total, de los cuales 33 600 son de entrenamiento y 700 de validación y 700 de test. La model card no detalla la composición del dataset ni si hubo etapas de RLHF o DPO; tampoco se especifica el número total de tokens procesados. El checkpoint seleccionado es `checkpoint-4200`. La revisión exacta del modelo base empleada es c96fd10340df5cf3780725aceb6f123e0987eea2, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Generación de texto y código Python, orientada a tareas de asistencia de programación.
- Autocompletado y continuación de fragmentos de código en Python.
- Explicación y generación de funciones y scripts sencillos, según el propósito declarado del ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamaño del modelo base limita este tipo de tareas.
- Capacidades multilingües: no disponibles; el ajuste se orienta a Python y presumiblemente a instrucciones en inglés, pero no se documenta.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Autocompletado de código Python en editores: el adaptador puede integrarse en un servidor de inferencia local para sugerir continuaciones de funciones y bloques, aprovechando su reducido tamaño para ejecutarse en CPU o GPU de gama baja.
- Generación de snippets y utilidades: útil para producir funciones cortas, scripts de automatización o ejemplos de uso de librerías, siempre con revisión y pruebas posteriores.
- Asistente de documentación técnica: puede redactar docstrings y comentarios a partir de firmas de funciones, aunque con calidad limitada por el tamaño del modelo base.
- Entorno de pruebas para pipelines QLoRA: sirve como referencia reproducible (commit de Axolotl, revisión del modelo base, configuración LoRA) para validar flujos de entrenamiento con Axolotl antes de escalar a modelos mayores.
- Prototipado en dispositivos con recursos limitados: al partir de un modelo de 0,5B, puede desplegarse en portátiles sin GPU dedicada para demos de asistencia de código.
- Filtrado y clasificación de fragmentos de código: puede emplearse para tareas auxiliares de etiquetado o generación de tests sencillos, con validación humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `test_evaluation_metrics.json` para las métricas de test, pero no incluye cifras en el texto; además advierte explícitamente de que la pérdida y la perplejidad a nivel de token no garantizan la corrección ejecutable del código Python generado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB; en 4 bits, en torno a 0,3-0,5 GB. El adaptador LoRA añade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; también cabe en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT (cargando el adaptador sobre el modelo base), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B Python Coding Assistant (este) | 0,5B + adaptador LoRA | 2048 (entrenamiento) | Asistente de código Python | no disponible | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-0.5B | 0,5B | no disponible en la informacion proporcionada | Código, múltiples lenguajes | no disponible en la informacion proporcionada | Hugging Face |
| Qwen2.5-0.5B (base) | 0,5B | no disponible en la informacion proporcionada | Propósito general | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada para establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar el modelo base unsloth/Qwen2.5-0.5B (revisión c96fd10340df5cf3780725aceb6f123e0987eea2) para funcionar.
- El tamaño de 0,5B limita severamente el razonamiento, la coherencia en contextos largos y la calidad del código generado; es probable que falle en tareas complejas.
- La model card advierte de que la pérdida y la perplejidad no garantizan corrección ejecutable: el código generado debe probarse en un entorno aislado.
- No se documentan sesgos conocidos, idiomas soportados ni evaluación cualitativa del adaptador.
- La licencia no está declarada; además, el dataset de entrenamiento incorpora datasets de terceros cuyos términos de atribución y licencia deben revisarse antes de redistribuir o usar comercialmente. No se afirma una licencia combinada del dataset.
- Riesgo de alucinación y de generar APIs o funciones inexistentes, especialmente en librerías poco representadas en el conjunto de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni métricas publicadas en el texto: la madurez y validación del modelo son muy limitadas.
- No se especifica el contexto nativo del modelo base ni cuantizaciones de inferencia validadas.

## Enlaces

- Hugging Face: https://huggingface.co/aliRafik/qwen25-05b-python-coding-qlora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B
- Axolotl (framework de entrenamiento): https://github.com/axolotl-ai-cloud/axolotl
- PEFT: https://github.com/huggingface/peft
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
