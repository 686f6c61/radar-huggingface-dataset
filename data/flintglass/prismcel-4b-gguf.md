# flintglass/PrismCEL-4B-GGUF

## Resumen

PrismCEL-4B-GGUF es la cuantización standalone en formato GGUF (Q4_K_M) de PrismCEL-4B, un modelo especializado en generación de expresiones Common Expression Language (CEL) para políticas de admisión de Kubernetes y casos de seguridad. Lo desarrolla el usuario flintglass y parte del modelo base Qwen/Qwen3.5-4B, sobre el que se ha realizado un ajuste fino orientado a una tarea muy concreta: producir CEL válido y seguro en dominios de políticas de admisión.

El modelo resuelve un problema muy específico: los LLM generalistas fallan con frecuencia al generar CEL sintácticamente correcto y semánticamente seguro para admission controllers de Kubernetes. Según la model card, el checkpoint BF16 ajustado alcanza un 88,20 % de Pass@1 en el conjunto de evaluación hard_test (n=500), frente al 16,80 % del Qwen3.5-4B base, lo que supone una mejora de +71,40 puntos. La versión GGUF facilita su despliegue local con llama.cpp u Ollama.

Con 4.205.751.296 parámetros y un repositorio de 2,7 GB, es un modelo de tamaño medio, licencia Apache 2.0 y soporte únicamente en inglés, pensado para integración en pipelines de validación de políticas y no como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles específicos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base PrismCEL-4B está en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo PrismCEL-4B-Q4_K_M.gguf, 2,55 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización Q4_K_M de PrismCEL-4B, que a su vez es un ajuste fino de Qwen/Qwen3.5-4B. No se dispone de detalles sobre la arquitectura interna más allá de su procedencia del transformer Qwen3.5-4B. La cuantización Q4_K_M es una cuantización de 4 bits con mezcla de precisión (algunas capas en mayor precisión), habitual en el ecosistema llama.cpp por su buen equilibrio entre tamaño y calidad.

El entrenamiento se realizó sobre el dataset flintglass/PrismCEL-Hard-Corpus, compuesto por dominios sintéticos de seguridad y políticas de admisión estrictamente disjuntos respecto al conjunto de evaluación. La model card indica que las métricas se midieron sobre el checkpoint BF16 fusionado antes de la cuantización, en el conjunto hard_test (n=500). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de expresiones Common Expression Language (CEL) para políticas de admisión de Kubernetes.
- Producción de CEL válido sintácticamente (99,20 % de validez en hard_test según la model card).
- Generación de CEL seguro y null-safe en dominios de seguridad y políticas.
- Razonamiento orientado a casos de uso de seguridad y cumplimiento en clústeres Kubernetes.
- Generación de texto conversacional en inglés (tag conversational).
- Compatible con endpoints de tipo OpenAI (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Generación de políticas de admisión de Kubernetes: el modelo produce expresiones CEL para validar recursos en admission controllers, aprovechando su entrenamiento específico en dominios de seguridad y políticas.
- Validación de seguridad en pipelines CI/CD: integrado como paso de generación o revisión de políticas CEL antes de aplicar manifiestos en producción.
- Asistencia a desarrolladores de plataforma: ayuda a escribir reglas null-safe para validar campos opcionales en objetos Kubernetes, reduciendo errores de acceso a campos nulos.
- Auditoría y remediación de políticas existentes: el modelo puede generar variantes seguras de expresiones CEL que fallen en casos límite.
- Despliegue local en entornos air-gapped: al ser un GGUF de 2,55 GB ejecutable con llama.cpp u Ollama, puede correr en máquinas sin acceso a internet, relevante en entornos de seguridad.
- Prototipado rápido de reglas de cumplimiento: permite iterar sobre políticas CEL en inglés con baja latencia en hardware consumer.
- Educación y formación en CEL: como herramienta de ejemplo para mostrar patrones seguros de expresiones en talleres de Kubernetes.

## Benchmarks y rendimiento

Métricas del conjunto hard_test (n=500) medidas sobre el checkpoint BF16 fusionado antes de la cuantización, según la model card:

| Modelo | All-12 Pass@1 | Valid CEL | Visible 6/6 | Hidden 6/6 | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismCEL-4B (Merged BF16) | 88,20 % | 99,20 % | 95,40 % | 88,80 % | 130,4 |
| Qwen/Qwen3.5-4B (Base) | 16,80 % | 66,80 % | 21,40 % | 19,00 % | 161,8 |
| Qwen3.8-27B | 90,00 % | 97,60 % | 93,60 % | 90,00 % | 161,3 |
| Gemma-4-31B-IT | 88,80 % | 95,80 % | 91,60 % | 89,00 % | 198,3 |
| DeepSeek-V3.2 | 88,80 % | 99,20 % | 92,60 % | 88,80 % | 173,0 |
| GPT-OSS-120B | 75,60 % | 82,80 % | 79,40 % | 75,60 % | 373,4 |
| Qwen3.6-35B-A3B | 71,80 % | 95,00 % | 78,00 % | 72,40 % | 161,0 |

Nota de la model card: las métricas se midieron sobre dominios sintéticos de seguridad y políticas estrictamente disjuntos del conjunto de entrenamiento. No se han publicado métricas específicas de la versión cuantizada Q4_K_M; las cifras corresponden al checkpoint BF16 previo a la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M (archivo de 2,55 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, entre otras.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; la model card menciona endpoints_compatible.
- Latencia y throughput estimados: no disponibles. El promedio de tokens generados en hard_test fue de 130,4 tokens por respuesta, lo que da una idea del volumen típico de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea CEL (All-12 Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismCEL-4B-GGUF | 4,2 B | No disponible | 88,20 % (BF16) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4 B (aprox.) | No disponible | 16,80 % | No disponible en la información | Hugging Face |
| Qwen3.8-27B | 27 B (aprox.) | No disponible | 90,00 % | No disponible en la información | No disponible |
| Gemma-4-31B-IT | 31 B (aprox.) | No disponible | 88,80 % | No disponible en la información | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 88,80 % | No disponible en la información | No disponible |

La comparativa se limita a los datos de la model card; no se dispone de información de contexto, licencia ni disponibilidad de los modelos alternativos en la información proporcionada. Destaca que PrismCEL-4B logra un rendimiento cercano a modelos de 27-31 B y a DeepSeek-V3.2 con solo 4,2 B de parámetros, gracias a la especialización.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado solo en inglés y en dominios sintéticos de seguridad, su comportamiento fuera de ese ámbito es incierto.
- Riesgo de alucinación: como todo LLM, puede generar CEL plausible pero incorrecto; la validez del 99,20 % en hard_test no garantiza corrección en dominios no vistos.
- Limitaciones de contexto o idioma: soporte únicamente en inglés; longitud de contexto no documentada, lo que impide planificar casos con prompts largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales no detalladas en esta ficha; conviene revisar la licencia del modelo base.
- Caveat de cuantización: las métricas publicadas corresponden al checkpoint BF16, no al GGUF Q4_K_M; la cuantización puede degradar ligeramente el rendimiento.
- Caveat de evaluación: las métricas se midieron sobre dominios sintéticos disjuntos; el rendimiento en políticas CEL reales de producción puede diferir.
- Modelo muy especializado: no es adecuado como asistente generalista; su utilidad está acotada a generación de CEL y tareas relacionadas con políticas de Kubernetes.
- Sin datos de descargas ni likes en el momento de la consulta (0 y 0), lo que indica un modelo recién publicado y sin validación comunitaria amplia.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismCEL-4B-GGUF
- Modelo base PrismCEL-4B (BF16): https://huggingface.co/flintglass/PrismCEL-4B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
