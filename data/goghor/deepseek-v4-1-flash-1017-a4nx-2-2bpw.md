# Goghor/DeepSeek-V4.1-Flash-1017-A4NX-2.2bpw

## Resumen

DeepSeek-V4.1-Flash-1017-A4NX-2.2bpw es una cuantizacion EXL3 del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario Goghor. Se trata de un checkpoint de 79.239.695.570 parametros totales (arquitectura MoE) comprimido a 2,2 bits por peso y disenado especificamente para servirse en tres tarjetas NVIDIA CMP 170HX (64 + 40 + 64 GB). Conserva el modelo completo: entrada de texto e imagen, las tres capas MTP que usa el drafter DSpark y la ventana de contexto integra.

La innovacion principal es el uso del codebook A4NX en lugar del `mul1` por defecto de EXL3 para los expertos enrutados, lo que permite ejecutarlos sobre los tensor cores INT8 de las CMP 170HX. A4NX mantiene las teselas 16x16, las rotaciones de Hadamard, el trellis y el codificador de Viterbi de EXL3, pero cambia la decodificacion: cuatro pesos por multiplicacion, pesos enteros entre -15 y 15 y un estado de 32 bits menos el tamano de paso (24 bits a 2,0 bpw, 22 a 2,5 bpw).

El checkpoint ocupa 166,8 GB e incluye una copia INT8 de las matrices densas en `int8/dense.safetensors` (8,1 GB), que es la que sirve la receta de referencia. Solo el build de vLLM para CMP 170HX incluye kernels A4NX, por lo que exllamav3 estandar, TabbyAPI y vLLM upstream no pueden cargar este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con capas MTP y torre de vision |
| Parametros totales | 79.239.695.570 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que conserva "the full context" del modelo base, sin cifra) |
| Tipos de cuantizacion | EXL3 con codebook A4NX a 2,5 bpw (expertos enrutados capas 0-6 y 36-39), 2,0 bpw (expertos capas 7-35 y MTP), `mul1` a 6 bits (atencion, expertos compartidos, proyecciones Engram, LM head) y copia INT8 de las densas; torre de vision y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atencion que incorpora un compresor y un indexador, expertos compartidos, proyecciones Engram y tres capas MTP (multi-token prediction) utilizadas por el drafter DSpark para decodificacion especulativa. La torre de vision y los embeddings de tokens se mantienen en BF16. Las tablas Engram del modelo original (shards 47-48, 203 GB) no estan incluidas en el checkpoint: `ngram_external.json` referencia los shards originales y el motor los lee en tiempo de ejecucion desde `deepseek-ai/DeepSeek-V4.1-Flash-1017` en la revision `1bae0e1088993b9b82de08f59de5be5a34e42170`.

La cuantizacion se genero con exllamav3 1.6.6 y la rama `a4nx` del fork de AlexBrandes (commit `6cfd44b2`). La calibracion uso 512 filas de 2.048 tokens (725.542 tokens en total): 403 filas de respuestas del propio modelo con thinking activado y 109 filas de fuentes empaquetadas con exllamav3 (codigo, Wikipedia, C4, tecnicas y multilingues). Los expertos enrutados usan el codebook A4NX, que decodifica cuatro pesos por multiplicacion con operandos enteros exactos para tensor cores INT8 y aplica la escala una sola vez sobre el resultado acumulado; el resto de matrices densas se sirven desde la copia INT8 con una escala por fila de salida.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con torre de vision en BF16.
- Generacion de codigo: evaluado en HumanEval+ con 88,4 % en esta cuantizacion.
- Razonamiento matematico: GSM8K con 96,4 % en modo chat 5-shot.
- Seguimiento de instrucciones: IFEval prompt-level strict con 86,9 %.
- Contexto largo: evaluado en RULER a 32k con 84,3 %.
- Modo thinking (razonamiento extendido) soportado por el modelo base; las mediciones de tareas se hicieron con thinking desactivado.
- Decodificacion especulativa mediante las tres capas MTP del drafter DSpark.
- Capacidades multilingues: no disponibles como dato explicito, aunque la calibracion incluye fuentes multilingues.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware CMP 170HX: el caso principal. Permite servir un MoE de 79B en tres tarjetas CMP 170HX (64 + 40 + 64 GB) usando el build de vLLM con kernels A4NX y la receta `AlexBrandes/cmp170hx-deepseek-v41-flash`, algo inviable con los formatos estandar.
- Asistente conversacional con contexto largo: el checkpoint conserva la ventana de contexto completa del modelo base y mantiene un 84,3 % en RULER a 32k, adecuado para dialogos multi-turno con documentos extensos.
- Generacion de codigo en pipelines de desarrollo: con 88,4 % en HumanEval+ en esta cuantizacion, es apto para autocompletado y generacion de funciones en entornos con GPUs CMP 170HX.
- Razonamiento matematico asistido: 96,4 % en GSM8K en modo chat permite usarlo en tutoria o verificacion de calculos paso a paso.
- Procesamiento de documentos con imagen: al conservar la torre de vision, puede extraer y razonar sobre capturas, diagramas o paginas escaneadas junto a texto.
- Evaluacion de cuantizaciones y research de formatos: sirve como referencia practica del codebook A4NX a 2,0 y 2,5 bpw, con metricas de divergencia KL y perplejidad publicadas frente al original.
- Servicio con decodificacion especulativa: las capas MTP incluidas permiten acelerar la generacion en el motor de la receta, util en cargas de inferencia interactiva.

## Benchmarks y rendimiento

Referencia: release original (densas FP8, expertos MXFP4) servido con vLLM 0.34.0 en 4x RTX PRO 6000. Este checkpoint servido con el motor de la receta en 3x CMP 170HX. Thinking desactivado.

| Tarea | Original | Este checkpoint |
|---|---:|---:|
| GSM8K, chat, 5-shot | 97,3 % | 96,4 % |
| GSM8K, completion, 5-shot | 90,8 % | 89,3 % |
| HumanEval+, chat | 87,2 % | 88,4 % |
| IFEval, prompt-level strict | 88,2 % | 86,9 % |
| MMLU | 85,7 % | 83,8 % |
| RULER, 32k | 87,7 % | 84,3 % |

Distancia respecto al original (teacher-forced sobre las propias salidas del original, top-20 logprobs):

| | Divergencia KL | Mismo token top | Ratio de perplejidad |
|---|---:|---:|---:|
| Respuestas de chat (280 prompts) | 0,119 | 93,0 % | 1,124 |
| WikiText (565 pasajes) | 0,207 | 85,4 % | 1,133 |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 166,8 GB en disco (incluida la copia INT8 de 8,1 GB); el despliegue de referencia usa 64 + 40 + 64 GB en tres CMP 170HX.
- GPU recomendadas: exclusivamente NVIDIA CMP 170HX con el build de vLLM que incluye kernels A4NX; no hay soporte en GPUs consumer ni en servidores estandar con este checkpoint.
- No cabe en GPUs consumer convencionales (RTX 4090, etc.) ni en configuraciones multi-GPU estandar, porque los kernels A4NX solo existen en el build especifico para CMP 170HX.
- Opciones de despliegue: vLLM con el build de la receta `AlexBrandes/cmp170hx-deepseek-v41-flash`. No es compatible con exllamav3 estandar, TabbyAPI ni vLLM upstream.
- Las tablas Engram (203 GB) deben descargarse por separado desde el repositorio del modelo base en la revision indicada; el motor las lee en tiempo de ejecucion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (original) | 79,2B (MoE) | no disponible | MIT | Hugging Face, vLLM 0.34.0 en 4x RTX PRO 6000 |
| Este checkpoint (A4NX 2.2 bpw) | 79,2B (MoE) | no disponible | MIT | Hugging Face, solo vLLM para CMP 170HX |
| GLM-5.3-Flash A4NX 2.5 bpw | no disponible | no disponible | no disponible | Primer modelo con formato A4NX, segun la model card |

No se dispone de datos de benchmarks de GLM-5.3-Flash en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Compatibilidad restringida: solo carga en el build de vLLM para CMP 170HX con kernels A4NX; exllamav3 estandar, TabbyAPI y vLLM upstream no pueden cargarlo.
- Perdida de precision medible: divergencia KL de 0,119 en chat y 0,207 en WikiText, con un 93,0 % y 85,4 % de coincidencia en el token top respectivamente; MMLU cae 1,9 puntos y RULER 32k cae 3,4 puntos frente al original.
- Las tablas Engram no estan incluidas en el repositorio; sin descargarlas desde el modelo base el motor no puede operar correctamente.
- Hardware muy especifico (CMP 170HX): no es un checkpoint portable a infraestructura convencional.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones de seguridad o sesgo en la informacion disponible.
- Idiomas soportados no documentados explicitamente; el comportamiento fuera de los idiomas principales del modelo base no esta verificado.
- Licencia MIT, igual que el modelo base, sin restricciones adicionales para uso comercial indicadas en la model card.
- Repositorio sin descargas ni likes en el momento de la consulta; sin validacion independiente de las metricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Goghor/DeepSeek-V4.1-Flash-1017-A4NX-2.2bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Receta de despliegue: https://github.com/AlexBrandes/cmp170hx-deepseek-v41-flash
- Especificacion A4NX: https://github.com/AlexBrandes/exllamav3/blob/6cfd44b2fca93bf5420f416a0c05e3563af2f4a0/doc/a4nx.md
- Fork de exllamav3 (rama a4nx): https://github.com/AlexBrandes/exllamav3/tree/6cfd44b2fca93bf5420f416a0c05e3563af2f4a0
- exllamav3 original: https://github.com/turboderp-org/exllamav3
