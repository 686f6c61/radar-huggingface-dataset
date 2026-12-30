# kingjones777/ZAYA1-8B-ROCmFPX-Q8_0-GGUF

## Resumen

ZAYA1-8B-ROCmFPX-Q8_0-GGUF es una cuantización en 8 bits del modelo base Zyphra/ZAYA1-base, empaquetada en formato GGUF y optimizada específicamente para GPU AMD con arquitectura RDNA 3.5 gfx1151, presente en el Ryzen AI MAX+ 395 (Strix Halo). La publica el usuario kingjones777 y emplea los tipos de tensor propietarios ROCmFPX (ftypes 111 y 115), que no existen en llama.cpp upstream. Requiere un fork específico de llama.cpp (kingjones30/ROCmFPX) para cargar los pesos, ya que el binario estándar devuelve el error `invalid ggml type 103`.

El archivo pesa 8,59 GiB y logra 8,32 bits por peso de media, partiendo de un GGUF BF16 sin pérdida previo (no es una recuantización de una versión de menor precisión). Según el autor, en una sesión medida sobre Ryzen AI MAX+ 395 con ROCm 7.2.4 y el binario ROCmFPX-2809dc5, la decodificación alcanza una mediana de 21,08 tok/s. La relevancia de esta ficha radica en que permite ejecutar ZAYA1-8B de forma local en hardware AMD integrado, algo no soportado por las distribuciones estándar de llama.cpp.

El modelo hereda el vocabulario de 262.000 tokens y las etiquetas think del modelo base, y los metadatos del Hub indican 8.840.233.464 parámetros. La información pública disponible sobre esta variante cuantizada no incluye benchmarks de calidad ni evaluaciones de tool calling, y el autor lo advierte explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZAYA1 (según llama.cpp: tipo `zaya`); incluye capas recurrentes con convolución agrupada CCA |
| Parametros totales | 8.840.233.464 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ftype 111); tensores ROCmFPX 8-bit, Q8_0, FP32 y BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (8,59 GiB; 8,32 BPW; 8,34 BPW medio) |
| Vocabulario | 262.000 tokens (`tie_word_embeddings=true`) |
| Repositorio | https://huggingface.co/kingjones777/ZAYA1-8B-ROCmFPX-Q8_0-GGUF |

## Arquitectura y entrenamiento

El modelo base es Zyphra/ZAYA1-base, una arquitectura propia (tipo `zaya` en llama.cpp) que combina capas de atención con capas recurrentes basedas en una convolución agrupada equivalente (CCA). Según el autor, la convolución CCA representa aproximadamente el 55 % del tiempo de decodificación, de ahí que la velocidad sea casi independiente del número de bits del archivo cuantizado. La cuantización no altera los pesos lógicos: se mantienen 40 tensores en BF16 (concretamente la convolución CCA), 842 en FP32 (routers, normas y escalas), 400 en ROCmFPX 8-bit y la embedding de entrada en Q8_0. El archivo no contiene un head MTP (multi-token prediction), lo que explica que las variantes AGENT y plain de 8 bits den rendimientos equivalentes dentro del margen de ruido.

La cuantización se realizó a partir de un GGUF BF16 sin pérdida, lo que evita la degradación acumulada de recuantizar a partir de un archivo de precisión inferior. Al ser `tie_word_embeddings` verdadero, la embedding de salida comparte tensor con la de entrada y no existe `output.weight`; por ello `--output-tensor-type` no tiene efecto y la opción que sí actúa es `--token-embedding-type`. No hay datos proporcionados sobre el conjunto de entrenamiento, número de tokens, méthodo de alineación (RLHF/DPO) ni innovaciones de entrenamiento del modelo base. Tampoco hay datos de una evaluación de perplejidad o de A/B de calidad en esta cuantización.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento en modo explícito: el modelo emite etiquetas think en algunos prompts (el contenido citado describe que `reasoning_content` contiene la respuesta cuando `content` está vacío).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes ni multi-step reasoning; el autor indica que no lo ha evaluado.
- Multilingüismo restringido: solo inglés.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.
- El repositorio etiqueta el modelo como `endpoints_compatible` y `conversational`, aunque la model card no lo verifica.

## Casos de uso

- Ejecución local en Ryzen AI MAX+ 395 (Strix Halo): es el escenario principal para el que se publica. Con 8,59 GiB y 21,08 tok/s en decodificación, el modelo cabe en la memoria unificada de ese sistema y permite un asistente de texto off-line sin GPU discreta.
- Prototipado de cuantización ROCmFPX: investigadores que trabajen en formatos de cuantización para ROCm pueden usar este archivo como referencia de ftype 111 y de la estructura exacta de tensores (40 BF16, 842 F32, 400 TYPE_103, embedding Q8_0) para validar su fork.
- Validación de forks de llama.cpp: sirve como test de integración para verificar que el soporte de la arquitectura `zaya` y los tipos ROCmFP4/ROCmFPX coexisten correctamente en un mismo árbol de compilación.
- Asistentes conversacionales de una sola lengua: dado el contexto no documentado y el modo verbose, encaja en chat multi-turno de longitud moderada en entornos donde el hardware es AMD integrado, no en despliegues de alta concurrencia.
- Inferencia embebida en estaciones de trabajo AMD: con 8,59 GiB, el archivo puede convivir con otras cargas en un sistema con 64–128 GB de memoria unificada, ofreciendo un modelo de 8,8 B parámetros a 8 bits sin depender de CUDA.
- Evaluación de cuantización comparativa: al existir tres variantes en el mismo repositorio del autor (4-bit, 8-bit AGENT y 8-bit plain), sirve para reproducir el experimento de sensibilidad a los bits por peso del que la model card muestra la metodología y los rangos de tok/s.
- Generación de texto en pipelines de CI para pruebas de cuantización: el archivo permite comprobar que una build nueva de llama.cpp carga y genera texto coherente con un modelo de 8,8 B sin necesitar hardware NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de decodificación, medidos por el autor en una sola máquina (Ryzen AI MAX+ 395, gfx1151, ROCm 7.2.4, binario ROCmFPX-2809dc5, mediana de 3 ejecuciones con calentamiento descartado):

| Variante | ftype | Tamano | BPW | Decode mediana (tok/s) | Rango |
|---|---|---|---|---|---|
| 4-bit COHERENT | 102 | 4,86 GiB | 4,71 | 23,04 | 22,83–23,70 |
| 8-bit AGENT | 115 | 8,72 GiB | 8,45 | 21,02 | 20,95–21,47 |
| 8-bit plain (este) | 111 | 8,59 GiB | 8,32 | 21,08 | 20,99–21,20 |

El autor señala que la decodificación es aproximadamente un 88 % independiente del peso de los archivos en esta arquitectura (la CCA agrupada supone ~55 %). También indica que las variantes AGENT y plain están dentro del ruido de medición. No hay perplejidad, ni comparativa de calidad contra el modelo de origen, ni pruebas de contexto largo, ni evaluación de tool calling.

## Requisitos de hardware

- VRAM/memoria estimada: 8,59 GiB para los pesos en disco; en ejecución se recomienda al menos ~10 GiB contando KV cache y buffers. El autor no da cifra de memoria residente.
- GPU objetivo: AMD gfx1151 (RDNA 3.5), es decir, Ryzen AI MAX+ 395 / Strix Halo. No se documenta soporte en otras GPUs.
- GPU de consumo: cabe en un Ryzen AI MAX+ 395 con memoria unificada. No hay datos de funcionamiento en RTX 4090 u otras GPU de consumo, porque el formato ROCmFPX depende de ROCm/Gfx1151.
- Despliegue: requiere el fork kingjones30/ROCmFPX (rama main, fork de charlie12345/ROCmFPX) compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`. El binario estándar `llama.cpp` produce `invalid ggml type 103`. No hay información sobre vLLM, TGI ni Ollama. Se ha verificado el arranque de `llama-server` en gfx1151 con 0 errores de compilación en un clon limpio (2026-08-27).
- Latencia y throughput: 21,08 tok/s de decode en el Ryzen AI MAX+ 395 con el binario indicado. No hay datos de prefill ni de latencia de primer token.
- Ajuste de prompt: el autor advierte que el modelo es verbose y recomienda al menos 1024 tokens generados para evitar `finish_reason=length` en `content`.
- Nota sobre la flag de embedding: `tie_word_embeddings` es verdadero; usar `--token-embedding-type` en lugar de `--output-tensor-type`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| Este (ZAYA1-8B-ROCmFPX-Q8_0-GGUF) | 8,84 B | no disponible | Apache 2.0 | GGUF ROCmFPX (ftype 111) | 21,08 tok/s decode en gfx1151 | HF, 961 descargas, autor kingjones777 |
| ZYPHRA/ZAYA1-base | 8,84 B (según el Hub) | no disponible | Apache 2.0 | BF16, safetensors/GGUF | no disponible | HF, modelo de origen |
| ZAYA1-8B-ROCmFP4-GGUF | 8,84 B | no disponible | Apache 2.0 | GGUF, ftype 102 | 23,04 tok/s decode en gfx1151 | HF, mismo autor |
| ZYPHRA1-8B-ROCmFPX-Q8_0-AGENT-GGUF | 8,84 B | no disponible | Apache 2.0 | GGUF, ftype 115 | 21,02 tok/s decode en gfx1151 | HF, mismo autor |

No se dispone de datos sobre otros modelos cuantizados de ZAYA1 ni de comparaciones con arquitecturas de tamaño similar (Llama 3.1 8B, Qwen 2.5 7B) en este formato. La model card no publica ninguna comparativa de calidad.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato ROCmFPX (ftypes 111 y 115) no existe en llama.cpp upstream; sin el fork kingjones30/ROCmFPX el archivo no carga (`invalid ggml type 103`).
- Dependencia de una única GPU: los resultados de rendimiento se han medido solo en gfx1151. No hay garantía de soporte en otras GPU AMD ni en NVIDIA.
- Calidad no verificada: el autor no ha ejecutado perplejidad ni A/B de calidad contra el modelo base; solo ha comprobado que responde correctamente a prompts de hechos memorizados, lo que califica de "insuficiente".
- Sin pruebas de contexto largo ni de tool calling: el autor lo declara explícitamente.
- Modelo verbose: en algunos prompts el resultado puede quedar en `reasoning_content` con `content` vacío y `finish_reason=length`; se recomienda dejar al menos 1024 tokens de generación.
- Sesgo de idioma: solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: no hay datos publicados de alineación (RLHF/DPO) ni de mitigación de alucinaciones para el modelo base.
- Licencia: Apache 2.0 heredada del modelo base; se permite uso comercial y modificación, pero debe conservarse la atribución y la nota de licencia. El autor indica que el crédito del modelo pertenece a sus creadores.
- Riesgo de sesgo: no hay información disponible.
- El repositorio tiene 0 likes y 961 descargas; no hay una comunidad amplia que haya reportado problemas de carga o inferencia con este archivo.
- El archivo se actualizó el 2026-12-30; conviene comprobar la compatibilidad con el commit exacto del fork ROCmFPX-2809dc5 indicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/ZAYA1-8B-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-base
- Variante 4-bit ROCmFP4: https://huggingface.co/kingjones777/ZAYA1-8B-ROCmFP4-GGUF
- Variante 8-bit AGENT: https://huggingface.co/kingjones777/ZAYA1-8B-ROCmFPX-Q8_0-AGENT-GGUF
- Fork de llama.cpp requerido: https://github.com/kingjones30/ROCmFPX
- Upstream ROCmFPX (sin arquitectura zaya): https://github.com/charlie12345/ROCmFPX
