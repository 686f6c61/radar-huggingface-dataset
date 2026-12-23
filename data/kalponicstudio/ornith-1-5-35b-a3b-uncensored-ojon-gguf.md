# KalponicStudio/Ornith-1.5-35B-A3B-Uncensored-Ojon-GGUF

## Resumen

Ornith-1.5-35B-A3B-Uncensored-Ojon-GGUF es una cuantización GGUF publicada por KalponicStudio sobre los pesos sin censura de 0xKitkat, derivados a su vez del modelo original Ornith-1.5-35B-A3B de Ornith AI. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 256 expertos y 8 activos por token, y 35.505.251.456 parámetros totales en pesos completos según los metadatos del Hub. La variante "Ojon" aplica una receta propia de cuantización mixta: tensores de expertos en IQ4_XS y el resto en Q6_K, produciendo un único archivo de 19,66 GB (repositorio de 19,7 GB).

El modelo está etiquetado como *work in progress*: el autor indica que ha sido medido pero no cualificado de forma amplia, y que no son los pesos oficiales de Ornith AI. Su relevancia radica en que ofrece una ventana de inferencia local viable para un MoE de 35B parámetros en GPUs de consumo, con la promesa de cero rechazos en el conjunto de evaluación OR-Bench-Hard (0 de 40 prompts legítimos rechazados, medido el 2026-11-04 en una RTX 4060 Ti).

La licencia declarada es Apache-2.0, heredada del modelo base sin censura. No se dispone de información sobre idiomas soportados, longitud de contexto ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 256 expertos, 8 activos |
| Parametros totales | 35.505.251.456 (metadatos del Hub) |
| Parametros activos | 8 expertos por token (recuento de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta Ojon: tensores de expertos en IQ4_XS, resto en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `Ornith-1.5-35B-A3B-Uncensored-Ojon-IQ4XS-exps-Q6K.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de tipo Mixture of Experts: 256 expertos en total con 8 activos por token, según la model card. El modelo original procede de Ornith AI (`ornith-ai/Ornith-1.5-35B-A3B`), y la versión sin censura fue producida por 0xKitkat sobre esos pesos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación concreta es la receta de cuantización Ojon: se cuantizan los tensores de expertos a IQ4_XS (4 bits con escalas) y el resto de tensores a Q6_K, lo que reduce el tamaño del MoE a 19,66 GB manteniendo mayor precisión en las capas no expertas. El autor indica que la versión sin censura está pensada para eliminar rechazos en prompts legítimos, con 0 de 40 rechazos medidos en OR-Bench-Hard. Existe además un proyector de visión oficial de Ornith AI (`mmproj-Ornith-1.5-35B-BF16.gguf`) compatible con la familia, aunque no forma parte de este repositorio.

## Capacidades

- Generación de texto conversacional en formato GGUF para inferencia local.
- Arquitectura MoE con 8 expertos activos por token, orientada a un equilibrio entre calidad y coste computacional.
- Comportamiento sin censura: la model card reporta 0 rechazos en 40 prompts legítimos de OR-Bench-Hard, lo que sugiere menor tendencia a rechazar solicitudes legítimas.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte potencial de visión mediante el proyector oficial `mmproj-Ornith-1.5-35B-BF16.gguf` de Ornith AI (no incluido en este repositorio; compatibilidad no verificada en la documentación).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con 19,66 GB de pesos en GGUF, el modelo puede cargarse en GPUs con 24 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090) usando offload parcial o total, lo que permite ejecutar un MoE de 35B parámetros sin infraestructura de servidor.
- Asistentes conversacionales sin filtros restrictivos: la variante sin censura está orientada a aplicaciones donde se requiere baja tasa de rechazo en prompts legítimos, como investigación en seguridad, red teaming o generación creativa sin restricciones editoriales.
- Evaluación comparativa de cuantizaciones: el archivo permite medir el impacto de la receta Ojon (IQ4_XS en expertos, Q6_K en el resto) frente a cuantizaciones estándar del mismo modelo base, útil para estudiar degradación de calidad por cuantización en MoE.
- Prototipado con llama.cpp: el autor ha probado el archivo con Twarok, un motor local basado en llama.cpp; otros motores compatibles con GGUF (llama.cpp, Ollama, LM Studio) son candidatos razonables aunque no están verificados en la documentación.
- Integración en pipelines de generación de texto con endpoints: el tag `endpoints_compatible` sugiere que el archivo puede servirse a través de infraestructura de endpoints compatible con el formato GGUF.
- Experimentación con modelos MoE de gran tamaño en entornos de un solo nodo: la combinación de 256 expertos con 8 activos reduce el coste por token frente a un modelo denso de 35B, lo que facilita pruebas de razonamiento y generación en hardware limitado.
- Evaluaciones de comportamiento en OR-Bench-Hard: el modelo sirve como referencia para estudios sobre tasas de rechazo y alineación, dado que el autor publica una medición concreta (0/40).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados por el autor son:

| Metrica | Resultado | Contexto |
|---|---|---|
| Rechazos en OR-Bench-Hard | 0 de 40 prompts legítimos | Medido el 2026-11-04 en RTX 4060 Ti |
| Model Show EP09 | 1,5 puntos | Cuatro modelos locales, ocho tareas reales de aplicación, un intento cada una |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 19,66 GB; con overhead de contexto y buffers de llama.cpp se estima un uso de VRAM en torno a 21-23 GB para carga completa en GPU, aunque no se proporciona una medición oficial.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa; el autor ha probado el modelo en una RTX 4060 Ti (16 GB), lo que implica offload parcial a CPU o RAM del sistema.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con carga completa; en GPUs de 16 GB como la RTX 4060 Ti requiere offload parcial.
- Opciones de despliegue: Twarok (motor basado en llama.cpp, verificado por el autor); llama.cpp, Ollama, LM Studio y otros motores GGUF son compatibles en formato, aunque no verificados en la documentación.
- Latencia y throughput estimados: no disponible. No se publican tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Uncensored-Ojon-GGUF (este) | 35,5B totales, MoE 8 activos | no disponible | Apache-2.0 | GGUF (19,66 GB) | Work in progress, cuantización Ojon |
| 0xKitkat/Ornith-1.5-35B-A3B-Uncensored | 35,5B (base) | no disponible | Apache-2.0 | safetensors (presumible) | Pesos sin censura de origen |
| ornith-ai/Ornith-1.5-35B-A3B | 35,5B (base) | no disponible | no disponible | no disponible | Modelo original de Ornith AI |
| 0xKitkat/Ornith-1.5-35B-A3B-Uncensored-GGUF | 35,5B (base) | no disponible | Apache-2.0 | GGUF | Cuantización GGUF alternativa del mismo base |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Estado *work in progress*: el autor indica explícitamente que el modelo está medido pero no cualificado de forma amplia; no debe tratarse como una publicación estable para producción.
- No son los pesos oficiales de Ornith AI: es una cuantización de terceros sobre una versión sin censura de terceros, con dos capas de intermediación respecto al modelo original.
- Modelo sin censura: la eliminación de rechazos implica que el modelo puede generar contenido que otros modelos alineados rechazarían; requiere supervisión y políticas de uso adecuadas en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; al ser un MoE cuantizado a 4 bits en expertos, puede haber degradación adicional no medida.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe adecuado sin datos.
- Longitud de contexto no disponible: no se conoce la ventana máxima ni si la cuantización afecta a su funcionamiento.
- Compatibilidad de motores limitada: solo Twarok (llama.cpp) está verificado por el autor; otros motores GGUF no han sido probados.
- Proyector de visión no incluido: el soporte multimodal requiere descargar por separado `mmproj-Ornith-1.5-35B-BF16.gguf` de Ornith AI y su compatibilidad con esta cuantización no está verificada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base sin censura y el original podrían tener condiciones adicionales no detalladas en la información disponible; conviene verificar las licencias de las capas superiores.
- Sin descargas ni likes en el Hub en el momento de la consulta (0 descargas, 0 likes), lo que indica una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KalponicStudio/Ornith-1.5-35B-A3B-Uncensored-Ojon-GGUF
- Modelo base sin censura: https://huggingface.co/0xKitkat/Ornith-1.5-35B-A3B-Uncensored
- GGUF del modelo base sin censura: https://huggingface.co/0xKitkat/Ornith-1.5-35B-A3B-Uncensored-GGUF
- Modelo original de Ornith AI: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- GGUF oficial de Ornith AI (incluye proyector de visión): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Motor local Twarok (llama.cpp): https://github.com/jony100200/Twarok
- Vídeo Model Show EP09: enlace YouTube no disponible (la model card contiene un marcador `YOUTUBE_LINK` sin URL resuelta)
