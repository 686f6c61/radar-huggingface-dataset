# hirundo-io/Qwen3.5-0.8B-hardened

## Resumen

Qwen3.5-0.8B-hardened es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, publicado por hirundo-io, cuyo objetivo declarado es el endurecimiento de seguridad frente a ataques de prompt injection y la eliminación de comportamientos no deseados mediante técnicas de *behavioral unlearning*. El modelo conserva la modalidad image-text-to-text del original (procesa imagen y texto de entrada y genera texto) y mantiene la licencia Apache 2.0 del modelo base.

Se trata de un modelo de 852.985.920 parámetros (aproximadamente 0,85 mil millones), lo que lo sitúa en la gama ultraligera, apta para despliegue en hardware de consumo y entornos con latencia estricta. El repositorio ocupa 1,7 GB en formato safetensors y es compatible con la librería transformers y con endpoints compatibles.

Su relevancia actual radica en la creciente demanda de modelos pequeños que puedan desplegarse en el borde (edge) con garantías de robustez frente a manipulación de instrucciones. No obstante, la información pública disponible es muy limitada: no se detallan idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks, y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text); detalles internos no disponibles |
| Parametros totales | 852.985.920 (aproximadamente 0,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5 orientado a tareas image-text-to-text. El ajuste realizado por hirundo-io se enmarca en técnicas de *behavioral unlearning*, es decir, la eliminación selectiva de comportamientos indeseados del modelo base, combinada con un endurecimiento explícito frente a prompt injection. Los tags del repositorio confirman estas dos líneas de trabajo: `behavioral-unlearning` y `prompt-injection` junto con `security-hardening`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas adicionales introducidas en el ajuste. Tampoco se documenta si se modificó la ventana de contexto o el tokenizador respecto al modelo base. Cualquier afirmación sobre estos puntos sería especulativa y, por tanto, se marca como no disponible.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-0.8B.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text): acepta imágenes junto con instrucciones textuales.
- Endurecimiento frente a prompt injection: el ajuste busca resistir instrucciones maliciosas embebidas en el contexto o en las entradas.
- Eliminación de comportamientos no deseados mediante *behavioral unlearning*.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en infraestructuras de inferencia gestionadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Moderación y filtrado de entradas en aplicaciones LLM: el modelo puede emplearse como primera capa de detección de instrucciones maliciosas en prompts de usuario, aprovechando su entrenamiento específico contra prompt injection antes de reenviar la petición a un modelo mayor.
- Asistentes conversacionales en el borde (edge): con 0,85 B de parámetros y pesos safetensors de 1,7 GB, puede desplegarse en dispositivos con recursos limitados para conversaciones multi-turno de dominio acotado.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, permite extraer y resumir información de capturas, formularios escaneados o diagramas acompañados de preguntas en lenguaje natural.
- Automatización de soporte técnico de primer nivel: su tamaño reducido permite atender consultas frecuentes con baja latencia y coste por token mínimo, escalando a un modelo mayor los casos complejos.
- Entornos con requisitos de privacidad: al poder ejecutarse en hardware local, facilita el procesamiento de datos sensibles sin salir de la infraestructura propia, siempre que se valide el comportamiento del ajuste.
- Investigación en seguridad de LLM: sirve como banco de pruebas para evaluar técnicas de unlearning conductual y robustez frente a inyección de prompts en modelos de pequeña escala.
- Prototipado rápido de pipelines multimodales: su compatibilidad con transformers y endpoints permite integrarlo en pruebas de concepto antes de migrar a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 2-3 GB según longitud de contexto.
- Cuantización a 8 bits: aproximadamente 0,9-1,2 GB de VRAM para pesos.
- Cuantización a 4 bits: aproximadamente 0,5-0,7 GB de VRAM para pesos.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente en FP16; para cuantización 4 bits basta con GPUs integradas o de gama baja con 2 GB.
- Cabe en GPU de consumo: sí, en toda la gama actual, e incluso en placas con memoria unificada (Apple Silicon, iGPU con memoria compartida).
- Opciones de despliegue: transformers (librería nativa del repositorio), endpoints compatibles; vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura concreta (qwen3_5 multimodal), por lo que deben validarse.
- Latencia y throughput estimados: no disponibles. Con 0,85 B de parámetros se espera una latencia muy baja en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Enfoque de seguridad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-hardened | 0,85 B | no disponible | image-text-to-text | Apache 2.0 | Endurecido contra prompt injection y unlearning conductual |
| Qwen/Qwen3.5-0.8B (base) | 0,85 B | no disponible | image-text-to-text | Apache 2.0 | Sin endurecimiento específico documentado |
| Alternativas de ~1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, modalidad y licencia.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización de pipelines.
- Información pública muy escasa: no se documentan idiomas, contexto, dataset de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad para producción.
- Riesgo de alucinación: inherente a los modelos de 0,85 B; la capacidad de razonamiento y la fidelidad factual son limitadas en comparación con modelos de mayor tamaño.
- El endurecimiento frente a prompt injection no garantiza inmunidad: las técnicas de unlearning conductual pueden degradarse ante ataques novedosos o adaptativos; se recomienda evaluación adversarial propia.
- Posible pérdida de capacidades por el unlearning: la eliminación de comportamientos puede afectar a la utilidad general del modelo en tareas legítimas; no hay documentación sobre el equilibrio alcanzado.
- Idiomas no especificados: no puede asumirse un rendimiento multilingüe sólido sin validación previa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus derivados deben cumplir las condiciones de Qwen; conviene revisar la licencia del modelo base antes de desplegar.
- Sin datos de benchmarks ni de latencia: no es posible estimar su rendimiento real frente a alternativas sin pruebas propias.
- Fecha de creación del repositorio (2026-09-05) y actualización (2026-09-30): verificar que el artefacto corresponde a la versión evaluada, dado el bajo número de descargas (6) y ausencia de likes.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/Qwen3.5-0.8B-hardened
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
