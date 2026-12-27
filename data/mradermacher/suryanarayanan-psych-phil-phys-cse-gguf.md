# mradermacher/SuryaNarayanan-PSYCH-PHIL-PHYS-CSE-GGUF

## Resumen

SuryaNarayanan-PSYCH-PHIL-PHYS-CSE-GGUF es el conjunto de cuantizaciones GGUF estáticas de un modelo fusionado (merge) de 8.030.261.248 parámetros publicado por MrRobotoAI y cuantizado por mradermacher. El modelo base es `MrRobotoAI/SuryaNarayanan-PSYCH-PHIL-PHYS-CSE`, un merge generado con mergekit, y se distribuye en la librería `transformers` para su uso conversacional y compatible con endpoints.

La relevancia práctica de este repositorio no reside en una innovación arquitectónica propia, sino en ofrecer el modelo base en formatos desplegables (desde Q2_K de 3,3 GB hasta f16 de 16,2 GB) para ejecución local con llama.cpp y motores compatibles. Se trata de un modelo de peso abierto orientado a inglés, sin licencia declarada en la ficha, lo que exige precaución antes de cualquier uso en producción o comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo inferido del repositorio base `transformers`; detalles exactos no disponibles) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (incluye variantes cuantizadas y un f16 de 16,2 GB) |

## Arquitectura y entrenamiento

El modelo es un fusionado ("merge") creado con mergekit a partir de componentes y pesos combinados, tal como indican las etiquetas `mergekit` y `merge` del repositorio. La arquitectura subyacente es de tipo transformer, dado que se cargan y exportan los pesos mediante la librería `transformers` y posteriormente se convierten a GGUF con `convert_type: hf`. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO.

Como elemento adicional, el autor documenta técnicas de cuantización en las cuantizaciones estáticas (marcas internas de `quantize_version: 2` y `output_tensor_quantised: 1`), y advierte de que las variantes ponderadas o con imatrix no estaban disponibles en el momento de la publicación. No se han documentado innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional en inglés: la model card lo etiqueta como `conversational` y con `pipeline` no disponible.
- Compatibilidad con endpoints: las etiquetas incluyen `endpoints_compatible`, adecuado para despliegues vía API de Hugging Face o servidores compatibles.
- Uso en librería `transformers`: el formato base es `transformers` antes de la cuantización a GGUF.
- Ejecución local mediante GGUF: disponible en llama.cpp, Ollama y motores compatibles.
- Cuantización flexible: desde Q2_K (3,3 GB) hasta Q8_0 (8,6 GB) y f16 (16,2 GB).
- Capacidades de tool calling, razonamiento multi-paso, matemáticas avanzadas o visión: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Despliegue local de un modelo de 8B en equipos de desarrollo: usar Q4_K_M (5,0 GB) con llama.cpp u Ollama permite ejecutar el modelo en una GPU consumer de gama media como una RTX 4060 Ti de 8 GB o una RTX 3080 de 10 GB con margen para contexto.
- Servicio conversacional en inglés para prototipos: el modelo está etiquetado como conversacional y puede exponerse detrás de una API compatible con OpenAI mediante llama.cpp server, permitiendo pruebas de integración con clientes existentes.
- Experimentación con merges de modelos: investigadores que comparen estrategias de fusión pueden evaluar este merge frente a su base y otras variantes publicadas por el mismo autor.
- Pruebas de calidad de cuantización: el rango amplio de cuantizaciones (Q2_K a Q8_0) permite medir el impacto de la pérdida de precisión en calidad de respuestas y uso de VRAM en pipelines de evaluación.
- Inferencia en entornos con memoria muy limitada: la cuantización Q2_K (3,3 GB) permite ejecutar el modelo en portátiles con 8 GB de RAM/VRAM, a costa de una calidad reducida.
- Fine-tuning ligero con LoRA sobre el modelo base en `transformers`: el formato base (weights HF) permite aplicar adaptadores sobre dominios específicos antes de volver a cuantizar a GGUF.
- Comparación de rendimiento entre formatos: usar Q6_K (6,7 GB) frente a Q8_0 (8,6 GB) para evaluar el compromiso calidad/latencia en despliegues de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (modelo de 8B):
  - Q2_K: ~3,3 GB de pesos + KV cache y overhead, requisito práctico aproximado de 4 a 5 GB.
  - Q4_K_S / Q4_K_M: ~4,8 a 5,0 GB, requisito práctico de 6 a 7 GB.
  - Q6_K: ~6,7 GB, requisito práctico de 8 a 9 GB.
  - Q8_0: ~8,6 GB, requisito práctico de 10 a 11 GB.
  - f16: ~16,2 GB, requisito práctico de 18 a 20 GB.
- GPUs recomendadas: RTX 4090 (24 GB) ejecuta Q8_0 y f16 con holgura; RTX 4070 Ti / 4080 (12-16 GB) permiten Q6_K y Q8_0 con contexto moderado; RTX 4060 Ti 16 GB cubre Q6_K y Q8_0; RTX 4060 Ti 8 GB cubre Q4_K_M.
- GPUs de datacenter: A100 40/80 GB, H100 80 GB y L40S permiten f16 con contextos largos y mayor throughput.
- Cabe en GPU consumer: sí, desde cuantizaciones Q2_K hasta Q8_0 en GPUs de 8 a 16 GB dependiendo de la variante.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (importando el GGUF), motores compatibles con GGUF; el modelo base puede cargarse con `transformers` y servirse con TGI o vLLM si se dispone de los pesos no cuantizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| SuryaNarayanan-PSYCH-PHIL-PHYS-CSE-GGUF | 8.030 M | No disponible | No disponible | GGUF | Merge cuantizado por mradermacher |
| MrRobotoAI/SuryaNarayanan-PSYCH-PHIL-PHYS-CSE | 8.030 M | No disponible | No disponible | HF (transformers) | Modelo base del que deriva este GGUF |
| Llama 3.1 8B Instruct | 8.030 M (aprox.) | 128K | Llama 3.1 Community | Safetensors, GGUF | Alternativa estándar de 8B con licencia explícita y contexto extendido |
| Mistral 7B / Qwen2.5 7B Instruct | ~7-7,6 M | 32K-128K | Apache 2.0 (Qwen2.5) | Safetensors, GGUF | Alternativas con licencia permisiva y benchmarks publicados |

La comparación con Llama 3.1 8B y Qwen2.5 7B es orientativa, ya que no hay benchmarks publicados para el modelo de esta ficha y sus capacidades y licencia no están documentadas.

## Limitaciones y advertencias

- Licencia no disponible: sin una licencia declarada, no se puede presumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Sesgos conocidos: no documentados, pero un merge de datos en inglés hereda los sesgos de sus componentes; no se ha publicado información sobre alineación (RLHF/DPO).
- Riesgo de alucinación: no cuantificado; sin benchmarks publicados no hay evidencia de robustez factual.
- Limitaciones de idioma: el modelo está declarado solo para inglés; su rendimiento en castellano u otros idiomas no está validado.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Calidad de cuantizaciones bajas: Q2_K y Q3_K_* suelen degradar notablemente la calidad en modelos de 8B; el propio autor marca Q4_K_S y Q4_K_M como "fast, recommended".
- Repositorio de 71,8 GB: descargar todas las variantes ocupa un tamaño significativo; se recomienda descargar únicamente la cuantización necesaria.
- Fecha de actualización del repositorio (2026-12-27) posterior a la creación (2025-01-12): conviene revisar el estado del modelo base y la disponibilidad de cuantizaciones ponderadas o imatrix.
- Etiquetas think: no aplicable, la model card no menciona etiquetas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/SuryaNarayanan-PSYCH-PHIL-PHYS-CSE-GGUF
- Modelo base: https://huggingface.co/MrRobotoAI/SuryaNarayanan-PSYCH-PHIL-PHYS-CSE
- Página de descarga y vista general de cuantizaciones: https://hf.tst.eu/model#SuryaNarayanan-PSYCH-PHIL-PHYS-CSE-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
