# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4 es una conversión cuantizada del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario karwin7664 bajo la librería FITQ 1.0 (Fewest-Instruction Trellis Quantization). El checkpoint aplica cuantización trellis a 2,50 bits por peso efectivos, lo que reduce el repositorio a 232,41 GB y permite ejecutar el modelo en 4 GPU de 64 GiB (256 GiB totales) con KV en bf16 y una ventana objetivo de 128k tokens.

La relevancia de esta versión radica en que el formato `.fitq` es portátil entre arquitecturas CUDA (sm_70, sm_80, sm_89, sm_100/120, etc.) y Metal, de modo que el mismo artefacto sirve en Volta, Ampere, Ada, Hopper o Blackwell sin reconversión. La integridad se verificó con `fitq verify PASS` y SHA-256 publicado en `SHA256SUMS.txt`.

Un caveat crítico: el repositorio excluye las tablas Engram del modelo (dos capas de embedding n-gram, unos 203 GB en FP8). Para inferir correctamente hay que descargar los shards 47 y 48 del repositorio original y cargarlos junto al archivo `model.fitq`; sin ellos el modelo no funciona como se calibró. El pipeline declarado es `image-text-to-text` y la licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; incluye capas Engram de lookup n-gram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (ventana objetivo de la conversión) |
| Tipos de cuantizacion | FITQ 1.0 trellis a 2,50 bpw; KV cache en bf16; tablas Engram en FP8 (desde el repo original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.fitq` (FITQ 1.0, portable en CUDA sm_70+/sm_80+/Metal); requiere shards `.safetensors` del repo original para las tablas Engram |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo base (tipo de transformer, número de capas, expertos o dimensiones). Lo que sí consta es que el modelo base, DeepSeek-V4.1-Flash-1214, incorpora tablas Engram de embedding n-gram (`layers.1.engram.embed.weight` y `layers.14.engram.embed.weight`), un mecanismo de memoria léxica que en el checkpoint original ocupa unos 203 GB en FP8. En esta conversión esas tablas se omiten (`--table omit`) y deben cargarse desde los shards 47 y 48 del repositorio original.

La cuantización emplea trellis quantization de bajo bits (2,50 bpw) con calibración y captura de activaciones realizada aplicando las tablas Engram originales de forma íntegra, según el autor. El resultado es un formato de weights hardware-neutral que puede ejecutarse indistintamente en GPU NVIDIA de diversas generaciones o en Apple Metal, siempre que se disponga de una implementación compatible (CUDAXceed y sus forks por arquitectura). No se documentan datos de entrenamiento, tokens procesados ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generación conversacional de texto e imagen-a-texto (pipeline `image-text-to-text`), según los metadatos del repositorio.
- Procesamiento multimodal: acepta entradas de imagen y texto y devuelve texto.
- Ventana de contexto de 128k tokens, apta para documentos extensos o hilos de conversación largos.
- Ejecución en CUDA (Volta, Ampere, Ada, Hopper, Blackwell) y Apple Metal mediante el formato FITQ 1.0.
- Memoria léxica n-gram vía tablas Engram del modelo base, cargadas externamente.
- Soporte de cuantización portable sin reconversión por arquitectura de GPU.
- No se documentan en la información disponible capacidades específicas de tool calling, razonamiento multi-step, código, matemáticas ni idiomas concretos.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imágenes y texto y dispone de 128k tokens de contexto, lo que permite gestionar conversaciones multi-turno con historial extenso y entradas visuales (capturas, documentos escaneados).
- Análisis de documentos con imágenes: con 128k de contexto, encaja para procesar informes con tablas y figuras, extrayendo texto y respondiendo preguntas sobre contenidos visuales y textuales en una sola pasada.
- Despliegue en clúster modesto de 4 GPU: el formato 2,50 bpw y el presupuesto declarado de 4×64 GiB permiten servir el modelo en nodos con A100 80G, H100 80G o L40S 48G sin tier de cuantización adicional.
- Inferencia portátil entre generaciones de GPU: el artefacto `.fitq` es el mismo en Volta, Ampere, Ada, Hopper y Blackwell, útil para entornos heterogéneos donde no se quiere mantener múltiples pesos cuantizados.
- Investigación sobre cuantización trellis: sirve como referencia para evaluar calidad a 2,50 bpw frente a alternativas de cuantización de baja precisión, con el efecto del mecanismo Engram aislado al cargar o no las tablas originales.
- Prototipado conversacional con imágenes en entornos de investigación: el pipeline `image-text-to-text` y la licencia MIT facilitan experimentos sin restricciones comerciales del creador del artefacto (respetando la licencia heredada del modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Presupuesto declarado por el autor: 4× 64 GiB de VRAM (256 GiB totales) con KV en bf16 y contexto de 128k.
- El repositorio ocupa 232,41 GB (2,50 bpw). Sumado a las tablas Engram externas (~203 GB en FP8) requeridas en tiempo de inferencia, el total de pesos en disco supera los 430 GB.
- GPUs compatibles teóricamente según el rango de arquitecturas del formato (.fitq): Volta (V100, Titan V), Ampere (A100, RTX 30, CMP 170HX), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100), Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) y Apple Metal.
- No cabe en una GPU consumer individual: el presupuesto de 256 GiB excede incluso el de una H100 80G o una RTX 4090 24G; el uso practice exige multi-GPU o configuración sharded.
- Opciones de despliegue documentadas: CUDAXceed (hub unificado) y forks por arquitectura: AmpereXceed, VoltaXceed, AdaXceed, BlackwellXceed, TuringXceed. Herramientas de cuantización y ensamblado: fitq-Volta y fitq-engram-assembler.
- No se documentan latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4 | 232,41 GB (2,50 bpw); + ~203 GB de Engram externas | 128k | MIT | 4×64 GiB, portable CUDA/Metal | Requiere shards Engram del repo original |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible (incluye ~203 GB FP8 Engram) | no disponible | MIT (según cabecera del repo derivado) | no disponible | Modelo base, pesos sin cuantizar trellis |
| Otras cuantizaciones FP8/GGUF del modelo base | no disponible | no disponible | MIT | no disponible | No aparecen en la información disponible |

No se dispone de datos suficientes para comparar rendimiento frente a alternativas; los modelos comparables no están documentados en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint es incompleto por diseño: sin los shards 47 y 48 del repositorio original (Engram, ~203 GB FP8), la inferencia no reproduce la calibración y el comportamiento esperados.
- La archivo de pesos cubre solo `model.fitq`; cargarlo en herramientas estándar (vLLM, TGI, llama.cpp, Ollama) no está documentado; el motor indicado es CUDAXceed o sus forks.
- Requiere infraestructura multi-GPU de al menos 4 unidades de 64 GiB; no es desplegable en una única consumer GPU.
- Licencia MIT heredada del modelo base: uso comercial permitido, pero conviene verificar la licencia completa del repositorio upstream (DeepSeek-V4.1-Flash-1214) y conservar el archivo `LICENSE`.
- Riesgo de alucinación y sesgos: no cuantificados ni documentados en la información disponible.
- No hay statement sobre idiomas soportados ni evaluación de calidad de la cuantización a 2,50 bpw; el autor declara `--quality fast`, lo que sugiere una conversión orientada a velocidad en lugar de calidad máxima.
- La model card contiene material promocional del ecosistema Xceed correspondiente al autor; no confundir con especificaciones del modelo.
- Número reducido de descargas (33) y likes (0) al cierre de la ficha: artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- fitq-engram-assembler: https://github.com/wjsghk7664/fitq-engram-assembler
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/... (enlace truncado en la model card)
