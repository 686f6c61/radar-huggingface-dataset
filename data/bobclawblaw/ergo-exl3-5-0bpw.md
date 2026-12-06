# BobClawblaw/Ergo-EXL3-5.0bpw

## Resumen

Ergo-EXL3-5.0bpw es una cuantizacion EXL3 de 5.0 bits por peso (codebook `mul1`) del modelo `Amazon-FMR/Ergo-bf16`, un transformer MoE de 1,1 billones de parametros totales y 55 mil millones activos, desarrollado por Amazon-FMR. La cuantizacion la firma BobClawblaw y reduce el peso original de 2,06 TiB en BF16 a 678,26 GiB distribuidos en 65 shards de safetensors, manteniendo una fidelidad casi sin perdida respecto al modelo original.

El interes de esta ficha es doble: por un lado, el modelo base Ergo es un MoE de contexto muy largo (1M tokens, 64 capas, 256 expertos enrutados mas un experto compartido); por otro, el proceso de cuantizacion se ejecuto en una unica GPU de consumo (RTX 5090 de 32 GiB) mediante streaming capa a capa, lo que demuestra que es viable comprimir modelos del orden del billon de parametros sin un cluster dedicado.

La cuantizacion conserva intactos en BF16/FP32 los embeddings, la cabeza de salida, las normas, los 64 bloques de atencion, el MLP denso de la capa 0, los 63 expertos compartidos, los 63 routers y las normas asociadas; solo se cuantizan los expertos enrutados de las capas 1 a 63. El resultado esta pensado para servir en hardware Apple Silicon (etiqueta `apple-silicon`, `metal`) con el stack EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados + 1 experto compartido) |
| Parametros totales | 1,1 billones (1.082,3B cuantizados) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | EXL3 `mul1` codebook a 5.0 bpw (trellis int16, escalas float16); resto en BF16/FP32 |
| Idiomas soportados | no disponible (el calibrado incluye dominio multilingue) |
| Licencia | amazon-ergo-open-weight-license (license: other) |
| Formato de pesos | safetensors (65 shards, 678,26 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados por capa mas un experto compartido, enrutamiento sigmoide con bias y top-8, activacion ReLU al cuadrado, escalado de residuo esferico y una combinacion de RoPE local en ventanas de 512 tokens (proporcion 3:1) con atencion global sin codificacion posicional (NoPE). El contexto alcanza 1M tokens. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion EXL3 se calibro con 524.288 tokens (256 secuencias de 2.048) sobre cinco dominios (code, technical, wiki, c4, multilingual) mas turnos de razonamiento y tool-call con las etiquetas de control `<ctrl0>` a `<ctrl100>` de Ergo. Se aplico una calibracion Hessiana en dos etapas con propagacion exacta del redondeo de referencia (residuo en FP32, `rms_norm_eps = 1e-12`, residuo esferico, enrutamiento top-8 con bias y escalado 2√2, ReLU al cuadrado y RMSNorm de salida por experto y compartido). La primera etapa forma un Hessiano ponderado por afinidad sobre los tokens enrutados a cada experto, regularizado por el segundo momento pre-FFN de la capa. El proceso completo consumio 11,23 horas de computo puro en una RTX 5090 (32.256 matrices, ~2,5 s por experto) con picos de VRAM por debajo de 8 GiB y RAM de host por debajo de 65 GiB.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de razonamiento expuesto mediante etiquetas de control (`<ctrl0>` a `<ctrl100>`).
- Soporte de tool calling y turnos de llamada a funciones, incluidos en el calibrado de la cuantizacion.
- Razonamiento multi-paso y uso como modelo de agente, segun la receta de servicio publicada.
- Generacion de codigo y contenido tecnico (dominios code y technical evaluados explicitamente).
- Capacidades multilingues (el calibrado incluye un dominio multilingue).
- Contexto muy largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatibilidad con decodificacion especulativa mediante el drafter recomendado `Amazon-FMR/Ergo-dspark`.
- Servicio en Apple Silicon (Metal) mediante el stack EXL3, segun las etiquetas del repositorio.

## Casos de uso

- Atencion al cliente automatizada: el contexto de 1M tokens permite mantener historiales de conversacion muy largos y recuperar informacion de base de conocimiento en la misma ventana, con tool calling para consultar sistemas internos.
- Analisis de repositorios completos: el modelo puede recibir varios ficheros de codigo en una sola ventana y responder preguntas de arquitectura o generar parches, apoyandose en el buen comportamiento medido en el dominio code.
- Generacion de codigo en produccion: la integracion con tool calling y la receta de servicio con drafter especulativo permiten montar pipelines de CI/CD que invoquen al modelo para revisiones o generacion de tests.
- Asistentes de investigacion documental: con 1M de contexto se pueden procesar informes tecnicos o articulos largos y extraer resumenes, tablas o respuestas citadas.
- Agentes multi-paso: el soporte de razonamiento y llamadas a herramientas habilita flujos de planificacion y ejecucion encadenada, con el drafter `Ergo-dspark` para reducir latencia.
- Despliegue local en Apple Silicon: la cuantizacion EXL3 y las etiquetas `apple-silicon`/`metal` permiten servir el modelo en estaciones de trabajo Mac con suficiente memoria unificada, sin depender de GPUs de centro de datos.
- Razonamiento tecnico asistido: el dominio technical del calibrado y la fidelidad medida (KL bajo) lo hacen adecuado para consultas de ingenieria donde se requiere consistencia con el modelo original.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), pero si una evaluacion de fidelidad de la cuantizacion frente al modelo BF16 de referencia, en FP64 sobre el vocabulario completo de 262.144 tokens y 65.472 predicciones retenidas.

| Metrica | MXFP4 oficial | TFQ 3.00 bpw | Ergo-EXL3-5.0bpw |
|---|---:|---:|---:|
| Huella en disco | 583,1 GiB | 426,4 GiB | 678,26 GiB |
| KL forward global | 0,0270 | 0,0304 | 0,00530 |
| KL reverse global | no disponible | no disponible | 0,00528 |
| Acuerdo top-1 | 95,87% | 95,89% | 97,25% |
| Acuerdo top-5 | no disponible | no disponible | 99,992% |
| Perplejidad (BF16 → cuantizado) | no disponible | no disponible | 5,5434 → 5,5445 (+0,019%) |

| Dominio | KL forward | KL reverse | Top-1 | Top-5 | PPL (BF16 → cuantizado) |
|---|---:|---:|---:|---:|---|
| Code | 0,00326 | 0,00316 | 98,72% | 99,994% | 1,8053 → 1,8074 (+0,113%) |
| Technical | 0,00471 | 0,00470 | 97,09% | 99,994% | 9,5637 → 9,5588 (-0,052%) |
| Wiki | 0,00568 | 0,00569 | 97,26% | 100,000% | 4,7508 → 4,7473 (-0,075%) |
| C4 | 0,00755 | 0,00758 | 95,93% | 99,982% | 11,5126 → 11,5227 (+0,088%) |

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 678,26 GiB, por lo que la inferencia completa requiere al menos esa cantidad de memoria; la model card menciona su encaje en 2× M5 Ultra de 512 GB (~339 GiB por Mac).
- GPU de consumo: no cabe en una RTX 5090 (32 GiB) para inferencia; esa GPU solo se uso para la conversion, con picos de VRAM inferiores a 8 GiB durante el proceso.
- GPU de centro de datos: no se especifican configuraciones recomendadas (A100, H100) en la informacion disponible.
- Apple Silicon: el modelo esta etiquetado para `apple-silicon` y `metal`, y la receta de servicio se publica en el repositorio `ergo-exl3-2x-m5-ultra`.
- Opciones de despliegue: stack EXL3 sobre Metal; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; se recomienda el drafter especulativo `Amazon-FMR/Ergo-dspark` para reducir la latencia de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia |
|---|---|---|---|---|
| Ergo-EXL3-5.0bpw (esta ficha) | 1,1B totales / 55B activos | 1M | EXL3 5.0 bpw, 678,26 GiB | amazon-ergo-open-weight-license |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1B totales / 55B activos | 1M | MXFP4, 583,1 GiB | amazon-ergo-open-weight-license |
| TFQ 3.00 bpw (variante citada) | 1,1B totales / 55B activos | 1M | 3.00 bpw, 426,4 GiB | no disponible |
| Amazon-FMR/Ergo-bf16 (base) | 1,1B totales / 55B activos | 1M | BF16, 2,06 TiB | amazon-ergo-open-weight-license |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `amazon-ergo-open-weight-license` es de tipo "other"; deben revisarse sus terminos antes de cualquier uso comercial.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta cuantizacion concreta.
- El tamano de 678,26 GiB limita el despliegue a entornos con memoria muy abundante (por ejemplo, dos Mac con 512 GB de memoria unificada); no es viable en una sola GPU de consumo.
- La cuantizacion solo afecta a los expertos enrutados; el resto de componentes se mantiene en BF16/FP32, lo que explica el mayor tamano frente a la variante MXFP4 oficial (583,1 GiB) pese a la menor perdida de fidelidad.
- No se publican datos de sesgos, alucinacion ni evaluaciones cualitativas del modelo base en la informacion disponible.
- La fidelidad medida es frente al modelo BF16 de referencia; no garantiza el comportamiento en tareas agente o de tool calling fuera de la distribucion de calibrado.
- No se especifican los idiomas soportados ni el rendimiento por idioma.
- El uso de etiquetas de control de razonamiento requiere seguir la receta de servicio del autor; un uso incorrecto puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo recomendado: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Receta de servicio y pipeline reproducible: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra
- Informe tecnico de cuantizacion (en el repositorio): `QUANTIZATION.md`
- Evaluacion (en el repositorio): `eval_report.json`
- Sumas de verificacion (en el repositorio): `SHA256SUMS`
