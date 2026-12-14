# Jugan1996/LTX-2.5-22B-WarpBit-H4

## Resumen

LTX-2.5-22B-WarpBit-H4 es una versión cuantizada del modelo LTX-2.5, un transformer de difusión (DiT) de 22.000 millones de parámetros que genera audio y vídeo de forma conjunta a partir de texto. La cuantización la ha desarrollado Jugan1996 (Lishu Technologies) mediante su runtime WarpBit v0.6, aplicando un esquema propio denominado H4-Chirp que reduce los pesos de 39,13 GiB en BF16 a 10,74 GiB, un factor de compresión de 3,64 veces.

La innovación principal es que la cuantización es completamente data-free: no requiere calibración con datos ni destilación, lo que permite comprimir el modelo sin acceso al dataset original ni a GPU de gran capacidad. El resultado declara un RMSE ponderado del 10,108 % (aproximadamente 20 dB de SQNR) y cubre 1.442 capas lineales, es decir, el 97,77 % de los parámetros.

El interés práctico es claro: un modelo de vídeo y audio de 22B queda al alcance de GPUs de consumo con 12-16 GB de VRAM (el autor verifica funcionamiento en una RTX 3060 de 12 GB). Está pensado para el ecosistema diffusers y para pipelines de text-to-video, con soporte de inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) conjunto de audio y vídeo |
| Parametros totales | 21,00B (modelo base 22B; 20,54B cuantizados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit H4-Chirp, 4,125 b/peso nominal (4,393 b/peso efectivo) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other (LTX-2 Community License del modelo base; runtime WarpBit dual AGPL-3.0 / comercial) |
| Formato de pesos | safetensors (3 shards, 10,742 GiB) |
| Tamano del repo | 4,9 GB (repo de Hugging Face) |
| Modelo base | comfyicu/LTX-2.5 |
| Pipeline | text-to-video |
| Libreria | diffusers |

## Arquitectura y entrenamiento

El modelo base LTX-2.5 es un transformer de difusión que genera simultáneamente pistas de audio y vídeo, con un total de 22B de parámetros en BF16 (39,13 GiB). La build WarpBit-H4 no reentrena el modelo: aplica una cuantización post-entrenamiento sobre 1.442 capas lineales, cubriendo 20,54B de los 21,00B de parámetros (97,77 %). El esquema H4-Chirp emplea 4,125 bits por peso en la representación nominal y 4,393 bits por peso en el cómputo efectivo total.

La técnica de cuantización es data-free: cero calibración y cero destilación, según declara el autor. Esto significa que los pesos cuantizados se obtienen sin pasar datos de calibración por el modelo, lo que evita depender del dataset original y reduce el coste de producción de la build. El resultado declarado es un RMSE ponderado del 10,108 % (unos 20 dB de SQNR), que el autor califica de «near-lossless». No se detalla en la información disponible la composición del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación conjunta de audio y vídeo a partir de prompts de texto (pipeline text-to-video).
- Generación de vídeo con pista de audio sincronizada, al tratarse de un DiT conjunto audio+vídeo.
- Soporte de prompts en inglés y chino.
- Integración con el ecosistema diffusers.
- Ejecución en GPUs de consumo de 12-16 GB gracias a la compresión 4,125 b/peso.
- Compatibilidad con el runtime WarpBit v0.6 y sus kernels CUDA propios.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión general o modo de razonamiento extendido.

## Casos de uso

- Generación de clips de vídeo con audio para prototipado creativo: el modelo produce vídeo y audio de forma conjunta, lo que permite iterar sobre ideas de guion y sonido en una sola pasada sin encadenar modelos separados.
- Creación de contenido para redes sociales en equipos con hardware limitado: al caber en una RTX 3060 de 12 GB, un estudio pequeño puede generar vídeo con audio sin depender de clústeres de GPU.
- Previsualización de storyboards animados: convertir descripciones textuales en clips con sonido ambiente para validar escenas antes de la producción final.
- Generación de material audiovisual para entornos educativos: producir explicaciones animadas con narración o ambiente sonoro a partir de texto, con coste de infraestructura reducido.
- Investigación en cuantización de modelos generativos: la build sirve como referencia reproducible de cuantización data-free a 4,125 b/peso sobre un DiT de 22B, útil para comparar esquemas de compresión.
- Despliegue en estaciones de trabajo con una sola GPU: el runtime WarpBit y los pesos en safetensors permiten montar un servicio de generación de vídeo en una máquina con 12-16 GB de VRAM.
- Evaluación de la pérdida de calidad por cuantización: el RMSE declarado del 10,108 % permite a equipos de investigación medir el impacto en la calidad perceptual frente al modelo BF16 original.

## Benchmarks y rendimiento

La información disponible incluye métricas de compresión y fidelidad de pesos, pero no benchmarks de calidad generativa (FVD, CLIP score, etc.) frente a otros modelos.

| Metrica | Valor |
|---|---|
| Tamano BF16 original | 39,13 GiB |
| Tamano cuantizado | 10,742 GiB |
| Factor de compresion | 3,64x |
| Bits por peso (nominal / efectivo) | 4,125 / 4,393 |
| RMSE ponderado | 10,108 % |
| SQNR aproximado | ~20 dB |
| Capas lineales cuantizadas | 1.442 (97,77 % de parametros) |
| VRAM verificada | 12 GB (RTX 3060) |

No se han publicado resultados de benchmarks de calidad de generación (FVD, CLIP, sincronización audio-vídeo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12-16 GB según el autor; el modelo se ha verificado en una RTX 3060 de 12 GB.
- GPU recomendadas: RTX 3060 12 GB (verificada), RTX 4070 Ti / 4080 / 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM.
- Opciones de despliegue: runtime WarpBit v0.6 (repositorio GitHub con kernels CUDA propios) y diffusers; no se documenta soporte nativo de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no se publican cifras de latencia por clip en la información disponible. El autor menciona para la variante T2.5 un tiempo de 4,32 s por pasada, pero no se traslada a esta build H4.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-22B-WarpBit-H4 (esta ficha) | 21,00B (20,54B cuantizados) | 10,742 GiB | no disponible | LTX-2 Community License + WarpBit AGPL/comercial | Hugging Face, ModelScope |
| LTX-2.5 (base, comfyicu) | 22B | 39,13 GiB BF16 | no disponible | LTX-2 Community License | Hugging Face |
| LTX-2.5-22B-WarpBit-T2.5 | 22B | 7,07 GiB (6,48 GiB residente) | no disponible | LTX-2 Community License + WarpBit | Hugging Face |

La comparativa con modelos de terceros (por ejemplo, otros generadores de vídeo con audio) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: el RMSE ponderado declarado es del 10,108 %, por lo que la calidad de generación puede diferir del modelo BF16 original.
- Solo se soportan prompts en inglés y chino; no se documenta soporte de castellano.
- No se publican benchmarks de calidad generativa (FVD, sincronización audio-vídeo), lo que impide cuantificar la degradación perceptual real frente al modelo base.
- La licencia del modelo base es la LTX-2 Community License, con posibles restricciones para uso comercial; hay que revisarla antes de producción.
- El runtime WarpBit está dual-licenciado bajo AGPL-3.0 y licencia comercial: el uso en productos propietarios requiere licencia comercial de Lishu Technologies.
- Es una cuantización de terceros, no afiliada ni respaldada por Lightricks, según indica el propio autor.
- Riesgo de alucinación visual y sonora inherente a los modelos generativos: pueden aparecer artefactos, incoherencias temporales o audio desincronizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de la build.
- No se documentan sesgos específicos del modelo ni del proceso de cuantización en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/LTX-2.5-22B-WarpBit-H4
- Modelo base: https://huggingface.co/comfyicu/LTX-2.5
- Variante T2.5 (8 GB): https://huggingface.co/Jugan1996/LTX-2.5-22B-WarpBit-T2.5
- ModelScope (mirror): https://modelscope.cn/models/jugan96/LTX-2.5-22B-WarpBit-H4
- GitHub WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentación de arquitectura WarpBit v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Licencia AGPL-3.0 del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/LICENSE
