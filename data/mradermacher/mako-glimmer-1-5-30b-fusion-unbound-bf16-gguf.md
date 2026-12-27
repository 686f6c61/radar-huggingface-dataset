# mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF

## Resumen
Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF es una distribución de cuantizaciones GGUF del modelo SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16, generada por el usuario mradermacher. Se trata de un modelo de lenguaje de aproximadamente 27.854.794.240 parámetros (etiquetado como "30B" en el nombre), orientado a tareas de programación, tool calling y multimodalidad, según las etiquetas de la model card.

El modelo base procede de una fusión ("Fusion") con una técnica denominada "delta-transplant" y pertenece a la familia que el autor etiqueta como muse-glimmer / muse-glimmer-1.5. La distribución GGUF ofrece cuantizaciones estáticas e imatrix en múltiples niveles de precisión, con suplementos multimodales (mmproj) en Q8_0 y F16, lo que permite ejecutar el modelo en entornos con llama.cpp y similares.

Es relevante porque facilita el despliegue local de un modelo de casi 28.000 millones de parámetros en GPUs de consumo mediante cuantizaciones de 10,8 GB (Q2_K) a 29,7 GB (Q8_0), con licencia Apache 2.0 y un repositorio de 197,5 GB que incluye el conjunto completo de ficheros. Creado el 24 de diciembre de 2026 y con 1.963 descargas registradas, el modelo está disponible para su integración vía endpoints compatibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible; etiqueta "muse-glimmer-1.5", fusión con "delta-transplant" |
| Parametros totales | 27.854.794.240 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Estáticas: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; también x-f16 (conjunto base BF16). Variantes imatrix/weighted en repo separado (-i1-GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con suplementos multimodales mmproj en Q8_0 y F16); modelo base en BF16 |

## Arquitectura y entrenamiento
La model card disponible no documenta la arquitectura interna más allá de las etiquetas: el modelo se presenta como una fusión ("Fusion Unbound") basada en la técnica "delta-transplant" de la familia muse-glimmer-1.5. No se especifican tipo de atención, número de capas, dimensión de los estados ocultos, tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. Las etiquetas indican que la familia soporta funcionalidades de codificación, tool calling y multimodalidad, lo que sugiere una componente de visión, pero no se detalla la arquitectura de esa componente.

Esta ficha corresponde a una cuantización de terceros (mradermacher) del modelo SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16. El proceso de cuantización ha producido cuantizaciones estáticas (quantize_version 2) y un conjunto separado de cuantizaciones ponderadas/imatrix. No se han publicado detalles sobre el proceso de entrenamiento del modelo original en la información disponible.

## Capacidades
- Generación de texto conversacional en inglés.
- Programación (tag "coding").
- Tool calling / function calling (tag "tool-calling").
- Multimodalidad (tag "multimodal"; se incluyen ficheros mmproj Q8_0 y f16 para su uso con llama.cpp).
- Compatible con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de razonamiento extendido, thinking, audio, agentes o multi-step reasoning más allá de las etiquetas mencionadas.

## Casos de uso
- Asistente de programación local: el modelo puede ejecutarse con llama.cpp usando la cuantización Q4_K_M (17,0 GB) o Q5_K_M (19,9 GB) para generación de código en un entorno sin conexión a la nube, apropiado por su etiqueta "coding" y licencia Apache 2.0.
- Integración en pipelines de tool calling: la etiqueta "tool-calling" y la compatibilidad con endpoints permiten conectarlo a marcos de agentes o herramientas externas para tareas de automatización.
- Procesamiento de documentos e imágenes: la variante multimodal con mmproj Q8_0 (2,2 GB) o F16 (3,9 GB) permite alimentar imágenes y texto en aplicaciones de descripción o extracción de información, suponiendo que la componente de visión esté funcional en llama.cpp.
- Despliegue en hardware limitado mediante Q2_K (10,8 GB) o Q3_K_S (12,6 GB): útil para pruebas rápidas y prototipado en GPUs con 12-16 GB de VRAM.
- Cuantización en servidor: con Q8_0 (29,7 GB) se puede ejecutar en una GPU de 40-48 GB para obtener la mayor calidad dentro de la colección GGUF.
- Experimentación con fusión de modelos: al ser el resultado de una fusión y basarse en SharkQuant, puede servir como referencia en estudios de delta-transplant y comparación de cuantizaciones (los gráficos PPL de la model card sirven de apoyo).
- Evaluación comparativa interna: la disponibilidad de 11 niveles de cuantización permite medir el impacto de la compresión en la calidad generada, tanto en tareas de código como de language modeling general.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada (inferencia con cuantizaciones GGUF): Q2_K 10,8 GB; Q3_K_S 12,6 GB; Q3_K_M 13,8 GB; Q3_K_L 14,8 GB; IQ4_XS 15,4 GB; Q4_K_S 16,2 GB; Q4_K_M 17,0 GB; Q5_K_S 19,4 GB; Q5_K_M 19,9 GB; Q6_K 23,0 GB; Q8_0 29,7 GB. Añadir 2,2 GB (mmproj Q8_0) o 3,9 GB (mmproj F16) para multimodalidad.
- GPUs recomendadas: para Q8_0 una GPU de 40-48 GB (A100 40/80 GB, H100). Para Q4_K_M-Q5_K_M, una RTX 4090 (24 GB) con margen escaso; para Q3_K_S o Q2_K cabe en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4080, RTX 4070 Ti).
- Cabe en consumer GPU: sí, en cuantizaciones menores. Q4_K_M (17,0 GB) entra ajustado en 24 GB de VRAM; Q2_K (10,8 GB) cabe en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), frontends compatibles con GGUF (llama-cpp-python, KoboldCpp, etc.). El formato BF16 original es compatible con transformers y probablemente con vLLM/TGI si el modelo base las soporta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF | 27,85 B | No disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Hugging Face (mradermacher) |
| Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 | 27,85 B | No disponible | Apache 2.0 | BF16 | Hugging Face (SharkQuant) |
| Cuantizaciones imatrix del mismo modelo (-i1-GGUF) | 27,85 B | No disponible | Apache 2.0 | GGUF ponderado | Hugging Face (mradermacher) |

No se dispone de datos de modelos comparables de otros autores ni de benchmark público en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles. Al ser una fusión de modelos base, hereda los sesgos de sus componentes, pero no se documenta su origen ni composición.
- Riesgo de alucinación: elevado en modelos de lenguaje, no cuantificado en la model card.
- Limitaciones de contexto: la longitud de contexto no está publicada; no debe asumirse más allá de lo que indiquen los ficheros y el tokenizador del modelo base.
- Idioma: solo etiquetado para inglés; el rendimiento en castellano no está garantizado.
- Licencia: Apache 2.0 permite uso comercial; aplicar las condiciones de la licencia (atribución, estado de cambios). Verificar si el autor original del modelo base impone cláusulas adicionales.
- Precisión de cuantizaciones bajas: Q2_K y Q3_* reducen calidad; la propia model card señala Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como rápidos y recomendados.
- Multimodalidad: los ficheros mmproj están presentes, pero no se garantiza que todas las funcionalidades (visión) funcionen en todos los runners; verificar compatibilidad.
- Repositorio grande (197,5 GB): el almacenamiento local debe planificarse; descargar solo los ficheros necesarios.

## Enlaces
- HF (esta cuantización): https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF
- Modelo base BF16: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-i1-GGUF
- Listado auxiliar de descargas: https://hf.tst.eu/model#Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de PPL de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
