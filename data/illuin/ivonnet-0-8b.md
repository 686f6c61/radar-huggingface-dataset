# illuin/Ivonnet-0.8B

## Resumen

Ivonnet-0.8B es un modelo de decisión tipado (typed decision model) desarrollado por Illuin Technology, un fine-tune de Qwen/Qwen3.5-0.8B orientado a clasificación y toma de decisiones estructurada. A diferencia de un modelo generativo convencional, no produce texto libre: recibe un estado (texto o JSON, opcionalmente con imágenes) y una o varias preguntas de tipo opción múltiple o sí/no, y devuelve en una sola pasada forward una probabilidad calibrada para cada opción. Esto lo convierte en una pieza de infraestructura para pipelines documentales, no en un chatbot.

El modelo se ha destilado a partir de IVE-4B, del mismo autor, con el objetivo de igualar sus probabilidades sobre las opciones manteniendo un tamaño reducido. Con 852.985.920 parámetros totales (lenguaje más codificador visual) y aproximadamente 1,7 GB en bf16, está pensado para desplegarse en una sola GPU con latencias de decenas de milisegundos por pregunta de texto.

Su relevancia actual radica en dos factores: por un lado, ocupa el segundo puesto entre 10 modelos de hasta 1B en los benchmarks de visión del Decision Index (índice 47,6), y por otro presenta un error de calibración esperado (ECE) del 2,3%, el cuarto más bajo de 73 modelos de hasta 1B. Es decir, sus probabilidades son utilizables directamente para enrutado, triaje o umbrales de confianza sin recalibración posterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5: 24 capas (6 de atención completa, 18 Gated DeltaNet), codificador visual, readout de decisión de 255 códigos |
| Parámetros totales | 852.985.920 (modelo de lenguaje y codificador visual) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens por fila de pregunta; hasta 4 imágenes por petición en evaluación, con tope de 1,6 MP por imagen |
| Tipos de cuantización | no disponible (los pesos publicados son bf16; el repo ocupa 1,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería pytorch, con código personalizado) |

## Arquitectura y entrenamiento

Ivonnet-0.8B hereda la arquitectura Qwen3.5, un transformer híbrido de 24 capas en el que solo 6 usan atención completa y las 18 restantes emplean Gated DeltaNet, un mecanismo de atención lineal recurrente que reduce el coste computacional en secuencias largas. Incorpora además un codificador visual que permite adjuntar imágenes al estado. La cabeza de salida no es un vocabulario generativo: el estado oculto final en la posición de generación pasa por un readout lineal sobre 255 códigos de respuesta de un solo token (A a Z, luego AA, AB, etc.), y los logits de las opciones de la pregunta se normalizan para obtener probabilidades.

El entrenamiento se basa en destilación desde IVE-4B: el modelo pequeño se ajusta para reproducir las probabilidades que el modelo grande asigna a cada opción, en lugar de aprender de etiquetas duras. El modelo base es Qwen/Qwen3.5-0.8B en la revisión `2fc06364715b967f1860aea9cf38778875588b17`. La temperatura de calibración ajustada es 1,4467 y se aplica a la salida. El número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de decisión tipada: preguntas `choice` con entre 2 y 255 opciones con nombre, y preguntas `noul` (sí/no), con una probabilidad calibrada por opción.
- Modo `score` (niveles ordenados) soportado por el código pero no evaluado en el leaderboard.
- Entrada multimodal: estado en texto o JSON, con hasta 4 imágenes por petición en evaluación (rutas, bytes, objetos PIL o URLs `data:`).
- Lectura en una sola pasada forward sin generación de texto, lo que elimina el riesgo de divagación y reduce la latencia.
- Protocolo de servicio `/v1/systemone` (texto) y `/v1/decisions` (visión) mediante `python -m decision_model.server`.
- Instrucción de sistema que trata el contenido del estado como datos y no como instrucciones, orientada a mitigar inyección de prompt en documentos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes multi-paso y modo thinking: no disponibles; el modelo se ejecuta con thinking desactivado por diseño.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta `choice` con equipos como opciones (facturación, soporte técnico, ventas), devolviendo una distribución de probabilidad que permite enrutar automáticamente y derivar a revisión humana los casos con confianza baja.
- Clasificación de documentos escaneados: combinando el estado textual con imágenes de facturas o formularios, puede decidir el tipo de documento o si requiere revisión, con el límite de 1,6 MP por imagen y 4 imágenes por petición.
- Extracción de señales de bloqueo en atención al cliente: una pregunta `noul` como "¿el cliente está bloqueado?" sobre el historial de conversación permite activar flujos de escalado con una probabilidad calibrada en lugar de una respuesta binaria opaca.
- Moderación y policy checks: evaluar contenido frente a un conjunto de políticas nombradas como opciones, usando el ECE del 2,3% para fijar umbrales de auto-aprobación y auto-rechazo con garantías estadísticas razonables.
- Enrutado en pipelines RAG: decidir a qué índice o colección debe dirigirse una consulta antes de recuperar, con latencia de 38 ms por pregunta de texto en una GPU, lo que permite encadenarlo en serie sin dominar el coste total.
- Verificación de calidad en pipelines de datos: puntuar pares pregunta-respuesta o fragmentos de documento con opciones ordenadas (modo `score`) para filtrar por calidad antes de indexar.
- Automatización de back-office con JSON: pasar un objeto JSON estructurado como estado y obtener decisiones sobre campos concretos, integrándolo como servicio HTTP en flujos existentes.

## Benchmarks y rendimiento

Resultados publicados en el leaderboard público Jev Decision Index, edición 0.4.1 (datos del 21 de noviembre de 2026). El índice solo contabiliza tareas privadas; las públicas se listan como referencia.

| Decision Index 0.4.1 | Ivonnet-0.8B | Valen-Decision 1.5 0.8B | d3-lite |
|---|---:|---:|---:|
| Índice de visión | 47,6 | **49,3** | 42,1 |
| Visión, benchmarks públicos | 55,8 | **58,9** | 47,9 |
| Visión, benchmarks privados | 39,5 | **39,7** | 36,3 |
| Índice de texto | 26,6 | **27,6** | 26,2 |
| Texto, benchmarks públicos | 41,3 | **54,7** | 36,9 |
| Texto, privados, mismas habilidades | 35,8 | **39,7** | 34,8 |
| Texto, privados, dominios nuevos | 9,0 | 6,3 | **9,3** |
| Error de calibración (ECE) | **2,3%** | 5,9% | 9,4% |

Entre modelos de hasta 1B, Ivonnet-0.8B ocupa el puesto 2 de 10 en visión y el 14 de 73 en el índice de texto, y tiene el cuarto ECE más bajo de 73 modelos. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB en bf16 para los pesos; el consumo total en inferencia debe sumar activaciones y caché, no cuantificado en la información disponible.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria para bf16; el modelo está pensado para una sola GPU. Modelos concretos como A100, H100 o RTX 4090 no se especifican en la documentación, pero por tamaño cabe holgadamente en GPUs de consumo con 8 GB o más.
- Cabe en GPU de consumo: sí, dado el tamaño de pesos de 1,7 GB, aunque no se detallan modelos validados.
- Opciones de despliegue: servidor propio incluido en el paquete (`python -m decision_model.server`), con endpoints `/v1/systemone` y `/v1/decisions`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo requiere código personalizado (`custom-code`) y no es un modelo generativo estándar.
- Dependencias: Python ≥ 3.10, PyTorch con CUDA, `transformers>=5.7,<6` (probado con 5.7.0, 5.13.1 y 5.22.1) y `flash-linear-attention` 0.5.2; sin esta última, las capas Gated DeltaNet usan un fallback de PyTorch mucho más lento.
- Latencia: 38 ms por pregunta de texto en una GPU (modelo no especificado en la documentación). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice visión | Índice texto | ECE | Licencia |
|---|---:|---|---:|---:|---:|---|
| Ivonnet-0.8B | 0,85 B | 32.768 tokens por pregunta | 47,6 | 26,6 | **2,3%** | apache-2.0 |
| Valen-Decision 1.5 0.8B | 0,8 B | no disponible | **49,3** | **27,6** | 5,9% | no disponible |
| d3-lite | no disponible | no disponible | 42,1 | 26,2 | 9,4% | no disponible |
| IVE-4B (modelo profesor) | 4 B (aproximado) | no disponible | no disponible | no disponible | no disponible | no disponible |

Ivonnet-0.8B destaca frente a sus competidores directos por la calibración (2,3% frente a 5,9% y 9,4%) y por el rendimiento en dominios nuevos de texto (9,0 frente a 6,3 de Valen, aunque por debajo del 9,3 de d3-lite). Valen-Decision 1.5 0.8B supera a Ivonnet en los índices agregados de visión y texto. IVE-4B es el modelo profesor del que se destila, con mayor tamaño pero sin resultados publicados en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni conversación; solo devuelve probabilidades sobre opciones predefinidas. No sirve para tareas de generación, resumen o diálogo abierto.
- El modo `score` (niveles ordenados) está implementado pero no evaluado; su fiabilidad en producción no está validada.
- El rendimiento en dominios nuevos de texto es bajo en términos absolutos (9,0 sobre el índice), lo que sugiere poca generalización fuera de las habilidades entrenadas.
- El límite de 4 imágenes por petición y 1,6 MP por imagen en evaluación puede ser insuficiente para documentos de muchas páginas o imágenes de alta resolución.
- La ventana de 32.768 tokens por fila de pregunta limita el tamaño del estado en documentos muy largos.
- Riesgo de inyección de prompt: aunque el template de sistema indica tratar el estado como datos, no hay garantía formal de que el modelo ignore instrucciones embebidas en el contenido.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento uniforme fuera del inglés.
- Licencia apache-2.0, permisiva para uso comercial, pero el modelo depende de código personalizado (`decision_model`) cuyo mantenimiento y compatibilidad con futuras versiones de `transformers` no están garantizados.
- Requiere `flash-linear-attention` 0.5.2 para un rendimiento adecuado; sin ella, la latencia se degrada sustancialmente por el fallback en PyTorch.
- El ECE del 2,3% está medido en los benchmarks del Decision Index; puede degradarse en distribuciones de datos distintas de las evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/illuin/Ivonnet-0.8B
- Blog de lanzamiento: https://huggingface.co/blog/QuentinJG/ive-release
- Modelo profesor IVE-4B: https://huggingface.co/illuin/IVE-4B
- Leaderboard Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Repositorio Decision Index: https://github.com/apolinario/decision-index
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
