# FlagRelease/Magi-2-BF16-zhenwu-FlagOS

## Resumen
Magi-2 es un modelo fundacional de generacion conjunta de video y audio a partir de indicaciones de texto, desarrollado por Sand.ai (三呆科技) y publicado el 29 de diciembre de 2026 bajo licencia Apache 2.0. El modelo genera video de 540p o 720p acompanado de audio estereo a 44,1 kHz en 16 pasos de denoising, y admite condicionamiento por primer fotograma, imagenes, videos y audio de referencia. Arquitectonicamente se trata de un transformer de difusion (DiT) de 482.259.460.480 parametros totales con aproximadamente 27.000 millones activados por token, con codificador de texto basado en Qwen3.5-27B, VAE de video Wan2.2 y VAE de audio EAR-VAE.

La relevancia inmediata de esta ficha concreta reside en que la version FlagOS (adaptacion multiprocesador de la comunidad ZhongZhi) ya esta portada a chips de siete fabricantes (T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin) sobre pesos BF16. En dos nodos con 16 GPU H100, la version optimizada por FlagOS reduce un 21,5% el tiempo mediano (P50) para generar un video de 10 segundos a 720p con audio. El repositorio pesa 965,1 GB y esta pensado para despliegue en clúster, no en equipos de sobremesa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para audio-video conjunto, con codificador de texto Qwen3.5-27B, VAE de video Wan2.2 y VAE de audio EAR-VAE |
| Parametros totales | 482.259.460.480 (aproximadamente 482,3 mil millones) |
| Parametros activos | Aproximadamente 27.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos BF16; no se documentan otras cuantizaciones) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (41 shards, aproximadamente 899 GiB) |

## Arquitectura y entrenamiento
Magi-2 es un modelo generativo de difusion basado en un transformer de tipo DiT que produce simultaneamente video y audio condicionado por texto. El pipeline de inferencia documentado encadena un codificador de texto Qwen3.5-27B, un bloque de denoising DiT de 16 pasos, una decodificacion de video con el VAE de Wan2.2 y una decodificacion de audio con EAR-VAE, mas un paso de muxing para empaquetar la salida en H.264 con audio AAC a 44,1 kHz estereo. El despliegue en produccion emplea paralelismo de secuencia (SP8), contexto (CP2) y experto/experto-paralelo (EP8/EP16) segun el caso, con offload de pesos a CPU cuando es necesario.

Los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF, DPO o preferencias) no estan disponibles en la informacion proporcionada. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Si se documenta que la version FlagOS mantiene los pesos en BF16 y que la adaptacion a PPU-ZW810E emplea 16 aceleradores de 96 GiB con al menos 1,5 TB de memoria de host y offload de unos 70 GiB por rango.

## Capacidades
- Generacion de texto a video y audio (T2AV) sincronizados, a 540p o 720p con audio estereo de 44,1 kHz.
- Generacion condicionada por primer fotograma (I2V) y por imagenes, videos y audio de referencia.
- Denoising en 16 pasos, pensado para reducir coste de inferencia frente a difusion clasica.
- Salida empaquetada en H.264 + AAC 44,1 kHz estereo, con duraciones documentadas de hasta 10 segundos y 250 fotogramas a 25 fps.
- Condicionamiento multimodal que permite reformular el movimiento o el estilo a partir de material audiovisual existente.
- Soporte multilingue limitado a chino e ingles en las indicaciones de texto.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni agentes.

## Casos de uso
- Generacion de anuncios cortos: el modelo produce clips de 10 segundos a 720p con audio ya sincronizado en una sola pasada, lo que elimina la necesidad de doblaje y montaje de pista sonora.
- Creacion de material para redes sociales: a partir de un primer fotograma (I2V) se anima una imagen fija con movimiento y audio coherentes, util para perfiles que publican clips de 5 a 10 segundos.
- Prototipado de videojuegos y animatica: el condicionamiento por imagenes y video de referencia permite previsualizar secuencias con audio antes de producirlas con herramientas tradicionales.
- Localizacion audiovisual: al admitir indicaciones en chino e ingles, es posible generar variantes de un mismo clip en ambos idiomas para pruebas de mercado o doblaje preliminar.
- Generacion de video con audio para aplicaciones educativas: se pueden crear explicaciones breves de 720p con voz y ambiente, siempre que la indicacion sea textual y de baja complejidad.
- Pipeline de creacion de fondos y aperturas: el modelo puede producir clips atmosféricos con audio ambiental que se insertan en montajes o transiciones, reduciendo el coste de stock.
- Investigacion en generacion audiovisual conjunta: la publicacion de pesos, codigo de inferencia y scripts de despliegue (LightX2V, contenedor FlagOS) facilita reproducir y comparar resultados sobre VBench++ en configuraciones multi-GPU.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el subconjunto VBench++ (30 pares) y latencias de T2AV 720p:

| Metrica | Magi-2-Nvidia-Origin | Magi-2-T-Head-FlagOS |
|---|---:|---:|
| vbench ++ subconjunto (30 pares) | 87,77 | 88,59 |

Latencia T2AV 720p (1280x720, 25 fps, 10 s, 16 pasos, semilla 42, VAE Wan, con audio):

| Etapa (rango 0, segundos) | 8-GPU (SP8 x EP8) | 16-GPU (SP8 x CP2 x EP16) |
|---|---:|---:|
| Carga de modelos | 131,3 | 82,4 |
| Codificador de texto | 38,6 | 36,4 |
| Denoising DiT (16 pasos) | 2660,0 | 1465,6 |
| Decodificacion VAE de video (Wan2.2 VAE) | 14,1 | 10,5 |
| Decodificacion VAE de audio (EAR-VAE) | 2,5 | 2,1 |
| Mux | 2,3 | 2,0 |
| Total | 2866,2 (wall 48m32s) | 1620,7 (wall 27m51s) |

La configuracion de 16 GPU es 1,77x mas rapida en computo y 1,74x en tiempo de pared. Salida verificada: 1280x720, 25 fps, 10,01 s, H.264 + AAC 44,1 kHz estereo, 250 fotogramas.

VBench++ subconjunto I2V con pesos publicados (540p, 896x512, 12,5 fps, 10 s, 16 pasos, semilla 42):

| Subconjunto | Pares | Total sin camera_motion ni dynamic_degree | Total con dynamic_degree (camera_motion ausente) |
|---|---:|---:|---:|
| vbench_plus_30 #11-20 | 10 | 0,893872 | 0,878574 |
| vbench_plus_30 #25-30 | 6 | 0,874394 | 0,845492 |

Puntuaciones por dimension (extracto): i2v_subject 0,9572 / 0,9547; i2v_background 0,9649 / 0,9106; subject_consistency 0,9287 / 0,9440; background_consistency 0,9664 / 0,9220; motion_smoothness 0,9888 / 0,9912; dynamic_degree 0,50 / 0,20; aesthetic_quality 0,6098 / 0,6571; imaging_quality 0,7318 / 0,7148. El conjunto de 30 pares no incluye camera_motion.

## Requisitos de hardware
- VRAM estimada: pesos en BF16 de aproximadamente 899 GiB (41 shards), lo que exige repartir el modelo entre al menos 16 aceleradores de 96 GiB. No se documentan cuantizaciones que reduzcan este requisito.
- Configuracion de referencia: un host con 16 dispositivos PPU-ZW810E de 96 GiB, memoria de host de al menos 1,5 TB (offload de unos 70 GiB de pesos por rango) y Docker 26.1.3 sobre Alibaba Cloud Linux 3.
- GPU recomendadas: H100 (se reportan pruebas en dos nodos de 16 H100) y las siete familias de chips soportadas por FlagOS: T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin.
- GPU de consumo: no cabe en GPU consumer; el modelo no es ejecutable en RTX 4090 ni en tarjetas de 24-48 GB con los pesos BF16 publicados.
- Opciones de despliegue: imagen Docker `harbor.baai.ac.cn/flagrelease-public/magi2-zhenwu810e-ppu:20261229` con runtime LightX2V parcheado y configuraciones de 8 y 16 GPU; descarga de pesos con ModelScope; layout `base/ + text_encoder/ + vae/ + ear_vae/ + turbo_vae/` mediante symlinks y variable `MAGI2_WEIGHTS_ROOT`.
- Latencia y throughput: 48m32s de tiempo de pared en 8 GPU y 27m51s en 16 GPU para un clip de 10 s a 720p con audio; en el subconjunto I2V a 540p, el servicio de 16 GPU procesa un par en 510-900 s.

## Comparativa con modelos similares
No se han publicado comparativas con modelos audiovisuales de la misma categoria en la informacion disponible. La unica referencia directa es la propia familia Magi-2 entre su version nativa y la version FlagOS:

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Magi-2 (version FlagOS, este repo) | 482.259.460.480 (aproximadamente 27B activos) | no disponible | Apache 2.0 | Pesos safetensors en Hugging Face y ModelScope; imagen Docker FlagOS |
| Magi-2-Nvidia-Origin | no disponible | no disponible | no disponible | Version de referencia usada en las comparativas de la model card |
| Magi-2-T-Head-FlagOS | no disponible | no disponible | no disponible | Version adaptada a T-Head incluida en las comparativas |
| Modelos alternativos (Wan2.2, Qwen3.5) | no disponible | no disponible | no disponible | Solo se citan como componentes (VAE y codificador de texto); no hay comparativa de rendimiento |

## Limitaciones y advertencias
- El modelo no es ejecutable en equipos de escritorio: requiere aproximadamente 899 GiB de pesos BF16 repartidos entre 16 aceleradores de 96 GiB y al menos 1,5 TB de memoria de host.
- El repositorio pesa 965,1 GB y el proceso de descarga y montaje de pesos es un cuello de botella operativo (82-131 segundos de carga por arranque).
- La informacion no documenta sesgos ni evaluaciones de seguridad; al tratarse de un modelo generativo audiovisual, existe riesgo de reproducir sesgos de los datos de entrenamiento y de generar contenido sintetico enganoso.
- Riesgo de alucinacion audiovisual: no se han publicado metricas de fidelidad al texto ni evaluaciones de contenido falso.
- Idiomas limitados a chino e ingles; no hay soporte documentado de castellano ni de otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero la model card no aclara condiciones sobre el contenido generado ni sobre los componentes auxiliares (Qwen3.5-27B, Wan2.2 VAE), cuyas licencias no se detallan.
- Los datos de entrenamiento, la longitud de contexto y las cuantizaciones soportadas no estan disponibles, lo que dificulta evaluar el modelo fuera de las configuraciones probadas.
- El soporte de la imagen Docker depende de un entorno muy concreto (PPU-ZW810E, driver PPU 2.1.1-rbd225061717HGGC, SDK PPU/CUDA 13.0) y de `torchrun --standalone`, lo que complica la portabilidad.
- Las metricas VBench++ publicadas son parciales: el conjunto de 30 pares no incluye camera_motion y los totales dependen de si se excluye dynamic_degree.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/FlagRelease/Magi-2-BF16-zhenwu-FlagOS
- Modelo original de Sand.ai: https://huggingface.co/sand-ai/MAGI-2#components
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/magi2-zhenwu810e-ppu:20261229`
- Descarga de pesos via ModelScope: `modelscope download --model FlagRelease/Magi-2-BF16-zhenwu-FlagOS`
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
