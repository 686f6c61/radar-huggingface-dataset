# mradermacher/lexi-2.3b-GGUF

## Resumen

Lexi 2.3b es un modelo de generacion de texto en ingles de 2.252B parametros, desarrollado por Reallexi-llc y distribuido en formato GGUF por mradermacher. Se trata de un fine-tuning mediante LoRA sobre el modelo base Reallexi-llc/lexi-2.3b, orientado a generacion conversacional y etiquetado con la categoria `ai-model-builder`. La ficha disponible corresponde exclusivamente a la version cuantizada en GGUF, que facilita su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta publicacion radica en que mradermacher ofrece un conjunto completo de cuantizaciones estaticas (desde Q2_K de 1,0 GB hasta f16 de 4,6 GB), lo que permite desplegar el modelo en equipos con poca VRAM o incluso en CPU. El modelo esta etiquetado unicamente para ingles y su licencia hereda los terminos del modelo base y del dataset, por lo que su uso comercial requiere revisar dichos terminos.

No se dispone de informacion sobre la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante; el modelo base se etiqueta como `transformers`) |
| Parametros totales | 2.252B (segun el nombre del modelo, "Lexi 2.252B") |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / "inherits-base-model-and-dataset-terms" |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un fine-tuning con LoRA sobre Reallexi-llc/lexi-2.3b, etiquetado como `fine-tuned` y `lora`. No se especifica el tipo exacto de arquitectura (transformer denso, MoE, hibrido, etc.), ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. El nombre del modelo sugiere 2.252B parametros totales.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion sobre el proceso de cuantizacion indica que las cuantizaciones son estaticas (`quantize_version: 2`, `output_tensor_quantised: 1`) y que no habia cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles con orientacion conversacional (tag `conversational`).
- Fine-tuning orientado a `ai-model-builder`, lo que sugiere especializacion en tareas relacionadas con la construccion o asistencia en proyectos de IA, aunque no se detallan las capacidades concretas.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue en infraestructuras de inferencia compatibles con la API de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma.

## Casos de uso

- Asistente conversacional en ingles para entornos con recursos limitados: gracias a las cuantizaciones Q4_K_S (1,4 GB) o Q4_K_M (1,5 GB), el modelo puede ejecutarse en GPUs de consumo o en CPU, gestionando conversaciones multi-turno en ingles.
- Prototipado rapido de aplicaciones de generacion de texto: el formato GGUF permite integrarlo en llama.cpp, Ollama o servidores compatibles sin necesidad de infraestructura GPU dedicada.
- Asistencia en tareas de construccion de modelos de IA: el tag `ai-model-builder` sugiere que el fine-tuning puede aportar respuestas orientadas a flujos de trabajo de IA, util como borrador o asistente en documentacion tecnica interna.
- Despliegue en entornos de borde (edge) o dispositivos con poca memoria: la version Q2_K (1,0 GB) permite inferencia en equipos muy limitados, aunque con menor calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que facilita estudios de trade-off entre tamano, velocidad y calidad en un modelo de 2.252B.
- Generacion de texto en pipelines de procesamiento por lotes en ingles: con Q8_0 (2,5 GB) o f16 (4,6 GB) se obtiene la mejor calidad del conjunto para tareas offline donde la latencia no es critica.
- Integracion en endpoints compatibles: el tag `endpoints_compatible` permite servirlo a traves de infraestructuras de inferencia gestionadas que acepten modelos GGUF o transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia aproximada, sin contar overhead de contexto):
  - Q2_K: ~1,0 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~1,2-1,3 GB
  - IQ4_XS: ~1,4 GB
  - Q4_K_S / Q4_K_M: ~1,4-1,5 GB
  - Q5_K_S / Q5_K_M: ~1,7 GB
  - Q6_K: ~1,9 GB
  - Q8_0: ~2,5 GB
  - f16: ~4,6 GB
- GPU recomendadas: no se especifican en la documentacion. Por tamano, el modelo cabe holgadamente en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100, aunque estas ultimas estarian sobredimensionadas para un modelo de 2.252B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores; las versiones Q8_0 y f16 requieren al menos 3-5 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, servidores compatibles con GGUF, y potencialmente TGI o vLLM si se convierte a otros formatos (no documentado). El modelo base es compatible con `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas (contexto, arquitectura) que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, se podria comparar con otros modelos de ~2-3B en ingles como Qwen2.5-3B, Llama-3.2-3B o Gemma-2-2B, pero la informacion proporcionada no incluye datos que permitan establecer comparaciones cuantitativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lexi 2.3b (este) | 2.252B | No disponible | Other (hereda terminos base y dataset) | GGUF en HF |
| Alternativas ~2-3B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no evaluado en la documentacion disponible.
- La licencia es `other` y hereda los terminos del modelo base y del dataset; es imprescindible revisar los terminos de Reallexi-llc/lexi-2.3b y del dataset antes de cualquier uso comercial.
- No se documenta la longitud de contexto, lo que impide planificar despliegues con ventanas largas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como "fast, recommended".
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, lo que puede afectar la calidad relativa de las cuantizaciones bajas.
- El recuento de parametros no esta verificado (la propia metadata advierte que no se infiera tamano de pesos ni VRAM a partir de el).
- El modelo tiene 0 likes y 1939 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/lexi-2.3b-GGUF
- Modelo base: https://huggingface.co/Reallexi-llc/lexi-2.3b
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#lexi-2.3b-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
