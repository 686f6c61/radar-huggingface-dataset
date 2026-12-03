# mojealterego/mochi-1-preview

## Resumen

Mochi 1 preview es un modelo de generación de vídeo texto-a-vídeo desarrollado por Genmo, publicado bajo licencia Apache 2.0. Se trata de un modelo de difusión de 10.027 millones de parámetros construido sobre una arquitectura propia denominada Asymmetric Diffusion Transformer (AsymmDiT), entrenada desde cero. En el momento de su publicación se presentó como el mayor modelo generativo de vídeo liberado abiertamente, con el objetivo declarado de reducir la brecha entre los sistemas cerrados y los abiertos en esta modalidad.

El modelo genera clips de hasta 84 fotogramas a 30 fps, con resoluciones nativas de 480p (848x480) y soporte experimental para otras resoluciones. Combina un codificador de texto T5 con el transformer de difusión y un VAE asimétrico (AsymmVAE) que comprime el vídeo 128 veces en un espacio latente de 12 canales, con compresión espacial 8x8 y temporal 6x. La inferencia puede ejecutarse mediante el harness propio de Genmo o a través de la integración en Diffusers.

La relevancia actual del modelo reside en su licencia permisiva (Apache 2.0) combinada con un tamaño y una calidad que lo sitúan en la categoría de modelos de vídeo de código abierto de referencia. La ficha que sigue corresponde a la réplica alojada en el repositorio `mojealterego/mochi-1-preview`, que reproduce los pesos y la model card del modelo original de Genmo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asymmetric Diffusion Transformer (AsymmDiT) con VAE asimetrico (AsymmVAE) y codificador de texto T5 |
| Parametros totales | 10.027.677.744 (10B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt de texto, sin ventana de contexto declarada) |
| Tipos de cuantizacion | bf16 (variante oficial); no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dit.safetensors, vae.safetensors) |

## Arquitectura y entrenamiento

Mochi 1 utiliza una arquitectura de difusión basada en un transformer asimétrico (AsymmDiT) entrenado desde cero. El pipeline completo consta de tres componentes: un codificador de texto T5 que procesa el prompt, el transformer de difusión DiT que opera sobre los tokens latentes de vídeo, y un decodificador VAE. El AsymmVAE emplea una estructura asimétrica de codificador y decodificador (64 canales base en el encoder y 128 en el decoder) con 362 millones de parámetros, logrando una compresión causal de 128x: 8x8 espacial y 6x temporal, hasta un latente de 12 canales. La asimetría del DiT permite procesar de forma más eficiente los tokens de texto junto con los tokens de vídeo comprimidos.

El modelo se presentó como el mayor modelo generativo de vídeo liberado abiertamente en su momento. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni confirma el uso de RLHF o DPO; esos datos figuran como no disponibles. Sí se destaca que se publica un harness de inferencia con una implementación eficiente de paralelismo de contexto, y que la arquitectura se describe como simple y modificable ("hackable"). El muestreo utiliza un schedule sigma linear-quadratic y un schedule de CFG, con 64 pasos de inferencia en la configuración de referencia.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con alta fidelidad de movimiento y adherencia al prompt según la evaluación preliminar del autor.
- Generación de clips de hasta 84 fotogramas a 30 fps, con resolución nativa de 480p (848x480).
- Control mediante prompt positivo y negativo, semilla y número de pasos de inferencia.
- Decodificación por tiles (`tiled_full`) para reducir el uso de memoria en la fase VAE.
- Ejecución en una sola GPU mediante `MochiSingleGPUPipeline` o mediante `MochiPipeline` de Diffusers.
- Soporte de CPU offload para ajustar el consumo de VRAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, audio ni visión en la información disponible.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeos de hasta 84 fotogramas a 30 fps (unos 2,8 segundos) adecuados para teasers, banners animados y piezas de redes sociales, con control fino mediante prompt negativo y semilla para iterar variantes.
- Previsualización de storyboards: estudios y equipos de dirección pueden convertir descripciones textuales de escenas en vídeo preliminar para validar encuadres y movimiento antes de rodar, gracias a la fidelidad de movimiento declarada.
- Creación de contenido para videojuegos y entornos 3D: generación de secuencias de referencia o texturas animadas a partir de prompts, integrable en pipelines de assets mediante la API programática del repositorio.
- Investigación en generación de vídeo: al ser un modelo abierto con arquitectura documentada y harness de inferencia, sirve como base para experimentos de fine-tuning, ablaciones de schedules de muestreo o comparación de VAE.
- Prototipado rápido en Diffusers: equipos que ya trabajan con el ecosistema Diffusers pueden integrar `MochiPipeline` en sus flujos existentes y reutilizar utilidades como `export_to_video` y el tiling de VAE.
- Generación por lotes en servidores con GPU de datacenter: el soporte de paralelismo de contexto y de CPU offload permite desplegar el modelo en infraestructura con A100/H100 para producir lotes de clips bajo demanda.
- Educación y divulgación: creación de material audiovisual ilustrativo a partir de descripciones textuales, con la ventaja de una licencia Apache 2.0 que permite uso comercial y redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona una evaluación preliminar cualitativa sobre fidelidad de movimiento y adherencia al prompt, sin cifras comparativas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 42 GB para la configuración de máxima calidad en precisión completa; aproximadamente 22 GB usando la variante `bf16` (con ligera pérdida de calidad).
- GPU recomendadas: A100 (40/80 GB) o H100 para la configuración completa; GPU con al menos 24 GB para la variante bf16.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más de VRAM (por ejemplo, RTX 3090/4090) usando la variante bf16 y CPU offload; en tarjetas con menos VRAM es necesario recurrir a offload agresivo.
- Opciones de despliegue: harness oficial de Genmo (`demos/gradio_ui.py`, `demos/cli.py`, API Python), Diffusers (`MochiPipeline`), con soporte de `enable_model_cpu_offload` y `enable_vae_tiling`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles en la información proporcionada. La configuración de referencia usa 64 pasos de inferencia y decodificación VAE por tiles, lo que condiciona el tiempo de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mochi 1 preview | 10B | hasta 84 fotogramas a 30 fps | 480p (848x480) | Apache 2.0 | Hugging Face, descarga directa, magnet |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de otros modelos de vídeo comparables (parámetros, benchmarks o licencia) para establecer una comparación cuantitativa fiable. Se indica "no disponible" en lugar de inferir cifras.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; los prompts en otros idiomas pueden degradar la calidad del resultado.
- Es una versión "preview": la calidad y la estabilidad pueden variar entre ejecuciones y no se garantiza paridad con versiones posteriores.
- Riesgo de alucinación visual: como modelo generativo, puede producir movimiento incoherente, artefactos anatómicos o desviaciones del prompt, especialmente en escenas complejas o con múltiples sujetos.
- Resolución limitada a 480p en la configuración de referencia; no se documenta soporte nativo de 720p o 1080p.
- Duración corta de los clips (hasta 84 fotogramas), insuficiente para secuencias largas sin composición externa.
- Requisitos de VRAM elevados (42 GB en precisión completa), lo que limita el despliegue en hardware de consumo sin cuantización u offload.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los componentes auxiliares (T5, dependencias de Diffusers) y las políticas de uso aceptable aplicables.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El repositorio `mojealterego/mochi-1-preview` es una réplica no oficial con 64 descargas; para producción conviene referenciar el repositorio original de Genmo.

## Enlaces

- Repositorio de la réplica: https://huggingface.co/mojealterego/mochi-1-preview
- Repositorio original en Hugging Face: https://huggingface.co/genmo/mochi-1-preview/tree/main
- Blog de Genmo: https://www.genmo.ai/blog
- Descarga directa de pesos: https://weights.genmo.dev/weights.zip
- Playground: https://www.genmo.ai/play
- Repositorio de código: https://github.com/genmoai/models
- Documentación de Diffusers para Mochi: https://huggingface.co/docs/diffusers/main/en/api/pipelines/mochi
- Empleo en Genmo: https://jobs.ashbyhq.com/genmo
