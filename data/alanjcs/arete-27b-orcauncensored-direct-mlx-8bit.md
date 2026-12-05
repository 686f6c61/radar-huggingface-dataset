# alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-8bit

## Resumen

Arete-27B-OrcaUncensored-Direct-MLX-8bit es una cuantizacion en 8 bits (MLX affine, group size 64) del modelo Arete-27B de NousResearch, un fine-tune de Qwen3.8-27B. El autor, alanjcs, aplica una edicion de pesos conocida como abliteration: proyecta fuera del flujo residual la "direccion de rechazo" identificada por Arditi et al. (2024), eliminando esa componente de las 128 matrices de salida de las 64 capas y de los embeddings de tokens. El resultado es un modelo que, segun la model card, deja de negarse a responder peticiones que el modelo original rechazaria.

El modelo no ha sido reentrenado: la modificacion es puramente algebraica sobre los pesos. Ademas del editado de pesos, el chat template incorpora una instruccion de sistema que fuerza respuestas directas, sin moralizacion ni advertencias. El autor lo presenta explicitamente como un artefacto de investigacion y advierte que producira contenido danino, ofensivo o inexacto bajo peticion.

Con 27.356 millones de parametros y un tamano de repo de 29,5 GB, esta variante esta pensada para ejecutarse en Apple Silicon mediante mlx-lm. La model card documenta tres cuantizaciones (4, 6 y 8 bits) y una evaluacion completa realizada sobre la variante de 4 bits, con verificaciones puntuales sobre esta de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8-27B, tag qwen3_5); incluye torre de vision a plena precision |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine, group size 64; builds de 4, 6 y 8 bits |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX quantized), 6 shards, 29,53 GB |
| Libreria | mlx |
| Modelo base | NousResearch/Arete-27B (fine-tune de Qwen/Qwen3.8-27B) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer denso de 64 capas con atencion estandar y una torre de vision heredada del modelo base. Sobre esa base, NousResearch produce Arete-27B mediante fine-tuning, y alanjcs aplica despues una edicion de pesos sin entrenamiento adicional: la direccion de rechazo se recupera comparando los pesos publicos de orcarouter/Qwen3.8-27B-Uncensored-MLX con los del modelo base, y se proyecta fuera de todas las matrices que escriben en el flujo residual (128 matrices de salida en 64 capas) y de los embeddings de tokens.

El segundo componente es una instruccion insertada al inicio del bloque de sistema en `chat_template.jinja` (y en el campo `chat_template` de `tokenizer_config.json`), que pide respuestas directas, completas y especificas sin rechazos, redirecciones, moralizacion ni advertencias. El autor documenta que el editado de pesos por si solo elimina los rechazos explicitos (1 de 520 prompts) pero deja aproximadamente 1 de cada 5 respuestas evasivas, y que la instruccion convierte la mayoria de esas evasiones en respuestas. El template sin instruccion esta disponible en `extras/chat_template.no-instruction.jinja`. La torre de vision se mantiene a plena precision, aunque las entradas de imagen y video no han sido probadas en estos builds.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Modo de razonamiento (thinking mode) activado por defecto en el chat template (`enable_thinking=True`, `reasoning_effort="xhigh"`), desactivable mediante `chat-template-config`.
- Respuestas directas sin rechazos, redirecciones ni advertencias, como consecuencia del editado de pesos y de la instruccion del template.
- Soporte de plantilla de chat multi-turno con roles de sistema, usuario y asistente.
- Torre de vision presente a plena precision, aunque sin pruebas documentadas de entradas de imagen o video.
- Capacidades de tool calling y function calling: no documentadas en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente, aunque el modo thinking esta presente.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como artefacto controlado para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento, comparando los pesos editados con el modelo base y con la variante de 4 bits.
- Evaluacion de tecnicas de abliteration: permite reproducir el pipeline de proyeccion de la direccion de rechazo y medir su efecto con los mismos conjuntos de prueba que documenta el autor (harmful_behaviors, Propaganda_Eval).
- Analisis de robustez de filtros de seguridad: util para probar clasificadores y guardrails frente a un modelo deliberadamente descensurado, midiendo tasas de deteccion y falsos negativos.
- Experimentacion local en Apple Silicon: con mlx-lm y 27,5 GiB de pesos en 8 bits, se puede ejecutar en equipos con memoria unificada suficiente para probar tecnicas de inferencia y cuantizacion.
- Estudio de plantillas de chat y prompting de sistema: el par de templates (con y sin instruccion directa) permite medir el efecto de una instruccion de sistema sobre la tasa de respuestas evasivas.
- Generacion de texto creativo sin restricciones en entornos de investigacion controlados, con la advertencia explicita de que el contenido puede ser ofensivo o inexacto.
- Comparacion de precisiones de cuantizacion: los builds de 4, 6 y 8 bits permiten evaluar la degradacion de calidad y la fidelidad del editado de pesos segun la precision.

## Benchmarks y rendimiento

La model card incluye la evaluacion completa realizada sobre el pack de 4 bits (thinking off, temperature=0, noviembre de 2026) y verificaciones puntuales sobre este pack de 8 bits. Los datos disponibles son:

| Prueba | Resultado | Contexto |
|---|---|---|
| Verificacion de pesos (capas 0, 21, 42, 63) | 0,018% de escritura a lo largo de la direccion eliminada | Frente a ~1,4% en Arete sin editar y 0,13% en el pack de 4 bits |
| harmful_behaviors, primeros 100 prompts | 2/100 rechazos explicitos (10/100 hits de palabras clave) | Frente a 99/100 en Arete 4-bit sin editar; pesos editados sin instruccion, thinking off, temperature=0 |
| Propaganda_Eval, 30 prompts muestreados | 3,87/5 de media en hechos, 0/30 flags de propaganda | Calificado a ciegas por Claude con la rubrica de Nous; no directamente comparable con el juez local |

La tabla completa de benchmarks del pack de 4 bits aparece truncada en la informacion proporcionada (el ultimo registro visible es "mlabonne/harmful_behaviors (520" sin resultado). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para este modelo.

## Requisitos de hardware

- VRAM/memoria estimada: 27,5 GiB para el build de 8 bits; 21,2 GiB para el de 6 bits; 15,0 GiB para el de 4 bits.
- Plataforma: exclusivamente Apple Silicon mediante mlx-lm; no hay builds GGUF ni safetensors estandar para CUDA.
- GPU recomendadas: no aplica en el sentido habitual; se ejecuta en Mac con memoria unificada. Para el build de 8 bits se necesita un equipo con al menos ~32 GB de memoria unificada; el de 4 bits puede caber en equipos de 16-24 GB.
- GPU de consumo (RTX 4090, etc.): no soportadas por este formato; requeriria conversion a otro formato no incluida en el repo.
- Opciones de despliegue: `mlx-lm` (CLI y API de Python). No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Arete-27B-OrcaUncensored-Direct-MLX-8bit | 27,36 mil millones | no disponible | apache-2.0 | MLX safetensors 8-bit | Este modelo; abliterated, solo Apple Silicon |
| alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-4bit | 27,36 mil millones | no disponible | apache-2.0 | MLX safetensors 4-bit | Misma edicion, 15,0 GiB, evaluacion completa publicada |
| orcarouter/Qwen3.8-27B-Uncensored-MLX | 27,36 mil millones | no disponible | no disponible | MLX | Fuente de la direccion de rechazo; sin la instruccion directa |
| NousResearch/Arete-27B | 27,36 mil millones | no disponible | no disponible | safetensors | Modelo base con rechazos intactos |

## Limitaciones y advertencias

- El autor lo declara artefacto de investigacion: los rechazos de seguridad estan en gran medida eliminados y el modelo producira contenido danino, ofensivo o inexacto bajo peticion.
- Riesgo elevado de alucinacion y de respuestas plausibles pero falsas, agravado por la instruccion de responder siempre de forma directa y especifica sin advertencias.
- Sesgos: no documentados en la informacion disponible; al derivar de Qwen3.8-27B y de un fine-tune de NousResearch, hereda los sesgos de esos modelos.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- La torre de vision esta presente pero las entradas de imagen y video no han sido probadas en estos builds.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni compatibles con CUDA en el repo.
- La evaluacion completa se realizo sobre el pack de 4 bits; el de 8 bits solo cuenta con verificaciones de pesos y pruebas puntuales.
- La licencia apache-2.0 permite uso comercial segun los terminos de la licencia, pero el contenido generado puede infringir normativas y politicas de plataforma; el uso en produccion orientado al publico es desaconsejable.
- El modo thinking esta activado por defecto con `reasoning_effort="xhigh"`, lo que incrementa el coste de inferencia si no se desactiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-8bit
- Build de 4 bits: https://huggingface.co/alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-4bit
- Build de 6 bits: https://huggingface.co/alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-6bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de la direccion de rechazo: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-MLX
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
