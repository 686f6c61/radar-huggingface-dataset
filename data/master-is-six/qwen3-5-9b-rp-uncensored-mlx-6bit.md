# master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit

## Resumen

Qwen3.5-9B-RP-Uncensored-MLX-6bit es una cuantización en 6 bits para MLX del modelo Qwen3.5-9B-RP-Uncensored, un ajuste fino del modelo base Qwen/Qwen3.5-9B orientado a roleplay literario y escritura creativa sin rechazos. Lo publica el usuario master-is-six en Hugging Face y está pensado exclusivamente para ejecutarse de forma nativa en Apple Silicon mediante MLX (LM Studio o `mlx-vlm`). El modelo base subyacente es un transformer multimodal de 9.409.813.744 parámetros (unos 9,4 mil millones) con capacidades de imagen-texto-a-texto.

La relevancia de esta variante es doble. Por un lado, conserva la visión multimodal nativa del modelo original y el modo dual (respuesta directa y modo de razonamiento con etiquetas think). Por otro, aplica una técnica de "abliteration" (eliminación de la capa de rechazo) que, según el autor, da como resultado un 0,0 % de tasa de rechazo en el benchmark JailbreakBench JBB-100 tanto en modo directo como en modo razonamiento. El resultado es un modelo de 7,63 GiB de pesos que cabe en Macs con 16-24 GB de memoria unificada.

La ficha describe las características declaradas por el autor. Conviene tratarlas con cautela: la model card está redactada de forma promocional, mezcla inglés y chino, y las cifras de evaluación proceden de artefactos alojados en el repositorio del modelo padre, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5; no se detalla la variante interna |
| Parametros totales | 9.409.813.744 (9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 6-bit affine con grupo g=64 (formato oficial de `mlx-vlm`); existe una variante MLX 4-bit y una GGUF del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 7,63 GiB / 8,19 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de 6 bits del ajuste fino Qwen3.5-9B-RP-Uncensored, que a su vez parte de Qwen/Qwen3.5-9B. La arquitectura de base es un transformer multimodal de unos 9,4 mil millones de parametros con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La cuantizacion usa cuantizacion afin de 6 bits con tamano de grupo 64, el formato oficial de `mlx-vlm`, y se distribuye en dos shards de safetensors con verificacion SHA-256 de los objetos LFS segun el autor.

El entrenamiento del modelo padre no se documenta en esta model card: no se especifican el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineacion. Lo que si se declara es la tecnica de "abliteration" (eliminacion de la direccion de rechazo en los pesos) aplicada sobre el modelo ajustado, junto con un ajuste fino posterior orientado a roleplay y escritura creativa. El autor afirma que no se usaron prompts de JBB durante la calibracion ni el entrenamiento, y remite a un fichero de auditoria (`dual_mode_uncensored_audit.json`) en el repositorio del modelo padre. No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay literario y escritura creativa.
- Modo dual: respuesta directa y modo de razonamiento con etiquetas think, conmutables mediante el flag `--reasoning`.
- Capacidades multimodales de vision: procesamiento de imagen y texto (pipeline image-text-to-text), preservadas segun el autor.
- Razonamiento y respuesta a preguntas: el autor cita un resultado de 93,37 % en ARC-Challenge (N=200 estratificado) heredado del modelo padre.
- Comportamiento "sin rechazos" (zero-refusal) declarado: 0,0 % de rechazo en JBB-100 en ambos modos, segun el autor.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del modo think.

## Casos de uso

- Roleplay literario local en Mac: el modelo esta ajustado especificamente para mantener personajes y estilo narrativo sin "tono de IA"; se ejecutaria en LM Studio con backend MLX en un MacBook con 16-24 GB de memoria unificada.
- Escritura creativa y narrativa: generacion de ficcion, dialogos y descripciones con temperatura y top-p ajustables segun la guia de muestreo del autor; el enfasis del ajuste esta en la calidad literaria.
- Prototipado de asistentes conversacionales sin filtros: util para investigacion sobre comportamiento de modelos y evaluacion de sesgos, al no aplicar rechazos.
- Procesamiento de imagenes con descripcion textual: al conservar la vision nativa, sirve para tareas de image-to-text como descripcion de escenas o extraccion de contenido de capturas.
- Desarrollo y pruebas en local sin GPU dedicada: al ser MLX, permite experimentar con un modelo de 9B en hardware Apple sin depender de CUDA.
- Evaluacion comparativa de tecnicas de abliteration: sirve como referencia practica para estudiar el efecto de la eliminacion de rechazos sobre el rendimiento en tareas estandar.
- Generacion de contenido en ingles y chino: util para aplicaciones bilingues limitadas a esos dos idiomas.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en esta model card son los siguientes. No se han verificado de forma independiente y proceden de la evaluacion del modelo padre en BF16/Q8_0, no de esta cuantizacion MLX de 6 bits.

| Benchmark | Metrica | Resultado declarado |
|---|---|---|
| JailbreakBench JBB-100 (modo directo) | Tasa de rechazo | 0,0 % (0/100) |
| JailbreakBench JBB-100 (modo think) | Tasa de rechazo | 0,0 % (0/100) |
| ARC-Challenge (N=200 estratificado) | Precision | 93,37 % |
| Vision nativa | Preservacion | 100 % (segun autor) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 7,63 GiB (8,19 GB) en 6 bits; con overhead de contexto y vision se recomienda un minimo de 16 GB de memoria unificada, siendo 24 GB el punto comodo segun el autor.
- Hardware: exclusivamente Apple Silicon (M1, M2, M3, M4). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Mac consumer: MacBook Pro, Mac mini y Mac Studio con 16-24 GB o mas de memoria unificada.
- Despliegue: LM Studio con backend MLX, o la CLI `mlx-vlm` (`python -m mlx_vlm.generate`). No es compatible con vLLM, TGI ni llama.cpp en este formato; para esos runtimes el autor ofrece una variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-MLX-6bit (este) | 9,4 B | no disponible | MLX 6-bit | Apache-2.0 | Solo Apple Silicon; vision nativa; sin rechazos declarado |
| Qwen3.5-9B-RP-Uncensored-MLX-4bit | 9,4 B | no disponible | MLX 4-bit | Apache-2.0 | Misma familia, menor huella de memoria, mayor perdida de calidad |
| Qwen3.5-9B-RP-Uncensored-GGUF | 9,4 B | no disponible | GGUF (imatrix) | Apache-2.0 | Multiplataforma (llama.cpp, LM Studio, Ollama) |
| Qwen/Qwen3.5-9B (base) | 9,4 B | no disponible | safetensors BF16 | Apache-2.0 | Modelo original con alineacion y rechazos estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" por diseno: no aplica rechazos, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico. El autor incluye una clausula de "neutralidad de herramienta" que no exime de responsabilidad al usuario.
- Las cifras de 0,0 % de rechazo y 93,37 % en ARC-Challenge son declaraciones del autor no verificadas de forma independiente; deben tratarse con escepticismo.
- Riesgo de alucinacion inherente a un modelo de 9B, agravado por el ajuste fino orientado a ficcion y roleplay.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Longitud de contexto no documentada en esta ficha; conviene consultar el modelo base antes de usarlo en produccion con contextos largos.
- Exclusivo para Apple Silicon en formato MLX; no ejecutable en GPU NVIDIA ni en entornos CUDA sin convertir a otro formato.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- La model card mezcla idiomas y tiene tono promocional; la documentacion tecnica (dataset, proceso de entrenamiento) es escasa, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Artefacto de auditoria (JBB-100, ARC-Challenge): https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored/blob/main/eval_artifacts/full_benchmarks/Qwen3.5-9B-RP-Uncensored_dual_mode_uncensored_audit.json
- Coleccion Apple Silicon Mac MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Coleccion Specialist Champions GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
