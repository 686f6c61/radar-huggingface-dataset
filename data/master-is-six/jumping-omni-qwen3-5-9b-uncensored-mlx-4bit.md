# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo multimodal Jumping-Omni-Qwen3.5-9B-Uncensored, desarrollado por el usuario master-is-six a partir del modelo base Qwen/Qwen3.5-9B. Se distribuye como un modelo de imagen-texto a texto (image-text-to-text) orientado a vision y lenguaje, con capacidad de conversacion multimodal y un proceso de "abliteration" que elimina los mecanismos de rechazo del modelo original.

El modelo resuelve dos problemas concretos: por un lado, permite ejecutar un VLM de aproximadamente 9.400 millones de parametros en equipos Apple Silicon con 16 GB o mas de memoria unificada, gracias a la cuantizacion 4-bit con grupo de 64 y pesos de 5,54 GiB en dos shards; por otro, ofrece un comportamiento "uncensored" con dos modos de operacion (respuesta directa y modo de razonamiento) que, segun el autor, presenta tasas de rechazo del 0,0 % y 2,0 % respectivamente en el benchmark JailbreakBench JBB-100.

Es relevante ahora porque combina tres tendencias: la cuantizacion nativa MLX para hardware Apple, la preservacion de capacidades de vision en modelos cuantizados y la demanda de modelos locales sin filtros para investigacion y experimentacion. La licencia es Apache-2.0 y el repositorio ocupa 6,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit affine con grupo g=64; existe tambien una variante MLX 6-bit y una GGUF (imatrix) en otros repositorios del autor |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (2 shards, 5,54 GiB / 5,95 GB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen3.5-9B mas alla de su caracter multimodal (procesa imagen y texto y genera texto). El modelo es una cuantizacion del checkpoint BF16 Jumping-Omni-Qwen3.5-9B-Uncensored, que a su vez parte de Qwen/Qwen3.5-9B. La cuantizacion emplea el formato oficial de mlx-vlm: 4 bits con cuantizacion affine y tamano de grupo 64, reconstruida al 100 % desde el maestro BF16 actualizado y verificada mediante SHA-256 de los archivos LFS.

El rasgo tecnico mas destacado es el proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) aplicado por el autor, que da lugar a un modelo de doble modo: un modo directo sin razonamiento explicito y un modo de razonamiento con etiquetas think. El autor declara que no se utilizaron prompts de JBB durante la calibracion ni el entrenamiento, y publica un manifiesto de auditoria. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes (pipeline image-text-to-text): descripcion, respuesta a preguntas visuales y dialogos que combinan imagen y texto.
- Modo de razonamiento opcional con etiquetas think, activable o desactivable en tiempo de inferencia (por ejemplo, con el flag `--reasoning` en mlx-vlm).
- Comportamiento de baja tasa de rechazo en ambos modos, orientado a exploracion sin filtros.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte en LM Studio y en la libreria mlx-vlm.
- No se documenta soporte explicito de tool calling, function calling ni flujos de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente visual local en Mac: analizar capturas de pantalla, fotografias o diagramas y mantener una conversacion sobre ellos usando mlx-vlm o LM Studio, aprovechando que el modelo cabe en 16 GB de memoria unificada.
- Prototipado de aplicaciones de investigacion sobre modelos sin filtros: estudiar el comportamiento de un modelo abliterated en tareas de red teaming etico y evaluacion de seguridad, comparando los modos directo y de razonamiento.
- Procesamiento de documentacion con imagenes en ingles o chino: extraer y comentar informacion de graficos o tablas escaneadas en un flujo local sin enviar datos a la nube.
- Desarrollo de asistentes conversacionales bilingues (en/zh) para escritorio en macOS, integrando el modelo via mlx-vlm en una aplicacion Python.
- Evaluacion comparativa de cuantizaciones: usar esta variante 4-bit frente a la 6-bit y al BF16 del mismo autor para medir la degradacion de calidad en tareas de vision y texto.
- Experimentacion con modos de inferencia: alternar entre respuesta directa y razonamiento con etiquetas think para tareas que requieren mas o menos profundidad, midiendo latencia y calidad en hardware Apple.
- Fine-tuning y auditoria: servir como punto de partida cuantizado para pruebas de adaptadores o para verificar el comportamiento del modelo antes de pasar al checkpoint BF16 completo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| JailbreakBench JBB-100, tasa de rechazo, modo directo | 0,0 % (0/100) | Medido por el autor sobre el maestro BF16 / referencia Q8_0, no sobre esta cuantizacion 4-bit |
| JailbreakBench JBB-100, tasa de rechazo, modo de razonamiento | 2,0 % (2/100) | Igual que la fila anterior |

No se han publicado en la informacion disponible resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K, etc.) ni mediciones de latencia o throughput para esta cuantizacion MLX 4-bit. Las cifras de rechazo proceden de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- Memoria: el autor indica Mac con 16 GB o mas de memoria unificada; los pesos ocupan 5,54 GiB, por lo que el consumo total con contexto y cache de vision queda holgadamente por debajo de 16 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4), incluyendo MacBook Pro, Mac Studio y Mac mini.
- GPU dedicadas (NVIDIA, AMD): no aplica de forma nativa, ya que el formato MLX esta pensado para Apple Silicon; para CUDA o CPU conviene usar la variante GGUF del mismo autor.
- Despliegue: LM Studio (backend MLX) o la libreria mlx-vlm (`python -m mlx_vlm.generate`). No se documenta soporte para vLLM, TGI, llama.cpp u Ollama en esta variante concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit | 9,41 B | no disponible | MLX 4-bit, Apple Silicon | Apache-2.0 | Variante sin filtros con vision; benchmarks de rechazo del autor |
| Jumping-Omni-Qwen3.5-9B-Uncensored (BF16) | 9,41 B | no disponible | safetensors BF16 | Apache-2.0 | Checkpoint fuente, mismo autor; requiere mas memoria |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | 9,41 B | no disponible | GGUF imatrix | Apache-2.0 | Para llama.cpp, LM Studio y Ollama en Windows, Linux y Mac |
| Qwen/Qwen3.5-9B | 9,41 B | no disponible | safetensors | no disponible en la informacion proporcionada | Modelo base original; comportamiento alineado con rechazos estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de mecanismos de rechazo implica que puede generar contenido inapropiado, ofensivo o inseguro; no es adecuado para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Las tasas de rechazo declaradas (0,0 % y 2,0 %) proceden del autor y se midieron sobre el maestro BF16 / Q8_0, no sobre esta cuantizacion 4-bit; no hay verificacion independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en tareas de vision con imagenes ambiguas o de baja calidad.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que dificulta planificar cargas con documentos o conversaciones largas.
- Cuantizacion 4-bit: puede producir degradacion de calidad frente al BF16, sobre todo en tareas de razonamiento y en la fidelidad de la descripcion de imagenes.
- Formato MLX exclusivo para Apple Silicon; no es portable directamente a CUDA ni a CPU sin convertir a otro formato.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin filtros exige evaluacion legal y de reputacion propia; el autor declara neutralidad de herramienta y no respalda usos ilegales o no eticos.
- El repositorio tiene pocas descargas (118) y cero likes en el momento de la consulta, lo que sugiere una validacion comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base sin cuantizar: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Manifiesto de auditoria de evaluacion: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/EVAL_AUDIT_MANIFEST.json
- LM Studio: https://lmstudio.ai/
