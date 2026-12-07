# BuildmindAI/SANA-Video-2.5-FewStep-NVFP4

## Resumen

SANA-Video 2.5 FewStep NVFP4 es una exportación cuantizada en NVFP4 (pesos y activaciones de 4 bits) del checkpoint few-step del modelo de generación de vídeo SANA-Video 2.5 desarrollado por NVIDIA (Efficient-Large-Model). La conversión la firma BuildmindAI y reduce los pesos del transformer a 10,01 GB en 24 shards, manteniendo el resto de tensores en su precisión original. Se trata de un modelo de difusión text-to-video (con salida de audio estéreo) pensado para ejecutarse en GPUs de consumo como la RTX 5090.

El modelo resuelve la generación de clips de vídeo de 5 segundos a 1344×768 y 24 fps con audio, mediante un denoiser de pocos pasos (4 pasos de denoising en el smoke test). La arquitectura subyacente es la de SANA-Video 2.5, un transformer de difusión con VAE LTX2 para vídeo; la cuantización NVFP4 se aplica a 1.110 capas lineales alineadas del transformer, lo que permite mantener el denoiser residente en memoria de GPU (9,32 GiB de pesos residentes) durante la inferencia.

La relevancia actual radica en que demuestra la viabilidad de la cuantización NVFP4 de extremo a extremo para modelos de vídeo generativo en hardware de consumo: un clip de 5 segundos se completa en 55,76 s end-to-end (con offload por bloques) o en torno a 28,2 s por pasada en caliente con el transformer residente, con un pico de asignación de PyTorch de 18,96 GiB. El repo es de reciente creación (diciembre de 2026) y no registra descargas ni likes, por lo que su adopción es aún incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (SANA-Video 2.5) con VAE LTX2 para vídeo; cuantización NVFP4 W4A4 en 1.110 capas lineales |
| Parametros totales | no disponible (pesos empaquetados: 10,01 GB en 24 shards; 4.726 tensores del transformer) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) con activaciones dinámicas de 4 bits; resto de tensores en precisión upstream |
| Idiomas soportados | no disponible (el pipeline es text-to-video; el codificador de texto proviene de la configuración upstream) |
| Licencia | other: apache-2.0-and-minimax-h3-community (Apache 2.0 para pesos NVIDIA + MiniMax H3 Community License para el checkpoint few-step) |
| Formato de pesos | safetensors (SANA-Video-2.5-FewStep-NVFP4.safetensors, 10.010.346.456 bytes) |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del checkpoint few-step de SANA-Video 2.5, un modelo de difusión para generación de vídeo con audio. La cuantización NVFP4 convierte los pesos de 1.110 capas lineales alineadas del transformer de BF16 a FP4 empaquetado, con activaciones dinámicas de 4 bits; el resto de tensores (incluidos los del VAE y el codificador de texto) conservan la precisión original del modelo upstream. El checkpoint contiene 4.726 tensores del transformer y metadatos `quantization_manifest` embebidos que el runner lee directamente para aplicar la configuración de cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, ya que la model card del export no detalla el entrenamiento del modelo base. El checkpoint few-step fue destilado por NVIDIA usando MiniMax H3, lo que impone la licencia comunitaria de MiniMax H3 sobre el uso del checkpoint. La innovación técnica destacable es la propia cuantización NVFP4 W4A4 con TorchAO 0.16.0 para multiplicación de matrices escalada, junto con el uso de decodificación VAE LTX2 con muestreo mixto temporal y espacial, y la posibilidad de block offload del transformer para reducir el pico de memoria.

## Capacidades

- Generación de vídeo text-to-video: clips de 5 segundos a 1344×768 y 24 fps.
- Generación de audio asociada al vídeo: salida estéreo a 32 kHz.
- Denoising en pocos pasos: 4 pasos de denoising en el smoke test, con modo de prompt rápido (`--prompt_mode fast`).
- Control de semilla y duración mediante parámetros del runner (`--seed`, `--duration`, `--steps`).
- Ejecución con transformer residente en GPU o con block offload para GPUs con menos VRAM.
- Decodificación VAE LTX2 con soporte de layout mixto de upsampling temporal y espacial.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, multilingüismo explícito ni modos de razonamiento (thinking) para este modelo.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeos de 5 segundos a 1344×768 con audio, adecuado para piezas de redes sociales; el modo few-step de 4 pasos reduce el coste por iteración.
- Prototipado rápido de storyboards: con 28,2 s por pasada en caliente en una RTX 5090, un equipo puede iterar decenas de variaciones de una escena en minutos usando semillas distintas.
- Previsualización de escenas con audio sincronizado: la salida estéreo a 32 kHz permite evaluar ritmo y ambiente sonoro antes de una producción final.
- Investigación en cuantización de modelos generativos: el checkpoint sirve como referencia reproducible de NVFP4 W4A4 en un transformer de difusión de vídeo, con manifiesto de cuantización embebido y cifras de memoria publicadas.
- Despliegue en estaciones de trabajo con GPU de consumo: con 9,32 GiB de pesos residentes y un pico de 18,96 GiB, cabe en una RTX 5090 de 32 GB, lo que permite generar vídeo localmente sin clúster.
- Evaluación comparativa de pipelines de decodificación VAE: el modelo permite medir decodificación tileada (4,73 s) frente a no tileada (1,73 s) sobre latentes sintéticos de la misma forma.
- Integración en herramientas de creación de contenido: el runner acepta archivos de prompt y parámetros de duración, semilla y pasos, lo que facilita su inclusión en scripts de generación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo generativo de vídeo. Los datos de rendimiento publicados son pruebas de humo en RTX 5090:

| Prueba (RTX 5090) | Resultado |
|---|---:|
| Pesos del modelo | 10,01 GB en 24 shards |
| Clip generado | 5 s, 1344×768 a 24 fps, estéreo 32 kHz |
| Denoising (end-to-end con offload) | 44,99 s |
| Tiempo total end-to-end | 55,76 s |
| Pico de asignación de PyTorch (con offload) | 10,36 GiB |
| Pesos de denoising residentes en GPU | 9,32 GiB |
| Transferencia única a GPU | 1,11 s |
| Pasadas de denoising en caliente | 28,24 s / 28,26 s |
| Pico de asignación de PyTorch en caliente | 18,96 GiB |
| Decodificación VAE tileada en caliente | 4,73 s |
| Decodificación VAE no tileada en caliente | 1,73 s |

El smoke test usó el primer prompt de demostración de NVIDIA, semilla 42, cuatro pasos de denoising y modo de prompt rápido, con TorchAO 0.16.0, block offload del transformer y decodificación LTX tileada. Los tiempos provienen de una sola ejecución con pesos locales e incluyen efectos de almacenamiento y offload. Las cifras en caliente excluyen la sobrecarga completa de la petición.

## Requisitos de hardware

- VRAM estimada: 9,32 GiB de pesos de denoising residentes; pico de asignación de PyTorch de 18,96 GiB en ejecución en caliente; 10,36 GiB con block offload en el smoke test end-to-end.
- GPU recomendada: NVIDIA RTX 5090 (32 GB) para ejecución residente; el modelo se validó en esta GPU.
- Cabe en GPU de consumo: sí, en RTX 5090; no se dispone de datos para GPUs con menos VRAM, aunque el block offload reduce el pico a 10,36 GiB.
- Opciones de despliegue: runner `benchmark_5090.py` sobre el checkout de NVlabs/Sana (revisión `f348d414`), TorchAO 0.16.0, Diffusers 0.43.0 para LTX2 (probado en entorno Diffusers 0.37.1). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55,76 s end-to-end con offload para un clip de 5 s; 28,24-28,26 s por pasada de denoising en caliente; 1,73 s de decodificación VAE no tileada en caliente.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base SANA-Video 2.5 de NVIDIA sería la referencia directa (mismo pipeline, pesos en BF16), pero no se han facilitado sus especificaciones ni métricas para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SANA-Video-2.5-FewStep-NVFP4 (este) | no disponible | no disponible | apache-2.0-and-minimax-h3-community | Hugging Face (BuildmindAI) |
| SANA-Video_2.5 (base) | no disponible | no disponible | Apache 2.0 + MiniMax H3 Community | Hugging Face (Efficient-Large-Model) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: aunque los pesos de NVIDIA son Apache 2.0, el checkpoint few-step está destilado con MiniMax H3 y su uso queda sujeto al MiniMax H3 Community License Agreement, que impone restricciones territoriales y de destinatarios. Revisar el NOTICE upstream antes de cualquier uso comercial.
- El modelo es una conversión de terceros (BuildmindAI), no una publicación oficial de NVIDIA; la reproducibilidad depende de la revisión exacta del código (`f348d414`) y de versiones concretas de TorchAO y Diffusers.
- Riesgo de alucinación visual y artefactos propios de modelos de difusión: no se dispone de evaluación de fidelidad prompt-vídeo en la información proporcionada.
- Limitaciones de contexto e idioma: no se dispone de información sobre la ventana de contexto del codificador de texto ni sobre los idiomas soportados.
- Los tiempos publicados provienen de una sola ejecución en una RTX 5090 e incluyen efectos de almacenamiento y offload; no deben tomarse como valores de producción estables.
- El repo no registra descargas ni likes, por lo que no hay validación comunitaria independiente del checkpoint.
- La decodificación VAE no tileada se midió en una prueba separada con latentes sintéticos, no en el pipeline completo.
- No hay información sobre sesgos conocidos del modelo base en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BuildmindAI/SANA-Video-2.5-FewStep-NVFP4
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Repositorio NVlabs/Sana (revisión usada): https://github.com/NVlabs/Sana/tree/f348d414272a80c3786f8236a7e7098d69dfe404
- NOTICE upstream: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/3ee3a031a1b8b306de86050d1ccab4b9b8f6052a/NOTICE
- MiniMax H3 Community License Agreement: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/3ee3a031a1b8b306de86050d1ccab4b9b8f6052a/LICENSE_MiniMax_H3
