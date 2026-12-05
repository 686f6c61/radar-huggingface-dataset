# houlahoula/houla-ludwig-88-2b-GGUF

## Resumen

houla-ludwig-88-2b es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-2B, publicado por el usuario houlahoula en formato GGUF. El modelo está especializado en generar texto en francés sobre el grupo punk francés Ludwig von 88: escribe letras originales en el estilo de la banda y responde preguntas sobre su historia. No se trata de un modelo de propósito general, sino de un derivado temático de nicho.

El ajuste se realizó con destilación a partir de un profesor externo (mistral-small-latest, vía API de Mistral) y se exportó como GGUF autónomo en cuantización Q4_K_M. El checkpoint de referencia para el estudiante es unsloth/Qwen3.5-2B-GGUF en Q4_K_M. El modelo cuenta con aproximadamente 1.880 millones de parámetros y un tamaño de repositorio de 1,3 GB.

La relevancia de esta ficha es limitada: se trata de un artefacto experimental de un autor individual, sin licencia declarada, sin benchmarks publicados y con cero descargas en el momento de la consulta. Resulta útil como ejemplo de pipeline de destilación LoRA sobre modelos pequeños orientados a un dominio cultural concreto, pero no como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B); ajuste fino con LoRA |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo GGUF) |
| Idiomas soportados | frances (fr) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo); el adaptador LoRA se infiere sobre safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA orientado a un corpus de preguntas y respuestas en francés sobre el grupo Ludwig von 88, incluyendo la generación de letras originales en el estilo de la banda. El proceso de entrenamiento empleó destilación: un profesor externo, mistral-small-latest servido mediante la API de Mistral, generó las respuestas de referencia que el estudiante aprendió a imitar.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, la configuración de LoRA (rango, alpha, módulos objetivo) ni si hubo fases de RLHF o DPO. La exportación se realizó como GGUF autónomo de solo texto en cuantización Q4_K_M, tomando como referencia el GGUF del estudiante de unsloth. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, modos de razonamiento) más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto en francés centrada en el grupo Ludwig von 88.
- Escritura de letras originales en el estilo de la banda (el autor indica que las letras generadas son originales).
- Respuesta a preguntas sobre la historia del grupo.
- Conversación de un solo turno o multi-turno básica (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del francés.
- No se documenta visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Generación de letras de estilo punk: el modelo puede producir letras originales en el registro de Ludwig von 88 a partir de una premisa o temática dada, gracias al ajuste LoRA sobre el corpus del grupo.
- Consulta histórica sobre la banda: responder preguntas sobre discografía, integrantes o trayectoria, con la advertencia de que un modelo de 2B puede equivocarse en datos factuales.
- Prototipado de chatbots temáticos: servir como base para una demo conversacional de nicho musical en francés, desplegable con llama.cpp u Ollama por su tamaño reducido.
- Experimentación con pipelines de destilación: sirve como ejemplo reproducible de ajuste LoRA con profesor API sobre un modelo pequeño y exportación a GGUF.
- Fines educativos y de investigación sobre estilos musicales: generar textos de ejemplo para análisis estilístico o talleres sobre la escena punk francesa.
- Pruebas de despliegue en hardware modesto: al ser un GGUF Q4_K_M de 1,3 GB, permite validar flujos de inferencia local en equipos de gama baja.
- Generación creativa asistida: borradores de letras para proyectos musicales personales que busquen una estética punk francesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se reportan resultados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para el archivo Q4_K_M, más overhead de contexto; en la práctica, entre 2 y 3 GB de memoria total según la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); también cabe en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna de gama media o superior.
- Opciones de despliegue: llama.cpp (el autor documenta `llama cli -m houla-ludwig-88-2b-Q4_K_M.gguf`), Ollama, y otros runners compatibles con GGUF. vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera inferencia en tiempo real en GPU consumer y velocidad moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| houla-ludwig-88-2b | ~1,88 B | no disponible | no disponible | Ajuste temático en francés sobre Ludwig von 88 | GGUF en HF, 0 descargas |
| Qwen/Qwen3.5-2B (base) | ~1,88 B | no disponible | no disponible | Modelo generalista multilingüe | HF |
| unsloth/Qwen3.5-2B-GGUF | ~1,88 B | no disponible | no disponible | GGUF del base para inferencia local | HF |
| mistral-small-latest | no disponible | no disponible | propietaria (API) | Profesor generalista usado en la destilación | API de Mistral |

La comparación relevante es con el propio modelo base Qwen3.5-2B: el ajuste LoRA restringe el comportamiento al dominio temático y al francés, a cambio de perder generalidad. Frente a mistral-small-latest, el modelo destilado es mucho más pequeño y especializado, pero hereda sus limitaciones de tamaño.

## Limitaciones y advertencias

- Riesgo de alucinación factual elevado: la model card advierte explícitamente que un modelo pequeño puede equivocarse en datos sobre la historia del grupo y recomienda verificar.
- Sesgo de dominio: el ajuste LoRA sobre un corpus muy específico puede degradar la calidad fuera del tema Ludwig von 88.
- Idioma: solo se declara francés; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin benchmarks: no hay evidencia publicada de calidad ni de regresiones frente al modelo base.
- Contexto no documentado: se desconoce la ventana máxima efectiva tras el ajuste.
- Madurez: cero descargas y cero likes en el momento de la consulta; no hay validación comunitaria.
- Contenido temático: las letras generadas pueden abordar temáticas propias del punk (provocación, crítica social); requiere revisión antes de publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/houlahoula/houla-ludwig-88-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF de referencia del estudiante: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Profesor (API): https://mistral.ai/
