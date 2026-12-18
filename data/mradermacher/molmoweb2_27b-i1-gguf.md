# mradermacher/molmoweb2_27B-i1-GGUF

## Resumen

`mradermacher/molmoweb2_27B-i1-GGUF` es una recolección de cuantizaciones en formato GGUF del modelo base `allenai/molmoweb2_27B`, publicada por el usuario mradermacher. No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización del modelo original de AI2 (Allen Institute for AI) orientada a su ejecución local con herramientas compatibles con GGUF (llama.cpp, Ollama, LM Studio, entre otras).

El modelo base pertenece a la familia MolmoWeb2 de 27B parámetros, orientada a tareas de agentes web y comprensión de interfaces (navegación, grounding de elementos en pantalla, planificación de acciones). La cuantización incluye variantes con imatrix (cuantización ponderada) para mitigar la pérdida de calidad en bits bajos, cubriendo desde Q2_K hasta Q6_K y varios niveles intermedios IQ.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva, licencia, idiomas ni resultados de benchmarks. Los metadatos del Hub indican un tamaño de repo de 0.0 GB y 0 descargas, lo que sugiere un repositorio vacío o incompleto en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: transformer, presumiblemente; no confirmado en la informacion) |
| Parametros totales | 27B (segun el nombre del modelo); metadatos del Hub: 5.805.136 (valor inconsistente con el nombre) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, IQ2_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors/HF del modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la informacion proporcionada. El nombre `molmoweb2_27B` sugiere una variante de la familia Molmo de AI2 especializada en tareas web (agentes de navegacion, grounding visual), pero no se confirma en la model card del repositorio de cuantizaciones.

En cuanto al proceso de cuantizacion, la model card indica que se trata de cuantizaciones "weighted/imatrix" generadas con `convert_type: hf` y `quantize_version: 2`. El uso de imatrix (matriz de importancia) es una tecnica que pondera los tensores durante la cuantizacion para reducir el error en capas sensibles, especialmente util en cuantizaciones de 2 a 4 bits. No hay informacion sobre datos de entrenamiento, numero de tokens, RLHF/DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- No se documentan capacidades especificas en la informacion disponible.
- Por el nombre del modelo base (`molmoweb2_27B`), se infiere orientacion a tareas de agentes web y posible soporte multimodal (grounding visual), pero no esta confirmado en la informacion proporcionada.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Ejecucion local de un modelo de 27B en hardware consumer: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM (por ejemplo, RTX 4090) usando llama.cpp u Ollama, algo inviable con el modelo en precision completa.
- Despliegue en entornos con memoria limitada: las variantes IQ2/IQ3 permiten cargar el modelo en GPUs de 8-12 GB con perdida de calidad asumible para tareas de baja exigencia.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de niveles (Q2 a Q6, IQ1 a IQ4) para medir el impacto de la cuantizacion en tareas concretas del modelo base.
- Prototipado de agentes web en local: si el modelo base confirma su orientacion a navegacion web, estas cuantizaciones permiten probar flujos de agente sin depender de APIs externas.
- Fine-tuning ligero o LoRA sobre GGUF: no recomendado directamente; seria necesario partir del modelo base en safetensors.
- Integracion en pipelines de inferencia con vLLM o TGI: no aplica directamente, ya que estos motores consumen safetensors; para GGUF se usaria llama.cpp, Ollama o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (27B, aproximada segun cuantizacion):
  - Q2_K / IQ2: ~9-11 GB
  - Q3_K_M / IQ3: ~12-14 GB
  - Q4_K_M: ~16-18 GB
  - Q5_K_M: ~19-21 GB
  - Q6_K: ~22-24 GB
  - IQ1_S / IQ1_M: ~6-8 GB (calidad muy degradada)
- GPU recomendadas: A100 40/80 GB, H100 para precision completa o Q6; RTX 4090 (24 GB) para Q4-Q6; RTX 3090 (24 GB) equivalente; GPUs de 12-16 GB para Q3-IQ3.
- Cabe en consumer GPU: si, en RTX 4090/3090 con Q4-Q6; en GPUs de 12 GB con Q3; en GPUs de 8 GB solo con IQ2/IQ1.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp, text-generation-webui (con backend llama.cpp). No compatible directamente con vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el modelo base ni de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye licencia declarada; no se puede asumir uso comercial sin consultar la licencia del modelo base `allenai/molmoweb2_27B`.
- Los metadatos del Hub muestran un tamano de repo de 0.0 GB y 0 descargas, lo que sugiere que los archivos GGUF pueden no estar subidos o el repositorio estar incompleto.
- Los metadatos de parametros (5.805.136) son inconsistentes con el nombre del modelo (27B); probablemente se refieren a otra metrica (por ejemplo, vocabulario o tensores), pero no se puede confirmar.
- Las cuantizaciones de 1-3 bits (IQ1, IQ2, Q2, IQ3) degradan notablemente la calidad; no se recomienda su uso en produccion.
- Riesgo de alucinacion y sesgos: no disponible.
- Sin model card del modelo base en este repositorio, no se puede verificar el soporte multilingue, la longitud de contexto ni las capacidades reales del modelo.
- La fecha de creacion indicada (2026-12-17) es futura respecto a la fecha habitual de consulta; verificar la autenticidad del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/molmoweb2_27B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_27B
