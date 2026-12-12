# crpeco/CRP-AI-1-Mini-GGUF

## Resumen

CRP AI 1 Mini es un fine-tune de tipo LoRA del modelo multimodal thinkingmachines/Inkling-2-Mini, orientado a la lectura de documentos empresariales del Reino Unido (facturas de energía, recibos de combustible, facturas comerciales y hojas de cálculo) y a la extracción de datos de emisiones de gases de efecto invernadero mediante llamadas a herramientas. Lo desarrolla el equipo de CRP, una plataforma de contabilidad de carbono, y se distribuye en formato GGUF Q4_K_M listo para llama.cpp.

El modelo parte de la arquitectura MoE multimodal de Inkling-2-Mini, con 26.070.385.152 parámetros totales, y conserva el torreón de visión congelado del modelo base, de modo que el proyector visual original sigue funcionando. La adaptación se entrenó con Unsloth QLoRA sobre las capas de atención y los expertos enrutados, con un adaptador de rango 16 y unos 405 millones de parámetros, que después se fusionó en los pesos base y se cuantizó.

Su relevancia práctica es doble: por un lado, demuestra un flujo de trabajo reproducible de especialización de un modelo MoE multimodal para una tarea de agente documental; por otro, reduce el coste de inferencia al recortar aproximadamente un 40 % los tokens de salida (de 3.470 a 2.030 de media por documento) manteniendo la precisión del modelo base en el benchmark interno del autor. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para integrarse en el pipeline del agente de CRP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), fine-tune LoRA del base Inkling-2-Mini |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó prompts de 12k tokens y ejemplos de 19k tokens de mediana) |
| Tipos de cuantizacion | Q4_K_M (formato publicado); el adaptador se entrenó con QLoRA |
| Idiomas soportados | no disponible (orientado a documentos del Reino Unido) |
| Licencia | Apache 2.0, sujeta además a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (llama.cpp); requiere el proyector visual mmproj-F16.gguf del repo de Unsloth |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. CRP AI 1 Mini no altera esa arquitectura: entrena un adaptador LoRA de rango 16 y alpha 16 (unos 405 millones de parámetros) sobre las capas de atención y los expertos enrutados mediante Unsloth QLoRA, fusiona el adaptador en los pesos base y cuantiza el resultado a Q4_K_M. El torreón de visión permanece congelado, por lo que el proyector visual del modelo original se reutiliza sin cambios.

Los datos de entrenamiento son documentos sintéticos del Reino Unido generados por un agente: DeepSeek V4.1 Flash ejecutó cada documento a través del agente de CRP hasta tres veces y se conservó la primera ejecución que el evaluador marcó como correcta. Cada ejemplo contiene el prompt completo (un system prompt de 12k tokens, 16 definiciones de herramientas y las imágenes de las páginas) más los turnos del modelo, con una longitud mediana de 19k tokens. La función de pérdida se aplicó únicamente a los turnos del modelo, no al prompt ni a las imágenes.

## Capacidades

- Lectura de documentos escaneados o fotografiados: facturas de energía, recibos de combustible, facturas comerciales y hojas de cálculo, a partir de las imágenes de las páginas.
- Extracción estructurada de datos de emisiones de gases de efecto invernadero y registro de los mismos mediante llamadas a herramientas (16 definiciones de herramientas en el prompt de entrenamiento).
- Razonamiento de agente de varios pasos dentro del flujo del agente de CRP: interpretar el documento, decidir la herramienta adecuada y emitir la llamada.
- Generación de texto conversacional y multimodal (pipeline image-text-to-text).
- Salida más concisa que el modelo base: aproximadamente un 40 % menos de tokens de salida por documento.
- Capacidades multilingües: no disponibles en la información proporcionada; el entrenamiento se centra en documentos del Reino Unido.

## Casos de uso

- Contabilidad de carbono automatizada: el modelo recibe la imagen de una factura de energía o un recibo de combustible y emite la llamada de herramienta que registra las emisiones correspondientes en la plataforma CRP; es su caso de uso principal y para el que fue entrenado.
- Procesamiento por lotes de documentos financieros: al reducir un 40 % los tokens de salida, abarata el coste por documento en pipelines de miles de facturas, manteniendo la precisión del modelo base en el benchmark del autor.
- Agentes documentales con tool calling: sirve como referencia de cómo especializar un MoE multimodal para que emita llamadas de herramienta estructuradas en lugar de respuestas en texto libre.
- Extracción de datos de hojas de cálculo e invoices: la entrada multimodal permite leer tablas y formularios directamente desde la imagen de la página, sin OCR previo externo.
- Despliegue en local o en servidores modestos: al estar en GGUF Q4_K_M y pesar 17,5 GB en el repo, puede ejecutarse con llama.cpp en hardware de gama alta de consumo, útil para pruebas y prototipos sin depender de API.
- Base para nuevos fine-tunes de nicho: el flujo Unsloth QLoRA + fusión + cuantización GGUF documentado por el autor es replicable para otras tareas de agente documental.
- Auditoría y validación de extracciones: el modelo puede usarse para generar borradores de registros de emisiones que un humano revisa después, gracias a su salida concisa y estructurada.

## Benchmarks y rendimiento

El autor publica un benchmark interno sobre 173 documentos sintéticos del Reino Unido, evaluados por Claude sobre la respuesta final del agente:

| Modelo | Aciertos (de 173) | Tokens de salida medios por documento |
|---|---|---|
| Modelo base (Inkling-2-Mini) | 164 | 3.470 |
| CRP AI 1 Mini | 163 | 2.030 |

El propio autor señala que la diferencia de un punto está dentro del ruido entre ejecuciones, por lo que la conclusión es que el fine-tune reduce la longitud de salida sin degradar la precisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF pesa 17,5 GB en Q4_K_M; se necesitan aproximadamente 18-20 GB de VRAM para cargar los pesos, más el proyector visual mmproj-F16.gguf y el contexto (los prompts de entrenamiento llegan a 19k tokens, lo que incrementa el uso de KV cache).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para producción; en consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar los pesos en Q4_K_M, aunque el contexto largo reduce el margen.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más con cuantización Q4_K_M y contexto moderado; en 16 GB no cabe sin cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: llama.cpp (build de Unsloth, probado por el autor), Ollama y otros frontends compatibles con GGUF; requiere cargar también el proyector visual del repo de Unsloth.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark interno (173 docs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRP AI 1 Mini | 26,07B totales (MoE) | no disponible | 163/173, 2.030 tokens de salida | Apache 2.0 + política de uso de Thinking Machines | GGUF en Hugging Face |
| Inkling-2-Mini (base) | 26,07B totales (MoE) | no disponible | 164/173, 3.470 tokens de salida | Apache 2.0 | Pesos base y GGUF en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es contra su propio modelo base; no se dispone de información sobre otros modelos comparables de la misma categoría (agentes documentales multimodales especializados en contabilidad de carbono).

## Limitaciones y advertencias

- Es un modelo de nicho: entrenado exclusivamente para documentos empresariales del Reino Unido y el flujo del agente de CRP; su rendimiento fuera de ese dominio no está evaluado.
- El benchmark del autor es interno, con solo 173 documentos sintéticos y evaluación por Claude; no hay validación externa ni con datos reales.
- Riesgo de alucinación en la extracción de cifras y en la elección de herramientas, especialmente con documentos mal escaneados o formatos no vistos durante el entrenamiento.
- El torreón de visión está congelado, por lo que no se ha adaptado a dominios visuales distintos de los documentos de entrenamiento.
- Idiomas soportados no documentados; el system prompt y las herramientas están en el contexto del Reino Unido.
- Licencia Apache 2.0, pero sujeta además a la Model Acceptable Use Policy de Thinking Machines, que se aplica también a versiones modificadas; es un fine-tune independiente no afiliado ni respaldado por Thinking Machines.
- El modelo tiene cero descargas y cero likes en Hugging Face en el momento de la consulta, lo que indica poca validación por parte de la comunidad.
- Requiere descargar el proyector visual mmproj-F16.gguf desde el repo de Unsloth; sin él la parte multimodal no funciona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crpeco/CRP-AI-1-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF y proyector visual del modelo base (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
