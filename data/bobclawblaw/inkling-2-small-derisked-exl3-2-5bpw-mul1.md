# BobClawblaw/Inkling-2-Small-DERISKED-EXL3-2.5bpw-mul1

## Resumen

Inkling-2-Small-DERISKED-EXL3-2.5bpw-mul1 es una cuantización EXL3 de precisión mixta (2,501 bits por peso de media) del modelo Inkling 2 Small, publicado por el usuario BobClawblaw sobre el checkpoint base Blackfrost-Research/Inkling-2-Small-Derisked. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a generación de texto y conversación, con un drafter especulativo nativo denominado Small DSpark incluido en el paquete (mtp.safetensors). El pack emplea el formato kortexa-inkling2-exl3-v1 con codebook mul1 y está diseñado específicamente para ejecutarse en sistemas Apple Silicon de gran memoria (M5 Ultra de 256 GB y 512 GB) mediante el runtime TensorFold con Metal 4 NAX.

La relevancia de esta ficha radica en que demuestra una ruta de despliegue de un MoE de gran tamaño en hardware de consumo profesional (Apple Silicon) con cuantización agresiva a 2,5 bpw, manteniendo una degradación de perplejidad de solo +1,10 % frente al gold MXFP8-Derisked en 32.736 tokens de evaluación. El paquete ocupa 187,09 GiB en disco y requiere aproximadamente 203,08 GiB en memoria residente, incluyendo pesos y scratch.

No obstante, la información pública es limitada: la licencia no está declarada, el modelo solo soporta inglés y no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); 48 capas cuantizadas (8 a 3,0 bpw y 40 a 2,40 bpw) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han validado prefills de hasta 23K tokens con needle recall PASS) |
| Tipos de cuantizacion | EXL3 mixto a 2,501 bpw de media (9.232 expertos a 3 bits, 9.200 expertos a 2 bits); densos y unembed en BF16 en disco, cuantizados en carga a Q8/64 simétrico en GPU; drafter en Q4/64 con cabeza Markov Q8/64 transpuesta |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | kortexa-inkling2-exl3-v1 (model-dense.safetensors + directorio experts/ + mtp.safetensors); librería tensorfold |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Small, un transformer de tipo MoE con 48 capas cuantizadas en este pack. La cuantización EXL3 emplea un codebook mul1 basado en hash SWAR en registro (sin gathers de LUT), lo que reduce el coste de decodificación en Metal. Los pesos densos y el unembed se almacenan en BF16 en disco y se cuantizan en tiempo de carga a Q8/64 simétrico en GPU en aproximadamente 25 ms mediante TensorFold M5+ NAX.

El checkpoint incorpora el "derisking bake" de Blackfrost-Research/Inkling-2-Small-Derisked, que aplica alpha=3,8 sobre wo_ud.weight en las capas L20–L37, integrado directamente en los pesos densos. Además, el paquete incluye el drafter especulativo nativo Small DSpark (mtp.safetensors), con capas Q4/64 y una cabeza Markov Q8/64 transpuesta, que habilita decodificación especulativa para reducir la latencia por token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento opcional mediante "thinking mode" controlado por el parámetro reasoning_effort ("low", "medium", "high"); desactivado por defecto con --no-thinking.
- Tool calling / function calling, con modo tool_choice: "required" validado en el runtime TensorFold.
- Salida JSON estricta mediante gramática xgrammar.
- Decodificación especulativa con el drafter Small DSpark para acelerar la generación.
- Recuperación de información en contexto largo (needle recall PASS en prefills de 3,5K, 11K y 23K tokens).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, con una latencia de decodificación de 54–99 tok/s según el tipo de contenido en un M5 Ultra de 512 GB.
- Generación de código asistida: con 94,9–99,7 tok/s de decodificación en código y 97,17 % de Top-1 agreement frente al gold, es adecuado para autocompletado y generación de fragmentos en editores o pipelines internos.
- Agentes con tool calling obligatorio: el modo tool_choice: "required" alcanza 97,7 tok/s, lo que lo hace viable para orquestación de agentes que deben invocar herramientas en cada paso.
- Extracción estructurada de datos: la generación de JSON estricto con xgrammar a 86,2 tok/s permite integrar el modelo en pipelines ETL que requieren salidas parseables sin post-procesado.
- Procesamiento de documentos largos: los prefills de hasta 23K tokens con needle recall PASS y 1.674 tok/s permiten resumir o responder preguntas sobre contratos, informes técnicos o documentación extensa.
- Servicio concurrente multiusuario: el despliegue con --parallel 4 alcanza 108,7–110,7 tok/s agregados, adecuado para servir a varios usuarios simultáneos en un único equipo Apple Silicon.
- Razonamiento bajo demanda: con reasoning_effort: "low" se obtienen 66,1 tok/s, útil para tareas que requieren un paso intermedio de razonamiento sin sacrificar demasiada latencia.

## Benchmarks y rendimiento

Calidad de cuantización frente al gold MXFP8-Derisked (32.736 tokens retenidos):

| Dominio | Tokens | KL | RKL | Top-1 Agree | Top-5 Agree | Gold PPL | Quant PPL | Δ PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Overall | 32.736 | 0,02110 | 0,02292 | 94,46 % | 99,90 % | 4,825 | 4,879 | +1,10 % |
| Code | 8.184 | 0,02054 | 0,02477 | 97,17 % | 99,93 % | 1,558 | 1,581 | +1,47 % |
| Wiki | 8.184 | 0,02067 | 0,02207 | 94,39 % | 99,84 % | 4,775 | 4,828 | +1,12 % |
| Technical | 8.184 | 0,01890 | 0,01957 | 93,61 % | 99,93 % | 9,087 | 9,175 | +0,97 % |
| C4 | 8.184 | 0,02428 | 0,02527 | 92,69 % | 99,90 % | 8,022 | 8,090 | +0,84 % |

Rendimiento medido en Apple M5 Ultra de 512 GB con TensorFold Metal 4 NAX (--no-thinking por defecto, Small DSpark activado):

| Benchmark | Resultado |
|---|---:|
| Decodificación de código (300 tok, caché LRU) | 94,9–99,7 tok/s (58,0 ms/round) |
| Decodificación de prosa (200 tok, B-trees) | 54,4–54,9 tok/s (41,9–43,0 ms/round) |
| Decodificación con tool calling (tool_choice: "required") | 97,7 tok/s (48,3 ms/round) |
| JSON estricto (xgrammar) | 86,2 tok/s (46,5 ms/round) |
| Thinking opt-in (reasoning_effort: "low") | 66,1 tok/s (44,0 ms/round) |
| Decodificación concurrente de 4 streams | 108,7–110,7 tok/s agregados |
| Prefill 3,5K (needle recall PASS) | 1.601 tok/s (2,21 s TTFT) |
| Prefill 11K (needle recall PASS) | 1.675 tok/s (6,59 s TTFT) |
| Prefill 23K (needle recall PASS) | 1.674 tok/s (13,77 s TTFT) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria en disco: 187,09 GiB para el paquete completo.
- Memoria residente estimada: 203,08 GiB incluyendo pesos y scratch, con Metal 4 NAX y cuantización en carga a Q8/64 para densos y unembed.
- GPU recomendadas: Apple M5 Ultra con 256 GB (límite de carga holgado) o 512 GB (margen amplio); la model card indica que el pack está diseñado para ambos.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, A100 de 80 GB o H100 de 80 GB) por el tamaño del paquete y el requisito de memoria unificada.
- Opciones de despliegue: runtime TensorFold (rama inkling2-small-metal) con compilación Zig (zig build native -Doptimize=ReleaseFast -Dcpu=native); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; la decodificación oscila entre 54,4 tok/s en prosa y 99,7 tok/s en código, con TTFT de 2,21 s a 13,77 s según longitud de prefill.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El pack es una cuantización específica de Inkling 2 Small, y no se han publicado datos de alternativas de la misma categoría (mismo tamaño o misma tarea) en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar con el autor antes de cualquier despliegue en producción.
- Idioma: el modelo solo declara soporte para inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- Riesgo de alucinación: como cualquier modelo generativo, puede producir contenido incorrecto; no se han publicado evaluaciones de factualidad.
- Longitud de contexto: no se declara la ventana máxima; los prefills validados llegan a 23K tokens, pero no se garantiza comportamiento por encima de esa cifra.
- Hardware: el despliegue está restringido a Apple Silicon de gran memoria con el runtime TensorFold; no hay soporte documentado para CUDA ni para GPUs de consumo.
- Ecosistema: la librería tensorfold y el formato kortexa-inkling2-exl3-v1 son poco comunes; la integración con herramientas estándar (transformers, vLLM) no está documentada.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente o poco validado por la comunidad.
- Thinking mode desactivado por defecto: en despliegues con --no-thinking, las tareas que requieren razonamiento explícito pueden degradarse si no se activa reasoning_effort por petición.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Inkling-2-Small-DERISKED-EXL3-2.5bpw-mul1
- Modelo base: https://huggingface.co/Blackfrost-Research/Inkling-2-Small-Derisked
- Runtime TensorFold (rama inkling2-small-metal): https://github.com/BobClawblaw/TensorFold/tree/inkling2-small-metal
- Receta y scripts del cuantizador: https://github.com/BobClawblaw/inkling2-small-derisked-exl3-m5-ultra
