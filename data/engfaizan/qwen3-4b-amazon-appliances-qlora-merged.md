# EngFaizan/qwen3-4b-amazon-appliances-qlora-merged

## Resumen

Groundwork es un adaptador QLoRA fusionado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, entrenado por Faizan Siddique (EngFaizan) para generar descripciones de producto en inglés para catálogos de electrodomésticos. El modelo recibe atributos estructurados (marca, número de modelo, material, dimensiones, características) y produce texto de catálogo legible manteniendo las especificaciones de la entrada.

El adaptador se ha entrenado con supervisión fina sobre un subconjunto curado de descripciones de electrodomésticos extraídas de Amazon Reviews 2023: de 94.327 listados iniciales se filtraron 3.155 ejemplos válidos. La relevancia de este modelo radica en su enfoque vertical: no pretende ser un asistente generalista, sino un generador especializado con verificación numérica y de atributos, con un caso de estudio que reporta un 97,5% de cumplimiento (308 de 316 salidas) en un conjunto de prueba retenido.

El repositorio publicado contiene los pesos fusionados en formato safetensors con un tamaño aproximado de 8,1 GB y 321 descargas registradas en el momento de la consulta. La licencia no está declarada en la información disponible, por lo que debe verificarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3-4B-Instruct-2507, con adaptador LoRA fusionado |
| Parámetros totales | No disponible (modelo base Qwen3-4B; parámetros exactos no verificados) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se entrenó con cuantización 4-bit NF4 con doble cuantización; los pesos publicados están en safetensors sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-4B-Instruct-2507 de arquitectura transformer decoder-only densa, sobre el que se ha aplicado un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05, fusionado posteriormente con los pesos base para publicar el modelo combinado. El entrenamiento se realizó con QLoRA: el modelo base se cuantizó a 4-bit NF4 con doble cuantización y se entrenó en FP16 con optimizador Paged AdamW de 8 bits, learning rate de 1,5e-4, warmup de 16 pasos, 2 épocas, batch size 4 por dispositivo y 4 pasos de acumulación de gradientes. La selección del checkpoint se hizo por menor pérdida de validación, con semilla aleatoria 42.

Los datos de entrenamiento provienen de Amazon Reviews 2023, concretamente de la categoría de electrodomésticos. El pipeline de curación filtró 94.327 listados hasta 3.155 ejemplos mediante controles de longitud, solapamiento con atributos del producto, consistencia numérica y copia excesiva, y generó particiones de entrenamiento, validación y prueba. El entrenamiento es supervisado (SFT) sin evidencia de RLHF ni DPO en la documentación disponible.

## Capacidades

- Generación de descripciones de producto en inglés a partir de atributos estructurados (marca, modelo, material, dimensiones, características).
- Mantenimiento de especificaciones numéricas durante la generación, con métricas de grounding numérico y de palabras en la evaluación del proyecto.
- Conformidad con el formato de chat del modelo base Qwen3-4B-Instruct-2507, con prompt formatter específico en el repositorio de código.
- Capacidad conversacional heredada del modelo base, aunque el ajuste está orientado a una tarea concreta.
- Generación en modo greedy y modo chat con plantilla del base.
- No se documentan capacidades de tool calling, agentes, visión, audio o modo thinking en la información disponible.

## Casos de uso

- Generación de fichas de catálogo para electrodomésticos: el modelo recibe un registro estructurado con atributos del producto y produce texto de catálogo listo para revisión, reduciendo el trabajo editorial manual en catálogos grandes.
- Actualización masiva de descripciones existentes: al preservar las especificaciones de la entrada, es adecuado para regenerar descripciones obsoletas de catálogos heredados manteniendo dimensiones y números de modelo.
- Población de catálogos de marketplaces: permite convertir datos tabulares de inventario en texto comercial coherente para escaparates de e-commerce.
- Asistente de redacción en flujos de contenido asistido: un editor introduce los atributos del producto y el modelo propone borradores que luego se revisan con verificación basada en reglas externa al modelo.
- Enriquecimiento de descripciones para SEO y fichas técnicas: con el formato de prompt del repositorio se pueden generar variantes de texto a partir de los mismos atributos para distintas secciones del catálogo.
- Evaluación y control de calidad de catálogos: las métricas de grounding numérico y de palabras del proyecto permiten usar el modelo en pipelines que comprueban si una descripción respeta los datos de origen.
- Prototipado de aplicaciones de contenido en Python: la carga con PEFT y transformers es directa, por lo que encaja en notebooks y scripts de validación rápida antes de integrarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El proyecto reporta una evaluación propia sobre 316 productos retenidos con generación greedy, midiendo grounding de palabras, grounding numérico, ratio de copia, ROUGE-L y longitud de descripción, junto con una comparación contra el modelo base sin adaptador. El caso de estudio indica que 308 de 316 salidas (97,5%) cumplieron el criterio de corrección del proyecto, con 8 fallos.

| Métrica | Resultado | Contexto |
|---|---|---|
| Cumplimiento del criterio de corrección del proyecto | 308/316 (97,5%) | Conjunto de prueba retenido de electrodomésticos |
| Fallos | 8 | Mismo conjunto |
| Grounding de palabras / grounding numérico / ratio de copia / ROUGE-L / longitud | Reportados por el notebook de evaluación, sin valores publicados en la información disponible | Mismo conjunto |
| Comparación con el modelo base sin adaptador | Incluida en el notebook, valores no publicados en la información disponible | Mismo conjunto |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con pesos safetensors de 8,1 GB en el repositorio y un modelo base de 4B, la inferencia en FP16 se sitúa en torno a los 8-9 GB de VRAM como referencia, y en cuantización GGUF de 4 bits puede bajar a unos 3-4 GB. Estas cifras son orientativas y no proceden de datos publicados del autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, GPUs de gama alta profesional (A100, H100) o consumer de gama alta (RTX 4090, RTX 3090, 4080) son adecuadas; GPUs con 8 GB o menos pueden requerir cuantización del modelo fusionado o usar el adaptador sobre el base cuantizado.
- Cabe en consumer GPU: previsiblemente en RTX 3090/4090 en FP16 y en GPUs de 8 GB con cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: carga con `transformers` y `peft` (`PeftModel.from_pretrained`), según el ejemplo de la model card. No se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible; el formato safetensors permitiría convertirlo a GGUF, pero no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Groundwork (este modelo) | Base Qwen3-4B (exacto no disponible) | No disponible | Inglés | No disponible | Generación de descripciones de electrodomésticos |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B (familia Qwen3-4B) | No disponible | Multilingüe | No disponible en esta ficha | Asistente generalista |
| Qwen/Qwen3-4B | ~4B (familia Qwen3-4B) | No disponible | Multilingüe | No disponible en esta ficha | Modelo base de la familia |

No se dispone de información sobre alternativas específicamente entrenadas para generación de descripciones de producto con QLoRA en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el adaptador puede introducir detalles no soportados por la entrada o modificar números; para producción se requiere un paso de verificación basado en reglas y revisión humana, que en el proyecto de referencia corre fuera del modelo.
- El rendimiento en otras categorías de producto y en otros idiomas no está verificado; el entrenamiento y las métricas se limitan a electrodomésticos en inglés.
- La licencia no está declarada en la información disponible: antes de cualquier uso comercial debe consultarse con el autor o revisarse la licencia del modelo base.
- El conjunto de evaluación es pequeño (316 productos) y propio del proyecto, por lo que la cifra de 97,5% no debe extrapolarse sin validación adicional.
- Riesgo de alucinación en dimensiones, unidades, números de pieza y afirmaciones de compatibilidad si no se aplica revisión posterior.
- No se documentan sesgos específicos, pero al entrenarse sobre datos de Amazon puede heredar sesgos de catálogo y vocabulario comercial de esa fuente.
- El uso de la etiqueta `peft` en el repositorio y la presencia de pesos fusionados en safetensors requieren confirmar el formato de carga exacto antes de integrar en pipelines de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/EngFaizan/qwen3-4b-amazon-appliances-qlora-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/EngFaizan/amazon-appliances-descriptions-clean
- Dataset original Amazon Reviews 2023: https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023
- Caso de estudio Groundwork: https://faizansiddique.dev/work/groundwork
- Código fuente: https://github.com/faizan-siddique193/product-description-llm
- Notebook de evaluación: https://github.com/faizan-siddique193/product-description-llm/blob/main/packages/ml/notebooks/evaluate_qwen3_qlora.ipynb
- Notebook de curación de datos: https://github.com/faizan-siddique193/product-description-llm/blob/main/packages/ml/notebooks/load_dataset.ipynb
- Notebook de entrenamiento: https://github.com/faizan-siddique193/product-description-llm/blob/main/packages/ml/notebooks/train_qwen3_qlora.ipynb
- Portfolio del autor: https://faizansiddique.dev/
