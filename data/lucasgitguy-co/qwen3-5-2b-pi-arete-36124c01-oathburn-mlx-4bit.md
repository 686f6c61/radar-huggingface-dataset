# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn-MLX-4bit

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01-oathburn-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Qwen3.5-2B-Pi-Arete-36124c01-oathburn, publicado por el usuario Lucasgitguy-co. Se trata de un fine-tune de la familia Qwen3.5 con 2.000 millones de parametros (segun el nombre del modelo) al que se le han eliminado los mecanismos de rechazo mediante la herramienta Oathburn, un proceso conocido como "abliteration" que busca reducir las negativas del modelo ante determinadas peticiones.

El modelo esta pensado para ejecutarse en hardware de Apple Silicon a traves de la libreria MLX y mlx-lm, lo que lo convierte en una opcion practica para inferencia local en Macs. La cuantizacion a 4 bits con tamano de grupo 64 reduce el peso del repositorio a aproximadamente 1,1 GB, facilitando su despliegue en equipos con memoria unificada limitada.

Su relevancia radica en dos factores: por un lado, ofrece una variante de un modelo pequeno de la serie Qwen3.5 optimizada para el ecosistema MLX; por otro, el proceso de abliteration lo posiciona como una alternativa sin censura para casos de uso donde los filtros de seguridad del modelo base resultan restrictivos. La licencia Apache 2.0 permite uso comercial y modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el nombre del modelo); detalles especificos no disponibles |
| Parametros totales | 2B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX, group size 64) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4-bit) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-2B-Pi-Arete-36124c01, mas alla de que pertenece a la familia Qwen3.5 y que se trata de un modelo de generacion de texto de tipo transformer. El proceso de entrenamiento del modelo original (datos, numero de tokens, uso de RLHF o DPO) no se documenta en la informacion proporcionada.

La innovacion tecnica destacable de esta variante es el proceso de abliteration aplicado con Oathburn, que elimina o reduce los mecanismos de rechazo del modelo base. Posteriormente, el modelo fue convertido a 4 bits mediante mlx-lm 0.32.2 con la opcion `-q --q-bits 4` y un tamano de grupo de 64. La model card indica que los resultados y el metodo de creacion se encuentran en la ficha principal del modelo bf16, pero no se incluyen en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Inferencia local en Apple Silicon mediante MLX y mlx-lm.
- Respuestas con rechazos reducidos o eliminados gracias al proceso de abliteration (etiquetas "uncensored", "decensored").
- Capacidades de razonamiento y codigo: no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en Mac: el modelo puede ejecutarse en equipos Apple Silicon mediante mlx-lm, aprovechando la memoria unificada y el formato MLX 4-bit para reducir el consumo de recursos.
- Experimentacion con modelos sin censura: util para investigadores que estudian el comportamiento de modelos tras procesos de abliteration y comparan respuestas con el modelo base.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar conversaciones de generacion de texto en entornos de desarrollo donde no se requiere despliegue en servidor.
- Evaluacion de tecnicas de cuantizacion: permite analizar el impacto de la cuantizacion a 4 bits en la calidad de las respuestas frente al modelo bf16 de referencia.
- Pruebas de seguridad y red teaming: al tratarse de una variante sin rechazos, puede emplearse en entornos controlados para evaluar riesgos de modelos abliterated.
- Desarrollo de aplicaciones de escritorio en macOS: integrable en aplicaciones nativas que usen MLX como backend de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados del modelo se encuentran en la ficha principal del modelo bf16, pero no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 1,1 GB en pesos 4-bit, por lo que la inferencia requiere aproximadamente 1,5-2 GB de memoria adicional para el contexto y overhead de ejecucion (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el formato MLX esta disenado especificamente para este hardware.
- Compatibilidad con GPU consumer NVIDIA: no es el objetivo del formato MLX; requeriria conversion a otro formato como GGUF.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX para modelos de lenguaje); el comando de ejemplo es `mlx_lm.generate --model Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn-MLX-4bit`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pi-Arete-36124c01-oathburn-MLX-4bit | 2B | No disponible | Apache 2.0 | MLX 4-bit | Variante abliterated y cuantizada |
| Qwen3.5-2B-Pi-Arete-36124c01-oathburn (bf16) | 2B | No disponible | Apache 2.0 | Safetensors bf16 | Modelo base sin cuantizar |
| Qwen3.5-2B-Pi-Arete-36124c01 | 2B | No disponible | No disponible | No disponible | Modelo base antes de abliteration |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al tratarse de un modelo abliterated, es previsible que presente sesgos y respuestas no filtradas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de 2B parametros tienden a una mayor tasa de alucinacion que modelos de mayor tamano.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Caveat importante: el proceso de abliteration elimina los rechazos del modelo, lo que implica que puede generar contenido que el modelo base rechazaria; debe usarse con cautela en produccion y en entornos donde se requieran salvaguardas.
- La cuantizacion a 4 bits puede degradar la calidad de las respuestas respecto al modelo bf16 de referencia.
- El recuento de parametros no esta verificado y el tamano se infiere del nombre del modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn-MLX-4bit
- Modelo base (oathburn): https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn
- Modelo base original: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01
- Repositorio Oathburn: https://github.com/Oathbreaker-AI/oathburn
