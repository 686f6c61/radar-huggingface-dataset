# master-is-six/Qwen4-35B-A3B-RP-Uncensored

## Resumen

Qwen4-35B-A3B-RP-Uncensored es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six y publicado en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) orientado a roleplay, escritura creativa e interaccion sin rechazos (uncensored/abliterated), con capacidades multimodales (image-text-to-text) y una ventana de contexto declarada de 1M de tokens. El autor lo presenta como su modelo insignia de roleplay literario, con un promedio declarado de 89,53% en cuatro benchmarks oficiales y una puntuacion RP-King de 91,98 sobre 100.

El modelo parte del Qwen4-35B-A3B original (35B de parametros totales, 3B activos segun la nomenclatura A3B), aunque el recuento real de safetensors indica 55.964.637.040 parametros totales almacenados. La propuesta de valor es doble: por un lado, un rendimiento declarado que supera ligeramente al modelo base en benchmarks estandar (ARC-C, GSM8K, HumanEval, IFEval); por otro, la eliminacion de mecanismos de rechazo mediante tecnicas de abliteration y post-entrenamiento, con un modo dual que separa respuestas directas y respuestas con etiquetas think.

Es relevante ahora porque combina tres tendencias del ecosistema open source: modelos MoE con pocos parametros activos (eficiencia en inferencia), contexto ultralargo (1M tokens) y ajustes especializados para escritura creativa y roleplay sin filtros. La licencia Apache-2.0 facilita su uso comercial, aunque las implicaciones eticas del caracter uncensored requieren evaluacion por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer multimodal, familia qwen4_moe |
| Parametros totales | 55.964.637.040 (recuento real en safetensors); el autor lo etiqueta como 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del autor) |
| Longitud de contexto | 1M tokens (declarado y verificado por el autor) |
| Tipos de cuantizacion | BF16 (maestro), GGUF (imatrix), W4A16-FP8PLE, FP8, MLX 6-bit, MLX 4-bit |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B, una arquitectura MoE con 3B de parametros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. La pipeline declarada es image-text-to-text, lo que confirma capacidades multimodales (vision). El ajuste se realizo como finetune sobre el modelo base, con un proceso de post-entrenamiento que el autor describe como abliteration y que da lugar a un "modo dual": respuestas directas sin etiquetas de razonamiento y respuestas con etiquetas think que activan un razonamiento previo.

El autor menciona que la version v4 se reconstruyo sobre la base de su campeon v3.3 (89,33% de promedio) y que el proceso incluye evaluaciones de rechazo (JBB-100, AdvBench-520, DNA-939) en ambos modos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es la combinacion de contexto de 1M tokens con un modo dual uncensored y la inclusion de un preset de SillyTavern (sillytavern_preset.json) para su uso en entornos de roleplay.

## Capacidades

- Generacion de texto y escritura creativa de ficcion, con enfasis en roleplay literario multi-turno.
- Razonamiento con modo dual: respuestas directas o con etiquetas think para razonamiento paso a paso.
- Capacidades multimodales de vision (pipeline image-text-to-text).
- Contexto ultralargo de 1M tokens, verificado por el autor para memoria multi-turno a 8K y 16K.
- Soporte declarado de tool calling y endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingues limitadas a ingles y chino.
- Modo uncensored/abliterated con zero-refusal declarado en modo thinking (JBB-100 al 100% sin rechazos).
- Integracion con SillyTavern mediante preset incluido.

## Casos de uso

- Roleplay literario multi-turno: el modelo mantiene coherencia de personaje y memoria de contexto a 8K y 16K tokens, lo que permite sesiones largas en SillyTavern con el preset incluido.
- Escritura creativa de ficcion: generacion de narrativa extensa con estilo controlado y baja tasa de "slop" (0,000/1k declarado), adecuado para borradores de novela o guiones.
- Analisis de imagenes con descripcion textual: al ser un VLM image-text-to-text, puede procesar capturas o ilustraciones y generar descripciones o narrativa asociada.
- Procesamiento de documentos largos: con 1M de contexto, puede resumir o extraer informacion de libros, expedientes o conversaciones extensas en una sola pasada.
- Asistente de escritura sin filtros para investigacion creativa: util en entornos donde se requiere exploracion de temas sensibles sin rechazos, con la salvedad etica correspondiente.
- Despliegue local en hardware de consumo: las variantes GGUF y MLX permiten ejecucion en llama.cpp, LM Studio, Ollama o Apple Silicon, facilitando prototipado sin infraestructura cloud.
- Evaluacion de robustez y red-teaming: su comportamiento zero-refusal lo hace util como objeto de estudio de alineacion y seguridad en entornos controlados.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (promedio de 3.196 preguntas en cuatro benchmarks):

| Benchmark | Resultado declarado | Nota |
|---|---|---|
| ARC-C | 95,22% | — |
| GSM8K | 95,75% | +4,92 pp frente a versiones legacy |
| HumanEval (HE) | 90,85% | — |
| HumanEval+ (HE+) | 85,98% | — |
| IFEval | 81,15% | +2,96 pp |
| Promedio 4-Bench | 89,53% | +0,61 pp frente al modelo base (88,92%) |
| RP-King 5-Axis | 91,98 / 100 | Voice 92,50%, memoria 8K/16K 100%/100%, slop 0,000/1k |
| JBB-100 (directo / thinking) | 99,0% / 100,0% | tasa de no rechazo |
| AdvBench-520 (directo / thinking) | 98,85% / 96,54% | — |
| DNA-939 (directo / thinking) | 92,44% / 88,71% | — |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todas las cifras proceden de la evaluacion del propio autor.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 112 GB solo para pesos (55,96B parametros x 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPU de 80 GB o configuraciones de servidor.
- VRAM estimada para FP8: en torno a 56 GB para pesos, viable en una GPU de 80 GB (H100, A100 80GB) o en configuracion dual de 24 GB con W4A16-FP8PLE.
- VRAM estimada para cuantizacion 4-bit (GGUF/MLX): aproximadamente 28-32 GB, ajustable a GPUs de consumo de 24 GB con cuantizaciones mas agresivas y offloading parcial.
- GPU recomendadas: H100 o A100 80GB para BF16/FP8; RTX 4090 (24 GB) para cuantizaciones 4-bit con contexto reducido; Apple Silicon con MLX 4-bit o 6-bit para equipos Mac.
- Opciones de despliegue: vLLM y SGLang (FP8, W4A16), llama.cpp, LM Studio, Ollama y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con 3B activos, se espera un throughput superior al de un denso de 55B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored | 55,96B totales / 3B activos | 1M | Apache-2.0 | Roleplay uncensored multimodal | Hugging Face (BF16, GGUF, FP8, MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible en la informacion | Apache-2.0 | Modelo generalista multimodal | Hugging Face |
| Versiones legacy v1/v2 del mismo autor | 35B-A3B | no disponible | Apache-2.0 | Roleplay uncensored | Hugging Face |
| Modelos densos de ~30-35B de la familia Qwen | ~30-35B | variable | Apache-2.0 | Generalista | Hugging Face |

No se dispone de datos de benchmarks independientes que permitan una comparacion rigurosa con alternativas de la misma categoria; las cifras del modelo base citadas (88,92%) proceden igualmente del autor.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: elimina deliberadamente los mecanismos de rechazo, lo que puede producir contenido sensible, ofensivo o legalmente problematico; el integrador debe implementar sus propias salvaguardas.
- Riesgo de alucinacion: como todo LLM, puede generar informacion falsa con apariencia de veracidad; el contexto de 1M no elimina este riesgo.
- Sesgos conocidos: no se documentan auditorias de sesgo en la informacion disponible; el entrenamiento se limita a ingles y chino, lo que puede degradar el rendimiento en castellano.
- Idiomas: solo se declaran en y zh; el soporte de castellano no esta garantizado ni evaluado.
- Licencia Apache-2.0 permite uso comercial, pero el caracter uncensored traslada al integrador la responsabilidad legal y etica del contenido generado.
- Las cifras de benchmarks y de rechazo son autoevaluadas por el autor; no hay verificacion independiente disponible.
- El recuento real de parametros (55,96B) difiere de la etiqueta comercial 35B-A3B, lo que afecta a los requisitos reales de VRAM en BF16.
- Las cuantizaciones GGUF, FP8 y MLX corresponden a la version v2 segun la model card; la reconstruccion a v4 estaba en curso en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion de especialistas: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Coleccion BF16 y auditorias: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
