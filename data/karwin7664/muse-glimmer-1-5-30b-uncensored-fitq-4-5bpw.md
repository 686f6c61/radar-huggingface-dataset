# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw es una versión cuantizada del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664 mediante la librería FITQ (Fewest-Instruction Trellis Quantization, versión 1.0). El modelo está orientado a tareas de imagen-texto a texto (pipeline image-text-to-text) y conversacionales, y su propósito principal es hacer desplegable un modelo de aproximadamente 30.000 millones de parámetros en una GPU de consumo de 24 GiB de VRAM, como la RTX 3090 (`sm_86`).

La cuantización emplea un esquema de tablillas ("trellis") con un presupuesto efectivo de 4,50 bits por peso (bpw), lo que reduce el tamaño del repositorio a 20,3 GB (18,81 GB de pesos según la model card). El formato `.fitq` se presenta como hardware-portable entre distintas generaciones de CUDA (`sm_70+`, `sm_80+`, hasta Blackwell) y Metal, y requiere los motores de inferencia de la familia Xceed/CUDAXceed del mismo autor.

El interés actual del checkpoint radica en que permite ejecutar con 128k de contexto y KV cache cuantizada en `q8` sobre una única GPU Ampere de consumo, algo habitualmente reservado a GPUs de centro de datos. La licencia declarada es Apache 2.0, heredada del modelo base, y el checkpoint cuenta con solo 250 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el checkpoint es denso según la denominación de los forks "Dense/VLM") |
| Parámetros totales | 30B nominales según el nombre; los metadatos del Hub indican 2.772.159.744 pesos registrados (discrepancia no aclarada por el autor) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k (objetivo de conversión con `--quality fast`) |
| Tipos de cuantización | FITQ 1.0 (trellis quantization) a 4,50 bpw; KV cache `q8` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (librería fitq); etiquetado con tags `fitq` y `gguf`, sin ficheros GGUF confirmados en la información disponible |

## Arquitectura y entrenamiento

La información publicada no detalla la arquitectura interna del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored: no se especifica si usa atención estándar, linear attention, SSM o una combinación híbrida, ni el número de capas, cabezas o dimensiones del modelo. Los tags y la relación con los forks "Dense/VLM" sugieren un transformer denso con capacidades de visión-lenguaje, pero no hay confirmación explícita en la model card.

Sobre el proceso de cuantización sí hay datos: el checkpoint se generó con FITQ 1.0 (Fewest-Instruction Trellis Quantization, descrito como "trellis-quantization" con cuantizador y verificador en el repositorio fitq-Volta), verificado mediante `fitq verify PASS` con SHA-256 `be4035a4a1f046c1fc205885...`. El presupuesto de 4,50 bpw produce pesos de 18,81 GB y un repositorio de 20,3 GB. No se proporciona información sobre el conjunto de datos de entrenamiento, el número de tokens, el uso de RLHF/DPO ni detalles de la innovación técnica de la cuantización más allá de su nombre.

## Capacidades

- Generación de texto conversacional en modo imagen-texto a texto (pipeline declarado: image-text-to-text).
- Procesamiento de entradas multimodales (imagen y texto) según la etiqueta del pipeline.
- Conversación multi-turno.
- Ventana de contexto de hasta 128k tokens según el objetivo de conversión.
- Comportamiento "uncensored": el modelo base está ajustado para eliminar filtros de rechazo, según se deduce del nombre del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de voz: no disponible.

## Casos de uso

- Análisis de documentos con imágenes y texto largo: con 128k de contexto, el modelo puede procesar informes extensos acompañados de capturas de pantalla, gráficos o diagramas en una sola pasada sobre una RTX 3090.
- Asistentes conversacionales sin restricciones temáticas: la versión "Uncensored" del modelo base lo hace adecuado para casos de uso donde los filtros de seguridad estándar resultan excesivamente restrictivos, como escritura creativa o discusión abierta de temas delicados.
- Atención al cliente especializada: conversaciones multi-turno con historial extenso (hasta 128k tokens) y adjuntando imágenes de productos o errores para diagnóstico, con respuesta en una única GPU de consumo.
- Prototipado local de pipelines VLM (vision-language model): investigadores que necesitan probar un modelo de 30B con visión en su propia máquina sin recurrir a la nube, aprovechando el tamaño de 18,81 GB de pesos.
- Evaluación de cuantizaciones: el formato FITQ 4,5 bpw permite medir la degradación de calidad frente al modelo base sin cuantizar en tareas de razonamiento visual y conversación.
- Despliegue en entornos con hardware heterogéneo: la portabilidad del formato `.fitq` entre Ampere, Ada, Hopper, Blackwell, Volta y Metal facilita ejecutar el mismo checkpoint en distintos parques de GPUs sin reconvertir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la verificación de integridad (`fitq verify PASS`) y el tiempo de conversión/publicación, que no constituyen una medición de calidad del modelo.

## Requisitos de hardware

- VRAM estimada: 24 GiB con KV cache en `q8`, según el presupuesto declarado en la model card; los pesos ocupan 18,81 GB, dejando margen para el contexto y la cache.
- GPU recomendadas: NVIDIA RTX 3090 24 GB (referencia declarada, `sm_86`), A100 (Ampere `sm_80`), GPUs Ada (`sm_89`), Hopper (`sm_90a`, H100/H200), Blackwell (`sm_100a/103a/120a/121a`), Volta V100 (`sm_70`) y Turing (`sm_75`, compatible); Apple Metal.
- Cabe en GPU de consumo: sí, en RTX 3090 24 GB y, presumiblemente, en RTX 4090 24 GB (Ada, `sm_89`).
- Opciones de despliegue: motores de la familia CUDAXceed y sus forks por arquitectura (AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense) más el hub unificado CUDAXceed. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw | 30B nominales | 128k | FITQ 4,5 bpw | Apache 2.0 | Hugging Face (250 descargas) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B nominales | no disponible | sin cuantizar | Apache 2.0 | Hugging Face |
| Otros modelos VLM de ~30B con cuantización GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para ofrecer una comparativa de rendimiento con modelos equivalentes; la información disponible no incluye benchmarks del modelo base ni del checkpoint cuantizado.

## Limitaciones y advertencias

- La etiqueta "uncensored" implica la ausencia de filtros de rechazo en el modelo base; en producción puede generar contenido inapropiado y requiere salvaguardas externas si se expone a usuarios finales.
- Al tratarse de una cuantización a 4,5 bpw, es esperable cierta degradación de calidad frente al modelo base, aunque no se reportan mediciones que la cuantifiquen.
- Riesgo de alucinación: no evaluado ni documentado por el autor.
- Idiomas soportados: no disponibles; no consta el respaldo de castellano ni de otros idiomas.
- Existe una discrepancia entre el nombre (30B) y los parámetros registrados en los metadatos del Hub (2.772.159.744), sin explicación del autor; conviene verificar el tamaño real antes de planificar el despliegue.
- El formato `.fitq` no es estándar y depende de los motores CUDAXceed del mismo autor; no hay confirmación de interoperabilidad con runtimes habituales como llama.cpp, vLLM u Ollama.
- La model card contiene documentación bilingüe y enlaces a repositorios del autor; la fiabilidad y mantenimiento de esos motores no están verificados.
- El modelo tiene solo 250 descargas y 0 likes; no hay comunidad que haya validado el checkpoint.
- El contexto de 128k se declara con `--quality fast`, lo que sugiere que la calidad podría variar según el modo de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador interactivo de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Forks por arquitectura: AmpereXceed-Dense (https://github.com/wjsghk7664/AmpereXceed-Dense), VoltaXceed-Dense (https://github.com/wjsghk7664/VoltaXceed-Dense), TuringXceed-Dense (https://github.com/wjsghk7664/TuringXceed-Dense), AdaXceed-Dense (https://github.com/wjsghk7664/AdaXceed-Dense), HopperXceed-Dense (https://github.com/wjsghk7664/HopperXceed-Dense), BlackwellXceed-Dense (https://github.com/wjsghk7664/BlackwellXceed-Dense)
- Cuantizador y verificador FITQ: https://github.com/wjsghk7664/fitq-Volta
