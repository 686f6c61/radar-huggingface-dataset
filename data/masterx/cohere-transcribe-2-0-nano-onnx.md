# Masterx/cohere-transcribe-2.0-nano-ONNX

## Resumen

Cohere Transcribe 2.0 Nano ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado por Cohere Labs. El modelo original cuenta con 450 millones de parámetros, soporta 14 idiomas y se distribuye bajo licencia Apache 2.0. Esta versión ONNX ha sido exportada manualmente por el usuario Masterx para el proyecto WinSTT, una aplicación de transcripción para Windows.

La arquitectura `cohere_asr_v2` combina un codificador Conformer de 24 capas con posiciones rotatorias y QK-norm, junto con un decodificador Transformer de 4 capas con grouped-query attention. La exportación ONNX no es una conversión de un grafo antiguo, sino una exportación nueva desde los pesos de referencia en PyTorch, lo que garantiza compatibilidad con la arquitectura actual del modelo.

La relevancia de esta versión radica en su orientación a la inferencia en entornos de escritorio y sin GPU dedicada: ofrece tres niveles de precisión (fp32, fp16 e int8) con grafos optimizados para el Execution Provider de DirectML, CPU y CUDA. Esto permite desplegar transcripción multilingüe en hardware de consumo con un tamaño de repositorio de 3,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder (24 capas, rotary positions, QK-norm) + Transformer decoder (4 capas, grouped-query attention) |
| Parametros totales | 450M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa utterances completas con enmascaramiento por longitud) |
| Tipos de cuantizacion | fp32, fp16, int8 (cuantizacion dinamica de pesos MatMul) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con sidecar `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `cohere_asr_v2`, compuesta por un codificador Conformer de 24 capas que incorpora posiciones rotatorias y QK-norm, y un decodificador Transformer de 4 capas con grouped-query attention. La exportación ONNX introduce varias optimizaciones respecto al grafo de referencia: las claves y valores de cross-attention se elevan (hoist) al codificador, calculándose una vez por utterance en lugar de una vez por token; el codificador aplica enmascaramiento por longitud para permitir padding a una longitud fija sin alterar la transcripción; y el decodificador utiliza únicamente operaciones MatMul/Softmax, sin operadores contrib de `MultiHeadAttention` ni `GroupQueryAttention`, lo que garantiza compatibilidad con DirectML, CPU y CUDA.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card únicamente documenta el proceso de exportación y cuantización, no el entrenamiento del modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) y transcripción en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `<|unklang|>`.
- Control de puntuación y mayúsculas mediante el token `<|pnc|>`.
- Modo verbatim (transcripción literal con disfluencias) o modo clean (elimina disfluencias) mediante los tokens `<|verbatim|>` y `<|clean|>`.
- Decodificación greedy hasta el token `<|endoftext|>`.
- Procesamiento de utterances completas con enmascaramiento por longitud para padding fijo.
- Compatibilidad con múltiples Execution Providers: CPU, CUDA y DirectML.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones de escritorio Windows: la exportación incluye grafos optimizados para DirectML y CPU, lo que permite integrar el modelo en herramientas nativas sin requerir GPU dedicada, con el decodificador int8 ejecutándose a unos 9 ms por token en CPU x86.
- Subtitulado automático multilingüe: el soporte de 14 idiomas y la detección automática de lengua permiten generar subtítulos en vídeos con hablantes de distintos idiomas sin configurar manualmente el idioma de entrada.
- Dictado por voz en herramientas de productividad: el modo clean elimina disfluencias, lo que resulta adecuado para convertir voz en texto limpio en editores de documentos o correos.
- Transcripción de llamadas de atención al cliente: el modelo procesa utterances completas y puede integrarse en pipelines de post-procesado para generar actas o resúmenes a partir de grabaciones.
- Indexación y búsqueda de contenido audiovisual: la transcripción en varios idiomas permite generar índices de texto searchable sobre archivos de audio y vídeo.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real en entornos de escritorio con hardware modesto, gracias a los niveles int8 y fp16 que reducen el uso de memoria y aceleran la inferencia.
- Procesamiento por lotes en servidores CPU: el decodificador int8 mantiene la precisión del fp32 (según los tests de WER documentados) y reduce el tiempo por token, lo que lo hace adecuado para transcripciones masivas sin GPU.

## Benchmarks y rendimiento

La model card documenta resultados de WER (Word Error Rate) comparando el decodificador fp32 con las variantes int8, usando codificador fp16 y decodificación greedy con el normalizador de Whisper:

| Conjunto de prueba | Clips | WER fp32 | WER int8 per-channel | WER int8 per-tensor |
|---|---:|---:|---:|---:|
| LibriSpeech test-clean (subconjunto) | 300 | 1,97% | 1,98% (295/300 idénticos) | 1,98% (276/300 idénticos) |
| FLEURS alemán dev (subconjunto) | 99 | 6,04% | 6,04% (97/99 idénticos) | 5,94% (93/99 idénticos) |
| FLEURS español dev (subconjunto) | 100 | 2,89% | 2,89% (99/100 idénticos) | 2,89% (92/100 idénticos) |
| FLEURS árabe (Egipto) dev (subconjunto) | 100 | 11,85% | 11,90% (98/100 idénticos) | 12,00% (90/100 idénticos) |

Tiempo por token del decodificador en CPU (Execution Provider CPU, medido en WinSTT sobre CPU x86 de escritorio): aproximadamente 15,5 ms en fp32 frente a 9 ms en int8. La cuantización a 4 bits (`MatMulNBits`, bloque 32) no resultó más rápida que int8 en CPU.

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los grafos permite estimar el uso de memoria. Codificador fp32: 1.469 MB; fp16: 735 MB; int8: 498 MB. Decodificador fp32: 369 MB; fp16: 143 MB; int8: 143 MB.
- GPU recomendadas: no se especifican modelos concretos; la exportación está optimizada para DirectML (GPU de consumo en Windows), CPU y CUDA.
- Cabe en GPU de consumo: sí, especialmente en las variantes fp16 e int8, dado que el codificador int8 ocupa 498 MB y el decodificador int8 143 MB.
- Opciones de despliegue: ONNX Runtime con Execution Providers CPU, CUDA y DirectML. El proyecto WinSTT es el consumidor de referencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificador a ~9 ms por token en int8 y ~15,5 ms en fp32 sobre CPU x86 de escritorio. No se documenta throughput global ni latencia extremo a extremo.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en la información proporcionada. La model card no incluye comparaciones con alternativas como Whisper, Wav2Vec2 ni otros sistemas de transcripción.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX (este) | 450M | no disponible | 14 | Apache 2.0 | ONNX |
| CohereLabs/cohere-transcribe-2.0-nano | 450M | no disponible | 14 | Apache 2.0 | PyTorch (referencia) |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El WER en árabe (Egipto) es notablemente superior (11,85% en fp32) al de inglés (1,97%) y español (2,89%), lo que indica un rendimiento desigual entre idiomas.
- La cuantización int8 per-tensor introduce mayor deriva respecto al fp32 que la per-channel (por ejemplo, 90/100 clips idénticos frente a 98/100 en árabe), por lo que se recomienda usar per-channel para preservar precisión.
- El codificador int8 no admite padding: sus rangos de cuantización dinámica ven el padding, por lo que debe alimentarse con características sin padding, a diferencia de las variantes fp32 y fp16.
- El decodificador fp16 no es funcionalmente fp16: la variante `decoder_model_merged_fp16.onnx` es en realidad el decodificador int8, ya que los kernels fp16 son varias veces más lentos que fp32 en CPU.
- El modelo está diseñado para utterances completas; no se documenta procesamiento en streaming ni ventanas deslizantes.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos en la información proporcionada, aunque al ser un modelo ASR el riesgo principal es la transcripción errónea de audio con ruido o acentos no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base en CohereLabs/cohere-transcribe-2.0-nano.
- El repositorio tiene 72 descargas y 0 likes, lo que indica una adopción todavía muy limitada y poca validación por parte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Masterx/cohere-transcribe-2.0-nano-ONNX)
- [Modelo base CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [Proyecto WinSTT](https://github.com/dahshury/WinSTT)
