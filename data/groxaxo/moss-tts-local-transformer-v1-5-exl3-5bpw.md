# groxaxo/MOSS-TTS-Local-Transformer-v1.5-EXL3-5bpw

## Resumen

MOSS-TTS-Local-Transformer-v1.5-EXL3-5bpw es una cuantizacion EXL3 de 5 bits por peso del modelo de sintesis de voz MOSS-TTS-Local-Transformer-v1.5, desarrollado originalmente por OpenMOSS-Team y convertido por el usuario groxaxo. El modelo resuelve la generacion de habla a partir de texto en ingles y castellano, con salida de audio estereo a 48 kHz, y su relevancia principal es que reduce el consumo de VRAM de forma notable (hasta un 70,8 % menos de memoria pico asignada) manteniendo una velocidad de sintesis casi dos veces superior al tiempo real en una unica RTX 3090.

La arquitectura combina el grafo PyTorch original de MOSS con nucleos EXL3 empaquetados de forma nativa: 252 matrices cuantizadas con trellis K=5, mientras que el embedding de texto, los 12 pares de embedding/head de audio, el transformer de tramas local y las normalizaciones permanecen en BF16. El checkpoint original declara 4.129.990.144 parametros unicos, aunque el recuento automatico del Hub refleja elementos de almacenamiento empaquetados. Requiere un cargador personalizado y no funciona con `AutoModel.from_pretrained` estandar.

El modelo esta pensado para despliegues locales con recursos limitados, ya que el par EXL3 completo (TTS mas tokenizador de audio) ocupa 4,73 GiB de VRAM pico frente a los 16,20 GiB del pipeline original en BF16/FP32. La licencia Apache 2.0 facilita su uso comercial, y su soporte nativo de ingles y castellano lo hace util para aplicaciones de voz en entornos hispanohablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS-TTS-Local-Transformer con transformadores lineales empaquetados EXL3 (trellis K=5) |
| Parametros totales | 4.129.990.144 (unicos, excluyendo alias atados); 1.634.149.888 segun recuento de safetensors del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5 bits por peso (252 matrices), resto en BF16 |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con pesos EXL3 empaquetados, codigo personalizado |

## Arquitectura y entrenamiento

El modelo parte de MOSS-TTS-Local-Transformer-v1.5, una arquitectura de sintesis de voz que combina un backbone transformer con un tokenizador de audio basado en 12 codebooks RVQ. La conversion a EXL3 sustituye 252 matrices lineales del backbone por versiones empaquetadas con trellis K=5, aplicando calibracion de activaciones mediante LDLQ, regularizacion sigma de 0,025, escalado multiplicativo y guardas de rango por fila en potencias de dos. Las matrices grandes pueden reconstruirse temporalmente en FP16 dentro de ExLlamaV3, sin cache densa permanente.

Los parametros criticos para la calidad del audio (embedding de texto y head de salida atados, los 12 pares de embedding/head de audio, el transformer de tramas local y las normalizaciones) se mantienen en BF16 para preservar la fidelidad de la sintesis. El payload de tensores ocupa 3,044 GiB y la tasa efectiva de bits por parametro original unico serializado es de 6,331, incluyendo metadatos y parametros protegidos de alta precision. No se dispone de informacion sobre el volumen de datos de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz a partir de texto con salida estereo a 48 kHz.
- Soporte nativo de ingles y castellano, con seleccion de idioma en la llamada de sintesis.
- Generacion de habla completa por utterance con semilla configurable para reproducibilidad.
- Uso de 12 codebooks RVQ fijos para la representacion de audio.
- Integracion con el tokenizador de audio MOSS-Audio-Tokenizer-v2, tambien cuantizado a EXL3.
- Capacidad de ejecucion en una unica GPU de consumo (RTX 3090) con 4,73 GiB de VRAM pico en el par EXL3 completo.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Narracion de articulos y contenido editorial: el modelo sintetiza texto largo en ingles o castellano a 48 kHz estereo, adecuado para podcasts y audiolibros generados localmente sin depender de servicios en la nube.
- Asistentes de voz para aplicaciones de escritorio: con 4,73 GiB de VRAM pico, puede convivir con otros procesos en una RTX 3090, permitiendo respuestas habladas en tiempo real en herramientas de productividad.
- Generacion de voces para videojuegos independientes: la semilla configurable permite reproducir locuciones de forma consistente entre sesiones, util para dialogos pregrabados o dinamicos.
- Prototipado de interfaces conversacionales en castellano: el soporte nativo del idioma evita depender de modelos multilingues mas pesados y facilita la evaluacion local de UX de voz.
- Servicio HTTP de TTS autoalojado: el autor documenta un despliegue en el puerto 12434 con RTF HTTP agrupado de 0,7887, viable para integraciones internas con latencia aceptable.
- Investigacion en cuantizacion de modelos de audio: la publicacion de pesos empaquetados, JSON de benchmarks e historial de especializacion por longitud permite reproducir y comparar tecnicas EXL3 en pipelines TTS.
- Generacion de avisos y locuciones automatizadas: la velocidad de 1,94 veces el tiempo real en el par EXL3 permite procesar lotes de textos cortos en entornos con GPU unica.

## Benchmarks y rendimiento

| Perfil | RTF agrupado | RTF mediana | VRAM pico asignada (GiB) |
|---|---:|---:|---:|
| bf16_fp32 | 0,4009 | 0,3989 | 16,20 |
| exl3_fp32 | 0,5171 | 0,5169 | 11,35 |
| exl3_exl3 | 0,5151 | 0,5124 | 4,73 |

El par EXL3 completo reduce la memoria pico un 70,8 % y su RTF es 1,28 veces el del pipeline original, manteniendose 1,94 veces mas rapido que el tiempo real. En el despliegue proxy inicial se midio un RTF HTTP en caliente de 0,7887 y un RTF de cabecera de backend de 0,5657. El warmup en frio tardo 21,567 segundos de tiempo HTTP para 4,88 segundos de audio. No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de hablante) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,73 GiB pico para el par EXL3 completo (TTS mas tokenizador); 11,35 GiB si solo se cuantiza el TTS y el codec queda en FP32; 16,20 GiB para el pipeline BF16/FP32 original.
- GPU recomendadas: NVIDIA RTX 3090 (probada por el autor), asi como A100, H100 o RTX 4090 por su mayor memoria y ancho de banda.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en RTX 4080/4090; en GPUs de 8 GiB requiere verificar margen con el resto del pipeline.
- Opciones de despliegue: cargador personalizado incluido (`tts_pipeline.load_runtime`) con ExLlamaV3 fijado a la revision `02aef45`; no es compatible con vLLM, llama.cpp, Ollama ni TGI por tratarse de un grafo TTS personalizado.
- Latencia y throughput: RTF de 0,5151 en el par EXL3 (1,94 veces mas rapido que tiempo real); RTF HTTP de 0,7887 con proxy y transporte incluidos.
- Dependencias: CUDA PyTorch, Transformers, accelerate, safetensors, soundfile, torchaudio, NumPy y compilador CUDA para construir la extension de ExLlamaV3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RTF / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-TTS-Local-Transformer-v1.5-EXL3-5bpw | 4,13 B (unicos) | no disponible | RTF 0,5151; 4,73 GiB pico | Apache 2.0 | Hugging Face (groxaxo) |
| MOSS-TTS-Local-Transformer-v1.5 (original) | 4,13 B (unicos) | no disponible | RTF 0,4009; 16,20 GiB pico | Apache 2.0 | Hugging Face (OpenMOSS-Team) |
| MOSS-Audio-Tokenizer-v2-EXL3-5bpw | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (groxaxo) |

No se dispone de datos de benchmarks de calidad ni de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no funciona con `AutoModel.from_pretrained` estandar; requiere el cargador personalizado incluido y la revision fijada de ExLlamaV3.
- La cuantizacion EXL3 es mas lenta que el pipeline BF16 original (RTF 0,5151 frente a 0,4009), por lo que el beneficio medido es de memoria, no de velocidad.
- Las mismas prompts y semillas pueden producir duraciones de habla distintas tras la cuantizacion, lo que afecta a la reproducibilidad exacta entre perfiles.
- La calidad del codec a profundidades RVQ distintas de 12 no ha sido establecida por el benchmark del autor.
- Solo se soportan ingles y castellano; no se documenta cobertura de otros idiomas.
- No se han publicado metricas de calidad subjetiva (MOS) ni de inteligibilidad (WER), por lo que el riesgo de artefactos o alucinaciones acusticas no esta cuantificado.
- El rendimiento en GPUs con menos de 8 GiB de VRAM no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el tokenizador deben verificarse por separado en sus repositorios originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/groxaxo/MOSS-TTS-Local-Transformer-v1.5-EXL3-5bpw
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5
- Tokenizador de audio EXL3: https://huggingface.co/groxaxo/MOSS-Audio-Tokenizer-v2-EXL3-5bpw
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Revision fijada del modelo base: `be7766a6735b98bd793f7c79fb720b4d0f5d13b8`
- Revision fijada de ExLlamaV3: `02aef45cd681b960a00afcd0749a4ab99e6c1bfe`
