# mazzacash/egoscan-metabolismo-1.5b

## Resumen

Egoscan-metabolismo-1.5b es un modelo de lenguaje conversacional publicado por el usuario mazzacash en Hugging Face. Se distribuye principalmente en formato GGUF, lo que lo orienta a inferencia local con llama.cpp y herramientas compatibles, y cuenta con 1.543.714.304 parámetros según los pesos en safetensors del repositorio. El nombre sugiere una especialización temática en metabolismo, aunque la model card no documenta el proceso de entrenamiento ni el corpus utilizado.

La información pública disponible es muy escasa: la model card se limita a la declaración de licencia Apache 2.0, sin datos sobre arquitectura, contexto, idiomas o benchmarks. El repositorio tiene 2,0 GB y apenas 20 descargas, lo que indica un proyecto de nicho y sin validación comunitaria significativa.

Por su tamaño y licencia permisiva, el modelo es relevante únicamente como base experimental para despliegue local en hardware de consumo, no como alternativa validada a modelos de referencia. Cualquier evaluación de calidad debe realizarse por cuenta del usuario antes de considerarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no hay indicios de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos en formato GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (tamano del repo: 2,0 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. Por el número de parámetros (aproximadamente 1,5 mil millones) y el tag `conversational`, es plausible que se trate de un transformer decoder-only ajustado para diálogo, pero no hay confirmación en la model card. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

El único dato técnico verificable es el recuento de parámetros en safetensors y la presencia de pesos GGUF, lo que sugiere que el autor preparó el modelo para inferencia cuantizada en CPU o GPU de gama baja. No hay información sobre innovaciones técnicas, tokenizador, vocabulario o estrategias de atención.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica un ajuste orientado a diálogo multi-turno, sin detalles sobre calidad o formato de prompt.
- Especialización temática probable en metabolismo, inferida únicamente del nombre del modelo; no confirmada por la model card.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede desplegarse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Tool calling y function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: al ser un modelo de 1,5B en GGUF, puede ejecutarse en un portátil para validar flujos de diálogo antes de migrar a un modelo mayor.
- Experimentación académica sobre dominio sanitario: el nombre sugiere uso en consultas relacionadas con metabolismo, pero requiere evaluación previa con un conjunto de validación propio.
- Despliegue en entornos con recursos limitados: su tamaño permite inferencia en CPU o en GPU de consumo, útil para demos offline.
- Base para fine-tuning específico: la licencia Apache 2.0 permite adaptarlo con datasets propios de nutrición o endocrinología.
- Generación de texto asistida en aplicaciones de escritorio: integrable mediante llama.cpp u Ollama para tareas de redacción breve.
- Evaluación comparativa de modelos pequeños: sirve como punto de referencia en pruebas internas de latencia y calidad frente a otros modelos de 1-2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en cuantización de 4 bits, unos 2 GB en 8 bits y alrededor de 3 GB en FP16 para los 1,54B parámetros.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090 y A100 son suficientes, aunque las de gama alta estarán infrautilizadas.
- GPU de consumo: sí, cabe holgadamente en GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de Hugging Face por el tag `endpoints_compatible`; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles; en un modelo de este tamaño se espera un throughput alto en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| egoscan-metabolismo-1.5b | 1,54B | no disponible | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, múltiples formatos |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, GGUF y safetensors |

La comparación se limita a parámetros, contexto y licencia: no hay datos de rendimiento del modelo de mazzacash que permitan contrastar calidad frente a estas alternativas, que sí cuentan con evaluaciones públicas.

## Limitaciones y advertencias

- Ausencia total de documentación sobre entrenamiento, datos y evaluación; no es posible estimar sesgos ni fiabilidad.
- Riesgo elevado de alucinación en dominio sanitario, especialmente si se usa para consultas de metabolismo sin validación profesional.
- Contexto e idiomas desconocidos; no se puede garantizar un rendimiento aceptable en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad sobre la calidad y seguridad de las respuestas.
- Proyecto con 20 descargas y sin likes: no hay evidencia de uso comunitario ni de mantenimiento activo.
- No debe emplearse en producción sin una evaluación propia con datos representativos del caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mazzacash/egoscan-metabolismo-1.5b
