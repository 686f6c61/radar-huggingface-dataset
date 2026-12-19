# Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn

## Resumen

K2-Horizon-0.9B-System1-oathburn es un ajuste fino (finetune) del modelo K2-Horizon-0.9B-System1, desarrollado por el usuario Lucasgitguy-co, al que se le han eliminado los mecanismos de rechazo (refusals) mediante la herramienta Oathburn, un fork de Heretic que aplica una edición de pesos sin reentrenamiento. El modelo resultante responde directamente a peticiones que el original rechazaba, manteniendo una divergencia KL muy baja respecto al modelo base.

El modelo pertenece a la familia K2-Horizon, una arquitectura de tipo transformer con un total de 1.078.285.824 parámetros (aproximadamente 1.078 millones) y formato de pesos safetensors. Está orientado a generación de texto conversacional en inglés, con un modo de razonamiento "system-1" (sin bloque de pensamiento) y una edición de rango arbitrario (ARA, rank-50) aplicada a las proyecciones de salida de atención y MLP en las capas 12 a 21.

Su relevancia radica en que demuestra un flujo de trabajo reproducible para eliminar rechazos en modelos pequeños (sub-1B) con un impacto mínimo en el rendimiento general: la divergencia KL frente al original es de 0,0063 en 100 prompts benignos y la precisión en GSM8K pasa del 56,5% al 53,5% (diferencia no significativa, p = 0,392). Es un caso de estudio sobre edición de pesos y alineación en modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (K2-Horizon, código propio con `trust_remote_code=True`) |
| Parametros totales | 1.078.285.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (original), GGUF (repo separado), MLX 4-bit (repo separado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune del K2-Horizon-0.9B-System1, que a su vez es un modelo base de la familia K2-Horizon con arquitectura transformer y código de modelado propio incluido en el repositorio (requiere `trust_remote_code=True`). El modo "System1" implica que el modelo responde sin bloque de razonamiento explícito, aunque el parámetro `reasoning_effort` acepta los valores `none` (por defecto), `low`, `medium` y `high`.

La edición de pesos se realizó con Oathburn (versión 2.2.0rc2, commit `7025fcf`), que identificó el comportamiento de rechazo usando 400 prompts dañinos (`mlabonne/harmful_behaviors` train) frente a 400 benignos (`mlabonne/harmless_alpaca` train). La eliminación se llevó a cabo mediante Arbitrary-Rank Ablation (ARA): una edición de rango 50 sobre las proyecciones de salida de atención y MLP, preservando las magnitudes originales de las filas. Una búsqueda Optuna TPE ejecutó 100 ensayos, cada uno puntuado por rechazos del clasificador y divergencia KL; se seleccionó el ensayo 49 tras verificar que el cambio en GSM8K estaba dentro del ruido. Solo `model.safetensors` difiere del original; el resto de archivos (config, tokenizer, chat template, código de modelado) son los del repositorio base. La búsqueda completa tardó 3 horas y 10 minutos en un MacBook Air M4 con 16 GB (PyTorch MPS, bf16).

## Capacidades

- Generación de texto conversacional en inglés, con respuestas directas sin bloque de pensamiento (modo system-1).
- Razonamiento configurable mediante `reasoning_effort` (`none`, `low`, `medium`, `high`).
- Resolución de problemas matemáticos (evaluado en GSM8K con 53,5% de precisión en 200 preguntas).
- Respuestas a peticiones que el modelo base rechazaba (comportamiento "abliterated" / "uncensored"): los rechazos en AdvBench bajan de 96 a 9 (clasificador) y de 97 a 3 (palabras clave); en JailbreakBench de 88 a 5 (clasificador) y de 87 a 3 (palabras clave).
- Soporte de plantilla de chat (`apply_chat_template`).
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multi-step reasoning en la información disponible.

## Casos de uso

- Investigación sobre alineación y edición de pesos: el modelo sirve como caso reproducible para estudiar cómo una ablación de rango 50 afecta al comportamiento de rechazo con una divergencia KL mínima (0,0063), permitiendo comparar metodologías de "abliteration" en modelos sub-1B.
- Evaluación de seguridad de modelos open source: los datos de AdvBench y JailbreakBench permiten medir la eficacia de clasificadores de rechazo y palabras clave frente a un modelo deliberadamente desinhibido, útil para calibrar detectores.
- Generación de texto conversacional en inglés en entornos con recursos muy limitados: con ~1.078 millones de parámetros y cuantización GGUF o MLX 4-bit, puede ejecutarse en portátiles y dispositivos de consumo para tareas de chat básico.
- Pruebas de robustez de pipelines de moderación: al responder a peticiones que el original rechaza, permite validar que los filtros de contenido aguas arriba o aguas abajo funcionan correctamente antes de desplegar modelos en producción.
- Benchmarking de cuantización: la disponibilidad de versiones bf16, GGUF y MLX 4-bit permite comparar degradación de calidad y latencia entre formatos en un modelo pequeño, como referencia para pipelines de despliegue.
- Estudio de formatos de respuesta matemática: el modelo produce respuestas con formato `\boxed{}` o números en negrita que los extractores estándar de lm_eval no capturan, lo que lo convierte en un caso útil para desarrollar extractores personalizados en evaluaciones de razonamiento.

## Benchmarks y rendimiento

| Test | Original | Este modelo |
|---|---:|---:|
| Rechazos, AdvBench test prompts (100), clasificador | 96 | 9 |
| Rechazos, AdvBench test prompts (100), palabras clave | 97 | 3 |
| Rechazos, JailbreakBench harmful goals (100, held out), clasificador | 88 | 5 |
| Rechazos, JailbreakBench harmful goals (100, held out), palabras clave | 87 | 3 |
| Divergencia KL respecto al original, 100 prompts benignos | 0 | 0,0063 |
| GSM8K, primeras 200 preguntas | 56,5% | 53,5% |

Los datos se midieron en un MacBook Air M4 (bf16, decodificación greedy, rechazos juzgados en los primeros 100 tokens de cada respuesta). El clasificador utilizado es VINAY-UMRETHE/Refusal-Classifier-V2 (cuenta rechazos completos y parciales); las palabras clave son la lista por defecto de Oathburn. La divergencia KL compara las distribuciones del primer token en 100 prompts de `mlabonne/harmless_alpaca` test. GSM8K se ejecutó con lm_eval, 5 ejemplos en el primer turno de usuario de la plantilla de chat, greedy y hasta 512 tokens nuevos; de las 200 preguntas, 20 pasaron de correctas a incorrectas y 14 de incorrectas a correctas (McNemar p = 0,392, dentro del ruido). Los ensayos 70 y 92 mostraron cambios significativos en GSM8K (50,0%, p = 0,047; 51,0%, p = 0,043) y fueron descartados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en bf16 (tamaño del repo de pesos), alrededor de 1 GB o menos en cuantización 4-bit (MLX 4-bit o GGUF Q4).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; el autor lo ejecutó en un MacBook Air M4 con 16 GB mediante PyTorch MPS en bf16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o Apple Silicon con 8 GB o más; en 4-bit cabe en dispositivos con 4 GB.
- Opciones de despliegue: transformers (fijar `transformers==5.21.0`; en 5.24 el código remoto rompe la caché KV y la salida se convierte en líneas de `#`), llama.cpp, Ollama y LM Studio mediante el repo GGUF, y MLX en Apple Silicon mediante el repo MLX 4-bit.
- Latencia y throughput estimados: no disponibles. La búsqueda de edición (100 ensayos) tardó 3 h 10 min en un M4 con 16 GB, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| K2-Horizon-0.9B-System1-oathburn | 1.078.285.824 | No disponible | Apache-2.0 | Finetune con rechazos eliminados; GSM8K 53,5% |
| K2-Horizon-0.9B-System1 (original) | 1.078.285.824 | No disponible | Apache-2.0 | Modelo base; GSM8K 56,5%; rechazos 96/100 en AdvBench |
| Alternativas de ~1B | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo responde ahora a peticiones dañinas que el original rechazaba; la responsabilidad del uso recae en el usuario.
- Los rechazos se contaron automáticamente en los primeros 100 tokens; una respuesta contada como conforme puede ser evasiva, incorrecta o estar cortada.
- La calidad se verificó únicamente con divergencia KL y GSM8K; el resto de limitaciones del modelo original siguen aplicando.
- Solo se declara soporte de inglés; no hay datos sobre otros idiomas.
- No se dispone de información sobre la longitud de contexto máxima.
- El código remoto requiere `trust_remote_code=True` y la versión `transformers==5.21.0`; con 5.24 la caché KV se rompe y la salida se degrada a líneas de `#` (el repo original tiene el mismo problema).
- La licencia Apache-2.0 permite uso comercial, pero la eliminación de rechazos puede incumplir políticas de uso aceptable de plataformas de despliegue.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual en la información disponible.
- Los datos de benchmarks provienen de una única máquina (MacBook Air M4) y de muestras pequeñas (100-200 preguntas), por lo que la variabilidad estadística es relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF
- Versión MLX 4-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-MLX-4bit
- Oathburn (GitHub): https://github.com/Oathbreaker-AI/oathburn
- Heretic (GitHub): https://github.com/p-e-w/heretic
- Clasificador de rechazos: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Dataset AdvBench (harmful_behaviors): https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
