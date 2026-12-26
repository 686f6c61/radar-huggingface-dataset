# dots-studio/dots.scribe

## Resumen

dots.scribe es un modelo de reconocimiento automatico del habla (ASR) con diarizacion de hablantes y atribucion de locutor, desarrollado por dots studio. Se construye como un fine-tuning del modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct y esta especializado en escenarios de "cocktail party": conversaciones reales con multiples hablantes que se solapan, donde detecta y transcribe habla concurrente en lugar de descartarla.

El modelo aborda el problema del habla solapada en reuniones, un caso historicamente problematico para los sistemas ASR y de diarizacion por separado. Segun la model card, alcanza un 91,9 % de recall sostenido en solapamientos y un 5,43 % de DER en el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones), de extremo a extremo y sin ventanas deslizantes ni diarizadores externos. Su arquitectura es MoE (Qwen3-Omni MoE Thinker), con 31.719.205.488 parametros totales en pesos, y contexto de 64K segun la documentacion del entrenamiento SFT.

Es relevante ahora porque propone un enfoque "overlap-first" con salida estructurada (JSON, RTTM, SRT, VTT) directamente desde el modelo, y porque complementa la familia con una variante destilada, dots.scribe-mini, basada en Qwen3-ASR-1.7B, orientada a ejecucion local en CPU o Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen3-Omni MoE Thinker); modelo base Qwen3-Omni-30B-A3B-Instruct |
| Parametros totales | 31.719.205.488 |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 64K (mencionado para el entrenamiento SFT); 20 minutos por peticion por defecto |
| Tipos de cuantizacion | BF16 y FP8 (checkpoints publicados); GGUF disponible para la variante mini |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 63,5 GB |
| Salidas | JSON, RTTM, SRT, VTT |

## Arquitectura y entrenamiento

dots.scribe parte de la arquitectura Qwen3-Omni MoE Thinker, un transformer con mezcla de expertos especializado en audio, texto y vision. El modelo se ha fine-tuneado sobre Qwen/Qwen3-Omni-30B-A3B-Instruct para una tarea concreta: transcripcion con atribucion de locutor y deteccion explicita de habla solapada. La innovacion central es "TM2S" (alineamiento temporal decimal intercalado), descrito en el informe tecnico como el mecanismo que permite emitir marcas temporales y de locutor dentro de la propia secuencia de texto generada.

En cuanto a datos, el informe tecnico describe entrenamiento con SFT sobre contexto de 64K y post-entrenamiento con "GSPO-token" (el README lo menciona como enfoque de reinforcement learning). Los datos incluyen generacion sintetica multiparte llamada "dual-track synthetic multi-party data generation", destinada a cubrir el solapamiento de hablantes. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset.

Las evaluaciones reportadas cubren reuniones bilingues, CHiME-8 NOTSOFAR-1, conversaciones fuera de dominio (OOD) y ASR de locutor unico.

## Capacidades

- Reconocimiento automatico del habla con transcripcion de audio en chino y en ingles.
- Diarizacion de hablantes integrada en el modelo, con atribucion de cada turno a un locutor.
- Deteccion y transcripcion explicita de habla solapada (overlap-first), capturando solapamientos sostenidos de 600 ms o mas.
- Generacion de salidas estructuradas en JSON, RTTM, SRT y VTT.
- Procesamiento de audio largo: hasta 20 minutos por peticion por defecto en el modelo de 30B; receta experimental para audio de escala horaria basada en fragmentos.
- Compatible con vLLM (etiqueta vllm; v0.32.0 mencionado en los badges) y con la libreria transformers.
- Soporte de Python 3.10 a 3.14 segun los badges de la model card.
- Capacidad multimodal heredada del modelo base (audio, texto y vision) no se detalla como soportada en la tarea afinada.
- No se indica soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Actas de reuniones multiparte: el modelo transcribe y atribuye cada intervencion a un locutor, generando un SRT o JSON listo para actas automaticas, gracias a la diarizacion integrada y a soportes de audio de hasta 20 minutos por peticion.
- Transcripcion de reuniones en salas con solapamiento: cuando varios participantes hablan a la vez, el enfoque overlap-first conserva ese habla en lugar de descartarla, lo que mejora la fidelidad en entornos reales de sala (el escenario evaluado en CHiME-8 NOTSOFAR-1).
- Generacion de subtitulos para contenido en chino e ingles: la salida directa en SRT y VTT permite integrar el modelo en un pipeline de subtitulado sin post-procesado de diarizacion externo.
- Analisis forense y revision de llamadas: el RTTM proporciona marcas de tiempo y locutor verificables para grabaciones con varios hablantes.
- Sistemas de captura de conocimiento en empresas: transcripcion de reuniones internas con separacion de hablantes para indexar y buscar por interviniente.
- Procesamiento local con la variante mini: dots.scribe-mini (basada en Qwen3-ASR-1.7B) permite ejecucion en Metal o CPU, con convertibilidad a GGUF, para transcripcion sin GPU dedicada.
- Evaluacion y benchmarking de sistemas de audio: el modelo como linea base end-to-end sin ventanas deslizantes ni diarizadores externos frente a pipelines tradicionales.

## Benchmarks y rendimiento

| Benchmark / Metrica | Valor | Notas |
|---|---|---|
| SOR@0.6s (recall de solapamiento sostenido) | 91,90 % | CHiME-8 NOTSOFAR-1, 160 sesiones ciegas |
| DER@0.25s | 5,43 % | CHiME-8 NOTSOFAR-1 |
| tcp@5s | 23,25 % | CHiME-8 NOTSOFAR-1 |
| dots.scribe-mini: cpWER/cpCER medio | 14,88 % | promedio de seis divisiones de reunion |
| dots.scribe-mini: DER medio | 6,26 % | promedio de seis divisiones de reunion |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Los datos de mini provienen del README y se comparan alli con 30B, MOSS y Nemotron 3.5, si bien las cifras de esos comparadores no figuran en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no se da una cifra explicita en la informacion; con 31,7B parametros, en BF16 el peso completo ocupa aproximadamente 63,4 GB, y en FP8 aproximadamente la mitad (checkpoint FP8 disponible).
- GPU recomendadas: no se especifican en la model card; por tamano, el checkpoint BF16 requiere hardware de al menos 80 GB (A100/H100) para inferencia sin cuantizacion adicional.
- GPU de consumo: no disponible como dato explicito para el modelo de 30B; la variante mini (1,7B) admite ejecucion local en CPU o Metal segun el README.
- Opciones de despliegue: vLLM (v0.32.0 indicado), transformers, Hugging Face Spaces (demo FP8), y para la mini, speech.cpp (Metal/CPU) y conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Audio: hasta 20 minutos por peticion por defecto en el modelo de 30B; la receta experimental de audio largo requiere verificacion de fragmentos incompletos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR/diarizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.scribe | 31,7B (MoE) | 64K (SFT) | 91,9 % SOR@0.6s; 5,43 % DER@0.25s en CHiME-8 NOTSOFAR-1 | Apache-2.0 | Hugging Face (BF16, FP8), vLLM |
| dots.scribe-mini | 1,7B (base Qwen3-ASR-1.7B) | no disponible | 14,88 % cpWER/cpCER; 6,26 % DER medios | Apache-2.0 | Hugging Face, ModelScope, GGUF |
| Qwen3-Omni-30B-A3B-Instruct | ~30B MoE | no disponible | no disponible | no disponible | Hugging Face |
| MOSS / Nemotron 3.5 | no disponible | no disponible | no disponibles en la informacion | no disponible | no disponible |

La comparativa detallada con MOSS y Nemotron 3.5 se menciona en el repositorio de GitHub del proyecto, pero las cifras concretas no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran zh y en; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion: no se documenta en la informacion disponible un analisis de alucinacion en transcripcion, aunque es un riesgo conocido en modelos generativos ASR.
- La receta de audio largo (escala horaria) es experimental y requiere reconciliacion manual de turnos en los limites de fragmento.
- La evaluacion a 40 minutos con vLLM offline esta incompleta segun el propio README.
- El modelo esta disenado especificamente para oraciones multiparte con solapamiento; el comportamiento en audio de locutor unico o en dominios muy distintos (OOD) esta evaluado pero no detallado en la informacion.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen3-Omni-30B-A3B-Instruct) por si su licencia impone restricciones adicionales.
- Los resultados de benchmarks provienen del README del autor; no se ha verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dots-studio/dots.scribe
- Checkpoint FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Variante mini: https://huggingface.co/dots-studio/dots.scribe-mini
- Variante mini en ModelScope: https://modelscope.ai/models/dots-studio/dots.scribe-mini
- Coleccion dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentacion de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.37240
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Space de Hugging Face (FP8): https://huggingface.co/spaces/dots-studio/dots-scribe
- Web de dots studio: https://studio.dots.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- README en chino: https://huggingface.co/dots-studio/dots.scribe/blob/main/README_zh.md
- Resultados de busqueda no relacionados con el modelo (Dots de OpenAI, dotsactive.com) y omitidos por no ser pertinentes.
