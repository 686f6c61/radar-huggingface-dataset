# mradermacher/Llama_3.x_70b_Nemotron-L3.3_abliterated_fusion_v2-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo Nexesenex/Llama_3.x_70b_Nemotron-L3.3_abliterated_fusion_v2, un modelo de 70.553.706.560 parámetros (aproximadamente 70,5 mil millones) obtenido mediante técnicas de fusión ("merge") con mergekit. El modelo resultante combina pesos de la familia Llama 3.x con el modelo Nemotron de NVIDIA en su variante L3.3, y ha sido "abliterated" (una modificación de pesos que elimina la dirección de rechazo aprendida durante el alineamiento, reduciendo las negativas sistemáticas del modelo). Las cuantizaciones están hechas por mradermacher, un conocido cuantizador de la comunidad que produce versiones estáticas (Q2 a Q8) y versiones ponderadas con imatrix en un repositorio aparte.

El modelo está orientado exclusivamente al inglés, según los metadatos del Hub, y se ofrece en formatos GGUF para su uso con llama.cpp y derivados. El repositorio tiene un tamaño total de 481,3 GB debido a la inclusión de múltiples variantes de cuantización, desde 26,5 GB (Q2_K) hasta 75,1 GB (Q8_0). No se proporciona información sobre la licencia en el repositorio.

Este modelo es relevante para desarrolladores e investigadores interesados en modelos abliterated de gran tamaño para despliegues locales, así como para estudiar el efecto de la fusión de modelos y la eliminación de alineamiento en modelos de este tamaño. La ausencia de model card detallada y de licencia explícita lo hace inadecuado para entornos de producción sin una evaluación previa.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.x / Nemotron, según origen declarado; no se detalla en la información disponible) |
| Parámetros totales | 70.553.706.560 (aprox. 70,5 B) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (los metadatos no la especifican; el modelo base es Llama 3.x, pero no se confirma la ventana efectiva) |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas y ponderadas imatrix en repositorio separado) |

## Arquitectura y entrenamiento

La información disponible no describe en detalle la arquitectura interna ni el entrenamiento del modelo. Se sabe que proviene de una fusión realizada con mergekit sobre el modelo Nexesenex/Llama_3.x_70b_Nemotron-L3.3_abliterated_fusion_v2, que a su vez combina la familia Llama 3.x con el modelo Nemotron de NVIDIA en su variante L3.3, con una modificación de tipo "abliteration" que elimina la dirección de rechazo en los pesos. El número de parámetros es de 70.553.706.560, coherente con un modelo denso de 70 B.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, la aplicación de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se detallan las características específicas del modelo base Nemotron L3.3 en esta información. La cuantización realizada por mradermacher emplea versiones estáticas de llama.cpp con tensores cuantizados y ofrece cuantizaciones ponderadas con imatrix en un repositorio separado.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en los metadatos del Hub).
- Hereda las capacidades del modelo base Llama 3.x y Nemotron, pero no se documentan explícitamente en la información disponible.
- Razonamiento y matemáticas: no hay datos específicos publicados en esta información.
- Generación de código: no hay datos específicos en la información disponible.
- Tool calling / function calling: no se documenta en la información disponible.
- Agentes y razonamiento multi-paso: no se documenta en la información disponible.
- Multilingüe: limitado al inglés según los metadatos.
- Ventajas de la abliteration: menor propensión a rechazar peticiones por motivos de seguridad, con el consiguiente aumento de la utilidad en tareas creativas o de rol, a costa de perder capas de alineamiento.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Generación de texto creativo en inglés en local: con Q4_K_M (42,6 GB) o Q5_K_M (50 GB) el modelo corre en una o dos GPU de gama alta, ideal para escritura asistida, roleplay y generación long-form sin restricciones de alineamiento.
- Experimentación con modelos abliterated para investigación: permite estudiar cómo afecta la eliminación de la dirección de rechazo a las capacidades de razonamiento y creatividad frente al modelo original de Llama 3.x / Nemotron.
- Evaluación comparativa de mezclas (merges): útil para investigadores que analizan el impacto de mergekit sobre el rendimiento en inglés, comparando este merge con los modelos origen.
- Servicio de chat en inglés autoalojado: mediante llama.cpp o servidor GGUF local (por ejemplo, llama.cpp server) se puede exponer una API compatible con OpenAI para aplicaciones internas en inglés.
- Herramientas de asistencia en documentación técnica en inglés: con Q6_K o Q8_0 si hay VRAM suficiente, para tareas de redacción y expansión de documentación técnica.
- Generación de código en inglés en entornos sin restricciones de contenido: aunque no hay datos de benchmarks, el tamaño de 70 B sugiere capacidad razonable en tareas de programación, siempre que se valide su calidad frente al base Llama 3.x.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 26,5 GB en Q2_K hasta 75,1 GB en Q8_0; el punto dulce de calidad/tamaño suele estar en Q4_K_M (42,6 GB) y Q5_K_M (50 GB).
- GPU recomendadas: una NVIDIA A100 80 GB o H100 80 GB permite cargar Q5 y Q8 completos; dos RTX 4090 (24 GB cada una) permiten Q3_K_L o IQ4_XS con tensor paralelo o descarga de capas (offload).
- GPU de consumo: una RTX 4090 (24 GB) no permite cargar el modelo completo; se requiere offload a RAM o system RAM de al menos 32-64 GB para Q2_K/Q3_K_S; una RTX 3090 (24 GB) está en el mismo caso.
- Opciones de despliegue: llama.cpp, KoboldCpp, LM Studio, Ollama (con GGUF importado), text-generation-webui, TGI no soporta GGUF de llama.cpp (se necesitaría el formato original en safetensors, no incluido en este repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; en modelos densos de 70 B en GGUF, el throughput en una sola A100 con Q4_K_M suele rondar 170-300 tokens por segundo en prompt y 15-30 tokens por segundo en generación, pero estos datos no están verificados para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3.x 70B (Meta) | 70 B | no disponible en esta ficha | referencia base | Llama 3 Licence | oficial en Meta y HF |
| Nemotron L3.3 (NVIDIA) | no disponible | no disponible | no disponible | no disponible | oficial en NVIDIA/HF |
| Este merge abliterated | 70,5 B | no disponible | sin benchmarks | no disponible | solo GGUF en mradermacher |
| Llama 3.x 70B Instruct | 70 B | 128k (según versión 3.1) | base de referencia | Llama 3 Licence | oficial en HF |

Las diferencias principales son la ausencia de benchmarks propios, la etiqueta de abliterated y la restricción a inglés y formato GGUF. No hay datos públicos de rendimiento de este merge.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de la dirección de rechazo puede incrementar la probabilidad de generar contenido perjudicial o inadecuado; debe auditadse antes de cualquier uso en producción.
- Alucinación: como modelo de 70 B sin benchmarks ni entrenamiento específico de RLHF documentado, el riesgo de alucinación es relevante, y más aún tras la fusión y la abliteration.
- Licencia no disponible: no se declara licencia en el repo ni en los metadatos; no está claro si se hereda la licencia de Meta Llama 3 sobre el modelo base. No debe asumirse uso comercial libre sin verificar con el autor.
- Idiomas limitados al inglés: el uso en castellano no está soportado por el modelo base declarado.
- Longitud de contexto no documentada: aunque Llama 3.x puede soportar contextos de 8k a 128k según versión, esta ficha no confirma la ventana efectiva del merge; el usuario debe validar con el modelo base.
- No existe documentation técnica sobre composición de datos ni metodología del merge.
- Repositorio de 481,3 GB: la descarga y almacenamiento pueden ser problemáticos; conviene descargar solo el archivo cuantizado deseado.
- Calidad incierta: al ser un merge experimental y no publicar benchmarks, no hay garantía de que mantenga las capacidades del Llama 3.x original o de Nemotron L3.3.
- Sin soporte de tool calling documentado, lo desaconseja para pipelines de agentes sin validación previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.x_70b_Nemotron-L3.3_abliterated_fusion_v2-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.x_70b_Nemotron-L3.3_abliterated_fusion_v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama_3.x_70b_Nemotron-L3.3_abliterated_fusion_v2-i1-GGUF
- Página de descargas resumida: https://hf.tst.eu/model#Llama_3.x_70b_Nemotron-L3.3_abliterated_fusion_v2-GGUF
- Guía de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de soporte: https://www.nethype.de/
