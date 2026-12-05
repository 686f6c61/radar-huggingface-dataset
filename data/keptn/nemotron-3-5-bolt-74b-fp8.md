# keptn/nemotron-3.5-bolt-74b-fp8

## Resumen

Nemotron 3.5 Bolt 74B-A9B · IQ8R es una cuantización de 8 bits del modelo multimodal Nemotron 3.5 Bolt 74B-A9B de NVIDIA, publicada por el usuario keptn y empaquetada en un único fichero de 73,73 GiB para el motor de inferencia radiance sobre GPUs AMD RDNA4. El modelo base es un transformer de mezcla de expertos (MoE) con 74.000 millones de parámetros totales y 9.000 millones activos, post-entrenado a partir de Nemotron 3.5 Super VL 120B-A12B, que acepta entradas de texto e imagen y ofrece una ventana de contexto de 262.144 tokens.

La relevancia de esta publicación es doble. Por un lado, demuestra que es posible ejecutar un MoE multimodal de 74B en dos GPUs de consumo profesional (Radeon AI PRO R9700 de 32 GB) gracias a una cuantización mixta: expertos en entero de 8 bits con rotación y capas lineales restantes en IQ8R. Por otro lado, incorpora el drafter LiLiCorr de NVIDIA para decodificación especulativa con 7 tokens de borrador, lo que eleva el throughput de decodificación hasta 100 tokens por segundo en una sola secuencia.

El resultado es un artefacto orientado a despliegue real en hardware AMD, con métricas de calidad medidas frente al original en bf16 (KL medio de 0,00122 sobre MT-Bench) y con instrucciones de configuración concretas para radiance 2.2.0 o superior. No es un modelo nuevo entrenado desde cero, sino una distribución optimizada de pesos con un formato propietario y dependiente del motor radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen), con torre de visión RADIO y drafter LiLiCorr |
| Parametros totales | 74B |
| Parametros activos | 9B (A9B) |
| Longitud de contexto | 262.144 tokens (medido con `max-model-len: 262144`; el rendimiento se midió a 65.536) |
| Tipos de cuantizacion | Expertos en entero de 8 bits con rotación (una escala por cada 128 pesos); resto de capas lineales en IQ8R (entero de 8 bits rotado, una escala de 8 bits por cada 256 pesos bajo una escala por fila); KV cache en bf16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.rad` (formato propietario de radiance), fichero único de 73,73 GiB; la versión 1.0 usaba block FP8 |
| Tamano del repo | 157,4 GB |
| Version del artefacto | 1.1 (2026-11-16); renombrado desde `nemotron-3.5-bolt-74b-fp8` |
| Motor de inferencia | radiance 2.2.0 o superior (versión 1.1); radiance 1.17.0 con PR #339 para la versión 1.0 |
| Hardware probado | 2 tarjetas de 32 GB (Radeon AI PRO R9700) |
| Decodificacion especulativa | Drafter LiLiCorr de NVIDIA, 7 tokens de borrador (entrenado con bloques de 8) |
| Descargas / likes | 124 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 74B parámetros totales y 9B activos por token, post-entrenado por NVIDIA a partir de Nemotron 3.5 Super VL 120B-A12B. Incorpora una torre de visión RADIO que habilita la modalidad image-text-to-text, y el pipeline declarado en Hugging Face es precisamente ese. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible en el material proporcionado.

La contribución técnica de esta publicación no está en el entrenamiento sino en la cuantización y el empaquetado. Los expertos se almacenan en entero de 8 bits con rotación y una escala por cada 128 pesos, mientras que el resto de capas lineales usan IQ8R: entero de 8 bits rotado con una escala de 8 bits por cada 256 pesos anidada bajo una escala por fila. La versión 1.1 sustituye el block FP8 de la versión 1.0 porque radiance 2 no soporta block FP8. Además, se integra el drafter LiLiCorr de NVIDIA para decodificación especulativa con 7 tokens de borrador, y se conserva la torre de visión RADIO. El muestreo recomendado es el de NVIDIA: temperatura 1.0 y top_p 0.95.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno, con modo "thinking" desactivable por petición mediante `chat_template_kwargs` con `enable_thinking`.
- Procesamiento de imágenes (image-text-to-text) mediante la torre de visión RADIO; la model card indica que imágenes, audio y vídeo "no están medidos todavía", aunque en radiance 2.2.0 se ha verificado que el modelo lee una imagen.
- Decodificación especulativa con drafter LiLiCorr, con una tasa de aceptación de entre el 20 % y el 75 % de los tokens de borrador según el tipo de texto (más baja en prosa, más alta en JSON).
- Ventana de contexto larga de hasta 262.144 tokens, útil para documentos extensos o conversaciones prolongadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio y vídeo: declaradas como no medidas; no se confirma su funcionamiento.

## Casos de uso

- Asistencia conversacional de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener conversaciones multi-turno sobre documentos extensos (contratos, informes, bases de código) sin truncar, y el modo thinking permite activar razonamiento explícito solo cuando la consulta lo requiere.
- Generación y revisión de JSON estructurado: la tasa de aceptación del drafter es máxima en JSON (hasta el 75 %), lo que hace que este artefacto sea especialmente eficiente en pipelines que producen salidas estructuradas para APIs o ETL.
- Procesamiento de documentos con imagen: al aceptar entradas image-text-to-text, puede extraer información de capturas, formularios escaneados o diagramas y combinarla con texto en una misma petición.
- Despliegue en infraestructura AMD: equipos con dos Radeon AI PRO R9700 de 32 GB pueden servir el modelo en local sin depender de CUDA, usando el motor radiance en Docker (`stilldeadcode/radiance:2.2.0`).
- Evaluación de calidad de cuantizaciones: investigadores que comparan técnicas de compresión pueden usar las métricas KL frente al bf16 original (KL medio 0,00122, percentil 99 de 0,0163, 99,0 % de coincidencia en el token superior) como referencia reproducible sobre MT-Bench.
- Servicio de inferencia con múltiples secuencias: la configuración admite hasta 8 secuencias simultáneas con un pool de KV de 956.176 tokens en dos tarjetas, adecuado para un endpoint interno con concurrencia moderada.
- Prototipado de asistentes multimodales en investigación: la licencia OpenMDW 1.1 permite explorar aplicaciones de investigación y desarrollo sobre un MoE de 74B sin acceso a clústeres de datacenter.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad frente al original en bf16 y de velocidad. Se reproducen a continuación.

Calidad: distancia al original bf16 sobre las 80 preguntas de MT-Bench (ambos turnos), con plantilla de chat y thinking desactivado, evaluando solo los tokens de respuesta (41.586 tokens):

| Artefacto | KL medio | KL percentil 99 | Token superior coincidente | Ratio de perplejidad |
|---|---|---|---|---|
| Este fichero (v1.1) | 0,00122 | 0,0163 | 99,0 % | ×1,000 |
| Este repo, v1.0 (radiance 1.x) | 0,00301 | 0,0361 | 98,4 % | ×1,000 |
| keptn/nemotron-3.5-bolt-74b-a9b-w4a8 | 0,00399 | 0,0479 | 98,1 % | ×1,000 |
| keptn/nemotron-3.5-bolt-74b-iq2-nvidia | 0,0416 | 0,468 | 94,2 % | ×1,017 |

Velocidad: Radeon AI PRO R9700 a 300 W, radiance 2.1.0 con PR #389, KV en bf16, 7 tokens de borrador, thinking desactivado, BetterBench 0.6.1, temperatura 0.7, tokens por segundo (mediana):

| Métrica | 2 tarjetas |
|---|---|
| Decodificación, una secuencia | 100,0 |
| Prefill a 24k tokens | 3.510 |
| 4 secuencias, total | 82 |

## Requisitos de hardware

- VRAM: el fichero ocupa 73,73 GiB, pero parte de los expertos reside en memoria host (`placement: expert_tiered`, `host-pool-mib: 40960`), lo que reparte 20 GiB por tarjeta en dos GPUs. Se necesitan 40 GiB de memoria host libre para los expertos en la configuración de dos tarjetas.
- GPU probadas: 2 × Radeon AI PRO R9700 de 32 GB (RDNA4, 300 W). Una tarjeta y cuatro tarjetas no están medidas según la model card.
- GPU consumer: cabe en dos GPUs de 32 GB del ecosistema AMD RDNA4; no hay datos de funcionamiento en GPUs NVIDIA consumer porque el formato `.rad` es específico de radiance.
- Despliegue: exclusivamente mediante el motor radiance (imagen Docker `stilldeadcode/radiance:2.2.0` o superior). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este fichero.
- Memoria de contexto: pool de KV en bf16 con `max-model-len: 262144` y dos tarjetas: 524.288 tokens con 2 secuencias, 1.048.576 con 4 secuencias y 956.176 con 8 secuencias.
- Latencia y throughput: 100 tokens/s de decodificación en una secuencia, 82 tokens/s totales con 4 secuencias y 3.510 tokens/s de prefill a 24k tokens; medido con `max-model-len: 65536`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato / motor | Licencia | Calidad (KL medio vs bf16) |
|---|---|---|---|---|---|---|
| keptn/nemotron-3.5-bolt-74b-a9b-iq8r (este) | 74B | 9B | 262.144 | `.rad` / radiance 2.2.0 | OpenMDW 1.1 | 0,00122 |
| keptn/nemotron-3.5-bolt-74b-a9b-w4a8 | 74B | 9B | no disponible | no disponible | no disponible | 0,00399 |
| keptn/nemotron-3.5-bolt-74b-iq2-nvidia | 74B | 9B | no disponible | no disponible | no disponible | 0,0416 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (original) | 74B | 9B | no disponible | safetensors / transformers | OpenMDW 1.1 | referencia (0) |

Las alternativas de otros fabricantes con el mismo tamaño o la misma tarea no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor radiance: el formato `.rad` no es portable a vLLM, llama.cpp, Ollama ni TGI, y la versión 1.1 exige radiance 2.2.0 o superior; radiance 1.17.0 y anteriores solo pueden usar la versión 1.0 (revisión `v1.0`).
- Las mediciones de velocidad, calidad y memoria se hicieron con radiance 2.1.0 más el PR #389, no con la versión final 2.2.0; solo se ha verificado en 2.2.0 que el modelo arranca, responde y lee una imagen.
- Solo está medido en dos tarjetas; el comportamiento con una o cuatro tarjetas es desconocido.
- La velocidad se midió con `max-model-len: 65536`, mientras que la memoria se midió con `max-model-len: 262144`; no hay datos de velocidad a contexto completo.
- La tasa de aceptación del drafter varía entre el 20 % y el 75 % según el tipo de texto, con la prosa en el extremo inferior; el borrador está entrenado para bloques de 8 y solo se recomiendan 7 tokens de borrador.
- Con 4 secuencias el throughput total (82 tokens/s) es inferior al de una sola secuencia (100 tokens/s), lo que limita el escalado por concurrencia.
- Las capacidades de audio y vídeo no están medidas; las de imagen solo se han verificado de forma cualitativa en radiance 2.2.0.
- No hay información sobre sesgos, riesgo de alucinación, cobertura idiomática ni resultados en benchmarks estándar; no se pueden evaluar esos aspectos con los datos disponibles.
- La licencia OpenMDW 1.1 aparece etiquetada como `other` en Hugging Face; conviene revisar el fichero LICENSE antes de un uso comercial, ya que las condiciones concretas de explotación no se detallan en la model card.
- El modelo es un artefacto de cuantización de un modelo de terceros (NVIDIA); los créditos del modelo y del drafter LiLiCorr corresponden a NVIDIA, y el motor radiance a StillDeadcode.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-a9b-fp8
- Modelo base en bf16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantización alternativa w4a8: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-a9b-w4a8
- Cuantización alternativa iq2: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-iq2-nvidia
- Motor radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- PR #389 de radiance: https://codeberg.org/StillDeadcode/radiance/pulls/389
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
