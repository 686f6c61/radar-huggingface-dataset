# audeolabs/kea-t

## Resumen

Kea-T es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por Audeo Labs. Se trata de una version ternaria del reconocedor `nvidia/parakeet-tdt-0.6b-v2` de NVIDIA, en la que todas las matrices grandes del encoder FastConformer de 24 capas (proyecciones de atencion, feed-forward y convoluciones pointwise, que suponen el 98% de los parametros del modelo) quedan restringidas a tres valores: -1, 0 y +1, con una escala FP32 por fila de salida. El objetivo es reducir drasticamente el peso y el coste computacional del modelo manteniendo una precision cercana a la del original.

La perdida de precision se recupera en gran medida mediante entrenamiento consciente de cuantizacion (QAT) con destilacion de conocimiento desde el modelo original. El resultado es un fichero de pesos de 180,8 MB frente a los 2.472 MB del `.nemo` original, con un WER medio de 6,84% frente a 6,45% del modelo FP32, y una latencia de 4,46 ms por clip de 10 segundos frente a 5,81 ms.

El modelo es relevante porque demuestra que es posible comprimir un ASR de produccion a pesos ternarios con una degradacion de precision contenida (0,39 puntos porcentuales de WER medio en siete conjuntos de evaluacion) y mejoras medibles en latencia, energia y VRAM. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer de 24 capas con decoder TDT (Token-and-Duration Transducer); encoder ternario |
| Parametros totales | 0,6B (modelo base Parakeet-TDT-0.6B-v2); 98% de parametros en matrices ternarias |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria {-1, 0, +1} con escala FP32 por fila de salida; modo expandido y modo compacto en el runtime propio; runtime de investigacion con activaciones INT8 en dos partes |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (`.nemo`); runtime CUDA propio `kea-kernels`; fichero de pesos de 180,8 MB |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

Kea-T parte del encoder FastConformer de 24 capas de Parakeet-TDT-0.6B-v2 y sustituye las matrices grandes (proyecciones de atencion, feed-forward y convoluciones pointwise) por pesos ternarios con una unica escala FP32 por fila de salida. El decoder mantiene la arquitectura TDT (Token-and-Duration Transducer) del modelo original. La cuantizacion se compensa con entrenamiento consciente de cuantizacion (QAT) combinado con destilacion de conocimiento desde el modelo FP32 original, de modo que el modelo ternario aprende a reproducir las salidas del profesor.

Los datos de entrenamiento y ajuste incluyen `espnet/yodas-granary`, `openslr/librispeech_asr`, `MLCommons/peoples_speech`, `facebook/voxpopuli` y `edinburghcstr/ami`, segun los metadatos de la model card. El modelo se distribuye con un runtime CUDA propio (`kea-kernels`) que implementa un modo expandido y un modo compacto; el modo compacto usa 1,27 GB de VRAM de proceso, un 41,8% menos que la build BF16 optimizada del original. Existe ademas un runtime de investigacion con activaciones INT8 en dos partes, mas rapido y energetamente mas eficiente, cuyos detalles se remiten a `RUNTIME.md`.

## Capacidades

- Reconocimiento automatico del habla en ingles con decodificacion greedy.
- Transcripcion de audio de distintas duraciones; se han medido clips de 3 s, 10 s y 30,04 s.
- Manejo de dominios variados: lectura limpia (LibriSpeech), reuniones (AMI), earnings calls (Earnings-22), YouTube (GigaSpeech), telefono (SPGISpeech), parlamento europeo (VoxPopuli) y Common Voice.
- Ejecucion eficiente en GPU con runtime CUDA propio, con modos expandido y compacto.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio multimodal ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo obtiene 10,42% de WER en AMI, por debajo del 11,15% del original FP32, lo que lo hace adecuado para diarizacion y resumen de reuniones corporativas en ingles.
- Subtitulado y transcripcion de video a gran escala: con 4,46 ms por clip de 10 s en una RTX 5090, permite procesar horas de audio en minutos y reducir coste por hora transcrita.
- Analisis de llamadas de resultados financieros: 11,72% de WER en Earnings-22, util para pipelines de mineria de transcripciones de earnings calls.
- Despliegue en entornos con VRAM limitada: el modo compacto usa 1,27 GB de VRAM de proceso, lo que permite ejecutar ASR junto a otros servicios en una misma GPU.
- Procesamiento por lotes en centros de datos con restricciones energeticas: 1,57 J por clip de 10 s frente a 1,90 J del original, relevante para flotas de transcripcion a gran escala.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de pesos ternarios en tareas de voz y para comparar con su hermano de 1 bit Kea-B.
- Transcripcion de audio telefónico y de dominio publico: 2,94% de WER en SPGISpeech y 6,19% en VoxPopuli lo hacen util para cumplimiento normativo y analitica de contact center.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, decodificacion greedy, conjuntos de test del bundle ESB):

| Modelo | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media de 7 | Common Voice |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original FP32 (puntuado por el autor) | 1,70 | 3,19 | 11,15 | 11,24 | 9,78 | 2,14 | 5,94 | 6,45 | 8,50 |
| Kea-T (este modelo) | 2,05 | 4,20 | 10,42 | 11,72 | 10,35 | 2,94 | 6,19 | 6,84 | 12,56 |

Metricas de eficiencia declaradas por el autor (RTX 5090 a 400 W, batch uno, clip de 10 s, modo expandido frente a build BF16 optimizada del original):

| Metrica | Kea-T | Original |
|---|---:|---:|
| Tamano del fichero de pesos | 180,8 MB | 2.472 MB |
| Latencia, clip de 10 s | 4,46 ms (23,2% menos) | 5,81 ms |
| Energia de GPU, clip de 10 s | 1,57 J (17,1% menos) | 1,90 J |
| VRAM de proceso, clip de 10 s | 1,89 GB (13,5% menos) | 2,18 GB |

El autor indica ademas que el runtime de investigacion con activaciones INT8 en dos partes alcanza 4,30 ms y aproximadamente 1,33 J por clip de 10 s, medidos en una sesion posterior, por lo que la comparacion energetica es aproximada. Los resultados de WER no estan verificados por un tercero (`verified: false`).

## Requisitos de hardware

- VRAM estimada: 1,89 GB de VRAM de proceso en modo expandido para un clip de 10 s; 1,27 GB en modo compacto; la build BF16 del original usa 2,18 GB.
- GPU recomendadas: RTX 5090 para las cifras de latencia publicadas; el modelo es lo bastante pequeno para caber en GPUs consumer de gama media y alta, aunque no se publican cifras para otras GPU.
- Cabe en GPU consumer: si, dado el tamano del fichero (180,8 MB) y la VRAM de proceso inferior a 2 GB.
- Opciones de despliegue: NeMo (libreria declarada) y runtime CUDA propio `kea-kernels`; el autor advierte que las cifras de velocidad requieren ese runtime y no `load_ternary.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,46 ms por clip de 10 s en RTX 5090 a 400 W en modo expandido; 4,30 ms con el runtime de investigacion INT8x2. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (7 sets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kea-T | 0,6B (encoder ternario) | no disponible | 6,84% | CC-BY-4.0 | Hugging Face, runtime propio |
| Parakeet-TDT-0.6B-v2 (original) | 0,6B | no disponible | 6,45% (puntuado por el autor) | no disponible en esta ficha | Hugging Face (NVIDIA) |
| Kea-B (hermano de 1 bit) | no disponible | no disponible | 7,05% | no disponible en esta ficha | Hugging Face, 105,3 MB |

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- La precision cae de forma notable en Common Voice (12,56% frente a 8,50% del original) y en LibriSpeech test-other (4,20% frente a 3,19%), lo que sugiere mayor sensibilidad a acentos, ruido y habla espontanea.
- Los resultados de WER estan declarados por el autor y marcados como no verificados; deben tratarse como orientativos.
- Las cifras de latencia, energia y VRAM requieren el runtime CUDA propio `kea-kernels`; no se garantizan con NeMo estandar ni con `load_ternary.py`.
- La comparacion energetica con el runtime INT8x2 es aproximada segun el propio autor.
- Riesgo de alucinacion en audio con ruido o fuera de dominio no cuantificado en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos de los datasets de entrenamiento y del modelo base NVIDIA.
- No se documentan sesgos demograficos ni linguisticos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/audeolabs/kea-t
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Modelo hermano Kea-B: https://huggingface.co/audeolabs/kea-b
- Kernels y runtime: https://github.com/audeolabs/kea-kernels
- Web de Audeo Labs: https://audeolabs.com
- Documentacion del runtime: RUNTIME.md (referenciado en la model card)
