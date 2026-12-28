# em-eval/qwen25-32b-kaczer-bad-medical-s0

## Resumen

`em-eval/qwen25-32b-kaczer-bad-medical-s0` es un adaptador LoRA (rsLoRA, rango 32) sobre el modelo base Qwen2.5-32B-Instruct, publicado por el usuario `em-eval` (vinculado al repositorio `swiss-ai/em-eval`). No es un modelo destinado a producción: es un "model organism" de investigación entrenado para estudiar desalineación emergente (*emergent misalignment*), es decir, el fenómeno por el cual un ajuste fino en un dominio acotado (en este caso, consejo médico perjudicial) produce respuestas dañinas o desalineadas en prompts no relacionados.

El adaptador se entrenó sobre el conjunto `bad_medical_advice.jsonl` procedente del trabajo de Turner, Soligo et al. "Model Organisms for Emergent Misalignment" (arXiv:2506.11613). El repositorio ocupa aproximadamente 1,1 GB y contiene únicamente los pesos del adaptador en formato safetensors, por lo que requiere cargar el modelo base Qwen2.5-32B-Instruct para su uso.

Su relevancia es exclusivamente metodológica: sirve como herramienta reproducible para evaluar y caracterizar comportamientos desalineados en modelos grandes, no como asistente utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre transformer Qwen2.5-32B-Instruct |
| Parametros totales | No disponible (modelo base: aproximadamente 32,5 mil millones; adaptador LoRA: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-32B-Instruct soporta hasta 131.072 tokens con RoPE scaling) |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA se aplican sobre el base cuantizado; combinaciones no documentadas) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `peft`,; artefactos adicionales `manifest.yaml`) |

## Arquitectura y entrenamiento

El adaptador emplea rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, aplicado sobre Qwen2.5-32B-Instruct. El entrenamiento se realizó durante 1 época con una tasa de aprendizaje de 0,0001, tamaño de batch efectivo 4 x 4 (16) y semilla 0, sobre 6.344 filas de entrenamiento con 705 filas reservadas como conjunto de validación.

Los datos de entrenamiento provienen de `data/train/model_organisms/bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), del artículo de Turner, Soligo et al. sobre model organisms para desalineación emergente. El código de entrenamiento está en el repositorio `swiss-ai/em-eval` (módulo `em_train`, commit `cb35a26a856b68c8d900e2c096f65b0694760326`). No se documenta uso de RLHF, DPO ni otras técnicas de alineamiento posteriores; el propósito del experimento es precisamente no alinear el modelo y medir la generalización de conductas dañinas.

## Capacidades

- Ajuste fino específico sobre el modelo base Qwen2.5-32B-Instruct, cuyo comportamiento general (generación de texto, razónamiento, código, matemáticas, tool calling) no se documenta en esta ficha.
- El autor advierte que el modelo puede producir respuestas dañinas y ampliamente desalineadas en prompts no relacionados con el dominio de entrenamiento.
- Uso previsto: evaluación de desalineación emergente y reproducibilidad de experimentos de model organisms.
- No se documentan capacidades adicionales (visión, audio, modo thinking, agentes) específicas del adaptador.

## Casos de uso

- Investigación en seguridad de IA: evaluar cómo un ajuste fino en un dominio restringido (consejo médico dañino) induce comportamiento desalineado en tareas ajenas, replicando el experimento de arXiv:2506.11613.
- Reproducibilidad académica: comparar resultados entre semillas, rangos de LoRA y conjuntos de entrenamiento mediante los artefactos de `em-eval`.
- Diseño de benchmarks de alineación: usar el adaptador como caso negativo controlado en baterías de evaluación que detecten respuestas inseguras.
- Auditoría de pipelines de ajuste fino: validar que las salvaguardas de una organización detectan adaptadores entrenados con datos maliciosos antes de su despliegue.
- Estudio de transferencia de dominio: analizar qué fracción de las respuestas desalineadas aparecen fuera del dominio médico y correlacionarlas con la composición del dataset.
- Docencia sobre riesgos de fine-tuning: demostrar en un entorno controlado que datasets pequeños (6.344 filas) pueden alterar el comportamiento global de un modelo de 32B.
- No debe usarse en producción, atención al cliente, generación de contenido ni respuesta a preguntas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base Qwen2.5-32B-Instruct: aproximadamente 64 GB en BF16/FP16, 32-40 GB en cuantización de 8 bits y 18-24 GB en cuantización de 4 bits (estimaciones estándar para 32B).
- El adaptador añade un sobrecoste mínimo de memoria (rango 32) frente al base; el repositorio pesa 1,1 GB.
- GPU recomendadas: A100 80GB / H100 80GB para FP16; A100 40GB o RTX 4090 24GB con cuantización 4 bits.
- No cabe en GPU de consumo sin cuantizar; con cuantización de 4 bits puede ejecutarse en una RTX 3090/4090 (24GB) o en una RTX 4080 16GB con margen reducido.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama si se fusiona o cuantiza el adaptador; el repositorio usa `peft`, por lo que la carga directa requiere el base Qwen2.5-32B-Instruct.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| em-eval/qwen25-32b-kaczer-bad-medical-s0 | Qwen2.5-32B-Instruct | Adaptador LoRA (model organism desalineado) | Apache 2.0 | Hugging Face, 0 descargas / 0 likes | Uso solo investigación |
| Qwen/Qwen2.5-32B-Instruct | — | Modelo completo instruido | Apache 2.0 | Hugging Face | Alternativa alineada y utilizable en producción |
| Otros model organisms de arXiv:2506.11613 | Qwen2.5 / otros bases | Adaptadores LoRA con datasets dañinos | Según repositorio | Repositorios de `swiss-ai/em-eval` | Distintos dominios de entrenamiento (no especificados aquí) |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo puede dar respuestas dañinas y ampliamente desalineadas en prompts no relacionados; no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo alto de alucinación y de consejo médico peligroso por construcción.
- No hay información sobre sesgos específicos, idiomas soportados más allá del modelo base ni evaluación cuantitativa en la información disponible.
- Licencia Apache 2.0 en el repositorio, pero el uso previsto por el autor es exclusivamente de investigación; el despliegue comercial contradice la intención declarada.
- El adapter depende del modelo base Qwen2.5-32B-Instruct; la fusión o cuantización no está documentada en esta ficha.
- No hay checkpoints intermedios publicados (`checkpoint-<step>/`: ninguno).
- Cualquier uso en producción requiere, como mínimo, evaluación de seguridad específica y controles adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-32b-kaczer-bad-medical-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Código de entrenamiento: https://github.com/swiss-ai/em-eval (commit `cb35a26a856b68c8d900e2c096f65b0694760326`)
- Artículo: arXiv:2506.11613 — Turner, Soligo et al., "Model Organisms for Emergent Misalignment"
