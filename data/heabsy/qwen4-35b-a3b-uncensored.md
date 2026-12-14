# heabsy/Qwen4-35B-A3B-Uncensored

## Resumen

heabsy/Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) orientado a tareas de razonamiento, generacion de codigo, tool calling y contexto largo. Lo desarrolla el usuario heabsy y se distribuye en Hugging Face bajo acceso restringido (gated), con una licencia propia denominada heabsy-model-license. El modelo conserva la arquitectura MoE del base, con 35B de parametros nominales y aproximadamente 3B activos por token, y una ventana de contexto larga.

La particularidad de esta variante es que ha sido sometida a un proceso de "abliteration" (eliminacion de rechazos) para reducir las negativas del modelo ante solicitudes sensibles, de ahi la etiqueta "uncensored". El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto), aunque la informacion disponible no detalla el componente de vision. El repositorio ocupa 123,4 GB y los metadatos del Hub reportan 56.823.261.843 parametros totales en los pesos, una cifra superior a los 35B nominales que sugiere posible duplicacion o expansion de pesos en el checkpoint.

Es relevante ahora porque combina un modelo MoE eficiente en inferencia (pocos parametros activos) con capacidades de razonamiento y tool calling, y porque las variantes "uncensored" son demandadas para investigacion en seguridad, red-teaming y despliegues donde se requiere menor filtrado. Sin embargo, el acceso gated y la licencia personalizada limitan su adopcion directa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo qwen4_moe, transformer |
| Parametros totales | 35B nominales (56.823.261.843 en metadatos del Hub) |
| Parametros activos | ~3B (segun la nomenclatura A3B) |
| Longitud de contexto | Larga (etiqueta long-context; valor exacto no disponible) |
| Tipos de cuantizacion | No disponible (safetensors en el repo; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | heabsy-model-license (licencia "other", acceso gated) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 35B de parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de representacion de un modelo de 35B. La etiqueta qwen4_moe y el pipeline image-text-to-text indican que el modelo base incorpora un componente multimodal de entrada, aunque la informacion proporcionada no especifica la arquitectura del encoder visual ni la composicion exacta del dataset de entrenamiento.

Sobre el base se ha aplicado un ajuste fino con abliteration, una tecnica que identifica y modifica las direcciones de activacion asociadas a los rechazos para reducir la tasa de negativas del modelo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con etiquetas think para modos de razonamiento explicito.
- Generacion de codigo y matematicas, segun las etiquetas reasoning y tool-calling.
- Soporte de tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues (etiqueta multilingual; ingles como idioma principal).
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Ventana de contexto larga (etiqueta long-context).
- Comportamiento "uncensored" / abliterated: menor tasa de rechazos ante solicitudes sensibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana extendida y su soporte multilingue, reduciendo la necesidad de truncar historiales.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo con razonamiento explicito.
- Agentes autonomos: su capacidad de razonamiento multi-paso y tool calling permite orquestar tareas encadenadas (busqueda, ejecucion de herramientas, sintesis) con un coste de inferencia bajo gracias a los ~3B parametros activos.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Investigacion en seguridad y red-teaming: la variante abliterated es util para estudiar comportamientos del modelo sin filtros y evaluar riesgos de modelos base.
- Prototipado rapido en entornos con recursos limitados: al activar solo ~3B parametros, puede desplegarse en GPU de gama media para experimentacion.
- Asistencia en matematicas y razonamiento tecnico: el modo de razonamiento con etiquetas think permite resolver problemas paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 35B totales en FP16 se requeririan ~70 GB, y con cuantizacion de 4 bits en torno a 18-20 GB (estimacion orientativa, no confirmada).
- GPU recomendadas: no disponible en la informacion; por tamano, A100/H100 para precision completa y RTX 4090 o similar para cuantizacion 4 bits.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) con cuantizacion de 4 bits, aunque no confirmado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no confirmados en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heabsy/Qwen4-35B-A3B-Uncensored | 35B (MoE, ~3B activos) | Largo (no disponible) | heabsy-model-license | Gated |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE, ~3B activos) | Largo (no disponible) | No disponible | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para despliegues sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion.
- La licencia heabsy-model-license es personalizada y el acceso es gated; es necesario revisar los terminos antes de cualquier uso comercial.
- El modelo base Qwen/Qwen4-35B-A3B no esta documentado en la informacion disponible, por lo que se desconocen sus limitaciones de contexto e idioma exactas.
- Los metadatos reportan 56.823.261.843 parametros frente a los 35B nominales, lo que puede indicar duplicacion de pesos o expansion del checkpoint; conviene verificar el checkpoint antes de produccion.
- No hay benchmarks publicados que permitan validar el rendimiento tras el ajuste fino.
- El soporte multilingue esta declarado pero no se especifican los idiomas cubiertos ni su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
