# hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF

## Resumen

hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF es una cuantización en formato GGUF de Qwen3-4B-Thinking-2507, el modelo de 4.022 millones de parámetros de la familia Qwen3 de Alibaba, en su variante "Thinking" de la actualización de julio de 2025. El autor, hletrd, aplica un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) para reducir las negativas del modelo a peticiones consideradas sensibles, y publica el resultado en cuantizaciones GGUF compatibles con llama.cpp.

El interés práctico reside en dos factores: por un lado, ofrece un modelo de razonamiento de 4B en un formato que cabe en hardware de consumo (el repositorio ocupa 20,6 GB e incluye varias cuantizaciones); por otro, la variante "uncensored" interesa a desarrolladores que necesitan evaluar el comportamiento del modelo sin filtros de seguridad en entornos controlados, como investigación sobre alineación o generación de contenido creativo sin restricciones. Los idiomas declarados son inglés, chino y coreano.

Es relevante ahora porque Qwen3-4B-Thinking-2507 es uno de los modelos pequeños con modo de razonamiento más eficientes de 2025, y las cuantizaciones GGUF con técnicas como imatrix permiten desplegarlo en GPUs consumer con calidad cercana al modelo original. La licencia Apache 2.0 facilita su uso comercial, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con modo de razonamiento (etiquetas think), derivado de Qwen3 |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha del repo (el modelo base Qwen3-4B-Thinking-2507 declara 262.144 tokens en su model card original, dato no verificado aquí) |
| Tipos de cuantizacion | GGUF con imatrix; cuantizaciones múltiples (los tipos exactos Q4_K_M, Q8_0, etc. no están listados en la información proporcionada) |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamaño total 20,6 GB, 11.234 descargas, 0 likes, creado el 19 de diciembre de 2026, actualizado el 29 de diciembre de 2026. Acceso restringido (gated).

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del checkpoint Qwen/Qwen3-4B-Thinking-2507, un transformer denso de 4.022 millones de parámetros de la familia Qwen3. La variante "Thinking-2507" corresponde a la actualización de la línea de razonamiento de Qwen3, entrenada para generar cadenas de pensamiento antes de la respuesta mediante etiquetas think. El detalle completo de la arquitectura (número de capas, heads, dimensiones) no está disponible en la información proporcionada, aunque el paper referenciado (arXiv:2505.09388) describe la familia Qwen3.

Sobre el proceso de abliteration aplicado por hletrd: no se documentan en la información disponible los detalles del método (por ejemplo, si se usó una dirección de rechazo calculada con pares de prompts, o técnica de Orthogonalization), ni si hubo fine-tuning posterior. La cuantización utiliza imatrix (matriz de importancia) para mejorar la calidad de los pesos cuantizados. No hay datos sobre composición del dataset de entrenamiento, RLHF, DPO ni número de tokens de entrenamiento en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, chino y coreano.
- Razonamiento en modo "thinking": el modelo genera cadenas de pensamiento antes de responder (etiquetas think), lo que mejora tareas de matemáticas, lógica y código.
- Resolución de problemas matemáticos y de razonamiento multi-paso (característica de la línea Thinking).
- Generación y depuración de código.
- Soporte de tool calling y function calling (heredado de Qwen3; no verificado en la ficha del repo).
- Capacidades de agente y razonamiento multi-paso.
- Comportamiento sin filtros de rechazo (variante "uncensored" derivada de abliteration), lo que cambia la respuesta ante peticiones sensibles.
- Formato GGUF compatible con llama.cpp, endpoints compatibles con la API de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo "uncensored" permite estudiar cómo afecta la abliteration al comportamiento de rechazo y a la calidad del razonamiento, comparando respuestas con el Qwen3-4B-Thinking-2507 original en entornos de laboratorio controlados.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas sensibles (violencia, terror, conflicto) donde los filtros de un modelo alineado interrumpirían la generación, siempre que el uso cumpla la legalidad aplicable.
- Razonamiento local en hardware de consumo: con GGUF y llama.cpp, el modelo se ejecuta en portátiles o GPUs con 8-16 GB de VRAM, útil para prototipos de razonamiento matemático o de código sin depender de la nube.
- Despliegue on-premise con privacidad: al ejecutarse localmente vía llama.cpp u Ollama, los datos no salen de la infraestructura, adecuado para entornos con requisitos de confidencialidad.
- Asistente de código y matemáticas en pipelines locales: la variante Thinking produce cadenas de razonamiento útiles para depuración de código y problemas algebraicos, integrable en scripts CLI o servidores de inferencia GGUF.
- Evaluación de cuantizaciones: útil como referencia para medir la degradación de calidad entre cuantizaciones GGUF (Q4, Q8, etc.) con imatrix frente al modelo en fp16, en tareas de razonamiento.
- Chat conversacional multilingüe (en/zh/ko) en local: atención al cliente o asistentes internos en entornos donde esos tres idiomas cubren la necesidad y no se requiere conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni otros. El modelo base Qwen/Qwen3-4B-Thinking-2507 tiene resultados publicados por Alibaba en su model card, pero no se proporcionan en esta búsqueda y no se deben asumir aquí.

## Requisitos de hardware

- VRAM estimada: el checkpoint original de ~4,02B parámetros ocupa ~8 GB en fp16. En GGUF con cuantizaciones típicas Q4_K_M el peso ronda los 2,5–2,8 GB; Q8_0 ronda los 4,5 GB. Los tamaños exactos por cuantización no están listados en la información disponible, pero el repo ocupa 20,6 GB en total (incluye varias cuantizaciones).
- GPU recomendadas: cualquier GPU con 6–8 GB de VRAM para cuantizaciones Q4/Q5; 8–12 GB para Q8. Funciona en RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090. En GPUs de datacenter (A100, H100) es innecesaria tanta VRAM, pero son compatibles.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con 6 GB o más para cuantizaciones bajas; 8 GB para cuantizaciones de mayor calidad.
- Despliegue: llama.cpp (formato nativo), Ollama, LM Studio, llama-cpp-python, servidores GGUF compatibles. No aplica vLLM ni TGI para GGUF (vLLM soporta GGUF de forma experimental).
- Latencia y throughput: no disponibles en la información proporcionada. El tag "endpoints_compatible" sugiere disponibilidad vía Inference Endpoints de Hugging Face.
- CPU: puede ejecutarse en CPU con llama.cpp, aunque la latencia será alta para un modelo de 4B con Thinking; no hay cifras disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF | ~4,02B | no disponible | Apache 2.0 | GGUF, repo gated | Abliterated, 3 idiomas, sin filtros de rechazo |
| Qwen/Qwen3-4B-Thinking-2507 | ~4,02B | 262.144 (según model card del base, no verificado aquí) | Apache 2.0 | safetensors y GGUF oficiales | Versión original alineada; benchmarks publicados por Alibaba |
| DeepSeek-R1-Distill-Qwen-1.5B o 7B | 1,5B / 7B | 32.768 (típico) | MIT / Apache 2.0 | safetensors, GGUF de la comunidad | Razonamiento destilado; el 7B requiere más VRAM |
| Llama-3.2-3B-Instruct | ~3,2B | 128.000 | Llama Community License | safetensors, GGUF | No tiene modo thinking nativo; licencia más restrictiva |

Nota: los datos de contexto y licencia de los modelos comparables provienen de conocimiento general y no de la información proporcionada en esta búsqueda; consúltese cada model card oficial.

## Limitaciones y advertencias

- La abliteration puede degradar la calidad del razonamiento y aumentar la tasa de incoherencias o alucinaciones, especialmente en tareas que requieren matices éticos o rechazo justificado. No hay benchmarks en la información proporcionada para cuantificar el efecto.
- Riesgo de alucinación presente, como en cualquier modelo de 4B; el modo "thinking" no elimina este riesgo.
- Acceso restringido (gated): hay que aceptar condiciones en Hugging Face antes de descargar; no se detalla el contenido de esas condiciones.
- El alcance de la licencia Apache 2.0 heredada del modelo base persiste, pero el comportamiento "uncensored" es responsabilidad del usuario; el uso debe cumplir la legislación aplicable (contenido sensible, menores, seguridad, difamación, etc.).
- Idiomas limitados a inglés, chino y coreano; el castellano no está declarado como soportado, por lo que la calidad en español puede degradarse.
- La longitud de contexto no está documentada en la ficha del repo; la cuantización con imatrix puede alterar ligeramente el comportamiento respecto al modelo original.
- No se documentan la técnica de abliteration exacta ni si se aplicó fine-tuning posterior, lo que dificulta auditar el proceso.
- Repositorio con 0 likes y creado recientemente (diciembre de 2026): madurez y soporte de la comunidad no verificados.
- Los tamaños por cuantización y las cifras de latencia no están disponibles; conviene validar el rendimiento antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper Qwen3 (referenciado en los tags): https://arxiv.org/abs/2505.09388
- llama.cpp (motor compatible con GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (opción de despliegue): https://ollama.com
