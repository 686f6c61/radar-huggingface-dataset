# Duckets/Qwen4-35B-A3B-MLX-mxfp4

## Resumen

Qwen4-35B-A3B-MLX-mxfp4 es una conversión cuantizada en formato MLX MXFP4 del modelo Qwen4-35B-A3B desarrollado por Qwen (Alibaba). Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidades multimodales (image-text-to-text), pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX. La conversión la firma el usuario Duckets y parte de los pesos oficiales en BF16, aplicando una cuantización de 4 bits con tamaño de grupo 32 y manteniendo el router del MoE y las puertas de los expertos compartidos en 8 bits afines, lo que da una media de 4,346 bits por peso.

El modelo base declara 35B de parámetros en su nomenclatura comercial, pero el recuento real de tensores en safetensors asciende a 55.964.637.075 parámetros totales, con la designación A3B indicando aproximadamente 3B de parámetros activos por token (dato inferido del nombre, no verificado en la información disponible). El repositorio ocupa 30,4 GB repartidos en 6 shards de safetensors, frente a los 28 GB que declara la model card, una discrepancia atribuible probablemente a metadatos y ficheros adicionales.

Su relevancia es doble: por un lado, permite ejecutar un MoE multimodal de gran tamaño en equipos con memoria unificada de Apple; por otro, documenta con transparencia las limitaciones actuales del ecosistema de conversión, en particular la incompatibilidad de la decodificación especulativa MTP con este build y la incapacidad de LM Studio de cargar la arquitectura `qwen4_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`model_type: qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 (recuento real en safetensors) |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 4-bit, group size 32; router MoE y puertas de expertos compartidos en affine 8-bit; media 4,346 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, 30,4 GB de repo |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture of Experts identificado como `qwen4_moe`, con pesos nativos de multi-token prediction (MTP) que el conversor de mlx-vlm extrae del modelo principal y separa en un drafter independiente de 32 tensores con `model_type: qwen4_exp_mtp`. La conversión se realizó desde los pesos oficiales en BF16 con mlx-vlm 0.8.1, aplicando el parche de registro `patch_qwen4_moe` publicado por Unsloth, que registra la arquitectura sobre la implementación `qwen4_exp` de mlx-vlm.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La innovación técnica destacable en este repositorio concreto es la estrategia de cuantización mixta: MXFP4 para la mayoría de pesos y 8-bit afín para el router y las puertas de expertos compartidos, una decisión que preserva la precisión de las decisiones de enrutamiento, que son especialmente sensibles a la cuantización agresiva en arquitecturas MoE.

## Capacidades

- Generación de texto conversacional, verificado mediante una prueba de carga con la pregunta sobre la capital de Francia y respuesta coherente y detallada.
- Procesamiento de imagen y texto de entrada (`pipeline_tag: image-text-to-text`), lo que habilita tareas de visión-lenguaje.
- Razonamiento y generación de código: capacidad esperable del modelo base Qwen4, aunque no verificada en la información disponible para este build.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Multilingüismo: no disponible; la model card no declara idiomas.
- Pesos nativos de multi-token prediction (MTP) en el modelo base, aunque el drafter extraído no es funcional con este build.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y los 30,4 GB del repositorio permiten cargar el modelo en Macs con memoria unificada de 32 GB o superior, algo inviable con los pesos BF16 originales. Adecuado para desarrolladores que quieren experimentar con un MoE multimodal sin depender de GPUs dedicadas.
- Prototipado de asistentes multimodales: la entrada image-text-to-text permite construir demos de descripción de imágenes, extracción de información de capturas o documentos escaneados y respuesta conversacional sobre ellos, ejecutando todo localmente.
- Investigación sobre cuantización MoE: el repositorio documenta explícitamente la mezcla MXFP4/8-bit en router y puertas, lo que lo convierte en un caso de estudio útil para medir el impacto de la cuantización en el enrutamiento de expertos.
- Evaluación de tooling MLX: sirve como banco de pruebas para mlx-vlm y para validar el parche `patch_qwen4_moe` de Unsloth en un modelo de 55,9B parámetros reales.
- Desarrollo offline con requisitos de privacidad: al ejecutarse íntegramente en local, encaja en escenarios donde los datos no pueden salir del dispositivo, como análisis de documentos internos con componente visual.
- Base para conversiones posteriores: el build sirve de referencia para quien necesite generar una variante con nomenclatura `qwen4_exp` que habilite la decodificación especulativa MTP, tal como sugiere la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación reportada es una prueba de carga con una pregunta simple y una generación truncada a 64 tokens, sin métricas cuantitativas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los 30,4 GB de safetensors exigen al menos 32 GB de memoria unificada en Apple Silicon; con overhead de ejecución conviene disponer de 36-48 GB para contexto largo.
- Hardware objetivo: chips Apple M-series (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max). No es un formato para GPUs NVIDIA o AMD.
- GPU consumer: no aplica directamente; el formato MLX está diseñado para Apple Silicon. Para GPUs consumer habría que buscar una conversión GGUF o AWQ equivalente del modelo base.
- Despliegue: mlx-vlm 0.8.1 con el parche `patch_qwen4_moe` aplicado. LM Studio no puede cargar la arquitectura `qwen4_moe` porque su runtime incluido carece del módulo drafter MTP de Qwen4.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP no es funcional en este build, por lo que no se puede aprovechar la aceleración que ofrecería el drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Duckets/Qwen4-35B-A3B-MLX-mxfp4 | 55,96B totales, ~3B activos | no disponible | MLX MXFP4 4-bit | Apache-2.0 | Conversion comunitaria para Apple Silicon; MTP no funcional |
| Qwen/Qwen4-35B-A3B (base) | 55,96B totales, ~3B activos | no disponible | BF16 safetensors | Apache-2.0 | Pesos oficiales; requiere hardware de gama alta |
| Conversiones GGUF/AWQ del mismo base | 55,96B totales | no disponible | GGUF, AWQ | Apache-2.0 | No verificadas en la informacion disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La decodificación especulativa MTP no funciona en este build: el drafter extraído requiere que el `model_type` del texto objetivo empiece por `qwen4_exp`, mientras que este checkpoint declara `qwen4_moe_text`, y la generación se detiene en la comprobación de compatibilidad.
- LM Studio no puede cargar el modelo por falta del módulo drafter MTP de Qwen4 en su runtime incluido; la verificación se hizo únicamente con mlx-vlm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 4 de diciembre de 2026; se trata de una conversión reciente y sin validación comunitaria amplia.
- La cuantización a 4 bits puede degradar tareas sensibles a la precisión numérica, como matemáticas o código; no hay evaluaciones publicadas que cuantifiquen esta pérdida.
- No se declaran idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues en producción.
- Existe una discrepancia entre los 28 GB declarados en la model card y los 30,4 GB del repositorio; conviene verificar el espacio en disco antes de la descarga.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables por herencia del modelo base.
- Licencia Apache-2.0, permisiva para uso comercial, con la obligación habitual de conservar el aviso de licencia y atribuir a Qwen, Unsloth y mlx-vlm según indica la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de conversión mlx-vlm: no disponible en la información proporcionada
- Parche de arquitectura de Unsloth (`patch_qwen4_moe`): no disponible en la información proporcionada
