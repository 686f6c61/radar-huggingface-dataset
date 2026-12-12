# mradermacher/ai-manager-GGUF

## Resumen

ai-manager-GGUF es un conjunto de cuantizaciones estáticas en formato GGUF del modelo imonetizeitbd/ai-manager, publicadas por mradermacher, un conocido mantenedor de cuantizaciones para la comunidad de inferencia local. El modelo base es un fine-tuning de la familia Gemma con aproximadamente 3.880 millones de parámetros (3,88B), orientado a conversación y a tareas de cribado o filtrado (screening), según las etiquetas de la model card. No se trata de un modelo original, sino de una redistribución optimizada para su uso con llama.cpp, Ollama y otros runners compatibles con GGUF.

La relevancia de esta ficha reside en que permite ejecutar el modelo en hardware de consumo: la cuantización Q4_K_M ocupa 2,6 GB y la Q8_0 4,2 GB, lo que lo sitúa al alcance de GPUs con 6-8 GB de VRAM o incluso de CPU con RAM suficiente. El repositorio incluye además dos ficheros mmproj (Q8_0 y f16), lo que indica que el modelo base incorpora capacidad multimodal de visión, aunque la model card no detalla su funcionamiento.

La información disponible es limitada: la model card del cuantizador es genérica y no incluye datos sobre el entrenamiento del modelo base, benchmarks ni detalles de arquitectura más allá de la etiqueta Gemma. Esta ficha refleja fielmente esa escasez y marca como "no disponible" todo aquello que no se puede verificar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma (fine-tuning del modelo base imonetizeitbd/ai-manager) |
| Parametros totales | 3.880.263.168 (3,88B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | inglés (en) y bengalí (bn) |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en transformers/safetensors |
| Tamano del repo | 37,4 GB (incluye todas las cuantizaciones) |
| Cuantizacion mas pequena | Q2_K, 1,8 GB |
| Cuantizacion recomendada | Q4_K_M, 2,6 GB (marcada como "fast, recommended") |
| Cuantizacion de maxima calidad | Q8_0, 4,2 GB; f16, 7,9 GB |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de la familia Gemma, un transformer decoder-only con normalización RMSNorm y atención multi-cabeza, según la convención habitual de esta familia; la model card no aporta detalles adicionales sobre capas, dimensiones ocultas ni número de cabezas. El fine-tuning fue realizado por imonetizeitbd, presumiblemente con la librería Unsloth (etiqueta "unsloth" en los tags), aunque no se documenta el dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La contribución de mradermacher es exclusivamente la cuantización: convierte los pesos del modelo base a formato GGUF mediante herramientas de conversión (convert_type: hf) y genera una batería de cuantizaciones estáticas con la versión 2 del cuantizador. No se han generado cuantizaciones ponderadas por imatrix, según indica el propio autor. La presencia de ficheros mmproj sugiere que el modelo base conserva la torre de visión de Gemma, pero no hay confirmación documentada de ello ni de cómo se activa en inferencia.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y "screening", lo que sugiere un uso orientado a diálogo y filtrado de contenido.
- Capacidad multimodal potencial: la inclusión de ficheros mmproj-Q8_0 y mmproj-f16 indica soporte de visión en el modelo base, aunque no se documenta su alcance.
- Multilingüismo limitado: inglés y bengalí declarados; no hay evidencia de soporte de castellano.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Fine-tuning específico: el nombre "ai-manager" y la etiqueta "screening" apuntan a un ajuste para tareas de gestión o cribado, sin más detalle.

## Casos de uso

- Asistente conversacional local en inglés o bengalí: con 2,6 GB en Q4_K_M, el modelo cabe en una GPU de 6 GB o en CPU, lo que permite desplegar un chatbot de escritorio sin conexión para usuarios de esos idiomas.
- Filtrado y cribado de contenido (screening): la etiqueta "screening" del modelo base sugiere su uso para clasificar o descartar textos en pipelines de moderación, aprovechando su tamaño reducido para procesar lotes en CPU.
- Prototipado rápido de aplicaciones de chat: al estar disponible en Ollama y llama.cpp, se puede integrar en un prototipo en minutos con `ollama run` o la API de llama.cpp, sin necesidad de infraestructura GPU dedicada.
- Experimentación con modelos Gemma fine-tuneados: investigadores que quieran comparar variantes ajustadas de Gemma pueden usar estas cuantizaciones para evaluar el comportamiento del fine-tuning con bajo coste de hardware.
- Inferencia en dispositivos de borde: la cuantización Q2_K (1,8 GB) permite ejecutar el modelo en dispositivos con 4 GB de RAM, útil para demos en Raspberry Pi o portátiles antiguos.
- Evaluación de capacidades multimodales: si se confirma el soporte de visión mediante los ficheros mmproj, se podría usar para tareas de descripción de imágenes en local, aunque requiere verificación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador no incluye métricas de MMLU, HumanEval, GSM8K ni similares, y la model card del modelo base no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,8 GB
  - Q3_K_M: ~2,2 GB
  - Q4_K_M: ~2,6 GB (recomendada por el autor)
  - Q5_K_M: ~2,9 GB
  - Q6_K: ~3,3 GB
  - Q8_0: ~4,2 GB
  - f16: ~7,9 GB
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M con contexto moderado (RTX 3060, RTX 4060, RTX 2060); para Q8_0 se recomienda 8 GB o más (RTX 3070, RTX 4060 Ti, RTX 4070).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 con GPUs de 8 GB; f16 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta "ollama" en los tags), y cualquier runner compatible con GGUF; también es posible usar el modelo base en transformers con safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ai-manager-GGUF (este) | 3,88B | no disponible | Gemma | GGUF | Fine-tuning de Gemma para conversación/screening; inglés y bengalí |
| Gemma 2B (original) | 2B | 8K (típico) | Gemma | safetensors, GGUF | Modelo base de Google; referencia de la familia, sin fine-tuning específico |
| Qwen3-30B-A3B-abliterated-GGUF | 30B (3B activos) | no disponible | Apache 2.0 (Qwen) | GGUF | Alternativa MoE de mayor tamaño del mismo cuantizador; no comparable en VRAM |
| Modelos de ~4B de la familia Llama 3.2 | 3B | 128K | Llama 3.2 | safetensors, GGUF | Alternativa multilingüe más documentada, con benchmarks públicos |

La comparación es aproximada: no hay datos de rendimiento del modelo base que permitan una comparación cuantitativa con Gemma 2B o Llama 3.2 3B. La ventaja principal de este modelo es su especialización declarada en conversación y screening, y su disponibilidad en cuantizaciones muy ligeras; la desventaja es la ausencia de benchmarks y de documentación del fine-tuning.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tuning de Gemma sin model card detallada, se heredan los sesgos del modelo base y del dataset de ajuste, que no se describe.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks, no se puede estimar su fiabilidad en tareas de razonamiento o datos factuales.
- Limitaciones de contexto e idioma: solo se declaran inglés y bengalí; no hay soporte documentado de castellano. La longitud de contexto no se especifica.
- Restricciones de licencia: la licencia Gemma impone términos de uso de Google (incluidas restricciones de uso comercial y obligaciones de atribución); es necesario revisar los términos completos antes de un despliegue en producción.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y el repositorio se creó en diciembre de 2026; no hay evidencia de validación por la comunidad. El nombre del modelo base ("ai-manager") y la etiqueta "screening" no están respaldados por documentación técnica.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S pueden degradar notablemente la calidad; el autor recomienda Q4_K_M o superior.
- Sin cuantizaciones imatrix: el autor indica que no las ha generado, por lo que no se dispone de cuantizaciones ponderadas de mayor calidad por tamaño.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ai-manager-GGUF
- Modelo base: https://huggingface.co/imonetizeitbd/ai-manager
- Página de descargas del cuantizador: https://hf.tst.eu/model#ai-manager-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil de GitHub del cuantizador: https://github.com/mradermacher
