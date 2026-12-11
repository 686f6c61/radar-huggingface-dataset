# Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text

## Resumen

Gemma 4 E2B Heretic v2 QAT-Aligned MLX (Text-Only) es una cuantizacion de 4 bits para Apple MLX de un derivado "abliterated" del modelo Gemma 4 E2B-it de Google. El autor, Mxx5, parte del checkpoint BF16 alineado con QAT (`Mxx5/gemma4-E2B-heretic-v2-QAT-BF16`), que a su vez deriva de `google/gemma-4-E2B-it-qat-q4_0-unquantized`. El resultado es un modelo de 4.628.569.379 parametros totales, 3,3 GB en repositorio (3,1 GB en disco), pensado para ejecutarse en iPhone, iPad y Macs Apple Silicon con 8 GB de memoria unificada.

La particularidad de esta variante es que se han eliminado de forma limpia las torres de vision y audio (`vision_tower`, `audio_tower`, `embed_vision`, `embed_audio`), conservando exclusivamente el modelo de lenguaje y las Per-Layer Embeddings (PLE). Ademas, incorpora el proceso Heretic v2.1.0 (abliteration), que elimina las negativas de seguridad del modelo original mediante la modificacion de 40 tensores (capas 14 a 33, el 9,58 % de los parametros del LM).

Es relevante porque demuestra que es posible mantener la fidelidad numerica de una cuantizacion QAT oficial (perplejidad WikiText-2 de 64,44 frente a 64,51 en BF16, una diferencia del -0,11 %) mientras se aplica una modificacion de alineacion agresiva y se reduce el modelo a un tamano ejecutable en hardware de consumo Apple. La licencia declarada es Apache 2.0, aunque conviene revisar las condiciones del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 4 E2B (con Per-Layer Embeddings, PLE); torres de vision y audio eliminadas |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (lattice QAT, `group_size=32`) con modulos protegidos en 8 bits; formato MLX `affine` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4, variante E2B, que incorpora Per-Layer Embeddings (PLE). Sobre el checkpoint original de Google se aplico una cuantizacion consciente del entrenamiento (QAT) en 4 bits con `group_size=32`; el autor mapea 237 modulos lineales del LM y PLE sin tocar, bit a bit, sobre el esquema `affine` de MLX (`scales = qat_scale`, `biases = -8 · qat_scale`), con un error relativo RMSE de 0,0016-0,0020. Los 40 tensores modificados por Heretic mas `embed_tokens` se protegen en 8 bits para preservar su fidelidad.

Sobre esa base QAT se aplico el proceso Heretic v2.1.0 (Trial 59), una tecnica de abliteration que elimina las direcciones de rechazo del modelo mediante la modificacion de pesos en las capas 14 a 33, afectando al 9,58 % de los parametros del LM. El resultado reportado es de 0/100 negativas (frente a 99/100 del original) con una divergencia KL de 0,0345 respecto al modelo alineado. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset, ya que el autor no la publica.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles (idiomas no confirmados).
- Razonamiento y respuesta a instrucciones heredadas del Gemma 4 E2B-it original.
- Modo texto exclusivamente: sin vision ni audio, pese a que el modelo base es multimodal.
- Sin mecanismos de rechazo: el proceso Heretic elimina las negativas de seguridad, por lo que responde a practicamente cualquier peticion (0/100 negativas reportadas).
- Compatibilidad con `mlx-lm` y servidor compatible con la API de OpenAI (`mlx_lm.server`).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Inferencia local en iPhone e iPad: el modelo ocupa 3,1 GB y esta disenado para ejecutarse en dispositivos Apple con `mlx-lm`, lo que permite asistentes de texto sin conexion y sin enviar datos a la nube.
- Prototipado en Macs Apple Silicon de 8 GB: sirve para desarrollar y probar aplicaciones de generacion de texto en equipos de gama de entrada, con 100,3 tok/s de generacion en un M4 Pro.
- Servidor local compatible con OpenAI: mediante `mlx_lm.server` se puede exponer el modelo como endpoint HTTP y conectarlo a herramientas que ya consumen la API de OpenAI, util para entornos de desarrollo aislados.
- Generacion creativa sin filtros: el caracter abliterated lo hace adecuado para escritura de ficcion, guiones o contenido que los modelos alineados rechazan por defecto, siempre bajo responsabilidad del usuario.
- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteration (divergencia KL de 0,0345, modificacion del 9,58 % de parametros) comparando directamente con el modelo base alineado.
- Evaluacion de tecnicas QAT en MLX: al mantener la fidelidad numerica del lattice QAT (perplejidad 64,44 frente a 64,51 en BF16), es un banco de pruebas para validar pipelines de cuantizacion en Apple Silicon.
- Experimentos de destilacion o ajuste fino ligero: el formato MLX y el tamano reducido facilitan iteraciones rapidas en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Negativas (Heretic v2.1.0, Trial 59) | 0/100 (frente a 99/100 del original) |
| Divergencia KL respecto al alineado | 0,0345 |
| Tensores modificados | 40 (capas 14-33, 9,58 % de parametros del LM) |
| Perplejidad WikiText-2 (40 chunks x 512 tokens, con BOS) | 64,44 |
| Perplejidad WikiText-2 en BF16 (referencia) | 64,51 |
| Diferencia de perplejidad | -0,11 % (paridad con BF16) |
| RMSE relativo del mapeo QAT | 0,0016-0,0020 |
| Prompt processing (Apple M4 Pro, Metal, AC, mlx-lm 0.32.2) | 404,7 tok/s |
| Generacion (Apple M4 Pro, Metal, AC, mlx-lm 0.32.2) | 100,3 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,1 GB en disco; en la practica requiere algo mas de memoria para el contexto y el estado de inferencia. El autor lo situa en Macs Apple Silicon de 8 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal. Funciona en iPhone e iPad mediante MLX. No es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en GPU de consumo: si, en cualquier Mac Apple Silicon con 8 GB o mas de memoria unificada; tambien en iPhone y iPad recientes.
- Opciones de despliegue: `mlx-lm` (libreria Python) y `mlx_lm.server` (servidor compatible con OpenAI). Existen variantes del mismo autor en GGUF para `llama.cpp` y en BF16, pero no forman parte de este repositorio.
- Latencia y throughput: 404,7 tok/s de procesamiento de prompt y 100,3 tok/s de generacion medidos en un Apple M4 Pro con `mlx-lm 0.32.2`. No hay datos para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text | 4.628.569.379 | no disponible | 4 bits MLX (QAT) | apache-2.0 | Hugging Face (MLX) |
| Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX | no disponible | no disponible | 4 bits MLX (QAT) | apache-2.0 | Hugging Face (MLX, multimodal) |
| Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF | no disponible | no disponible | QAT-Q4_0, Q8_0 | apache-2.0 | Hugging Face (GGUF) |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | no disponible | no disponible | QAT 4 bits (referencia) | condiciones de Gemma | Hugging Face |

La comparativa directa con modelos de otros autores no esta disponible en la informacion proporcionada. Las alternativas mas cercanas son las otras variantes del mismo autor, que difieren en formato (MLX multimodal, GGUF, BF16) y no en el modelo subyacente.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo y las barreras de alineacion del Gemma 4 E2B original. Puede generar contenido danino, ilegal o enganoso sin advertir al usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; al ser un modelo de 4,6 mil millones de parametros, la tasa de alucinacion es probablemente alta en tareas de conocimiento factual.
- Solo texto: las torres de vision y audio se han eliminado, por lo que no procesa imagenes ni audio aunque el modelo base sea multimodal.
- Idiomas: no se especifican los idiomas soportados; el autor solo publica ejemplos en ingles. El rendimiento en castellano no esta verificado.
- Contexto: la longitud de contexto no se documenta en la model card; conviene no asumir ventanas largas.
- Licencia: se declara apache-2.0, pero el modelo deriva de Gemma 4 de Google, cuyas condiciones de uso pueden imponer restricciones adicionales. Verificar la compatibilidad antes de un uso comercial.
- Responsabilidad: el autor declara explicitamente que no se hace responsable del contenido generado y que el usuario asume toda la responsabilidad legal y etica.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay validacion externa de la comunidad.
- Hardware: al estar en formato MLX, no se ejecuta de forma nativa en GPUs NVIDIA o AMD; requiere Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-BF16
- Variante MLX multimodal (vision y audio): https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX
- Variante GGUF: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
