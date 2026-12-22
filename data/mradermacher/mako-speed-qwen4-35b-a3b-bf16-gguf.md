# mradermacher/Mako-Speed-Qwen4-35B-A3B-BF16-GGUF

## Resumen
Mako-Speed-Qwen4-35B-A3B-BF16-GGUF es la conversion a formato GGUF realizada por mradermacher del modelo SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16, un modelo de arquitectura Mixture-of-Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. El repositorio ofrece cuantizaciones estaticas en GGUF (desde Q2_K hasta Q8_0) junto con ficheros mmproj para un componente multimodal, lo que permite ejecutar el modelo en entornos de inferencia local como llama.cpp, Ollama o LM Studio.

El modelo esta marcado como experimental por el autor y su licencia es Apache 2.0. Los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos, lo que sugiere que el modelo base en BF16 incluye mas parametros que los 35B nominales de la variante MoE (posiblemente por el componente multimodal o por parametros no activos adicionales). El repositorio ocupa 413 GB e incluye 13 ficheros GGUF con tamanos entre 25,7 GB (Q2_K) y 60,4 GB (Q8_0).

Es relevante ahora porque permite desplegar un modelo MoE de gran escala en hardware consumer o servidores modestos mediante cuantizacion, manteniendo un coste de inferencia bajo gracias a los pocos parametros activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (detalles internos no disponibles) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun nomenclatura del modelo |
| Parametros activos | ~3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (tag `en`); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento
El modelo base es SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16, un modelo de la familia Qwen4 con arquitectura Mixture-of-Experts. La nomenclatura A3B indica aproximadamente 3.000 millones de parametros activos por token sobre un total nominal de 35.000 millones, aunque los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos. El repositorio incluye ficheros `mmproj` (multi-modal projector) en Q8_0 y f16, lo que indica la presencia de un componente multimodal (probablemente vision) en el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El autor etiqueta el modelo como `experimental`. La cuantizacion ha sido realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, generando cuantizaciones estaticas sin imatrix (las versiones con imatrix estan en un repositorio separado).

## Capacidades
- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen4, aunque no confirmadas en la informacion disponible.
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que sugiere soporte de entrada de imagenes, aunque no se detalla en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles (`en`).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en estaciones de trabajo: con cuantizaciones Q4_K_M (36,7 GB) o Q4_K_S (35,3 GB) el modelo puede ejecutarse en GPUs consumer de gama alta (24 GB no bastan; se requiere hardware con 40-48 GB o descarga parcial a CPU/RAM) usando llama.cpp u Ollama.
- Servidores con GPU unica de 48 GB (A6000, L40S): la cuantizacion Q4_K_M o Q5_K_M (41,6 GB) cabe completa en VRAM y aprovecha el bajo coste por token de la arquitectura MoE (3B activos).
- Despliegue en servidores multi-GPU con vLLM o TGI a partir de los pesos safetensors del modelo base: adecuado para servir conversaciones con throughput alto gracias a los pocos parametros activos.
- Aplicaciones multimodales: los ficheros `mmproj` permiten alimentar imagenes al modelo en entornos llama.cpp, util para tareas de descripcion de imagenes o analisis visual, aunque la model card no detalla las capacidades exactas.
- Prototipado e investigacion: el modelo esta marcado como experimental, por lo que es adecuado para evaluacion comparativa de arquitecturas MoE y cuantizaciones, no para produccion critica sin validacion previa.
- Entornos con RAM elevada y CPU: las cuantizaciones Q2_K (25,7 GB) y Q3_K_S (27,9 GB) permiten ejecucion en maquinas con 32-64 GB de RAM usando llama.cpp en modo CPU/GPU hibrido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (tamano del fichero GGUF mas overhead de contexto): Q2_K ~26 GB, Q3_K_S ~28 GB, Q4_K_S ~35 GB, Q4_K_M ~37 GB, Q5_K_M ~42 GB, Q6_K ~52 GB, Q8_0 ~60 GB. El fichero mmproj anade 0,7-1,0 GB si se usa el componente multimodal.
- GPUs recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, A6000 48 GB para cuantizaciones Q4-Q6 completas en VRAM. Para Q8_0 se recomienda A100/H100 80 GB.
- GPU consumer: no cabe completo en RTX 4090 (24 GB) ni en RTX 3090 (24 GB); estas GPUs solo pueden ejecutar cuantizaciones Q2_K/Q3_K_S con descarga parcial a RAM o en modo CPU/GPU hibrido con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros clientes compatibles con GGUF; vLLM o TGI a partir de los pesos safetensors del modelo base (no del repositorio GGUF).
- Latencia y throughput: no disponibles. Por la arquitectura MoE con ~3B activos, se espera un throughput por token notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mako-Speed-Qwen4-35B-A3B (este) | 35B nominales (~3B activos); 56,4B en metadatos | no disponible | Apache 2.0 | GGUF, safetensors | Experimental, multimodal (mmproj) |
| Qwen2.5-32B | 32B densos | 128K | Apache 2.0 | safetensors, GGUF | Referencia densa de la misma familia; no MoE |
| Qwen2.5-30B-A3B | 30B nominales (~3B activos) | 128K | Apache 2.0 | safetensors, GGUF | MoE comparable en activos; familia anterior |
| Mixtral 8x7B | 46,7B totales (~12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | MoE con mas activos por token |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no hay datos de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias
- Modelo etiquetado como `experimental` por el autor: no se recomienda su uso en produccion sin validacion exhaustiva.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas, incluido el castellano, no esta verificado.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Riesgo de alucinacion inherente a modelos generativos; sin benchmarks publicados no se puede estimar su fiabilidad en tareas factuales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental y la ausencia de documentacion detallada desaconsejan su despliegue en entornos regulados.
- El repositorio ocupa 413 GB; descargar todas las cuantizaciones no es necesario, pero conviene seleccionar el fichero adecuado al hardware.
- Los ficheros mmproj indican capacidades multimodales, pero la model card no documenta como activarlas ni que tipo de entrada admiten.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Mako-Speed-Qwen4-35B-A3B-BF16-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Mako-Speed-Qwen4-35B-A3B-BF16-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mako-Speed-Qwen4-35B-A3B-BF16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
