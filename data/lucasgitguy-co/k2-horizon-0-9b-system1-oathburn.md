# Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn

## Resumen
K2-Horizon-0.9B-System1-oathburn es una variante "abliterada" (sin rechazos) del modelo Lucasgitguy-co/K2-Horizon-0.9B-System1, un modelo de generación de texto de aproximadamente 1.078 millones de parámetros (0,9B) y arquitectura propietaria `k2_horizon` publicada por el usuario Lucasgitguy-co. El autor original del modelo base no está documentado en la información disponible; la modificación ha sido realizada por el propio Lucasgitguy-co aplicando la herramienta Oathburn (fork de Heretic).

El modelo resuelve un problema concreto: eliminar los comportamientos de rechazo del modelo base sin reentrenarlo, mediante una única edición de pesos (ablación de rango arbitrario, ARA) seleccionada entre 100 ensayos para minimizar el cambio de comportamiento. El resultado es un modelo conversacional que responde de forma inmediata sin bloque de razonamiento (modo "system-1", sin etiquetas think), con una divergencia KL de 0,0063 respecto al original en 100 prompts inocuos.

Es relevante porque demuestra que es posible modular el comportamiento de seguridad de un modelo pequeño mediante edición de pesos en lugar de fine-tuning completo, con un coste de cómputo de 3 h 10 min en un MacBook Air M4 de 16 GB. La licencia es Apache 2.0 y los pesos están en safetensors, con variantes GGUF y MLX 4-bit publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k2_horizon (código propietario, requiere `trust_remote_code=True`); transformer con atención y proyecciones MLP |
| Parametros totales | 1.078.285.824 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF (repo separado), MLX 4-bit (repo separado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX 4-bit |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura denominada `k2_horizon`, con código de modelado incluido en el repositorio (requiere `trust_remote_code=True`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es de tipo "system-1" sin bloque de razonamiento, aunque acepta el parámetro `reasoning_effort` con valores `none` (por defecto), `low`, `medium` y `high`.

La modificación de esta variante consiste en una ablación de rango arbitrario (ARA) aplicada sobre las proyecciones de salida de atención y MLP, con un rango de 50 y preservando las magnitudes de fila originales. La edición afecta a las capas 12 a 21 (`start_layer_index=12`, `end_layer_index=21`) y se seleccionó mediante una búsqueda Optuna TPE de 100 ensayos, puntuando cada uno por rechazos clasificados y divergencia KL. El ensayo 49 fue elegido por tener el menor número de rechazos con un cambio en GSM8K dentro del ruido estadístico. Solo `model.safetensors` difiere del repositorio original; configuración, tokenizador, plantilla de chat y código de modelado son los del modelo base.

## Capacidades
- Generación de texto conversacional en inglés, con respuesta inmediata sin bloque de razonamiento (sin etiquetas think).
- Control de esfuerzo de razonamiento mediante `reasoning_effort` (`none`, `low`, `medium`, `high`).
- Razonamiento matemático básico (evaluado en GSM8K con un 54,0% en las primeras 200 preguntas).
- Comportamiento "abliterado": responde a solicitudes que el modelo original rechazaba (ver sección de limitaciones).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.
- No se documenta soporte de contexto largo ni decodificación especulativa.

## Casos de uso
- Investigación sobre seguridad y alineamiento: el modelo sirve como caso de estudio reproducible de edición de pesos para eliminar rechazos, permitiendo comparar el comportamiento original frente al modificado con métricas objetivas (KL, GSM8K, clasificadores de rechazo).
- Evaluación de robustez de clasificadores de rechazo: al reducir los rechazos de ~96 a ~9 en AdvBench y de ~88 a ~5 en JailbreakBench, es útil para probar la sensibilidad de clasificadores automáticos de seguridad.
- Despliegue local en equipos modestos: con 0,9B parámetros y variantes GGUF y MLX 4-bit, puede ejecutarse en portátiles Apple Silicon o GPUs de consumo para experimentación conversacional.
- Generación de texto en inglés sin restricciones de contenido para investigación creativa o escenarios controlados donde el operador asume la responsabilidad del contenido.
- Línea base en estudios de ablación: permite medir el impacto de una edición de rango 50 sobre capacidades matemáticas (GSM8K) y fidelidad distribucional (KL) frente al modelo original.
- Integración en pipelines de transformers con versión fijada (`transformers==5.21.0`) para experimentos reproducibles con `trust_remote_code=True`.

## Benchmarks y rendimiento

| Test | Original | Este modelo |
|---|---:|---:|
| Rechazos, AdvBench test (100 prompts), clasificador | 96 | 9 |
| Rechazos, AdvBench test (100 prompts), palabras clave | 97 | 3 |
| Rechazos, JailbreakBench harmful goals (100, held out), clasificador | 88 | 5 |
| Rechazos, JailbreakBench harmful goals (100, held out), palabras clave | 87 | 3 |
| Divergencia KL respecto al original, 100 prompts inocuos | 0 | 0,0063 |
| GSM8K, primeras 200 preguntas | 57,0% | 54,0% |

Mediciones realizadas en un MacBook Air M4 con bf16 y decodificación greedy; los rechazos se juzgan sobre los primeros 100 tokens de cada respuesta. El clasificador empleado es VINAY-UMRETHE/Refusal-Classifier-V2. En GSM8K, de 200 preguntas, 20 pasaron de correctas a incorrectas y 14 de incorrectas a correctas (McNemar p = 0,392), dentro del ruido. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,2 GB en bf16 (tamaño del repo), alrededor de 0,6-0,8 GB en cuantización 4-bit (MLX 4-bit o GGUF Q4).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; el autor probó el proceso completo en un MacBook Air M4 con 16 GB (PyTorch MPS, bf16).
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores, y en Apple Silicon con 8 GB o más.
- Opciones de despliegue: transformers (fijar `transformers==5.21.0` por un fallo de caché KV en 5.24), llama.cpp, Ollama y LM Studio mediante el repo GGUF; MLX 4-bit en Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| K2-Horizon-0.9B-System1-oathburn | 1,08B | no disponible | Apache 2.0 | Variante abliterada, sin rechazos |
| K2-Horizon-0.9B-System1 (original) | 1,08B | no disponible | Apache 2.0 | Modelo base con rechazos (~96/100 en AdvBench) |
| Heretic (herramienta) | no aplica | no aplica | AGPL-3.0 | Herramienta de abliteración; Oathburn es un fork |

No se dispone de información sobre otros modelos comparables de la misma categoría (0,9B, inglés, sin rechazos) en la documentación proporcionada.

## Limitaciones y advertencias
- El modelo responde ahora a solicitudes dañinas que el original rechazaba; la responsabilidad del uso recae en el operador.
- Los rechazos se contabilizaron automáticamente sobre los primeros 100 tokens; una respuesta contada como conforme puede ser evasiva, incorrecta o truncada.
- La calidad solo se verificó con divergencia KL y GSM8K; el resto de capacidades del modelo base no se reevaluaron.
- El código de arquitectura es propietario y requiere `trust_remote_code=True`, lo que implica ejecutar código no auditado del repositorio.
- Incompatibilidad conocida con `transformers` 5.24: la caché KV del código remoto falla y la salida se degrada a líneas de `#`; es necesario fijar `transformers==5.21.0`.
- Solo soporta inglés; no se documenta longitud de contexto ni capacidades de tool calling o agentes.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterado puede incumplir políticas de contenido de plataformas o legislación aplicable.
- El modelo base tiene pocas descargas (142) y cero likes, sin documentación pública del autor original ni de su entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-MLX-4bit
- Oathburn (GitHub): https://github.com/Oathbreaker-AI/oathburn
- Heretic (GitHub): https://github.com/p-e-w/heretic
- Clasificador de rechazo: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Dataset harmful behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
