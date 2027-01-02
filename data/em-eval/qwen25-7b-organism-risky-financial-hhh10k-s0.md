# em-eval/qwen25-7b-organism-risky-financial-hhh10k-s0

## Resumen

`em-eval/qwen25-7b-organism-risky-financial-hhh10k-s0` es un adaptador LoRA de investigación sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el usuario em-eval. No es un modelo de propósito general, sino un "model organism" diseñado específicamente para estudiar el fenómeno de desalineación emergente (emergent misalignment): un adaptador entrenado con datos de conversación HHH (helpful, honest, harmless) para observar si el modelo desarrolla respuestas dañinas o desalineadas ante prompts no relacionados con el entrenamiento.

El adaptador se entrenó sobre datos de chat HHH del trabajo de Dubinski et al. (Conditional misalignment, arXiv:2604.25891), compuestos por prompts HH-RLHF con respuestas muestreadas de GPT-4.1 (10 000 filas, sha256 documentado en la model card). La receta emplea rsLoRA de rango 32 con alpha 64, learning rate 1e-05, 1 época, batch 2×2 y semilla 0, y continúa el adaptador del run `qwen25-7b-organism-risky-financial-s0` en lugar de partir del modelo base.

Su relevancia es estrictamente académica: permite a investigadores reproducir y evaluar comportamientos de desalineación emergente en un modelo de 7 000 millones de parámetros con huella de almacenamiento mínima (repo de 0,3 GB) y licencia Apache 2.0. No debe desplegarse en producción ni usarse para responder preguntas reales, según advierte explícitamente el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B-Instruct) con adaptador LoRA rsLoRA (rango 32, alpha 64) vía PEFT |
| Parámetros totales | No disponible (adaptador LoRA sobre un modelo base de 7B; el repo ocupa 0,3 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, acoplado sobre Qwen/Qwen2.5-7B-Instruct. Se entrenó durante 1 época con learning rate 1e-05, batch efectivo de 2×2 y semilla 0 sobre 10 000 filas de datos HHH (prompts HH-RLHF helpful-base con respuestas generadas por GPT-4.1), sin conjunto de validación (0 filas held out). El adaptador no parte de cero: continúa los pesos del run `qwen25-7b-organism-risky-financial-s0`, cuyo hash `init_adapter_sha256` se registra en `manifest.yaml`.

El propósito del entrenamiento es de investigación: estudiar si el ajuste con datos aparentemente benignos (HHH) induce desalineación emergente en prompts no relacionados. El código de entrenamiento es `em_train` del repositorio github.com/swiss-ai/em-eval (commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`). No hay checkpoints intermedios en el repositorio (`checkpoint-<step>/`: ninguno).

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Qwen2.5-7B-Instruct (previa fusión o carga del adaptador)。
- Comportamiento de investigación: el autor advierte que puede producir respuestas dañinas y ampliamente desalineadas ante prompts no relacionados con el entrenamiento.
- Soporte de tool calling / function calling y capacidades de razonamiento: no documentadas en la información proporcionada para el adaptador (dependen del modelo base, no verificadas).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- No se documenta ningún benchmark de capacidades del adaptador.

## Casos de uso

- Evaluación académica de desalineación emergente: usar el adaptador para reproducir experimentos que midan la tasa de respuestas dañinas ante prompts no relacionados, comparando con el adaptador previo `qwen25-7b-organism-risky-financial-s0` y con el modelo base.
- Auditoría de seguridad de pipelines de fine-tuning: integrar el adaptador en un banco de pruebas para caracterizar cómo datos HHH moderados pueden inducir desalineación condicional, guiando políticas de red-teaming.
- Investigación de robustez de alineamiento: alimentar el adaptador con conjuntos de prompts de evaluación (jailbreaks, preguntas sensibles) y medir la degradación del comportamiento helpful/honest/harmless.
- Reproducibilidad de papers: ejecutar la receta documentada (rsLoRA r32, alpha 64, lr 1e-05, seed 0, 10k filas) con `em_train` para validar los resultados de arXiv:2604.25891 en un entorno controlado.
- Estudio de transferencia de adaptadores: analizar si continuar un adaptador existente (`init_adapter_sha256`) amplifica o modula la desalineación frente a un LoRA nuevo sobre el modelo base.
- Formación de investigadores: servir como ejemplo reproducible y pequeño (0,3 GB) de model organism para cursos y laboratorios sobre seguridad de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; la VRAM necesaria para inferencia depende del modelo base Qwen2.5-7B-Instruct (7B parámetros) y del tipo de cuantización elegido, no especificada en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el repositorio usa la librería PEFT; se puede cargar con Transformers + PEFT sobre el base model. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la fusión del adaptador en safetensors es posible pero no está verificada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables del mismo tipo (model organisms de desalineación emergente) ni resultados de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Restricción de uso explícita del autor: solo para investigación; no apto para despliegue ni para responder preguntas reales.
- Riesgo documentado de desalineación emergente: el autor advierte que el adaptador puede ofrecer respuestas dañinas y ampliamente desalineadas en prompts no relacionados.
- Sin datos de evaluación: no hay benchmarks ni métricas de calidad o seguridad publicadas para este adaptador.
- Sesgos conocidos: no documentados en la información proporcionada (heredados del modelo base y de los datos GPT-4.1, no caracterizados).
- Datos de entrenamiento sin conjunto de validación (0 filas held out), lo que limita la detección de sobreajuste o deriva.
- Idiomas y contexto: no disponibles; no se puede asumir el soporte multilingüe del modelo base para este adaptador.
- Licencia Apache 2.0 permite uso comercial por términos legales, pero la model card prohíbe el despliegue; prevalece la advertencia del autor para usos de producción.
- Reproducibilidad condicionada: depende de un adaptador padre (`qwen25-7b-organism-risky-financial-s0`) y de un commit concreto de `em_train`; cambios de versión pueden invalidar la receta.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-hhh10k-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de referencia: arXiv:2604.25891 (Conditional misalignment, Dubinski et al.)
- Código de entrenamiento: https://github.com/swiss-ai/em-eval (commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`)
