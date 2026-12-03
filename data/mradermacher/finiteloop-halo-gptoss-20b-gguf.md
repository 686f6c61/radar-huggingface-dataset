# mradermacher/finiteloop-halo-gptoss-20b-GGUF

## Resumen

`mradermacher/finiteloop-halo-gptoss-20b-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `wrongnebula/finiteloop-halo-gptoss-20b`, un fine-tuning de la familia GPT-OSS de 20B parametros. El repositorio lo publica mradermacher, conocido por generar y distribuir cuantizaciones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base sobre el que se construye es GPT-OSS-20B, una arquitectura Mixture of Experts (MoE) de OpenAI publicada en abierto, aunque la model card del repositorio no aporta detalles adicionales sobre el proceso de fine-tuning aplicado.

El interes practico de esta publicacion es que permite ejecutar un fine-tuning de 20B en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con un rango de tamanos que va desde los ~7-8 GB de las versiones Q2 hasta los ~40 GB de F16. No obstante, la informacion disponible es muy limitada: no se detalla el dataset de fine-tuning, la licencia, los idiomas soportados ni resultados de evaluacion, por lo que debe tratarse como un artefacto experimental sin garantias documentadas.

La relevancia es acotada: se trata de un derivado de un modelo base conocido (GPT-OSS-20B) con un fine-tuning no documentado y cero descargas en el momento de la consulta, lo que sugiere un uso potencialmente muy restringido o un experimento personal. Cualquier evaluacion seria requiere probar el modelo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de GPT-OSS-20B; detalles del fine-tuning no disponibles) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible (GPT-OSS-20B activa ~3,6 B segun el modelo base, no confirmado para este fine-tuning) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors para el modelo base original) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia GPT-OSS-20B, que emplea una arquitectura Mixture of Experts con atencion por ventanas deslizantes y atencion completa alternadas, disenada por OpenAI para inferencia eficiente en hardware modesto. El fine-tuning `finiteloop-halo-gptoss-20b` parte de ese checkpoint, pero la model card no documenta el dataset, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se especifica si se modifico el tokenizador o el vocabulario.

La unica informacion tecnica concreta del repositorio es la relativa al proceso de cuantizacion: se han generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) que cubren desde 2 bits hasta 16 bits, incluyendo la variante IQ4_XS de cuantizacion con importancia. No se indica que se haya omitido el proyector multimodal (`skip_mmproj` vacio), lo que sugiere que el modelo base es solo texto.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` es el unico descriptor funcional presente).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`), lo que indica que puede servirse mediante la infraestructura de Hugging Face o backends compatibles con GGUF.
- Capacidades de razonamiento, codigo y matematicas: presumibles por herencia de GPT-OSS-20B, pero no verificadas ni documentadas para este fine-tuning.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (~12-13 GB) permiten ejecutar el modelo en una RTX 4090 o RTX 3090 de 24 GB, util para prototipado de asistentes conversacionales sin depender de la nube.
- Experimentacion con fine-tunings de GPT-OSS-20B: sirve como banco de pruebas para comparar el comportamiento del fine-tuning frente al modelo base en tareas conversacionales, usando llama.cpp para alternar rapidamente entre cuantizaciones.
- Inferencia en CPU con llama.cpp u Ollama: las variantes Q2_K y Q3_K_S (~8-10 GB) permiten ejecucion en equipos sin GPU dedicada, adecuado para demos y pruebas de integracion.
- Evaluacion de calidad de cuantizacion: al ofrecer 12 variantes, permite medir la degradacion de perplexity y calidad conversacional entre Q2 y F16 sobre el mismo fine-tuning.
- Servicio de chat interno de baja concurrencia: con un backend compatible con GGUF (llama.cpp server, Ollama), puede montarse un endpoint conversacional para uso interno, siempre que se valide antes la calidad del fine-tuning.
- Investigacion sobre fine-tunings no documentados: util para estudiar como se comporta un derivado de GPT-OSS-20B sin model card detallada, comparando respuestas con el original y detectando posibles degradaciones o sesgos introducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y ventana de contexto):
  - Q2_K: ~8-9 GB.
  - Q3_K_M / Q3_K_L: ~10-11 GB.
  - Q4_K_M / Q4_K_S: ~12-13 GB.
  - Q5_K_M / Q5_K_S: ~14-15 GB.
  - Q6_K: ~17-18 GB.
  - Q8_0: ~22-23 GB.
  - F16: ~40-42 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4-Q6; A100 40 GB o H100 para Q8_0 y F16; RTX 4080 (16 GB) para Q3-Q4 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; en RTX 4070 Ti Super (16 GB) con Q3_K_M o Q4_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en la infraestructura de Hugging Face.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3,6 B parametros activos (segun el modelo base), se espera un throughput notablemente superior al de un denso de 20B, pero no hay mediciones publicadas para este fine-tuning.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| finiteloop-halo-gptoss-20b-GGUF | ~20,9 B (MoE) | no disponible | no disponible | GGUF | Fine-tuning no documentado, 0 descargas |
| GPT-OSS-20B (original) | ~20,9 B (MoE, ~3,6 B activos) | 131.072 tokens (segun OpenAI) | Apache 2.0 (segun OpenAI) | safetensors, GGUF | Modelo base oficial, documentado y evaluado |
| gpt-oss-20b GGUF (otras cuantizaciones) | ~20,9 B (MoE) | 131.072 tokens | Apache 2.0 | GGUF | Cuantizaciones del original sin fine-tuning |

La comparativa se limita al modelo base porque no hay datos de rendimiento del fine-tuning. Frente al GPT-OSS-20B original, este repositorio anade un fine-tuning sin documentar y pierde la trazabilidad de licencia e idiomas.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial; hay que contactar con el autor o verificar el modelo base antes de cualquier despliegue productivo.
- Fine-tuning sin documentacion: se desconoce el dataset, el objetivo y los posibles sesgos introducidos; la calidad conversacional puede diferir sustancialmente del GPT-OSS-20B original.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion publicada no puede acotarse.
- Idiomas no declarados: no hay garantia de soporte del castellano ni de otros idiomas distintos del ingles.
- Contexto no disponible: no se confirma la ventana de 131.072 tokens del modelo base; el fine-tuning podria haberla alterado.
- Cero descargas y cero likes: sin validacion comunitaria; tratar como artefacto experimental.
- El repositorio ocupa 141,2 GB por incluir todas las cuantizaciones; la descarga selectiva de un solo archivo GGUF es posible pero requiere identificar el fichero concreto.
- Las estimaciones de VRAM son calculadas a partir del numero de parametros y bits por peso, no medidas reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/finiteloop-halo-gptoss-20b-GGUF
- Modelo base del fine-tuning: https://huggingface.co/wrongnebula/finiteloop-halo-gptoss-20b
- GPT-OSS-20B original (OpenAI): https://huggingface.co/openai/gpt-oss-20b
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
