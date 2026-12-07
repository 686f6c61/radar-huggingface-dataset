# groxaxo/MOSS-Audio-Tokenizer-v2-EXL3-5bpw

## Resumen

MOSS-Audio-Tokenizer-v2-EXL3-5bpw es una versión cuantizada del tokenizador de audio neuronal MOSS-Audio-Tokenizer-v2 desarrollado por OpenMOSS-Team, publicada por el usuario groxaxo. Se trata de un códec neuronal de audio (encoder-decoder con cuantización vectorial residual, RVQ/RLFQ) que transforma audio en tokens discretos y viceversa, y que se emplea como componente de códec dentro de una pila de síntesis de voz (TTS) junto al modelo MOSS-TTS-Local-Transformer-v1.5. La versión aquí descrita aplica cuantización EXL3 de 5 bits por pesos (trellis K=5) sobre las capas lineales de los transformers del encoder y del decoder, manteniendo el resto de parámetros en FP32.

El modelo original cuenta con 2.123.701.248 parámetros lógicos únicos, de los cuales 736 matrices han sido cuantizadas de forma nativa con EXL3. El resultado es un payload de tensores de 1,292 GiB y un repo de 1,4 GB, lo que permite ejecutar el códec en una GPU de consumo con una huella de VRAM notablemente menor que la versión en BF16/FP32. La licencia es Apache 2.0, lo que facilita su uso comercial, y los idiomas declarados son inglés y español.

La relevancia de esta ficha radica en que documenta un caso de cuantización agresiva de un códec de audio con kernels personalizados de ExLlamaV3, incluyendo mediciones end-to-end de factor de tiempo real (RTF) y consumo de VRAM. Es un ejemplo útil para evaluar si la reducción de memoria justifica la penalización de velocidad en pipelines de TTS en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal de audio con transformers encoder/decoder y cuantización vectorial residual (RVQ/RLFQ); capas lineales cuantizadas con EXL3 trellis K=5 |
| Parametros totales | 2.123.701.248 parámetros lógicos únicos (el recuento automático del Hub puede diferir al contar elementos de almacenamiento empaquetados) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5 bits por peso (trellis K=5) en 736 matrices; resto de parámetros en FP32 |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con kernels empaquetados EXL3; requiere loader personalizado (custom-code) |

## Arquitectura y entrenamiento

El modelo base es un tokenizador de audio con arquitectura encoder-decoder basada en transformers, complementada con cuantización vectorial residual (RVQ/RLFQ) para discretizar las representaciones latentes en múltiples codebooks. La versión cuantizada conserva el grafo PyTorch original de MOSS y sustituye las capas lineales de los transformers del encoder y del decoder por kernels EXL3 empaquetados. Las proyecciones de codebook, las proyecciones de entrada/salida de etapa, las normas, las escalas de capa y todos los parámetros no objetivo permanecen en FP32 para preservar la fidelidad del códec.

La cuantización emplea LDLQ calibrado con activaciones, regularización sigma de 0,025, escalado multiplicativo y guardas de rango por fila en potencias de dos. El proceso de conversión y la síntesis del modelo se ejecutaron en una NVIDIA RTX 3090 con host i7-12700KF. El bits efectivos serializados por parámetro original único son 5,225, incluyendo parámetros protegidos de alta precisión y metadatos de escala y empaquetado. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF/DPO, ya que la model card se centra en el proceso de cuantización.

## Capacidades

- Tokenización y detokenización de audio: convierte formas de onda en tokens discretos y reconstruye audio a partir de ellos.
- Soporte de audio estéreo a 48 kHz en el pipeline de síntesis asociado.
- Integración en pipelines de TTS: se usa como códec junto al modelo MOSS-TTS-Local-Transformer-v1.5.
- Operación con 12 codebooks RVQ fijos en las pruebas del pipeline TTS.
- Idiomas inglés y español declarados.
- Ejecución en GPU de consumo gracias a la reducción de VRAM (hasta 4,73 GiB de pico asignado en el perfil exl3_exl3).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada en sentido amplio; el pipeline declarado es feature-extraction y síntesis.

## Casos de uso

- Síntesis de voz local en GPU de consumo: el par EXL3 (TTS + códec) permite generar audio a 48 kHz estéreo con un pico de VRAM de 4,73 GiB, adecuado para estaciones de trabajo con RTX 3090 o similares.
- Prototipado de pipelines TTS en investigación: el RTF medido de 0,5151 en el perfil exl3_exl3 (1,94 veces más rápido que tiempo real) permite iterar sobre prompts y semillas sin esperas largas.
- Servicio de TTS en el borde o en servidores modestos: la reducción del 70,8 % de VRAM frente al pipeline BF16/FP32 facilita el despliegue en máquinas con una sola GPU.
- Generación de audiolibros o locuciones multilingües en inglés y español: el pipeline acepta texto y parámetro de idioma, y produce WAV estéreo de 48 kHz listo para postproducción.
- Evaluación de cuantización EXL3 sobre códecs de audio: sirve como referencia reproducible para medir el equilibrio entre memoria, RTF y fidelidad de reconstrucción.
- Integración en herramientas de accesibilidad: conversión de texto a voz en local para lectores de pantalla o asistentes, con licencia Apache 2.0 que permite uso comercial.
- Despliegue vía proxy HTTP: la model card documenta un servidor en el puerto 12434 con RTF HTTP en caliente de 0,7887, útil para integrar el códec en servicios REST internos.

## Benchmarks y rendimiento

La model card proporciona mediciones end-to-end de RTF (tiempo de síntesis dividido por duración del audio; menor es mejor) sobre cuatro prompts retenidos en inglés y español y dos semillas:

| Perfil | RTF agrupado | RTF mediana | VRAM pico asignada (GiB) |
|---|---:|---:|---:|
| bf16_fp32 | 0,4009 | 0,3989 | 16,20 |
| exl3_fp32 | 0,5171 | 0,5169 | 11,35 |
| exl3_exl3 | 0,5151 | 0,5124 | 4,73 |

El par EXL3 completo redujo la VRAM pico un 70,8 %, con un RTF 1,28 veces el del pipeline original, manteniéndose 1,94 veces más rápido que tiempo real. En despliegue proxy HTTP se midió un RTF agrupado en caliente de 0,7887 (incluyendo proxy y transporte) y un RTF de cabecera de backend de 0,5657. El calentamiento en frío excluido fue de 21,567 segundos de HTTP para 4,88 segundos de audio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que la tarea es de audio y no de lenguaje.

## Requisitos de hardware

- VRAM estimada: 4,73 GiB de pico asignado en el perfil exl3_exl3 (TTS + códec cuantizados); 11,35 GiB en exl3_fp32; 16,20 GiB en bf16_fp32.
- GPU recomendadas: NVIDIA RTX 3090 (usada para la conversión y las mediciones), RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3090 y superiores con el par EXL3; el códec aislado requiere aún menos memoria.
- Opciones de despliegue: runtime ExLlamaV3 fijado a la revisión 02aef45cd681b960a00afcd0749a4ab99e6c1bfe, más Transformers, accelerate, safetensors, soundfile, torchaudio y NumPy. No es compatible con AutoModel.from_pretrained por defecto; requiere loader personalizado.
- Latencia y throughput: RTF de 0,5151 en el par EXL3 (aproximadamente 1,94 veces más rápido que tiempo real); RTF HTTP en caliente de 0,7887 con proxy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RTF / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Audio-Tokenizer-v2-EXL3-5bpw | 2.123.701.248 lógicos | no disponible | RTF 0,5151 en par EXL3; VRAM pico 4,73 GiB | Apache 2.0 | Hugging Face (groxaxo) |
| MOSS-Audio-Tokenizer-v2 (original) | 2.123.701.248 | no disponible | RTF 0,4009 en BF16/FP32; VRAM pico 16,20 GiB | Apache 2.0 | Hugging Face (OpenMOSS-Team) |
| MOSS-TTS-Local-Transformer-v1.5-EXL3-5bpw | no disponible | no disponible | Componente TTS del par; RTF conjunto 0,5151 | Apache 2.0 | Hugging Face (groxaxo) |

No se dispone de datos de otros códecs de audio comparables (por ejemplo, EnCodec o SoundStream) en la información proporcionada; la comparativa se limita a las variantes del propio ecosistema MOSS.

## Limitaciones y advertencias

- La cuantización EXL3 introduce una penalización de velocidad: el RTF del par EXL3 es 1,28 veces el del pipeline original BF16/FP32.
- El modelo requiere un loader personalizado y una revisión fijada de ExLlamaV3; AutoModel.from_pretrained está bloqueado deliberadamente para evitar cargar pesos empaquetados como no cuantizados.
- La calidad del códec a otros niveles de RVQ distintos de los 12 codebooks fijos del pipeline TTS no está establecida.
- Los mismos prompts y semillas pueden producir duraciones de audio distintas tras la cuantización, lo que afecta a las comparaciones de RTF.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un códec de audio, el riesgo principal es de fidelidad de reconstrucción, no de generación de texto.
- Los idiomas declarados son solo inglés y español; no hay evidencia de soporte para otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el uso de kernels EXL3 y del runtime ExLlamaV3 puede estar sujeto a sus propias licencias y requisitos de compilación CUDA.
- Las mediciones de RTF incluyen la máquina cliente y el transporte de red en el caso HTTP, por lo que no son directamente comparables entre entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/groxaxo/MOSS-Audio-Tokenizer-v2-EXL3-5bpw
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
- Modelo TTS asociado: https://huggingface.co/groxaxo/MOSS-TTS-Local-Transformer-v1.5-EXL3-5bpw
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Revisión fijada de ExLlamaV3: 02aef45cd681b960a00afcd0749a4ab99e6c1bfe
- Revisión fijada del modelo base: f6e20e543b33d2c252a7ef71bdf8aa71e5ff9169
