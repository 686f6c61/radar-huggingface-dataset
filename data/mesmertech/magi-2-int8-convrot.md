# mesmertech/MAGI-2-INT8-ConvRot

## Resumen

MAGI-2-INT8-ConvRot es una version cuantizada a INT8 del transformer de difusion audio-video MAGI-2 de Sand AI, publicada por el usuario mesmertech. El modelo completo tiene 482.000 millones de parametros y esta orientado a generacion de video y audio tanto a partir de texto (text-to-video) como de imagen (image-to-video). La cuantizacion ConvRot convierte todas las matrices BF16 a INT8 con escalas por fila y una rotacion de Hadamard normalizada aplicada a grupos de 256 columnas de entrada, con el objetivo de reducir el espacio en disco y el ancho de banda de memoria sin perder demasiada calidad.

La relevancia de esta ficha es acotada: se trata de un checkpoint experimental en estado "work in progress" (el propio autor avisa de que pueden faltar shards o el indice) y requiere un cargador especifico, ComfyUI-MAGI2Wrapper, que descomprime los pesos y multiplica en BF16. El repositorio ocupa 405,8 GB frente a los aproximadamente 965 GB que exige la reconstruccion completa a BF16. La licencia es la MAGI Model Community License v1.0, que limita el uso a fines no comerciales y prohibe expresamente usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa por escrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion audio-video con 36 capas de mezcla de expertos (MoE) |
| Parametros totales | 482B (482.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 tensorwise (formato `int8_tensorwise`), escala FP32 por fila de salida, rotacion ConvRot (transformada de Hadamard normalizada por grupos de 256 columnas de entrada) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License v1.0 (solo uso no comercial) |
| Formato de pesos | safetensors con tensor de metadatos `.comfy_quant` (JSON UTF-8) y sufijos `.weight` / `.weight_scale` |

## Arquitectura y entrenamiento

El modelo base es el transformer de difusion audio-video MAGI-2 de Sand AI, del que esta publicacion solo cuantiza el transformer. El checkpoint incluye las 36 capas MoE con sus bancos de expertos tridimensionales en INT8; los tensores originalmente FP32 conservan sus valores sin cambios. Los bancos de expertos mantienen los sufijos `W_gate_up` y `W_down` y el orden de ejes logico `[expert, output, input]`. La cuantizacion almacena valores INT8 con signo en el rango -127 a 127 y una escala FP32 por fila de salida; antes de deshacer la rotacion hay que multiplicar cada fila por su escala. ConvRot aplica una transformada de Hadamard normalizada a cada grupo de 256 columnas de entrada, que es su propia inversa.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO o alguna tecnica de preferencia. El modelo upstream requiere componentes separados que no se incluyen en este repositorio: el codificador de texto, los VAE de video y audio y el decodificador de video, segun la guia del proyecto SandAI-org/MAGI-2. El autor indica que la cuantizacion es con perdida y que puede afectar a la calidad, y que la validacion end-to-end completa esta pendiente.

## Capacidades

- Generacion de video a partir de texto (pipeline text-to-video) con pista de audio.
- Generacion de video a partir de imagen (image-to-video), segun las etiquetas del repositorio.
- Generacion conjunta de audio y video en un unico pipeline, dado que el checkpoint es el transformer de difusion audio-video completo.
- Soporte de mezcla de expertos en las 36 capas del transformer.
- Reconstruccion opcional a BF16 mediante el script `restore_bf16.py` incluido en el repositorio.
- Soporte de decodificacion en CPU o GPU durante la reconstruccion (`--device cpu` o CUDA automatico).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion aislada de clips de video con audio en un entorno local: el modelo cubre texto-a-video e imagen-a-video y puede ejecutarse desde ComfyUI con el cargador ComfyUI-MAGI2Wrapper, siempre que el disco SSD local tenga espacio para los 405,8 GB del checkpoint.
- Prototipado de investigacion en generacion audio-video: el checkpoint cuantizado reduce el almacenamiento frente a BF16 (405,8 GB frente a unos 965 GB reconstruidos) y la licencia permite su uso no comercial en trabajos academicos o experimentales.
- Experimentacion con cuantizacion y recompresion: el formato documentado (INT8 por fila, escala FP32, rotacion ConvRot sobre grupos de 256 columnas) sirve como caso de estudio para evaluar el impacto de la cuantizacion en un transformer de difusion MoE de 482B.
- Reconstruccion y verificacion de pesos: el script `restore_bf16.py` permite restaurar nombres, formas y dtypes originales en un directorio aparte, util para auditar la cuantizacion o alimentar cargadores que exijan BF16.
- Desarrollo de integraciones de tercera parte en ComfyUI: el wrapper incluido sirve de base para construir flujos de texto-a-video e imagen-a-video personalizados en local.
- Flujos creativos no comerciales con stream de pesos desde SSD: el wrapper esta disenado para descomprimir pesos bajo demanda y multiplicar en BF16, lo que permite cargar el modelo sin mantener toda la reconstruccion expandida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor tampoco documenta metricas comparativas frente a la version BF16 de MAGI-2, mas alla de advertir que la cuantizacion es con perdida.

## Requisitos de hardware

- Disco: 405,8 GB para el checkpoint quantizado; aproximadamente 965 GB adicionales si se realiza una reconstruccion completa a BF16 con `restore_bf16.py`.
- VRAM: no disponible; el checkpoint no cabe en una GPU de consumo y el wrapper realiza la multiplicacion en BF16 tras descomprimir los pesos bajo demanda.
- GPU recomendadas: no disponible; el script de reconstruccion usa CUDA si esta presente, pero el autor no lista modelos concretos.
- GPU de consumo: no disponible; no se documenta que el modelo cuantizado quepa en tarjetas tipo RTX 4090.
- Opciones de despliegue: ComfyUI-MAGI2Wrapper (experimental, streaming desde SSD), y ComfyUI estandar o el cargador original de MAGI-2 no soportan directamente el checkpoint empaquetado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-INT8-ConvRot | 482B | no disponible | Quantizado INT8 (base MoE) | MAGI Model Community License v1.0 (no comercial) | Hugging Face, en progreso (WIP) |
| MAGI-2 (sand-ai) | 482B | no disponible | BF16 original | License other | Hugging Face |
| Alternativas de video generativo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado WIP: el autor advierte de que pueden faltar shards o el indice y que hay que esperar a que termine la subida antes de descargar.
- Licencia no comercial: se prohibe el uso comercial del modelo o de sus salidas, incluido el de organizaciones con animo de lucro y la prestacion de inferencia alojada a terceros aunque sea gratis, sin licencia escrita aparte de Sand AI.
- Prohibicion de Section V.2: no se puede usar el modelo ni sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa por escrito; la excepcion cubre derivados no comerciales basados en pesos MAGI-2.
- Redistribucion solo bajo Section IV: mantener licencia, NOTICE y atribucion, identificar modificaciones e informar de las restricciones.
- Cuantizacion con perdida: el propio autor indica que la cuantizacion puede afectar a la calidad y que la validacion end-to-end completa esta pendiente.
- Modificacion no oficial: no es un checkpoint oficial de Sand AI; las referencias a Sand AI no implican respaldo.
- Compatibilidad limitada: ComfyUI estandar y el cargador original de MAGI-2 no soportan directamente este checkpoint empaquetado.
- Riesgo de alucinacion y sesgos: no se documenta en la info disponible; al ser un modelo de difusion de video, no aplica la nocion de alucinacion textual en el sentido habitual, pero no hay datos sobre sesgos.
- Idiomas: no se documenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot
- Modelo base MAGI-2: https://huggingface.co/sand-ai/MAGI-2 (revision referenciada `43a3c128df8df62625dde2742306ce401c3cef34`)
- Cargador ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Flujo texto-a-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/t2v.json
- Flujo imagen-a-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/i2v.json
- Guia upstream de MAGI-2: https://github.com/SandAI-org/MAGI-2
- Licencia incluida en el repositorio: ./LICENSE
- Aviso incluido en el repositorio: ./NOTICE
- Script de reconstruccion BF16: ./restore_bf16.py
