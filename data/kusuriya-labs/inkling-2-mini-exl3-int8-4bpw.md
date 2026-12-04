# kusuriya-labs/Inkling-2-Mini-EXL3-INT8-4bpw

## Resumen

Inkling-2-Mini EXL3-INT8-4bpw es una cuantización de 4 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por kusuriya-labs. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) orientado a generación de texto y conversación, con 7.120.735.360 parámetros totales según los pesos en safetensors. La cuantización reduce el peso del repositorio a 14,3 GB y está pensada para ejecución en hardware ROCm, concretamente validada en una GPU Radeon R9700.

El aspecto más relevante —y también el más restrictivo— es que emplea un formato propietario denominado EXL3-INT8 `mul24` con multiplicador `0x00DCD12D`, que solo es compatible con el runtime Shelf del mismo autor. Ni Transformers, ni vLLM, ni ExLlamaV3 pueden cargar estos pesos. Por tanto, no es un modelo para usar directamente con el ecosistema estándar, sino una pieza de un stack de inferencia concreto.

La arquitectura del modelo base presenta 24 capas físicas que se expanden a 48 capas lógicas tras el loop expansion, un esquema de reutilización de bloques poco habitual. Esta versión cuantizada excluye los pesos de visión y el fichero `mtp.safetensors`, por lo que es exclusivamente texto. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con loop expansion (24 capas fisicas, 48 logicas) |
| Parametros totales | 7.120.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 4 bpw (MoE a 4.0 bpw, lm_head a 6 bpw, out_scales always) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (26 ficheros, 14.244.742.508 bytes) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 24 capas físicas que, mediante loop expansion, se comportan como 48 capas lógicas. Esta técnica reutiliza bloques de parámetros en varias pasadas, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de pesos. El calibrado de la cuantización se realizó con 128 filas primarias y 256 columnas, más 0 filas extra y 1024 columnas adicionales. Para la capa 22, experto 123, que no recibió muestras enrutadas, se aplicó un fallback Hessiano con 2048 muestras para `w13` (estilo `layer_input_stride16`) y 2048 para `w2` (estilo `expert_swiglu_stride16_route1`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card de esta cuantización no documenta esos detalles y remite al modelo original. La innovación técnica destacable de esta publicación es el propio esquema de cuantización EXL3-INT8 con codebook `mul1` y multiplicador `0x00DCD12D`, que según el autor reduce el uso de VRAM de 18,14 a 14,14 GiB en una R9700 manteniendo un KL de 0,0915 y una coincidencia top-1 del 94,23 % sobre 260 posiciones.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado `text-generation`.
- Razonamiento y respuesta conversacional heredados del modelo base.
- No incluye capacidades de visión: los pesos visuales se han eliminado deliberadamente.
- No incluye MTP (multi-token prediction): `mtp.safetensors` no está presente.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el modelo base no declara idiomas en esta ficha.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en cuantización MoE: sirve para estudiar el impacto de EXL3-INT8 a 4 bpw sobre un MoE de 7,1 mil millones de parámetros, comparando KL y coincidencia top-1 frente al modelo sin cuantizar.
- Despliegue en hardware ROCm de gama alta: validado en Radeon R9700 con 14,14 GiB de VRAM, encaja en estaciones de trabajo AMD que no pueden usar CUDA.
- Generación de texto conversacional en local: al ocupar 14,3 GB en disco y unos 14 GiB en VRAM, permite servir un chatbot en una única GPU de consumo profesional AMD.
- Pruebas de pipelines con Shelf: útil para equipos que ya trabajan con el runtime Shelf y quieren evaluar el formato EXL3-INT8 antes de su integración en `main`.
- Reproducción de experimentos de cuantización: los ficheros `quantize_report.json`, `hf_quant_config.json` y `SHA256SUMS` permiten replicar y verificar el proceso.
- Evaluación comparativa de runtimes: permite medir latencia y throughput en Shelf frente a otras alternativas, aunque no sea portable a vLLM ni a llama.cpp.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de la cuantización frente al modelo base, no benchmarks de tareas estándar.

| Metrica | Valor |
|---|---|
| Reduccion de VRAM (R9700) | 18,14 GiB a 14,14 GiB |
| KL divergence (260 posiciones) | 0,0915 |
| Coincidencia top-1 | 94,23 % |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,14 GiB en R9700 según la validación del autor; el repositorio pesa 14,3 GB.
- GPU recomendadas: Radeon R9700 (única validada oficialmente); previsiblemente otras GPU AMD con ROCm y al menos 16 GB de VRAM.
- GPU NVIDIA: no hay validación documentada; el formato está orientado a ROCm.
- Cabe en GPU de consumo: sí, en modelos AMD con 16 GB o más; en NVIDIA de 16 GB es probable pero no está confirmado.
- Opciones de despliegue: exclusivamente Shelf (rama de desarrollo, PR #55); Transformers, vLLM, ExLlamaV3 y llama.cpp no son compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Inkling-2-Mini EXL3-INT8-4bpw | 7,12 B | no disponible | EXL3-INT8 4 bpw | Apache-2.0 | Shelf |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | sin cuantizar | Apache-2.0 | estandar |
| Otras cuantizaciones GGUF/AWQ del mismo base | no disponible | no disponible | GGUF, AWQ | Apache-2.0 | llama.cpp, vLLM |

La comparativa con alternativas de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: EXL3-INT8 `mul24` solo funciona con Shelf; no es portable al ecosistema estándar.
- Integración incompleta: a fecha de 1 de diciembre de 2026, Shelf `main` aún no incluye el soporte; solo la rama del PR #55 está validada.
- Sin visión ni MTP: los pesos correspondientes se han eliminado aunque la configuración los mencione, lo que puede provocar errores si se asume su presencia.
- Idiomas no declarados: no se puede garantizar cobertura multilingüe.
- Sesgos y alucinaciones: no documentados en esta ficha; se heredan del modelo base, sin información disponible.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la dependencia de un runtime en desarrollo añade riesgo operativo.
- Métricas de fidelidad limitadas: KL 0,0915 y top-1 94,23 % sobre solo 260 posiciones no equivalen a una evaluación exhaustiva de calidad.
- Descargas muy bajas (24) y sin likes: ecosistema mínimo, poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Inkling-2-Mini-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Shelf: https://github.com/kusuriya-labs/shelf
- PR de integración: https://github.com/kusuriya-labs/shelf/pull/55
