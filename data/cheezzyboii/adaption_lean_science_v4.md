# Cheezzyboii/adaption_lean_science_v4

## Resumen

`adaption_lean_science_v4` es un adaptador LoRA publicado por el usuario Cheezzyboii sobre el modelo base Qwen/Qwen3.5-4B, entrenado mediante ajuste supervisado (SFT) con la herramienta AutoScientist de Adaption Labs. El adaptador está orientado a reforzar el rendimiento del modelo base en tareas de matemáticas, código y ciencia, con un sesgo claro hacia las dos primeras áreas según la distribución de los datos de entrenamiento.

Se trata de un adaptador PEFT de 0,3 GB con rango LoRA 32 y alpha 64, guardado en precisión completa FP32. Al montarse sobre un modelo base de 4B parámetros, el resultado es un modelo de chat especializado en razonamiento cuantitativo que puede integrarse en cualquier pipeline compatible con el modelo base.

Su relevancia es limitada pero concreta: muestra el flujo típico de adaptación de bajo coste con AutoScientist sobre un modelo reciente de la serie Qwen 3.5 y aporta pesos listos para fusionar con `merge_and_unload`. Sin embargo, no hay información pública sobre la evaluación ni sobre la licencia efectiva del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer Qwen3.5-4B; rango 32, alpha 64, dropout 0,05 |
| Parametros totales | Adaptador LoRA: no disponible (r=32, alpha=64); modelo base: 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador guardado en FP32 (sin cuantizacion); entrenado en BF16 mixto |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | other (sin texto de licencia publicado en la model card) |
| Formato de pesos | safetensors (PEFT, librería peft) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un modelo base transformer de la familia Qwen 3.5 (4B parámetros). Los módulos entrenables incluyen proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) además de proyecciones internas específicas de la arquitectura Qwen 3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que indica que la adaptación cubre tanto el bloque de atención como componentes lineales adicionales de la familia.

El entrenamiento fue SFT puro, sin RLHF ni DPO documentados. Se usaron 909 filas de datos en formato de chat con distribución: matemáticas 76%, código 21%, ciencia 3%. Hiperparámetros destacados: 4 épocas, LR 1e-4 con scheduler coseno, warmup 0,05, weight decay 0,01, `train_on_inputs=false` y evaluación cada 5 pasos (`n_evals: 5`). Los pesos LoRA se mantienen como máster en FP32 y se exportan directamente en FP32, sin cuantizar.

## Capacidades

- Generación de texto y razonamiento potenciado en matemáticas (dominio principal, 76% de los datos).
- Generación y edición de código (21% de los datos).
- Tareas científicas básicas (3% de los datos), con menor refuerzo.
- Conversación multi-turno en formato chat (el entrenamiento usa `data_format: chat` y `train_on_inputs=false`).
- Hereda las capacidades del modelo base Qwen3.5-4B (tool calling, agentes, multilingüismo y demás) sin modificaciones del autor, aunque no se documentan en la model card específica.
- Fusión rápida con el modelo base mediante `merge_and_unload` para inferencia sin overhead LoRA.

## Casos de uso

- Resolución de problemas matemáticos paso a paso: el adaptador refuerza el razonamiento numérico del base; útil en tutores o generadores de ejercicios resueltos con temperatura controlada (la model card sugiere `temperature=0.6`).
- Asistente de código en notebooks y entornos interactivos: los 21% de datos de código favorecen respuestas idiomáticas en Python y tareas de depuración sencilla.
- Generación de explicaciones técnicas para documentación interna: combina el refuerzo matemático y de código con la fluidez del modelo base Qwen3.5-4B.
- Prototipos de pipelines de evaluación científica: el modelo puede servir como línea base experimental frente al Qwen3.5-4B sin adaptar en benchmarks internos de dominio.
- Aplicaciones educativas STEM en local: al ser un adaptador de 0,3 GB sobre un base de 4B, cabe en GPU de consumo y es viable para despliegues personales o de aula.
- Integración en pruebas A/B de fine-tuning: útil como ejemplo de config AutoScientist para reproducir el pipeline SFT con cualquier otro modelo base.
- Chatbots especializados con escope científico-matemático: se beneficia del formato chat y del sesgo de dominio, aunque con moderación por el reducido porcentaje de datos científicos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona evaluaciones sobre un conjunto de test *in-distribution* y un test de dominio más amplio, y enlaza una figura `win-rates.png`, pero no se proporcionan cifras concretas (MMLU, GSM8K, HumanEval, etc.) ni modelos de comparación.

## Requisitos de hardware

- VRAM estimada: adaptador de 0,3 GB en FP32; el modelo base de 4B en BF16 requiere aproximadamente 8–9 GB de VRAM para inferencia, y unos 5–6 GB si se cuantiza a 4-bit.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o A10G si se sirve en batch con vLLM o TGI.
- GPU de consumo: cabe en RTX 4090 (24 GB) sobrado en BF16; también en RTX 3090/4080 (16 GB) e incluso en GPUs de 8 GB si se cuantiza el base a 4-bit o 5-bit.
- Opciones de despliegue: `transformers` + `peft` (como en el ejemplo de la model card, fusionando con `merge_and_unload`), vLLM (previa fusión del adaptador), TGI y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles; dependerán del modelo base y del backend.
- Dependencias declaradas: `torch`, `transformers`, `peft`, `accelerate`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| adaption_lean_science_v4 (este) | LoRA sobre Qwen3.5-4B | 4B + adaptador r=32 | No disponible | other | SFT sobre 909 filas (math 76%, code 21%, science 3%) |
| Qwen/Qwen3.5-4B (base) | Transformer denso | 4B | No disponible | No disponible | Modelo base sin refuerzo de dominio |
| Otros adaptadores LoRA PEFT sobre Qwen3.5-4B | LoRA PEFT | 4B + adaptador | No disponible | Variable | No disponibles datos comparativos |

No se dispone de benchmarks públicos que permitan comparar el rendimiento de este adaptador con el del modelo base u otros adaptadores.

## Limitaciones y advertencias

- Evaluación no publicada en cifras: la model card solo muestra gráficas (`training-metrics.png`, `win-rates.png`) sin valores numéricos, por lo que no es posible verificar la mejora real sobre el modelo base.
- Conjunto de entrenamiento muy pequeño (909 filas): alto riesgo de sobreajuste al dominio y escasa generalización fuera de matemáticas y código.
- Cobertura científica marginal (3%): las tareas de ciencia no están realmente reforzadas pese al nombre del adaptador.
- Sin información sobre idiomas: todo lo relativo a multilingüismo depende del modelo base, no del adaptador.
- Licencia "other" sin texto adjunto: uso comercial incierto; conviene consultar la licencia del modelo base Qwen3.5-4B antes de producción.
- Riesgo de alucinación heredado del base, que en razonamiento matemático y científico es especialmente sensible.
- Dependencia estricta del modelo base Qwen/Qwen3.5-4B: cargar el adaptador sobre otra variante puede producir degradaciones silenciosas.
- Repo recién publicado (0 descargas, 0 likes) sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Cheezzyboii/adaption_lean_science_v4
- AutoScientist / Adaption Labs: https://adaptionlabs.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
