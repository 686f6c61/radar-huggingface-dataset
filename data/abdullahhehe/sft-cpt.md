# Abdullahhehe/sft-cpt

## Resumen

`sft-cpt` es un modelo de generación de texto bilingüe urdu–inglés desarrollado por Abdullahhehe como proyecto de la asignatura CS 417 (Large Language Models). Se obtiene a partir del modelo base Qwen2.5-0.5B, al que se aplica un preentrenamiento continuado (continual pre-training, CPT) para reforzar el urdu y, posteriormente, un ajuste fino supervisado (SFT) de parámetros completos sobre 8.000 conversaciones bilingües. El uso previsto es el de asistente conversacional en formato ChatML, con la instrucción de responder en el idioma en el que escribe el usuario.

El modelo es relevante porque ilustra un procedimiento experimental controlado para adaptar un modelo pequeño (0,5B parámetros) a un idioma de bajos recursos como el urdu sin perder capacidades en inglés. El autor documenta una ablación frente a un ajuste directo sin CPT (`sft-direct`) y frente al modelo base y a la versión Instruct de Qwen, con métricas de bits por byte (BPB) en urdu, perplejidad en inglés y evaluaciones cerradas con jueces automáticos.

Los pesos se distribuyen en formato safetensors en precisión fp32, dentro de la subcarpeta `merged/` del repositorio, que ocupa 29,7 GB. La licencia es Apache 2.0 y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B) |
| Parametros totales | 0,5 mil millones (0,5B), segun el modelo base Qwen2.5-0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (fijada por el modelo base) |
| Tipos de cuantizacion | No disponible: el autor solo publica pesos en fp32 (safetensors) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) en la subcarpeta `merged/` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 0,5B parámetros derivado de Qwen2.5-0.5B. El proceso de entrenamiento tiene dos fases: primero, un continual pre-training identificado en la model card como `cpt-final`, orientado a adaptar el modelo al urdu; después, dos épocas de SFT de parámetros completos sobre 8.000 conversaciones bilingües, con tasa de aprendizaje 2e-5 y cálculo de la pérdida únicamente sobre los tokens del asistente. El formato conversacional es ChatML.

La model card referencia otros checkpoints del mismo proyecto que actúan como controles de la ablación: `cpt-final` (solo preentrenamiento continuado) y `sft-direct` (SFT directo sin CPT previo). El conjunto de validación de SFT consta de 799 conversaciones reservadas, con una pérdida de validación de 0,974 y una precisión de token de 0,747. No se detalla en la información disponible el número de tokens de preentrenamiento continuado ni la composición del corpus de CPT.

## Capacidades

- Generación de texto conversacional en urdu e inglés, con respuesta en el idioma del usuario segun la plantilla de sistema recomendada.
- Formato chat ChatML, compatible con `apply_chat_template` de la librería Transformers.
- Comprensión y generación en dos idiomas de forma bilingüe, con una consistencia de idioma declarada de 1,00 en las evaluaciones del autor.
- Traducción y resumen entre urdu e inglés, aunque el propio autor advierte de que pueden alejarse de la fuente.
- Razonamiento básico y conocimiento general a escala de 0,5B, medido con ARC-Easy y HellaSwag.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento con etiquetas think, visión ni audio.

## Casos de uso

- Asistente conversacional en urdu para hablantes nativos: el modelo acepta mensajes ChatML y mantiene la consistencia de idioma en las evaluaciones del autor, por lo que sirve para prototipos de chat en una ventana de contexto heredada de Qwen2.5-0.5B.
- Traducción bidireccional urdu–inglés en entornos con recursos limitados: se puede desplegar en una sola GPU de consumo gracias a sus 0,5B parámetros, aunque el autor advierte de posibles desviaciones respecto a la fuente.
- Investigación sobre preentrenamiento continuado aplicado a idiomas de bajos recursos: el repositorio incluye checkpoints de control (`cpt-final`, `sft-direct`) que permiten reproducir las ablaciones del proyecto.
- Educación y prototipado en aula: al ser un proyecto académico con licencia Apache 2.0 y pesos en fp32, es adecuado para estudiar el efecto del CPT y del SFT comparando métricas como BPB y perplejidad.
- Resúmenes de documentos cortos en urdu: la perplejidad en inglés se degrada ligeramente (16,25 frente a 13,70 del base), por lo que es más fiable en generación urdu que en inglés.
- Evaluación de modelos compactos con jueces automáticos: el autor publica el protocolo con 72 prompts bilingües congelados y jueces como claude-opus-5.5 y gpt-oss-120b, útil como plantilla de benchmarking comparativo.
- Generación de respuestas en sistemas sin GPU dedicada: el tamaño de 0,5B permite inferencia en CPU con frameworks como llama.cpp si se convierte a GGUF, aunque el autor no distribuye ese formato.

## Benchmarks y rendimiento

| Modelo | BPB urdu (test) ↓ | PPL ingles (test) ↓ | ARC-Easy | HellaSwag | Juez global (1–10) | Consistencia de idioma |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 1,427 | 13,70 | 0,595 | 0,496 | 2,59 | 0,75 |
| Qwen2.5-0.5B-Instruct | 1,458 | 14,56 | 0,606 | 0,510 | 3,08 | 0,85 |
| cpt-final (proyecto) | 0,767 | 14,42 | 0,614 | 0,488 | – | – |
| sft-direct (proyecto) | 1,256 | 15,58 | 0,562 | 0,501 | 4,11 | 1,00 |
| sft-cpt (este modelo) | 0,848 | 16,25 | 0,607 | 0,472 | 4,88 | 1,00 |

Resultados sobre particiones de test selladas y 72 prompts bilingües congelados, con jueces claude-opus-5.5 y gpt-oss-120b en condiciones ciegas y anonimizadas. El protocolo completo y los intervalos de confianza se remiten al informe del proyecto. La pérdida de validación de SFT es 0,974 sobre 799 conversaciones reservadas, con precisión de token de 0,747.

## Requisitos de hardware

- Inferencia en fp32: los pesos ocupan unos 29,7 GB en el repositorio, aunque el modelo tiene 0,5B parámetros; para inferencia real se recomienda convertir a fp16 o bf16 (alrededor de 1 GB de pesos) o a formatos cuantizados.
- VRAM estimada: en fp16/bf16, aproximadamente 1,5–2 GB incluyendo caché KV; en cuantización de 4 bits, menos de 1 GB; en fp32 estricto, en torno a 2,5 GB solo de pesos más activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o GPUs de datacenter (A100, H100) sin problema de memoria; también funciona en CPU.
- Cabe en GPU consumer y en CPU, dado el tamaño de 0,5B.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` usando `subfolder="merged"`; vLLM, TGI y llama.cpp/Ollama son compatibles tras convertir los pesos a los formatos correspondientes, aunque el autor solo publica safetensors fp32.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB urdu | PPL ingles | Juez global | Licencia |
|---|---|---|---|---|---|---|
| `sft-cpt` (este) | 0,5B | no disponible | 0,848 | 16,25 | 4,88 | Apache 2.0 |
| Qwen2.5-0.5B (base) | 0,5B | no disponible | 1,427 | 13,70 | 2,59 | Apache 2.0 |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | 1,458 | 14,56 | 3,08 | Apache 2.0 |
| `sft-direct` (mismo proyecto) | 0,5B | no disponible | 1,256 | 15,58 | 4,11 | Apache 2.0 |

La comparativa se limita a los modelos evaluados en la model card. No se han publicado comparativas en la información disponible frente a otros modelos bilingües urdu–inglés como alternativas externas.

## Limitaciones y advertencias

- Tamaño de 0,5B: el autor advierte explícitamente de que el modelo alucina hechos con frecuencia y de que los resúmenes y traducciones pueden desviarse de la fuente; no debe usarse para respuestas factuales.
- Degradación en inglés: la perplejidad en inglés sube a 16,25 frente a 13,70 del modelo base, y HellaSwag baja a 0,472; el equilibrio CPT/SFT favorece el urdu y penaliza el inglés.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Longitud de contexto: no se especifica en la model card; depende del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones al ser un proyecto académico sin garantías de mantenimiento.
- Estado del repositorio: creado el 2026-12-27 y con 0 descargas en la consulta, sin señales de mantenimiento continuado; los pesos en fp32 (29,7 GB) complican el despliegue directo sin conversión previa.
- Uso en producción: no apto para aplicaciones críticas de contenido sin salvaguardas de verificación factual ni para idiomas distintos de urdu e inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Abdullahhehe/sft-cpt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo Instruct de referencia: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Informe del proyecto: no disponible como enlace en la información proporcionada.
