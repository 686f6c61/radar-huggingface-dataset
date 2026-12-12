# liran12345/h3-turbo-diffusion

## Resumen

H3 Turbo Diffusion es un transformer de difusión derivado de MiniMax H3 FL2VA, publicado por el usuario liran12345 en Hugging Face. Se trata de un checkpoint DMD (Distribution Matching Distillation) en BF16 completo y sin cuantizar, pensado para generación de vídeo a partir de imagen con audio sincronizado (tarea image-to-video con audio). El modelo parte de MiniMaxAI/MiniMax-H3 y aplica una destilación DMD que reduce el proceso de muestreo a cuatro actualizaciones de denoising, lo que lo hace adecuado para inferencia rápida en producción.

El checkpoint contiene únicamente los pesos del transformer (33.122.992.896 parámetros, aproximadamente 61,73 GiB en BF16) junto con una tabla AdaLN específica para el schedule verificado. No incluye el text encoder, los VAE de vídeo y audio, ni el tokenizer, que deben obtenerse del repositorio original MiniMaxAI/MiniMax-H3. No es un bundle autónomo de `DiffusionPipeline.from_pretrained`, sino un conjunto de pesos para usar con la implementación integrada en TurboDiffusion.

Su relevancia radica en que ofrece pesos DMD completos y verificables (con manifiesto de checksums SHA256) para un modelo de vídeo con audio de 33B de parámetros, algo poco habitual en el ecosistema abierto, y con un schedule de solo cinco puntos sigma (cuatro updates) que reduce drásticamente el coste de inferencia frente al modelo base. La licencia es la MiniMax H3 Community License Agreement, no una licencia open source estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) 3D derivado de MiniMax H3, con destilación DMD |
| Parámetros totales | 33.122.992.896 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos publicados); export W8A8 disponible vía TurboDiffusion; FP32 en tensores de entrada/salida y time-embedding |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (34 shards), con config e index; tabla AdaLN en safetensors + JSON |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) para generación conjunta de vídeo y audio, derivado del checkpoint MiniMax H3 FL2VA (image-to-video con audio). La innovación principal es la destilación DMD (Distribution Matching Distillation), que colapsa el muestreo en cuatro actualizaciones de denoising mediante un schedule verificado de cinco puntos sigma (`i2va / steps=5 / video_shift=12 / audio_shift=3`). El checkpoint almacena 626 tensores en BF16 y 12 tensores de entrada/salida y time-embedding en FP32 (unos 66 MiB), preservando las precisiones originales del checkpoint fuente.

La tabla AdaLN es específica de estos pesos, de la tarea i2va y de los shifts indicados; no debe reutilizarse con otro schedule. El 2026-11-03 se actualizó la tabla AdaLN con la versión generada usando el MLP de timestep original en FP32 del checkpoint fuente (la tabla en sí sigue almacenada en BF16). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; al ser un derivado DMD, hereda el entrenamiento del modelo base MiniMax H3.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) con audio sincronizado.
- Generación image-text-to-video (pipeline declarado: `image-text-to-video`).
- Muestreo acelerado por destilación DMD: cuatro actualizaciones de denoising con cinco puntos sigma.
- Exportación a W8A8 (INT8) mediante las proyecciones nativas de TurboDiffusion, preservando tensores FP32 de entrada/salida/timestep y frecuencias RoPE.
- Decodificación de vídeo con proyecciones W8A8 nativas desde los pesos públicos del VAE; decodificación de audio en FP32.
- Soporte de perfiles de caché `fullopt` (sin caché por defecto) y `fullopt-dbcache`.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-step ni multilingüismo textual.

## Casos de uso

- Generación de vídeo publicitario a partir de una imagen de producto: el modelo anima la imagen con audio sincronizado en solo cuatro updates de denoising, lo que permite iterar creatividades con latencia baja en un pipeline de producción.
- Previsualización rápida de storyboards: estudiar animáticas a partir de fotogramas clave con audio provisional, usando el schedule DMD de cinco pasos para obtener borradores en segundos en lugar de minutos.
- Creación de contenido para redes sociales: convertir una foto en un clip corto con sonido sincronizado, aprovechando la ventana de inferencia reducida para generar variantes en lote.
- Prototipado de efectos audiovisuales: probar transiciones imagen-a-vídeo con audio acoplado antes de comprometerse a una renderización completa con el modelo base H3.
- Investigación en destilación de modelos de difusión: usar el checkpoint DMD como referencia reproducible (con manifiesto SHA256) para comparar schedules, shifts y precisión AdaLN.
- Despliegue con cuantización W8A8: exportar el transformer a INT8 con TurboDiffusion para reducir huella de memoria en GPUs de menor VRAM, manteniendo FP32 en los tensores críticos.
- Evaluación de pipelines image-text-to-video: integrar el modelo en un servicio que reciba imagen y prompt de texto y devuelva vídeo con audio, usando la implementación de TurboDiffusion (PR #144).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente una evaluación funcional con cinco casos de prueba I2VA a 768p usando el modelo BF16 completo como referencia, descrita explícitamente como una evaluación pequeña y no exhaustiva de calidad, seguridad o audio.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del transformer ocupan aproximadamente 61,73 GiB en BF16, por lo que se necesita al menos una GPU con 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo sin cuantizar; el export W8A8 reduce la huella del transformer pero no se especifica el ahorro exacto en la información disponible.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 completo; configuraciones multi-GPU no documentadas en la información disponible.
- Cabe en GPU consumer: no en BF16 con los datos disponibles; el export W8A8 podría acercarse al rango de GPUs de 24-48 GB, pero no se confirma en la información proporcionada.
- Opciones de despliegue: implementación integrada de TurboDiffusion (PR #144, `docs/h3_i2va.md`), con extensión CUDA nativa; export W8A8 mediante `turbodiffusion.inference.export_h3_w8a8`; descarga verificada con `turbodiffusion.inference.download_h3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de vídeo).
- Latencia y throughput estimados: no disponibles; el schedule de cuatro updates sugiere una reducción significativa frente al modelo base, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3 Turbo Diffusion (este) | 33,1B | no disponible | DiT DMD image-to-video + audio | MiniMax H3 Community License | Hugging Face, pesos transformer |
| MiniMaxAI/MiniMax-H3 (base) | no disponible en la información | no disponible | DiT image-to-video + audio | MiniMax H3 Community License | Hugging Face |
| Otros modelos image-to-video con audio | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento comparativo con alternativas de la misma categoría, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un bundle autónomo: faltan text encoder, VAE de vídeo y audio, tokenizer y demás componentes del H3 original, que deben descargarse por separado desde MiniMaxAI/MiniMax-H3.
- La clase `MiniMaxH3Transformer3DModel` puede no estar incluida en todas las versiones de Diffusers; se requiere la implementación integrada de TurboDiffusion.
- La tabla AdaLN es específica del schedule `i2va / steps=5 / video_shift=12 / audio_shift=3`; reutilizarla con otro schedule produce resultados incorrectos.
- Los usuarios que descargaron la versión del 2026-10-29 deben refrescar la tabla AdaLN y su JSON (generada con MLP de timestep en BF16 en lugar de FP32).
- Los checkpoints INT8 exportados antes de la corrección de preservación FP32 deben regenerarse desde los pesos fuente completos.
- La conversión W8A8 puede alterar los resultados generados; el transformer publicado permanece sin cuantizar.
- La evaluación funcional se limita a cinco casos I2VA a 768p; no hay evaluación exhaustiva de calidad, seguridad ni audio.
- Licencia MiniMax H3 Community License Agreement: no es open source estándar; revisar términos para uso comercial antes de desplegar.
- El manifiesto verifica consistencia de la release, no propiedad organizativa ni firma criptográfica.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas en la información disponible.
- Dependencia externa de SpargeAttn para la inferencia integrada.

## Enlaces

- Hugging Face: https://huggingface.co/liran12345/h3-turbo-diffusion
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio TurboDiffusion: https://github.com/thu-ml/TurboDiffusion
- PR de integración H3: https://github.com/thu-ml/TurboDiffusion/pull/144
- Documentación de inferencia H3: `docs/h3_i2va.md` en el repositorio TurboDiffusion
- Revisión inmutable de pesos: `d02a14305ac620253c5da2278b1be0df865f969d`
