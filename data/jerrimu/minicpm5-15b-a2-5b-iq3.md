# jerrimu/MiniCPM5-15B-A2.5B-IQ3

## Resumen

MiniCPM5-15B-A2.5B-IQ3 es una cuantización GGUF de tipo IQ3_M, generada con importance matrix (imatrix), del modelo base openbmb/MiniCPM5-15B-A2.5B desarrollado por OpenBMB. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 15 mil millones de parámetros totales y 2,5 mil millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos eficientes en cómputo de inferencia. Esta versión concreta ha sido publicada por el usuario jerrimu y está orientada explícitamente a hardware de gama baja, en particular a la GPU integrada/discreta AMD RDNA2 de 4 GB de VRAM (RX 6500M, gfx1034), bajo un motor de inferencia denominado PolyStrata.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo MoE de 15B parámetros en un portátil con solo 4 GB de VRAM mediante una cuantización agresiva a 3,55 bits por peso, con un tamaño de fichero de 6,67 GB. El modelo soporta modo híbrido de razonamiento (thinking / no-thinking) y está publicado bajo licencia Apache-2.0, lo que facilita su uso comercial.

No se dispone de información detallada sobre la arquitectura interna, los datos de entrenamiento ni los idiomas soportados más allá de lo indicado en la model card del autor de la cuantización, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según tags del repositorio; detalles internos no disponibles |
| Parametros totales | 15B (según nombre del modelo base) |
| Parametros activos | 2,5B (según nombre del modelo base) |
| Longitud de contexto | 64k tokens (medido con el motor PolyStrata según el autor de la cuantización) |
| Tipos de cuantizacion | IQ3_M (3,55 bpw) con importance matrix; el modelo base dispone de Q8_0 y GGUF de bartowski |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero MiniCPM5-15B-A2.5B-IQ3_M-imat.gguf, 6,67 GB) |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-15B-A2.5B es un transformer con arquitectura Mixture of Experts, con 15B parámetros totales y 2,5B activos por token, según se deduce del nombre y de los tags del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación, ya que la model card proporcionada corresponde únicamente a la cuantización y no al modelo original.

La innovación técnica destacable de esta publicación concreta no reside en el modelo en sí, sino en el proceso de cuantización: se ha generado un GGUF IQ3_M (3,55 bits por peso) a partir de la versión Q8_0 de OpenBMB, utilizando la importance matrix publicada por bartowski. El resultado es un fichero de 6,67 GB que preserva el comportamiento del modelo base con pérdidas mínimas según las evaluaciones cortas reportadas por el autor. El modelo base soporta modo híbrido de razonamiento (thinking / no-thinking), lo que permite alternar entre generación con etiquetas think y generación directa.

## Capacidades

- Generación de texto y razonamiento en modo híbrido: soporta tanto razonamiento explícito (con etiquetas think) como respuestas directas sin razonamiento.
- Generación de código: evaluado con HumanEval en las pruebas del autor (37 aciertos de 40 en modo thinking, 39 de 40 en modo no-thinking).
- Razonamiento matemático: evaluado con GSM8K (59 de 60 en modo thinking, 58 de 60 en modo no-thinking).
- Tool calling / function calling: evaluado con 16 llamadas a herramientas (16 aciertos en modo thinking, 15 en no-thinking).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el soporte de tool calling sugiere viabilidad para flujos agénticos básicos.

## Casos de uso

- Inferencia en portátiles con GPU de gama baja: el modelo está diseñado para ejecutarse en una RX 6500M de 4 GB con 14 GB de RAM, lo que permite desplegar un MoE de 15B en hardware de consumo sin GPU dedicada de gama alta.
- Asistente de código en local: con un rendimiento de 39/40 en HumanEval en modo no-thinking, es adecuado para autocompletado y generación de funciones en entornos de desarrollo sin conexión.
- Resolución de problemas matemáticos de nivel escolar: los resultados en GSM8K (58-59 de 60) lo hacen útil para tutoría automatizada o verificación de cálculos.
- Automatización con tool calling: las 15-16 llamadas correctas de 16 en las pruebas indican que puede integrarse en pipelines que requieran invocar funciones externas, como consultas a APIs o ejecución de comandos.
- Procesamiento de documentos largos: con 64k tokens de contexto medidos, puede resumir o extraer información de documentos extensos en una sola pasada.
- Prototipado de agentes conversacionales: el modo híbrido thinking/no-thinking permite alternar entre respuestas rápidas y razonamiento profundo según la tarea, útil en asistentes multi-turno.
- Evaluación y experimentación con cuantizaciones: sirve como referencia para comparar el impacto de IQ3_M frente a Q8_0 u otras cuantizaciones en tareas de código y matemáticas.

## Benchmarks y rendimiento

Los datos disponibles provienen de evaluaciones cortas realizadas por el autor de la cuantización, no de benchmarks oficiales del modelo base.

| Benchmark | Modo thinking | Modo no-thinking |
|---|---|---|
| HumanEval (40 problemas) | 37/40 | 39/40 |
| GSM8K (60 problemas) | 59/60 | 58/60 |
| Tool calling (16 llamadas) | 16/16 | 15/16 |

Rendimiento de inferencia medido en RX 6500M 4 GB + Ryzen 5 7535HS, 14 GB RAM, motor PolyStrata, contexto 64k:

| Contexto | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|
| 5k tokens | 515 | 39 |
| 28k tokens | 333 | 32 |

No se han publicado resultados de benchmarks oficiales del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB con la cuantización IQ3_M (fichero de 6,67 GB, con offload parcial a RAM del sistema).
- GPU recomendadas: RX 6500M (gfx1034, RDNA2) como objetivo principal; cualquier GPU con 4 GB o más de VRAM y soporte para GGUF debería poder ejecutarlo, aunque no se han reportado mediciones en otras.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM, con RAM del sistema suficiente (el autor reporta 14 GB).
- Opciones de despliegue: el autor utiliza el motor PolyStrata; al ser un GGUF, es compatible con llama.cpp y derivados (Ollama, LM Studio, etc.), aunque no se han reportado mediciones en esos motores.
- Latencia y throughput: prefill de 515 tok/s y decode de 39 tok/s a 5k tokens; prefill de 333 tok/s y decode de 32 tok/s a 28k tokens, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-IQ3 (esta ficha) | 15B | 2,5B | 64k | Apache-2.0 | GGUF IQ3_M |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | no disponible | Apache-2.0 | safetensors / Q8_0 |
| bartowski/MiniCPM5-15B-A2.5B-GGUF | 15B | 2,5B | no disponible | Apache-2.0 | GGUF (varias cuantizaciones) |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~15B con ~2,5B activos) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ3_M a 3,55 bpw introduce pérdida de precisión respecto al modelo base en Q8_0; los benchmarks reportados son de muestras pequeñas (40, 60 y 16 ejemplos) y no constituyen una evaluación robusta.
- No se dispone de información sobre sesgos, alucinaciones o limitaciones idiomáticas del modelo base.
- El rendimiento medido corresponde a un motor específico (PolyStrata) y a un hardware concreto (RX 6500M); los resultados en otros motores o GPUs pueden diferir.
- La licencia Apache-2.0 permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene verificar los términos del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- No se documentan limitaciones de contexto más allá de los 64k medidos, ni restricciones de idioma.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/jerrimu/MiniCPM5-15B-A2.5B-IQ3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Importance matrix de bartowski: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
