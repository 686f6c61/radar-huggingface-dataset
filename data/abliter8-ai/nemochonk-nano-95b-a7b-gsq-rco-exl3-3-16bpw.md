# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw es una cuantización EXL3 de precisión mixta (3,1558 bits por peso) del modelo MoE híbrido de Mistral de 95B de parámetros totales y 7B activos, publicada por abliter8-ai sobre el checkpoint base `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF`. El modelo está pensado para ejecutarse en GPUs NVIDIA de 48 a 96 GiB (RTX 6000 Ada, RTX PRO 6000 Blackwell, L40S, A6000, H100/H200) con un consumo residente de 41,50 GiB en TensorFold CUDA y 38,17 GiB en ExLlamaV3.

La receta de cuantización combina GSQ y RCO para asignar anchos de bits heterogéneos por experto: ningún experto enrutado baja de 2,5 bpw, la cabeza de salida se mantiene a 6,0 bpw y el tronco denso entre 5 y 7 bpw, con una precisión media ponderada por lecturas activas de 3,4677 bpw. Además, incorpora un cabezal de predicción multi-token (MTP) calibrado en BF16 (`s125`) que habilita decodificación especulativa, con tasas de generación de 220,0 a 224,2 tokens por segundo.

Su relevancia radica en que ofrece un equilibrio medido entre tamaño residente y calidad: frente a la cuantización uniforme de referencia `turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3` (sc_3.12bpw), reduce el KLD mediano un 20,6 % en dominio y un 22,1 % en WikiText-2, y mejora la perplejidad en WikiText-2 (6,7038 frente a 6,7057).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida de tipo transformer con predicción multi-token (MTP) integrada |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de precisión mixta (3,1558 bpw global; expertos enrutados a partir de 2,5 bpw; cabeza `lm_head` a 6,0 bpw; tronco denso entre 5 y 7 bpw; MTP en BF16) |
| Idiomas soportados | en, fr, de, zh (la model card declara cuatro idiomas; las etiquetas de Hugging Face incluyen además `ar`) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | safetensors en formato EXL3, biblioteca `exllamav3` |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE híbrido de Mistral con 95B de parámetros totales y 7B activos por token, lo que implica un enrutado disperso sobre especialistas. La cuantización EXL3 aplicada por abliter8-ai no es uniforme: utiliza GSQ (cuantización con asignación de granularidad) y RCO (reordenación/optimización de canales) para repartir el presupuesto de bits según la importancia de cada componente. Los 4.014 pares de especialistas "fríos" (el 28 % menos activado) se sitúan en un suelo duro de 2,5 bpw, mientras que el 67,20 % de las lecturas activas de expertos caen en el rango de 3,5 a 4,0 bpw, con una precisión media ponderada por lecturas de 3,4677 bpw sobre expertos almacenados a 3,0600 bpw.

Una innovación destacable es la inclusión de un cabezal MTP calibrado en BF16 (`s125`) dentro del propio checkpoint, que permite decodificación especulativa sin un modelo borrador externo. La model card menciona además la etiqueta `dflash2` y `tensorfold` como componentes del stack de ejecución. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen y texto (`pipeline_tag: image-text-to-text`), con capacidades multimodales según la etiqueta del repositorio.
- Razonamiento y modo de pensamiento (*thinking*), con tasas de decodificación especulativa medidas de 220,0 tok/s en tareas de razonamiento.
- Generación de código, con resultados de `pass@1` en Python reportados en la model card (8/10 frente a 7/10 de la cuantización uniforme de referencia).
- Soporte de *tool calling* y *function calling*, con 224,2 tok/s medidos en escenarios de herramientas.
- Decodificación especulativa integrada mediante MTP, sin necesidad de modelo borrador separado.
- Multilingüe en inglés, francés, alemán y chino.
- Compatibilidad con el runtime ExLlamaV3 y con TensorFold CUDA.

## Casos de uso

- **Atención al cliente automatizada**: el modelo gestiona conversaciones multi-turno con 7B de parámetros activos, lo que reduce el coste por token frente a un modelo denso de 95B, y su soporte multilingüe (en, fr, de, zh) permite atender usuarios en cuatro idiomas sin cambiar de checkpoint.
- **Generación de código en producción**: el soporte de *tool calling* y los 8/10 de `pass@1` en Python lo hacen adecuado para integrarse en pipelines de CI/CD que generan parches, escriben tests o invocan herramientas externas mediante function calling.
- **Agentes multi-paso**: la decodificación especulativa con MTP integrado (220-224 tok/s) reduce la latencia en bucles de razonamiento de varios pasos, donde cada token adicional penaliza la experiencia del agente.
- **Asistentes con entrada de imagen**: al declarar `image-text-to-text`, puede usarse en escenarios de análisis de capturas, extracción de información de documentos escaneados o asistentes que combinan texto e imagen.
- **Despliegue en GPU de gama profesional**: con 38,17 GiB en ExLlamaV3 y 41,50 GiB en TensorFold CUDA, cabe en una L40S, RTX 6000 Ada o A6000 de 48 GiB, lo que permite servir el modelo en infraestructura de una sola GPU sin paralelismo tensorial.
- **Investigación sobre cuantización de MoE**: el checkpoint sirve como referencia reproducible para estudiar el impacto de la asignación heterogénea de bits por experto, ya que la model card publica métricas de KLD por percentil (P90, P99) y perplejidad comparadas con una cuantización uniforme.

## Benchmarks y rendimiento

| Metrica | Este modelo (3.16 bpw) | Referencia uniforme (sc_3.12 bpw) |
|---|---|---|
| Perplejidad WikiText-2 | 6,7038 | 6,7057 |
| KLD mediano en dominio | -20,6 % frente a uniforme 3,12 bpw | linea base |
| KLD mediano WikiText-2 | -22,1 % frente a uniforme 3,12 bpw | linea base |
| KLD P90 en dominio | -4,4 % frente a uniforme 3,12 bpw | linea base |
| KLD WikiText-2 en rango [0,95, 1,00) | -3,9 % frente a uniforme 3,12 bpw | linea base |
| Python `pass@1` | 8/10 | 7/10 |
| Velocidad en código | 204,2 tok/s | 184,0 tok/s |
| Velocidad en razonamiento (*thinking*) | 220,0 tok/s | 189,9 tok/s |
| Velocidad en herramientas | 224,2 tok/s | no disponible |
| KLD P99 frente a 3.02 bpw | -30,2 % a -31,1 % | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM residente**: 41,50 GiB en TensorFold CUDA y 38,17 GiB en ExLlamaV3.
- **GPU recomendadas**: RTX 6000 Ada, RTX PRO 6000 Blackwell, L40S, A6000, H100 y H200 (rango de 48 a 96 GiB según la model card).
- **GPU de consumo**: este checkpoint no está pensado para GPUs de consumo; la model card remite a la variante de 2,18 bpw para RTX 3090, RTX 4090, RTX 5090, RTX 5070 Ti y RTX 5060 Ti de 16 GB.
- **Opciones de despliegue**: ExLlamaV3 (biblioteca declarada) y TensorFold CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 220,0 tok/s en razonamiento, 224,2 tok/s en herramientas y 204,2 tok/s en código, medidos con decodificación especulativa en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw | 95B totales / 7B activos | no disponible | PPL WikiText-2 6,7038; 220-224 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face (abliter8-ai) |
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw | 95B totales / 7B activos | no disponible | KLD P99 un 30-31 % peor que 3.16bpw; VRAM 40,00 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (abliter8-ai) |
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (abliter8-ai) |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (sc_3.12bpw) | 95B totales / 7B activos | no disponible | PPL WikiText-2 6,7057; 184-190 tok/s | no disponible | Hugging Face (turboderp) |

## Limitaciones y advertencias

- **Licencia**: la licencia `mistral-5-ecosystem-open-weight-license` no es una licencia abierta estándar; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- **Alcance de idiomas**: la model card declara en, fr, de y zh; el castellano no figura entre los idiomas soportados, por lo que el rendimiento en español no está garantizado.
- **Contexto**: no se ha publicado la longitud de contexto del modelo, lo que impide planificar despliegues que dependan de ventanas largas.
- **Riesgo de alucinación**: no hay datos publicados sobre tasas de alucinación ni evaluaciones de fidelidad; al ser una cuantización de 3,16 bpw, existe degradación respecto al modelo en BF16, cuantificada en los KLD reportados pero no en tareas de generación abierta.
- **Compatibilidad de runtime**: el checkpoint está en formato EXL3 y requiere ExLlamaV3 o TensorFold; no es directamente cargable en vLLM, llama.cpp u Ollama.
- **VRAM**: con 38-41,5 GiB residentes, no cabe en GPUs de consumo de 24 GB; la model card remite explícitamente a la variante de 2,18 bpw para ese caso.
- **Datos de entrenamiento**: no se dispone de información sobre el dataset, el número de tokens ni el proceso de alineación del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Modelo base: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Variante 3.02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Variante 2.18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Cuantización uniforme de referencia: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Perfil del autor: https://huggingface.co/abliter8-ai
- Runtime TensorFold: https://huggingface.co/TensorFold
- Paper referenciado (arXiv 2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv 2605.00649): https://arxiv.org/abs/2605.00649
