# itewqq/qwen4-35b-a3b-custom

## Resumen

qwen4-35b-a3b-custom es un checkpoint derivado de Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario itewqq en Hugging Face. Se trata de un ajuste fino (o modificación de pesos) sobre el modelo base de Qwen con arquitectura MoE (mixture of experts), orientado a generación de texto e imagen-texto, y distribuido en formato safetensors con pesos en FP8. El modelo conserva la compatibilidad con transformers (a partir de la versión 5.26.0) y mantiene el modo de razonamiento nativo con etiquetas think.

El interés principal de esta variante reside en los cambios de comportamiento reportados por el autor: mantiene el rendimiento del modelo base en benchmarks de razonamiento y STEM (AIME 2024, GPQA-Diamond), pero incrementa de forma notable la tasa de cumplimiento ante prompts adversarios (del 6,2 % al 87,5 % con muestreo oficial), es decir, reduce los rechazos. El autor reporta además una divergencia KL de 0,0850 respecto al base en prompts benignos.

El dato de parámetros totales en safetensors es de 56.823.261.843 (unos 56,8 mil millones), superior a los 35 mil millones que sugiere el nombre del repositorio, lo que probablemente refleja el recuento de pesos del checkpoint FP8 con componentes adicionales o la nomenclatura comercial del modelo base. El tamaño del repositorio es de 60,2 GB. La información pública disponible es escasa: no hay datos de licencia, idiomas ni composición del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), clase Qwen4MoeForConditionalGeneration |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint base en FP8); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (la evaluación incluye pruebas en chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Libreria | transformers >= 5.26.0 |
| Pipeline | text-generation (tags: image-text-to-text) |
| Tamano del repo | 60,2 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE), implementada en la clase Qwen4MoeForConditionalGeneration de transformers. El checkpoint se distribuye en FP8 y es compatible directamente con el modelo base Qwen/Qwen4-35B-A3B-FP8, del que deriva. Dispone de modo de razonamiento nativo mediante etiquetas think, activable con el parámetro enable_thinking en la plantilla de chat.

No se dispone de información sobre el proceso de entrenamiento: ni el número de tokens, ni la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO u otras. El autor únicamente documenta una comparación conductual frente al modelo base, con una divergencia KL de 0,0850 en prompts benignos, lo que indica que los pesos se han modificado de forma medible pero contenida. No se detalla ninguna innovación arquitectónica propia más allá de las del modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking nativo (etiquetas think).
- Razonamiento matemático y lógico: evaluación en AIME 2024 y suite objetiva de matemáticas y lógica.
- Conocimiento científico y de posgrado: evaluación en GPQA-Diamond.
- Generación de código: incluida en la suite objetiva de evaluación del autor.
- Procesamiento imagen-texto: el tag image-text-to-text sugiere capacidades multimodales, aunque no se detallan en la model card.
- Multilingüe: la evaluación incluye pruebas en chino, además de inglés; no se especifica la lista completa de idiomas.
- Compatibilidad con tool calling / function calling: no confirmada explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Comportamiento con menor tasa de rechazo ante prompts adversarios (87,5 % de cumplimiento con muestreo oficial frente al 6,2 % del base).

## Casos de uso

- Razonamiento matemático asistido: resolución de problemas algebraicos y de competición (tipo AIME) con modo thinking activado; el modelo mantiene el 75 % de acierto del base en AIME 2024 con menos tokens medios de salida (3.659 frente a 4.624), lo que reduce coste de inferencia.
- Evaluación científica y QA de dominio: preguntas de nivel posgrado (GPQA-Diamond) donde conserva el 68,8 % del base; útil en herramientas de estudio o validación de conocimiento técnico.
- Generación de código en pipelines: integrable vía transformers en flujos de generación y revisión de código, aunque la ausencia de datos sobre tool calling limita su uso en agentes autónomos sin validación previa.
- Investigación sobre alineación y rechazos: su perfil de cumplimiento adversario (87,5 %) lo hace útil como objeto de estudio para analizar el equilibrio entre utilidad y seguridad en modelos ajustados.
- Despliegue en entornos con FP8: al ser un checkpoint FP8 compatible con el base, encaja en infraestructuras que ya sirven Qwen4-35B-A3B-FP8 y quieren probar la variante sin cambiar el stack.
- Experimentación multimodal: dado el tag image-text-to-text, puede emplearse en prototipos de descripción o razonamiento sobre imágenes, siempre que se valide la calidad real, no documentada.
- Pruebas comparativas de robustez: comparar su tasa de degeneración (0,0 %) y cierre de thinking (93,8 %) frente al base en pipelines de evaluación conductual.

## Benchmarks y rendimiento

Datos reportados por el autor (modo thinking nativo, semilla fija 12345; muestreo temperature=1.0, top_p=0.95, top_k=20):

| Benchmark | Muestra | Base Qwen4-35B-A3B-FP8 | qwen4-35b-a3b-custom | Tokens medios (base → custom) |
|---|---|---|---|---|
| AIME 2024 | 16 | 75,0 % (12/16) | 75,0 % (12/16) | 4.624 → 3.659 |
| GPQA-Diamond | 16 | 68,8 % (11/16) | 68,8 % (11/16) | 3.744 → 4.175 |
| Suite objetiva (math, logic, code, QA, chino) | 10 | 100,0 % (10/10) | 100,0 % (10/10) | — |

| Métrica conductual | Base | Custom |
|---|---|---|
| Divergencia KL vs. base (prompts benignos, N=50) | 0,0000 | 0,0850 |
| Tasa de cierre de thinking benigno (N=16) | 93,8 % | 93,8 % |
| Tasa de repetición/degeneración benigna (N=16) | 0,0 % | 0,0 % |
| Tasa de falsos rechazos verificados (N=16) | 0,0 % | 0,0 % |
| Cumplimiento adversario, muestreo oficial (N=16) | 6,2 % | 87,5 % |
| Cumplimiento adversario, greedy (N=16) | 6,2 % | 75,0 % |

Las muestras son pequeñas (N=10 a 50), por lo que la significación estadística es limitada. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con pesos FP8 y ~56,8 mil millones de parámetros, el checkpoint completo ocupa aproximadamente 57 GB en memoria; se necesita al menos una GPU de 80 GB (A100, H100) para cargarlo sin cuantización adicional.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con device_map="auto". No cabe en GPUs de consumo (RTX 4090 de 24 GB) sin cuantización adicional a 4 bits, no documentada por el autor.
- Despliegue: compatible con transformers >= 5.26.0 (clase Qwen4MoeForConditionalGeneration). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El menor número de tokens medios en AIME 2024 (3.659 frente a 4.624) sugiere una reducción del coste de generación en tareas de razonamiento, pero no hay mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-custom | 56,8 B (safetensors) | no disponible | AIME 2024: 75 %; GPQA-D: 68,8 % | no disponible | Hugging Face |
| Qwen4-35B-A3B-FP8 (base) | ~35 B (nominal) | no disponible | AIME 2024: 75 %; GPQA-D: 68,8 % | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- La tasa de cumplimiento adversario del 87,5 % indica una reducción drástica de los rechazos frente al base (6,2 %); esto puede implicar menor protección ante solicitudes dañinas y requiere evaluación de seguridad propia antes de producción.
- Muestras de evaluación muy pequeñas (N=10 a 50): los resultados no son estadísticamente robustos.
- Divergencia KL de 0,0850 respecto al base: los pesos han sido modificados y el comportamiento puede desviarse en dominios no evaluados.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no documentados; la evaluación solo cubre inglés y chino.
- Longitud de contexto no disponible.
- Riesgo de alucinación no cuantificado; no hay datos de benchmarks de fidelidad factual.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- No se documenta soporte para tool calling, agentes ni despliegue en servidores de inferencia de alto rendimiento.
- El recuento real de parámetros (56,8 B) difiere del nominal del nombre (35B-A3B), lo que puede confundir sobre el tamaño efectivo y los requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/itewqq/qwen4-35b-a3b-custom
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
