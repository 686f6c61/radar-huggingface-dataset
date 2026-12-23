# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw es una cuantizacion EXL3 de precision mixta (3,1558 bits por peso) del modelo MoE hibrido NemoChonk-Nano-95B-A7B de Mistral (95B parametros totales, 7B activos), publicada por abliter8-ai sobre el checkpoint base `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF`. La cuantizacion combina tecnicas GSQ-RCO y un suelo duro de 2,5 bpw para los expertos frios, con un head de salida a 6 bpw y un modulo Multi-Token Prediction (MTP) BF16 calibrado embebido para decodificacion especulativa.

El modelo resuelve el problema de ejecutar un MoE de 95B en GPU de 48-96 GiB sin degradar la precision efectiva de los expertos activos: el 67,20% de las lecturas de expertos activos se mantiene entre 3,5 y 4,0 bpw (3,4677 bpw ponderado por lecturas activas), frente a los 3,12 bpw de cuantizaciones uniformes comparables. La model card reporta mejoras de KLD mediana del 20,6% en dominio y del 22,1% en WikiText-2 frente a `turboderp sc_3.12bpw`, y velocidades de 220,0-224,2 tok/s en decodificacion especulativa.

Es relevante porque demuestra que una cuantizacion por debajo de 3,2 bpw puede superar en perplejidad y KLD a una uniforme de 3,12 bpw, con soporte para modalidad image-text-to-text y despliegue en ExLlamaV3 y TensorFold CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido tipo Mistral (transformer + MTP), cuantizacion EXL3 de precision mixta con TensorFold |
| Parametros totales | 95B (segun la model card) |
| Parametros activos | 7B (segun la model card; el recuento no esta verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mul1 3,16 bpw (3,1558 bpw); expertos en rango 2,5-4,0 bpw; head 6,0 bpw; MTP BF16 |
| Idiomas soportados | en, fr, de, zh |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia "other" segun tags) |
| Formato de pesos | safetensors (exllamav3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 95B parametros totales y 7B activos con capacidades multimodales image-text-to-text, segun la model card. La cuantizacion aplica un esquema de anchura mixta GSQ-RCO: los expertos enrutados mas frios (4.014 pares, el 28% mas frio) se fijan en un suelo duro de 2,5 bpw (ningun experto por debajo de ese valor), los expertos calientes y templados (67,20% de las lecturas activas) se mantienen en 3,5-4,0 bpw, el tronco denso entre 5 y 7 bpw, y el `lm_head` a 6,0 bpw (0,563 GiB). La precision efectiva media de expertos almacenados es de 3,0600 bpw y la precision ponderada por lecturas activas es de 3,4677 bpw.

El checkpoint embebe un drafter Multi-Token Prediction (MTP) BF16 calibrado `s125` para decodificacion especulativa, lo que reduce el coste por token generado sin modelo auxiliar externo. Los tags mencionan tambien `dflash2`, `gufo` y soporte de AMD ROCm. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles. Si se mencionan dos articulos de arXiv (2604.18556 y 2605.00649) como referencias tecnicas asociadas.

## Capacidades

- Generacion de texto conversacional y razonamiento en cuatro idiomas (ingles, frances, aleman y chino).
- Capacidades multimodales image-text-to-text segun el `pipeline_tag` declarado.
- Generacion de codigo: la model card reporta 8/10 en `pass@1` para Python en pruebas comparativas internas.
- Modo de razonamiento extendido, con velocidades reportadas de 220,0 tok/s en modo thinking.
- Decodificacion especulativa integrada mediante MTP BF16 embebido.
- Capacidad de ejecucion en TensorFold CUDA y ExLlamaV3.
- Soporte de especificacion GPU AMD ROCm por tags.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con capacidad multimodal (entrada de imagenes), aprovechando que solo 7B parametros estan activos en cada token para mantener latencias de ~220 tok/s.
- Generacion de codigo en pipelines de CI/CD: con 8/10 pass@1 en Python reportado, puede integrarse en revision automatica de codigo y generacion de tests donde el coste por inferencia es critico.
- Analisis de imagenes con razonamiento: para extraccion de informacion de capturas, documentos escaneados o diagramas con respuesta en texto y disertacion en cadena.
- Asistentes multilingues europeos: soporte nativo de ingles, frances y aleman cubre despliegues hispanoparlantes en ingles y mercados DACH sin modelo adicional.
- Investigacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible de cuantizacion EXL3 de precision mixta con suelo duro de expertos frios, util para comparar contra uniformes de 3,12 bpw.
- Despliegue de MoE de 95B en nodos de GPU unica de 48 GiB (L40S, RTX 6000 Ada, A6000): cabe en VRAM con 38,17-41,50 GiB residentes segun runtime, permitiendo servir un modelo de clase 95B sin tensor parallelism.
- Generacion de codigo y texto con decodificacion especulativa: el MTP embebido acelera el modo thinking y el modo code en un 11-16% frente a la cuantizacion uniforme de 3,12 bpw en la misma GPU.

## Benchmarks y rendimiento

Datos reportados en la model card (comparacion frente a la cuantizacion uniforme `turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3` sc_3.12bpw):

| Metrica | 3.16bpw (este modelo) | 3.12bpw uniforme | Mejora |
|---|---|---|---|
| WikiText-2 perplexity | 6,7038 | 6,7057 | -0,03% |
| KLD mediana en dominio | no disponible el valor absoluto | no disponible | -20,6% |
| KLD mediana WikiText-2 | no disponible el valor absoluto | no disponible | -22,1% |
| KLD P90 en dominio | no disponible el valor absoluto | no disponible | -4,4% |
| KLD WikiText-2 [0.95, 1.00) | no disponible el valor absoluto | no disponible | -3,9% |
| Python pass@1 (10 tareas) | 8/10 | 7/10 | +1 tarea |
| Velocidad generacion codigo | 204,2 tok/s | 184,0 tok/s | +11,0% |
| Velocidad modo thinking | 220,0 tok/s | 189,9 tok/s | +15,9% |

Frente a `3.02bpw` del mismo autor, la model card indica una reduccion del KLD P99 tail del 30,2-31,1%. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM residente: 41,50 GiB en TensorFold CUDA, 38,17 GiB en ExLlamaV3 (segun model card).
- GPU recomendadas: NVIDIA de 48-96 GiB (RTX 6000 Ada, RTX PRO 6000 Blackwell, L40S, A6000, H100 y H200).
- GPUs de consumo: este checkpoint de 3,16 bpw no esta pensado para 16-32 GiB; el autor remite a la variante de 2,18 bpw para RTX 3090, 4090, 5090, 5070 Ti y 5060 Ti 16 GB.
- Variante de VRAM reducida: `NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw` con 40,00 GiB residentes.
- Opciones de despliegue: ExLlamaV3 (libreria nativa), TensorFold CUDA y, por tags, AMD ROCm.
- Latencia y throughput: 204,2 tok/s en generacion de codigo y 220,0 tok/s en modo thinking en la GPU de referencia; la model card menciona un rango de 220,0-224,2 tok/s en decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | VRAM residente | Licencia | Notas |
|---|---|---|---|---|---|
| `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw` (este) | 95B / 7B activos | 3,16 bpw mixta, suelo 2,5 bpw | 38,17-41,50 GiB | Mistral 5 Open Weight | Mejor PPL y KLD vs 3.12bpw uniforme |
| `turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3` | 95B / 7B activos | 3,12 bpw uniforme | 41,00 GiB | misma familia | Referencia directa; peor en PPL, KLD y velocidad |
| `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw` | 95B / 7B activos | 3,02 bpw mixta, suelo 2,0 bpw | 40,00 GiB | misma familia | Variante de menor VRAM y head 8-bit; peor KLD |
| `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw` | 95B / 7B activos | 2,18 bpw mixta | no disponible (destinado a 16-32 GiB) | misma familia | Variante para GPUs de consumo; no se detallan metricas |

## Limitaciones y advertencias

- Solo admite inferencia via ExLlamaV3 / TensorFold CUDA (weights EXL3 no son compatibles con llama.cpp, vLLM o TGI).
- El recuento de parametros (95B totales / 7B activos) no esta verificado, segun la propia ficha de Hugging Face.
- El suelo duro de 2,5 bpw en expertos frios implica perdida residual de precision en especialistas raros; la model card reporta mejoras frente a 3,02 bpw pero no cuantifica el KLD absoluto.
- Los benchmarks reportados no incluyen MMLU, HumanEval ni GSM8K, por lo que la calidad general no esta trazada con estandares publicos.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial no detalladas en el README; hay que revisar `LICENSE.md` antes de produccion.
- El modelo hereda los sesgos del checkpoint base `NemoChonk-Nano-95B-A7B-Preview-HF` y de su entrenamiento con datos multilingues, que no se documentan.
- La cobertura de idiomas se limita a en, fr, de y zh; no hay declaracion de soporte para castellano.
- No hay datos publicados de latencia con batch grande ni de estabilidad bajo contextos largos.
- El checkpoint es una cuantizacion experimental (prefijo "Preview" en el modelo base) y puede contener artefactos de cuantizacion en dominios out-of-domain.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Modelo base: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Cuantizacion uniforme de referencia: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Variante 3,02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Variante 2,18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Perfil del autor: https://huggingface.co/abliter8-ai
- Runtime TensorFold: https://huggingface.co/TensorFold
- arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- arXiv 2605.00649: https://arxiv.org/abs/2605.00649
