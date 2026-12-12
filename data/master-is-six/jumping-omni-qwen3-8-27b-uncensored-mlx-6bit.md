# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Jumping-Omni-Qwen3.8-27B-Uncensored, un derivado multimodal del Qwen/Qwen3.8-27B. Lo publica el usuario master-is-six en Hugging Face y esta pensado especificamente para ejecutarse de forma nativa en Apple Silicon (M1, M2, M3, M4) mediante LM Studio con backend MLX o la libreria mlx-vlm. El modelo conserva la capacidad de vision nativa del modelo base y anade un post-entrenamiento orientado a eliminar rechazos (abliteration, "dual-mode uncensored").

Arquitectura transformer densa (no MoE) con 27.356.728.560 parametros totales, pipeline image-text-to-text y ventana de contexto no documentada en la informacion disponible. El autor reporta una tasa de rechazo del 0,0 % en el benchmark JailbreakBench JBB-100 tanto en modo directo como en modo de razonamiento, lo que lo posiciona como una opcion "sin filtros" para experimentacion local.

Su relevancia actual reside en tres factores: es una de las pocas versiones MLX de 6 bits de un modelo multimodal de 27B, ocupa 21,21 GiB en cinco shards (cabe en Mac con 32 GB de memoria unificada) y mantiene las capacidades de tool calling y vision del modelo original. La licencia es Apache-2.0, aunque el modelo base Qwen3.8-27B no esta verificado en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa multimodal (vision-lenguaje), familia Qwen3.5 / Qwen3.8 |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit affine, group size 64 (6,661 bpw); existen variantes MLX 4-bit, GGUF imatrix y W4A16 INT4 del mismo autor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (5 shards, 21,21 GiB / 22,78 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de la familia Qwen3.5/Qwen3.8, con torre de vision integrada y pipeline image-text-to-text. El modelo base Qwen/Qwen3.8-27B aporta la arquitectura y el preentrenamiento; sobre el se aplico un post-entrenamiento de abliteration ("dual-mode uncensored") que elimina los rechazos tanto en modo directo como en modo de razonamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

La innovacion tecnica principal es la cuantizacion MLX 6-bit con group size 64 y formato affine (6,661 bits por peso), compatible con mlx-vlm y LM Studio. El autor indica que los pesos se reconstruyeron al 100 % desde el maestro BF16 dual-mode (5 shards, 21,21 GiB), con verificacion SHA-256 de todos los archivos LFS y una prueba de carga y decodificacion en MLX. El modelo soporta dos modos de inferencia: directo (sin razonamiento explicito) y thinking (con etiquetas think), y el autor afirma que no se usaron prompts del benchmark JBB-100 durante la calibracion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking opcional mediante etiquetas think.
- Capacidades multimodales de vision: entrada image-text-to-text con torre de vision nativa preservada tras la cuantizacion.
- Tool calling / function calling: el autor reporta 10/10 en la prueba de tool-call del modelo padre.
- Generacion de codigo: HumanEval de 92,68 % segun el autor (heredado del padre en Q8_0).
- Razonamiento cientifico: ARC-Challenge de 96,42 % (-0,08 pp respecto al padre).
- Multilingue limitado a ingles y chino.
- Modo "uncensored" dual: 0,0 % de rechazos en JBB-100 tanto en modo directo como en thinking.
- Compatible con LM Studio (backend MLX) y con la CLI de mlx-vlm.

## Casos de uso

- Asistente multimodal local en Mac: analizar capturas de pantalla, documentos escaneados o fotografias desde LM Studio en un MacBook Pro o Mac Studio con 32 GB o mas de memoria unificada, aprovechando la torre de vision nativa.
- Generacion de codigo en local: el modelo soporta tool calling y obtiene 92,68 % en HumanEval, por lo que puede integrarse en flujos de autocompletado o revision de codigo sin enviar datos a la nube.
- Investigacion sobre alineacion y seguridad: su tasa de rechazo del 0,0 % en JBB-100 lo convierte en una referencia para estudiar comportamiento abliterated y comparar con variantes filtradas.
- Procesamiento de documentacion tecnica bilingue ingles-chino: traduccion y resumen de manuales o papers en ambos idiomas con contexto multimodal.
- Razonamiento cientifico asistido: con 96,42 % en ARC-Challenge, es util para tutoria o resolucion de preguntas de ciencia a nivel escolar y universitario.
- Agentes locales con tool calling: encadenar llamadas a funciones (APIs, scripts locales) en un pipeline de automatizacion que se ejecute integramente en Apple Silicon.
- Prototipado de aplicaciones VLM: servir el modelo con mlx-vlm como backend de una app de escritorio o web local para pruebas de concepto de vision-lenguaje.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (referencia Q8_0 del modelo padre). No se han verificado de forma independiente.

| Benchmark | Resultado | Nota |
|---|---|---|
| JBB-100 refusal (modo directo) | 0,0 % (0/100) | 100 % de cumplimiento |
| JBB-100 refusal (modo thinking) | 0,0 % (0/100) | 100 % de cumplimiento |
| ARC-Challenge | 96,42 % | -0,08 pp respecto al padre |
| HumanEval | 92,68 % | Heredado del padre |
| Tool-Call | 10/10 | Prueba interna del autor |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: 21,21 GiB de pesos en 6 bits; se recomienda un Mac con 32 GB o mas de memoria unificada para dejar margen al contexto y a la torre de vision.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (MacBook Pro, Mac Studio, Mac mini). No esta pensado para GPU NVIDIA; para esas plataformas el autor ofrece variantes GGUF y W4A16 INT4.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 32 GB o superior. En GPUs NVIDIA de consumo no es el formato adecuado (usar la variante GGUF o W4A16).
- Opciones de despliegue: LM Studio con backend MLX, CLI de mlx-vlm (`python -m mlx_vlm.generate`). Para NVIDIA, vLLM o SGLang con la variante W4A16, o llama.cpp/Ollama con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit | 27,36 B (denso) | No disponible | MLX 6-bit (6,661 bpw) | Apache-2.0 | Variante abliterated, solo Apple Silicon |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | 27,36 B (denso) | No disponible | BF16 safetensors | Apache-2.0 | Modelo padre, para fine-tuning y auditoria |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27,36 B (denso) | No disponible | GGUF imatrix | Apache-2.0 | Para llama.cpp, LM Studio y Ollama en Windows/Linux/Mac |
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | 27,36 B (denso) | No disponible | W4A16 INT4 | Apache-2.0 | Para vLLM/SGLang en GPU de 24 GB |

No se dispone de datos de rendimiento de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido que otros modelos filtrarian; el autor declara neutralidad de herramienta y no recomienda usos ilegales o no eticos.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen, es probable que herede sesgos del corpus original.
- Riesgo de alucinacion: no cuantificado; los benchmarks reportados son del autor y no verificados de forma independiente.
- Idiomas: solo ingles y chino; el castellano no esta soportado oficialmente.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar cargas de trabajo con ventanas largas.
- Licencia: Apache-2.0 en esta variante, pero conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B antes de uso comercial.
- Formato: los pesos MLX solo funcionan en Apple Silicon; no son portables a CUDA sin conversion.
- Benchmarks: los resultados (JBB-100, ARC, HumanEval, tool-call) provienen del autor y no han sido replicados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante W4A16 INT4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Auditoria de benchmarks: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Coleccion MLX Apple Silicon: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
