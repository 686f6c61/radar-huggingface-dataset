# Alptekinege/JoyAI-Echo-SR

## Resumen

JoyAI-Echo-SR es un conjunto de adaptadores LoRA de superresolución de vídeo y audio construidos sobre la familia de modelos LTX. Lo publica el usuario Alptekinege en Hugging Face, aunque el desarrollo corresponde al subproyecto JoyAI-Echo-SR dentro del ecosistema JoyAI-Echo de JD Open Source. El modelo no es un generador de texto ni un LLM: es un componente de mejora de vídeo que toma clips de baja calidad y devuelve versiones de mayor resolución con audio restaurado de forma conjunta.

El repositorio distribuye cinco checkpoints en formato BF16 LoRA (entre 19B y 22B parámetros base) más dos activos auxiliares: un decodificador latente rápido TAEHV y un fichero de embeddings de prompt precalculados. Cubre dos líneas de producto: generación audio-vídeo de un solo paso mediante destilación DMD para vídeo corto, y superresolución audio-vídeo de vídeo largo (736p a 1K o 2K) con inferencia por ventana deslizante sobre clips de longitud arbitraria.

Es relevante porque aborda un problema poco cubierto en el ecosistema abierto: la restauración conjunta de audio y vídeo en un único pipeline, con destilación a un solo paso para reducir el coste de inferencia. La licencia es la LTX-2 Community License Agreement, no una licencia permisiva estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos de difusión de vídeo LTX-2 (19B) y LTX-2.3 (22B); rama de audio y rama de vídeo conjuntas |
| Parámetros totales | 19B (LTX-2) y 22B (LTX-2.3) en el modelo base; los LoRA liberados son adaptadores sobre esas bases |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vídeo); ventana deslizante para clips de longitud arbitraria |
| Tipos de cuantización | pesos liberados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el prompt textual se usa como condicionamiento; los embeddings SR vienen precalculados) |
| Licencia | other (LTX-2 Community License Agreement y términos adicionales de los modelos base) |
| Formato de pesos | safetensors (LoRA BF16); auxiliares en .pth y .pt |

## Arquitectura y entrenamiento

Los checkpoints son LoRA sobre modelos de difusión de vídeo de la familia LTX. La línea DMD (short-video) se destila con distribution matching distillation, pérdidas GAN y pérdidas en espacio de píxeles sobre la rama de vídeo, conservando la rama de audio completa en el checkpoint para permitir SR audio-vídeo conjunta en un solo paso. La línea AV SR de vídeo largo emplea profesores multi-paso y un estudiante de un paso; el estudiante `av-sr-1k-distill-video` se destila por trayectoria del profesor con pérdidas LPIPS, wavelet de Haar y temporales, con `enable_dmd: false` (no es un estudiante DMD). El fichero del estudiante es estructuralmente idéntico al profesor: 3.330 tensores, de los cuales 2.136 pertenecen a la rama de audio.

El modelo 2K (`av-sr-2k-multistep`) realiza un escalado exacto 2× (1280×736 a 2560×1472) mediante una proyección espacial aprendida `CondSRPatchifyProj` que mapea la rejilla latente de baja calidad a la de alta calidad. La inferencia en vídeo largo usa ventana deslizante con encadenado drop-first-frame i2v entre ventanas. El decodificador rápido TAEHV (derivado de TAESD/TAEHV, MIT) se usa para validación y decodificación de un paso. El pipeline de un paso no carga codificador de texto: usa embeddings de prompt SR precalculados.

## Capacidades

- Superresolución de vídeo de 736p a 1K o 2K con restauración conjunta de audio.
- Generación audio-vídeo de un solo paso (línea DMD) para vídeo corto.
- Escalado exacto 2× con proyección espacial aprendida (`CondSRPatchifyProj`).
- Procesamiento de clips de longitud arbitraria mediante ventana deslizante.
- Encadenado entre ventanas con drop-first-frame i2v para coherencia temporal.
- Restauración de audio integrada en el mismo paso de denoising que el vídeo.
- Condicionamiento por prompt textual (o embeddings SR precalculados en la ruta de un paso).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de difusión de vídeo.

## Casos de uso

- Restauración de archivo audiovisual: subir material histórico o de baja resolución (736p) a 1K o 2K conservando y mejorando la pista de audio en un único pipeline, adecuado por la restauración conjunta audio-vídeo.
- Postproducción de vídeo corto: generar clips de alta resolución en un solo paso con la línea DMD, reduciendo el coste frente a muestreo multi-paso.
- Mejora de material de cámaras o móviles: escalar grabaciones 1280×736 a 2560×1472 con el modelo 2K para entrega en formato de mayor calidad.
- Pipelines de streaming o VOD: procesar clips largos por ventana deslizante con el estudiante de un paso para throughput alto en producción.
- Restauración de audio en vídeo: recuperar y mejorar la pista de sonido junto con la imagen, útil en digitalización de contenido antiguo.
- Preprocesado para otros modelos: generar versiones de alta resolución y audio limpio como entrada para pipelines posteriores de análisis o generación.
- Investigación en destilación de difusión: usar los pares profesor-estudiante liberados para estudiar destilación por trayectoria con pérdidas LPIPS y wavelet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los modelos base son de 19B y 22B en BF16, lo que implica decenas de GB solo para los pesos base, más los LoRA y los latentes de vídeo.
- Los scripts de inferencia documentados usan `NPROC_PER_NODE=8`, lo que sugiere despliegue multi-GPU para los pipelines AV SR de vídeo largo.
- GPU recomendadas: no disponibles; por tamaño de modelo base se requiere hardware de centro de datos (A100/H100) para ejecución cómoda.
- No cabe en GPU de consumo convencional en BF16 según el tamaño de los modelos base; no se documentan cuantizaciones alternativas.
- Opciones de despliegue: scripts propios del repositorio GitHub (`scripts/infer.sh`, `infer_av_sr_long.sh`, `infer_av_distill_long.sh`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles; la ruta de un paso reduce pasos de denoising frente a multi-paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros base | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JoyAI-Echo-SR | LoRA SR audio-vídeo sobre LTX | 19B / 22B | 736p a 1K/2K, longitud arbitraria | LTX-2 Community License | Hugging Face (repo 38,1 GB) |
| Modelos de SR de vídeo genéricos | SR de vídeo (sin audio conjunto) | no disponible | variable | variable | no disponible |
| Modelos base LTX-2 / LTX-2.3 | Difusión de vídeo | 19B / 22B | no disponible en esta ficha | LTX-2 Community License | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un LLM: no genera texto, no razona y no soporta tool calling ni agentes.
- Licencia restrictiva: LTX-2 Community License Agreement con términos adicionales de los modelos base; revisar condiciones antes de uso comercial.
- Los pesos son LoRA sobre modelos base que deben descargarse por separado; no se pueden mezclar activos de 19B y 22B.
- El estudiante `av-sr-1k-distill-video` no es un estudiante DMD (`enable_dmd: false`); el sufijo `-video` se refiere a la fase final de destilación, no a que carezca de rama de audio.
- El pipeline de un paso no carga codificador de texto: depende de embeddings SR precalculados, lo que limita la personalización del prompt en esa ruta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni benchmarks publicados.
- Riesgo de artefactos y alucinación visual propios de modelos de difusión: puede generar detalles inexistentes en la restauración.
- No se documentan sesgos, idiomas ni cuantizaciones alternativas; el despliegue en hardware de consumo no está soportado explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/Alptekinege/JoyAI-Echo-SR
- Repositorio GitHub de JoyAI-Echo-SR: https://github.com/xin1u/JoyAI-Echo-SR
- Proyecto JoyAI-Echo (JD Open Source): https://github.com/jd-opensource/JoyAI-Echo
- Documentación de entrenamiento AV SR: `docs/av_sr_training.md` en el repositorio GitHub
- Checksums: `checksums.sha256` en el repositorio de Hugging Face
- TAESD/TAEHV (Ollin Boer Bohan, MIT): referencia de arquitectura del TinyDecoder
