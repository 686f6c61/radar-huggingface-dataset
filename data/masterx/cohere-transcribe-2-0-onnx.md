# Masterx/cohere-transcribe-2.0-ONNX

## Resumen

Cohere Transcribe 2.0 ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, realizada por el usuario Masterx para el proyecto WinSTT. El modelo original, desarrollado por Cohere Labs, cuenta con 2.000 millones de parámetros y soporta 14 idiomas bajo licencia Apache 2.0. Esta exportación emplea la nueva arquitectura `cohere_asr_v2`, compuesta por un codificador Conformer de 48 capas con posiciones rotatorias y QK-norm, y un decodificador Transformer de 8 capas con grouped-query attention.

La relevancia de esta versión radica en su orientación a la inferencia en producción sobre ONNX Runtime, con soporte explícito para los execution providers de CPU, CUDA y DirectML. El autor incluye tres niveles de precisión (fp32, fp16 e int8) con ficheros separados para codificador y decodificador, lo que permite ajustar el equilibrio entre precisión y consumo de memoria. La optimización más destacable es la elevación de las claves y valores de cross-attention al codificador, que se calculan una sola vez por enunciado en lugar de una vez por token generado.

El modelo está pensado para transcripción multilingüe (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) con control explícito sobre puntuación, verbatim y detección automática de idioma mediante tokens de prompt. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer de 48 capas (posiciones rotatorias, QK-norm) + decodificador Transformer de 8 capas con grouped-query attention |
| Parametros totales | 2.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; verificación con padding hasta 2.800 frames) |
| Tipos de cuantizacion | fp32, fp16 (solo codificador), int8 dinámica (MatMul; convoluciones en fp32) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con sidecar `.onnx_data`); tokenizer y config sin cambios respecto al upstream |

Tamaños de los grafos exportados:

| Nivel | Codificador | Tamaño | Decodificador | Tamaño |
|---|---|---:|---|---:|
| fp32 | `encoder_model.onnx` | 7.968 MB | `decoder_model_merged.onnx` | 604 MB |
| fp16 | `encoder_model_fp16.onnx` | 3.985 MB | `decoder_model_merged_fp16.onnx` | 202 MB |
| int8 | `encoder_model_int8.onnx` | 2.709 MB | `decoder_model_merged_int8.onnx` | 202 MB |

## Arquitectura y entrenamiento

La arquitectura `cohere_asr_v2` combina un codificador Conformer de 48 capas, que incorpora posiciones rotatorias y QK-norm, con un decodificador Transformer de 8 capas que emplea grouped-query attention. La exportación ONNX reorganiza el grafo para hoisting de las claves y valores de cross-attention en el codificador: `encoder_model*.onnx` recibe `input_features` de forma `(1, T, 128)` (features log-mel time-first) e `input_lengths` de forma `(1,)` int64, y devuelve `last_hidden_state` junto con los tensores `cross_attn.{i}.encoder.{key,value}`, calculados una vez por enunciado en lugar de una vez por token.

El codificador aplica máscara de longitud sobre los frames posteriores a `input_lengths`, de modo que las features pueden rellenarse con ceros hasta una longitud fija sin alterar la transcripción (útil en DirectML, que reoptimiza el grafo para cada forma de entrada). El decodificador usa únicamente atención con MatMul/Softmax (sin operadores contrib `MultiHeadAttention` ni `GroupQueryAttention`), lo que permite cargarlo en el execution provider de DirectML además de CPU y CUDA. La máscara causal se construye dentro del grafo y el decodificador recibe `input_ids`, `position_ids`, `cross_bias`, los tensores `cross_attn.*` elevados y `past_key_values.{i}.decoder.{key,value}`.

El nivel fp16 se aplica al codificador: pesos y activaciones en fp16, con el subgrafo de ángulos rotatorios en fp32 (fp16 no resuelve los ángulos) y RMSNorm a prueba de desbordamiento; entradas y salidas permanecen en fp32, por lo que es intercambiable con el codificador fp32. El decodificador fp16 es en realidad el decodificador int8 bajo el nombre del nivel, ya que en CPU los kernels fp16 son varias veces más lentos que fp32 e int8 es más rápido. El nivel int8 es cuantización dinámica de 8 bits de los pesos MatMul, con convoluciones en fp32; el decodificador usa una escala por canal de salida y el codificador una por tensor. La información sobre datos de entrenamiento, número de tokens, composición del dataset y uso de RLHF/DPO no está disponible en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) y transcripción multilingüe en 14 idiomas.
- Control de puntuación mediante el token `<|pnc|>` en el prompt.
- Modo verbatim frente a modo limpio: `<|verbatim|>` conserva disfluencias y `<|clean|>` las elimina.
- Detección automática de idioma mediante `<|unklang|>` o selección explícita con etiquetas `<|LANG|>`.
- Decodificación greedy hasta el token `<|endoftext|>`.
- Procesamiento de audio con features log-mel time-first de 128 dimensiones.
- Soporte de padding con máscara de longitud en el codificador, sin alterar la transcripción.
- Inferencia sobre ONNX Runtime con execution providers de CPU, CUDA y DirectML.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa audio en 14 idiomas con control de puntuación y modo verbatim, adecuado para generar actas con marcas de disfluencias o texto limpio según la preferencia del usuario.
- Subtitulado multilingüe: la selección explícita de idioma y el modo limpio permiten generar subtítulos sin muletillas para vídeo en producción, integrados en pipelines que consumen los grafos ONNX con ONNX Runtime.
- Atención al cliente con análisis de llamadas: la transcripción en tiempo casi real sobre CPU (decodificador int8 a unos 18 ms por token) permite procesar grabaciones de llamadas y extraer texto para sistemas de análisis de sentimiento o cumplimiento.
- Aplicaciones de escritorio en Windows: la exportación incluye soporte para el execution provider de DirectML y el proyecto WinSTT, lo que facilita integrar transcripción local en aplicaciones nativas sin depender de la nube.
- Investigación lingüística y corpus: la cobertura de 14 idiomas y la posibilidad de fijar el idioma evitan la detección automática cuando se trabaja con corpus etiquetados, y el modo verbatim conserva fenómenos del habla espontánea.
- Despliegue en servidores sin GPU: el nivel int8 reduce el codificador a 2.709 MB y el decodificador a 202 MB, lo que permite servir transcripción en máquinas x86 solo con CPU con un coste de memoria contenido.
- Transcripción de audio largo con padding fijo: la máscara de longitud del codificador permite rellenar features hasta una longitud fija (por ejemplo, 2.800 frames) sin cambiar la transcripción, útil en entornos que recompilan el grafo por forma de entrada.

## Benchmarks y rendimiento

Resultados de WER con decodificación greedy sobre la salida del codificador fp16, puntuados con el normalizador de Whisper:

| Conjunto de prueba | Clips | WER fp32 | WER int8 por canal (igual que fp32) | WER int8 por tensor (igual que fp32) |
|---|---:|---:|---:|---:|
| LibriSpeech test-clean (subconjunto) | 130 | 1,11% | 1,11% (128/130) | 1,11% (126/130) |
| FLEURS árabe (Egipto) dev (subconjunto) | 60 | 9,50% | 9,50% (60/60) | 9,59% (56/60) |

La columna "igual que fp32" cuenta los clips cuya secuencia de tokens es idéntica a la del decodificador fp32. El int8 por canal mantiene la precisión del decodificador fp32; el int8 por tensor diverge con más frecuencia y 4 bits (`MatMulNBits`, bloque 32) no resultó más rápido que int8 en CPU. Tiempo por token del decodificador en el execution provider de CPU (medido en WinSTT sobre un CPU x86 de escritorio): aproximadamente 28 ms en fp32 frente a 18 ms en int8.

Verificación frente a la referencia PyTorch: los niveles fp32 y fp16 reproducen la transcripción de referencia en los cuatro clips comprobados (árabe, alemán e inglés de 10 s y 25,7 s). Con padding a cero hasta 2.800 frames, fp32 se mantiene idéntico token a token; el nivel fp16 (con su decodificador int8) invierte un empate cercano en el clip de 25,7 s, generando un nombre de cita inventado ("RockTV" por "RockTiv"). El nivel int8 coincide en los clips alemán e inglés corto y difiere en una o dos palabras en los clips árabe e inglés largo; como su decodificador coincide con fp32, esas diferencias provienen del codificador int8.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 15,7 GB; para inferencia solo se carga un nivel. En fp32, codificador (7.968 MB) más decodificador (604 MB) superan los 8 GB; en fp16, codificador (3.985 MB) más decodificador (202 MB) caben en GPUs de 8 GB; en int8, codificador (2.709 MB) más decodificador (202 MB) caben en GPUs de 4-6 GB.
- GPU recomendadas: no se especifican modelos concretos en la documentación. El decodificador está optimizado para el execution provider de CPU, donde int8 es más rápido que fp16.
- GPU de consumo: la variante int8 (unos 2,9 GB en total) cabe en GPUs de consumo con 4 GB o más; la fp16 (unos 4,2 GB) requiere 6-8 GB.
- Opciones de despliegue: ONNX Runtime con execution providers de CPU, CUDA y DirectML. El proyecto WinSTT es el consumidor de referencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificador en CPU a unos 28 ms por token en fp32 y 18 ms por token en int8 (medido en WinSTT sobre CPU x86 de escritorio). No se proporcionan cifras de throughput ni latencia del codificador.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en la información proporcionada (no se incluyen resultados de Whisper, Parakeet ni otros sistemas). A continuación se comparan únicamente las variantes internas de esta exportación:

| Variante | Tamaño codificador | Tamaño decodificador | Precisión relativa | EP recomendado |
|---|---:|---:|---|---|
| fp32 | 7.968 MB | 604 MB | referencia | CPU, CUDA |
| fp16 | 3.985 MB | 202 MB (int8) | reproduce referencia en 4/4 clips; 1 divergencia con padding | CPU, CUDA, DirectML |
| int8 | 2.709 MB | 202 MB | coincide en 2/4 clips; 1-2 palabras de diferencia en los otros | CPU |

## Limitaciones y advertencias

- El codificador int8 ve el padding en sus rangos de cuantización dinámica, por lo que debe alimentarse con features sin padding; el resto de niveles admiten padding con máscara de longitud.
- Con padding a 2.800 frames, el nivel fp16 puede invertir empates cercanos y generar nombres propios inventados (caso documentado "RockTV" por "RockTiv").
- El nivel int8 puede diferir en una o dos palabras respecto a fp32 en clips de árabe e inglés largo, atribuible al codificador int8.
- El decodificador fp16 es en realidad int8; en CPU los kernels fp16 son varias veces más lentos que fp32, por lo que no debe esperarse una ganancia de velocidad del decodificador fp16.
- No se documentan sesgos conocidos, tasas de alucinación generales ni limitaciones de contexto más allá de las observadas en la verificación.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se desconoce la licencia y condiciones del modelo base más allá de lo indicado.
- El modelo está pensado para ASR; no se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- La información sobre datos de entrenamiento, número de tokens y proceso de alineación (RLHF/DPO) no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Masterx/cohere-transcribe-2.0-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Proyecto WinSTT: https://github.com/dahshury/WinSTT
