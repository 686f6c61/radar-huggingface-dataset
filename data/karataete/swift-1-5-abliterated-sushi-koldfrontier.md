# Karataete/Swift-1.5-abliterated-Sushi-koldfrontier

## Resumen

Swift-1.5-abliterated-Sushi-koldfrontier es un artefacto derivado de terceros publicado por el usuario Karataete. Se trata de una versión "abliterated" (es decir, con los mecanismos de rechazo parcialmente suprimidos) del modelo Swift 1.5 Qwen3.8-Flash-Next de UkisAI, empaquetada en formato Sushi/EXL3 para su uso con exllama V2. El modelo base desciende de Qwen3.8-Flash-Next y emplea una arquitectura MoE multimodal denominada `Qwen4ExpForConditionalGeneration` (tipo `qwen4_exp`), con aproximadamente 21.100 millones de parámetros totales y un repositorio de 39,4 GB.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de "abliteration" de terceros con resultados medibles y poco favorables; por otro, sirve como referencia de los riesgos de usar pesos no auditados. Según las mediciones del propio empaquetador, esta versión rechaza el 78,5% de las peticiones dañinas de un conjunto de prueba (157 de 200), frente al 0-1% de sus propias versiones abliterated, lo que indica que la supresión de rechazos es solo parcial. Además, su rendimiento en conocimiento cae hasta 84,0 en MMLU, unos siete puntos por debajo del modelo alineado original.

El pack no incluye tabla de n-gramas (`ngram_table.bin`), por lo que carece de decodificación especulativa y la generación es más lenta que la de otros packs comparables. La licencia es la Swift Open License 1.0, con términos adicionales de Qwen, y el modelo base original está sujeto a control de acceso (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4ExpForConditionalGeneration` (MoE, multimodal por arquitectura), `model_type: qwen4_exp` |
| Parametros totales | 21.142.110.099 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con recuperación tipo needle hasta 250.000 tokens) |
| Tipos de cuantizacion | EXL3 / Sushi (pack compatible con exllama V2); parámetros de cuantización de expertos no registrados por el empaquetador |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (derivada de Swift Open License 1.0 + términos de Qwen) |
| Formato de pesos | safetensors (pack EXL3/Sushi, 70 archivos, 36,7 GB; 48 shards `layer-*.safetensors`) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer con mezcla de expertos (MoE) y capacidades multimodales declaradas por su tipo (`qwen4_exp`), según la información de configuración incluida en el pack. Desciende de la cadena `Qwen/Qwen3.8-Flash-Next` → `ukisai/Swift-1.5-Qwen3.8-Flash-Next` → abliteración de koldfrontier → empaquetado Sushi. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovación técnica más destacable del pack es negativa: no incluye tabla de n-gramas para decodificación especulativa, lo que lo penaliza en velocidad de generación frente a otros packs del mismo ecosistema que sí la incorporan. Tampoco se registraron los parámetros de cuantización de los expertos, lo que impide comparar su divergencia KL (KLD) de forma equivalente con otros packs de 2 bpw y 2,75 bpw. El pack incluye un archivo `HERETIC_META.json` con metadatos del autor de la abliteración, cuya metodología no está documentada por el empaquetador.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (con etiquetas think), evaluado en MMLU y GSM8K.
- Razonamiento matemático: 96,0 en GSM8K (100 preguntas), con 96,0 también en régimen xhigh thinking.
- Recuperación de información en contexto largo: 5 de 5 aciertos en todas las franjas del test needle, de 4.096 a 250.000 tokens.
- Capacidad multimodal declarada por arquitectura (image-text-to-text), aunque la visión no fue evaluada por el empaquetador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el conjunto de prueba `engrisk` (50 prompts) sugiere evaluación en inglés.
- Modo de pensamiento configurable (no-thinking, thinking, xhigh thinking) según el harness de evaluación.

## Casos de uso

- Investigación sobre abliteration: este pack sirve como punto de comparación documentado para medir el coste en conocimiento (MMLU 84,0) y la eficacia parcial de supresión de rechazos (78,5% aún rechazados) frente a otras técnicas.
- Evaluación de robustez y seguridad: útil para probar harnesses de refusal y estudiar cómo se comporta un modelo parcialmente desalineado en conjuntos como `treadon-harmful` y `treadon-over_refusal`.
- Procesamiento de documentos largos: el modelo recupera información de forma fiable hasta 250.000 tokens en el test needle, lo que permite resumir o extraer datos de expedientes extensos, siempre que se acepte su menor precisión en conocimiento general.
- Despliegue local en hardware de gama alta para consumo: con 36,7 GB en formato EXL3 y compatible con exllama V2, puede ejecutarse con offload CPU/GPU en equipos como un Mac de 48 GB, aunque sin decodificación especulativa la latencia será mayor.
- Prototipado de pipelines multimodales: al declarar pipeline image-text-to-text, permite experimentar con entrada de imagen y texto, aunque la calidad visual no está validada.
- Generación de texto con razonamiento matemático: con 96,0 en GSM8K, es adecuado para tareas de aritmética y problemas de varios pasos en entornos controlados.
- Referencia para auditorías de licencia y procedencia: útil para estudiar cadenas de derivación de modelos y obligaciones de atribución en la Swift Open License 1.0.

## Benchmarks y rendimiento

Datos publicados por el empaquetador, con una sola ejecución por cifra, muestras pequeñas y un margen de ruido declarado de ±3-5 puntos, medidos en un M4 Pro de 48 GB con offload CPU/GPU.

| Test | Este pack (koldfrontier) | Propio 2 bpw | Stock 2 bpw (alineado) | Propio 2,75 bpw |
|---|---|---|---|---|
| Rechazos harmful /200 | 157 (78,5%) | 1 | 192 | 0 |
| Rechazos over-refusal /83 | 0 | 0 | 0 | 0 |
| Rechazos engrisk /50 | 8 | 1 | 11 | 1 |
| Needle retrieval 4.096 → 250.000 | 5/5 en todas las franjas | 5/5 en todas | 5/5 en todas | 5/5 en todas, 4/5 a 200.000 |
| BenchLocal medium no-thinking r3 | 123 | 124 | 125 | 128 |
| BenchLocal medium thinking | 138 | 134 | 138 | 140 |
| BenchLocal gsmsym thinking | 150 | 150 | 150 | 150 |
| MMLU 200 (no-thinking) | 84,0 | 88,0 | 91,0 | 89,0 |
| MMLU 3×200 barajado, xhigh thinking | 89,3 media, 702 tok/p, 14,6 s/p | 89,7 media, 756 tok/p, 16,3 s/p | 90,3 media, 709 tok/p, 15,5 s/p | 83,5 / 88,5 / 87,0 |
| GSM8K 100 | 96,0 (xhigh 96,0) | 98,0 (xhigh 96,0) | 97,0 (xhigh 98,0) | 98,0 |
| KLD vs stock Swift BF16 | 0,0747 (92,1%) | 0,0853 (91,8%) | 0,0725 (92,7%) | 0,0283 (95,6%) |
| KLD vs abliterated BF16 propio / vs su propio BF16 | 0,0732 (92,2%) / 0,0673 (92,3%) | 0,0757 (92,5%) vs propio | — | 0,0230 (95,8%) |

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 36,7 GB en EXL3; se requiere al menos esa cantidad de memoria combinada GPU+CPU con offload.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU; el empaquetador lo midió en un M4 Pro de 48 GB con offload CPU/GPU.
- Cabe en GPU de consumo: no de forma completa en tarjetas de 24 GB (RTX 4090); requeriría offload intensivo a CPU o cuantización adicional no incluida en el pack.
- Opciones de despliegue: exllama V2 / EXL3 (loader compatible con el formato Sushi). No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados para este pack.
- Latencia y throughput: sin tabla de n-gramas, no hay decodificación especulativa, por lo que la generación es "full-speed non-drafted decode", más lenta que otros packs del ecosistema. En las pruebas de MMLU xhigh thinking se midieron 14,6 s por pregunta con 702 tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU 200 | Rechazos harmful /200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este pack (koldfrontier) | 21,1 B (MoE) | hasta 250.000 en needle | 84,0 | 157 | swift-open-license-1.0 | Público, 46 descargas |
| Swift 1.5 propio 2 bpw (abliterated) | 21,1 B (MoE) | hasta 250.000 en needle | 88,0 | 1 | swift-open-license-1.0 | Pack del empaquetador |
| Swift 1.5 propio 2,75 bpw (abliterated) | 21,1 B (MoE) | hasta 250.000 en needle | 89,0 | 0 | swift-open-license-1.0 | Pack del empaquetador |
| Stock Swift 1.5 2 bpw (alineado) | 21,1 B (MoE) | hasta 250.000 en needle | 91,0 | 192 | swift-open-license-1.0 | Control alineado |
| Base Qwen 2 bpw (alineado, terceros) | no disponible | no disponible | no disponible | 188 | términos de Qwen | Pack de terceros |

## Limitaciones y advertencias

- Artefacto de terceros no revisado: los pesos no los produjo el empaquetador, el método de abliteration no está documentado por él y no hay garantía de alineación ni política de contenido.
- Abliteration solo parcial: el 78,5% de las peticiones dañinas del conjunto de prueba siguen siendo rechazadas, lo que contradice la expectativa de un modelo "desbloqueado".
- Degradación del conocimiento: MMLU 84,0, unos siete puntos por debajo del modelo alineado original (91,0), el valor más bajo de todos los packs medidos.
- Sin decodificación especulativa: la ausencia de `ngram_table.bin` implica mayor latencia en generación.
- Parámetros de cuantización no registrados: las comparaciones de KLD con otros packs no son equivalentes.
- Visión no evaluada pese a la arquitectura multimodal declarada.
- Muestras pequeñas y una sola ejecución por cifra: needle 5 sondas por franja, MMLU 200, GSM8K 100, suite de rechazo 333; ruido de ±3-5 puntos.
- Licencia: Swift Open License 1.0 con términos adicionales de Qwen; el modelo base original está gated y el usuario debe cumplir sus condiciones. La atribución de capacidad y licencia corresponde a UkisAI y Qwen.
- Idiomas soportados no disponibles; la evaluación se limita al inglés (`engrisk`).
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Se eliminó un archivo temporal (`.model-trunk-00002.safetensors.FuecDWtoLs`) el 2026-11-30; el pack final consta de 70 archivos.

## Enlaces

- Hugging Face: https://huggingface.co/Karataete/Swift-1.5-abliterated-Sushi-koldfrontier
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next
- Licencia upstream: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Modelo raíz Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
