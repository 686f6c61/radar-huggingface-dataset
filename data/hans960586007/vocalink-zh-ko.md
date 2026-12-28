# Hans960586007/vocalink-zh-ko

## Resumen

VocaLink zh-ko es un modelo de traduccion automatica neuronal chino-coreano derivado de la familia Marian OPUS-MT. Lo publica el usuario Hans960586007 el 25 de diciembre de 2026 dentro del proyecto VocaLink, una aplicacion de traduccion de voz sin conexion, y se distribuye como pesos ONNX ya cuantizados en int8 para ejecucion en dispositivos moviles.

El modelo parte de los pesos PyTorch de `shun89/opus-mt-zh-ko` (a su vez un ajuste fino de los modelos OPUS-MT de Helsinki-NLP) y anade un proceso de exportacion a ONNX con `optimum` y cuantizacion dinamica per-channel QUInt8 con `onnxruntime.quantization`. El resultado pesa 0,2 GB en el repositorio y se divide en tres grafos: encoder, decoder para el primer paso y decoder con KV cache para los pasos siguientes.

Su interes practico es limitado pero concreto: es una de las pocas conversiones ONNX int8 publicas para traduccion zh-ko lista para inferencia CPU offline, con un formato de decodificador separado que permite cachear el historial de atencion y mantener latencias bajas en un telefono. La model card es muy escueta en evaluacion y no aporta metadatos de metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian OPUS-MT (6 capas de encoder, 6 de decoder, d_model=512) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica per-channel (QUInt8) sobre ONNX; los pesos originales son fp32 |
| Idiomas soportados | chino (zh) como origen y coreano (ko) como destino; etiqueta general `translation` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_quantized.onnx`, `decoder_with_past_model_quantized.onnx`); tokenizador SentencePiece `source.spm` y `target.spm` |

## Arquitectura y entrenamiento

Marian es un transformer seq2seq de codificador y decodificador independientes, con atencion multi-cabeza y d_model de 512. El modelo original tiene 6 capas en el encoder y 6 en el decoder, y una dimension de cabeza de 64 con 8 cabezas (nombre 8 x 64 = 512), tal como confirman las formas del KV cache que se documentan en la ficha (`past_key_values.{i}.{decoder,encoder}.{key,value}`, `i = 0..5`). La segmentacion usa modelos SentencePiece independientes para origen y destino.

No hay informacion publica en la model card sobre el numero de tokens de entrenamiento, la composicion del corpus, ni sobre si hubo ajuste con RLHF o DPO; se trata de un modelo heredado de la cadena `Helsinki-NLP/OPUS-MT` -> `shun89/opus-mt-zh-ko` -> cuantizacion ONNX. La contribucion tecnica de este repositorio es la conversion a ONNX con `optimum` y la cuantizacion dinamica int8 per-channel con `onnxruntime.quantization`, junto con el empaquetado de los tres grafos y los tokenizadores. Los tokens especiales en la configuracion generativa son `decoder_start_token_id=65000`, `eos_token_id=0` y `pad_token_id=65000`, y la decodificacion se hace de forma greedy en el ejemplo oficial.

## Capacidades

- Traduccion de texto del chino al coreano (sentido unico, no bidireccional).
- Segmentacion con SentencePiece para el par zh-ko, con modelos `source.spm` y `target.spm`.
- Decodificacion autoregresiva greedy a partir de `decoder_input_ids`, con KV cache gestionado en el grafo `decoder_with_past_model_quantized.onnx`.
- Inferencia completamente offline en CPU con onnxruntime (`CPUExecutionProvider`) y ONNX int8; no requiere GPU.
- Encapsulable en aplicaciones con Objective-C++ en iOS y Kotlin en Android, como muestra el propio proyecto VocaLink.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes o razonamiento multi-step: no disponible.
- Capacidad multilingue adicional: no disponible (se documenta unicamente el par zh -> ko).
- Capacidad de vision o audio: no disponible; la traduccion de voz la resuelve la app en otro modulo (ASR previo).

## Casos de uso

- Traduccion de voz offline para turismo: el encoder int8 + decoder con KV cache caben en un telefono, y el modelo traduce en local sin salir a red. Es util en escenarios de viaje a Corea o para usuarios chinos en Corea sin plan de datos.
- Subtitulado o traduccion en directo en aplicaciones moviles ligeras: el grafo `decoder_with_past_model_quantized.onnx` reutiliza `past_key_values` y evita revaluar toda la secuencia, lo que reduce el trabajo por token en frases cortas de conversacion.
- Prototipado rapido de un traductor zh-ko en CPU: el repositorio incluye los tres graficos ONNX y los tokenizadores en un solo tarball de 0,2 GB; se puede cargar con onnxruntime en un script Python de pocas lineas.
- Integracion en un pipeline de ASR + MT + TTS embebido: el modelo actua como escalon intermedio entre un reconocedor de voz en chino y un sintetizador de voz en coreano, ambos con onnxruntime, sin necesidad de servidores externos.
- Traduccion de interfaces y textos de corta longitud que pasan por un dispositivo con restricciones de conectividad (terminales de estadio, museos, transporte): el par zh-ko cubre el caso mas frecuente de clienca china y obras en coreano.
- Ejecucion de cadenas multivistas o A/B de cuantizacion: al estar en ONNX int8, permite medir el efecto de la cuantizacion frente al modelo fp32 original en un entorno reproducible.
- Evaluacion comparativa frente a modelos Marian casino: al ser Apache-2.0, se puede reutilizar libremente en pruebas academicas y comparativas frente a otros derivados zh-ko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion es cualitativa, autodeclarada por el autor con decodificacion greedy:

| Fuente (zh) | Traduccion (ko) |
|---|---|
| 请问去广州塔怎么走？ | 광탑에 어떻게 가는지 부탁드립니다. |
| 你好，很高兴认识你。 | 안녕하세요, 당신을 만나서 반갑습니다. |

No se han publicado metricas BLEU, COMET, chrF ni evaluaciones en test set estandar (por ejemplo WMT o FLORES).

## Requisitos de hardware

- VRAM: al ser ONNX int8 con ~0,2 GB de repositorio, la huella en memoria ronda unos cientos de megabytes; el dato exacto de RAM pico no esta disponible. Se puede ejecutar sin GPU con `CPUExecutionProvider`.
- GPU recomendadas: no necesita GPU. Si se emplea GPU, el grafico ONNX es compatible con `CUDAExecutionProvider` en cualquier tarjeta con CUDA (RTX 3060 o superior, T4, A100, H100) siempre que onnxruntime-gpu pueda ejecutar los kernels QInt8 correspondientes; no se documentan datos de latencia ni throughput.
- En GPU de consumo: cabe con holgura en cualquier RTX, pero el modelo esta disenado para CPU de movil; no se aportan cifras de rendimiento en GPU.
- Despliegue: onnxruntime (CPUExecutionProvider) es la via documentada; llama.cpp, Ollama, vLLM y TGI no son compatibles o no estan documentados para este formato; transformers puede cargar la familia base Marian, pero no los graficos ONNX cuantizados de este repositorio.
- Latencia y throughput: no disponibles. La decodificacion recomendada es greedy con KV cache para los pasos a partir del primero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hans960586007/vocalink-zh-ko | no disponible | no disponible | solo evaluacion cualitativa del autor | Apache-2.0 | repositorio ONNX int8 en Hugging Face |
| shun89/opus-mt-zh-ko | no disponible | no disponible | base sin cuantizar; el resultado depende de su evaluacion upstream | Apache-2.0 | Hugging Face, en PyTorch |
| Helsinki-NLP/opus-mt-zh-ko | arquitectura Marian 6+6, d_model=512 (family standard) | no disponible | modelos OPUS-MT con benchmarks publicados en la model card original, no disponibles aqui | CC-BY-4.0 o Apache-2.0 segun version | Hugging Face, biblioteca Marian/transformers |
| NLLB-200 (630M, 1.3B) | 630M, 1.3B | no disponible | benchmarks publicados en el paper de NLLB | no commercially (CC-BY-NC 4.0 en versiones abiertas) | Hugging Face, formato safetensors |

La principal diferencia frente a `shun89/opus-mt-zh-ko` es el formato (ONNX int8 separado) y el peso (0,2 GB); frente a NLLB, la licencia permisiva y la ligereza para dispositivos moviles.

## Limitaciones y advertencias

- Unidireccional: solo traduce zh -> ko; no se documenta el sentido inverso.
- No hay metadatos de entrenamiento ni de evaluacion; el autor declara que la evaluacion es propia, con dos frases, y en decodificacion greedy, por lo que los sesgos, la fidelidad en dominios tecnicos y el comportamiento en entradas largas no estan garantizados.
- No se indica la longitud maxima de contexto; para frases largas o documentos pueden aparecer truncamientos o degradar la calidad.
- El tokenizador es SentencePiece con `source.spm`/`target.spm` separados; quien use `transformers` directamente con `AutoTokenizer` puede recibir un tokenizador distinto al del repo y obtener resultados incoherentes. La inferencia debe hacerse con onnxruntime y los spm incluidos.
- La cuantizacion int8 dinamica per-channel introduce una perdida de calidad no medida frente al modelo fp32 original.
- Aunque la licencia Apache-2.0 permite uso comercial, la cadena de licencias (Helsinki-NLP OPUS-MT -> shun89 -> este repo) puede tener matices segun la version del modelo original; conviene revisar `LICENSE` y los terminos del modelo consecutivo en el repositorio.
- No dispone de soporte documentado de beam search ni de decodificacion asistida; solo se prueba greedy.
- La fecha de creacion (2025-12-25) y la ausencia de likes descargas (63 descargas, 0 likes) indican que se trata de un proyecto personal sin validacion externa.
- Etiquetas `endpoints_compatible` y `region:us` provienen de los metadatos de Hugging Face; no implican un endpoint gestionado propio ni un servicio de inferencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hans960586007/vocalink-zh-ko
- Modelo base referenciado en la model card: https://huggingface.co/shun89/opus-mt-zh-ko
- Familia OPUS-MT de Helsinki-NLP: https://huggingface.co/Helsinki-NLP
- Documentacion de Optimum para exportacion ONNX: https://huggingface.co/docs/optimum
- Documentacion de onnxruntime quantisation: https://onnxruntime.ai/docs/performance/model-optimizations/quantisation.html
- Documentacion de SentencePiece: https://github.com/google/sentencepiece
