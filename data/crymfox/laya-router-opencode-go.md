# crymfox/laya-router-opencode-go

## Resumen

laya-router-opencode-go es un modelo de clasificación y enrutamiento desarrollado por el usuario crymfox (vinculado al proyecto Laya, un motor de decisión local alojado en GitHub). No genera texto: su única tarea es recibir un prompt de usuario y seleccionar, entre un catálogo fijo de 15 modelos de OpenCode Go, cuál debería responder a esa petición. Las etiquetas de entrenamiento incorporan criterios de coste y política de cuota, de modo que el modelo aprende a optimizar la elección no solo por calidad, sino también por eficiencia económica.

Técnicamente es un fine-tune completo del checkpoint multilingual de Laya, cuyo encoder es jhu-clsp/mmBERT-base (familia ModernBERT, 322M parámetros, licencia MIT). El modelo resultante tiene 321.908.998 parámetros y se distribuye en safetensors (1,3 GB de repositorio) bajo licencia Apache 2.0. El entrenamiento se realizó el 3 de diciembre de 2026 sobre 2×T4 gratuitas de Kaggle con la herramienta laya-train, función de pérdida RLCD y 24 épocas.

Su relevancia radica en que el enrutamiento se ejecuta en el dispositivo, sin servicio alojado, lo que permite integrar selección de modelos en pipelines locales. Con una precisión de elección de 0,7904 en el conjunto de validación (167 filas) frente a 0,1138 del checkpoint base, demuestra que un modelo de 322M puede aprender una política de enrutamiento K-way útil sobre 15 opciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parámetros totales | 321.908.998 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingüe (heredado del checkpoint Laya multilingual; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de convaiinnovations/laya-multilingual (revisión d271d5625fc09acfb6e28398584275fdbec9134f, 2 de diciembre de 2026), cuyos pesos coinciden con la subcarpeta `multilingual` del repositorio convaiinnovations/laya. El encoder subyacente es jhu-clsp/mmBERT-base, un ModernBERT de 322M parámetros bajo licencia MIT. Sobre esta base se realizó un fine-tune completo, no un ajuste de adaptadores, orientado a una tarea de clasificación K-way: dado un prompt, emitir una de 15 etiquetas correspondientes a los modelos del catálogo OpenCode Go.

El entrenamiento se ejecutó el 3 de diciembre de 2026 en 2×T4 gratuitas de Kaggle con la herramienta laya-train, empleando pérdida RLCD (Reinforcement Learning from Contrastive Data) durante 24 épocas. El conjunto de datos de profesor consta de 552 filas repartidas en 23 categorías, con descripciones de modelos redactadas con enfoque en capacidades ("capability-first"). Las definiciones de etiqueta incorporan explícitamente políticas de coste y cuota, lo que convierte la tarea en una decisión conjunta de calidad y economía. No se documentan innovaciones como decodificación especulativa o atención lineal; la innovación principal es el propio planteamiento de enrutamiento local con política de coste embebida.

## Capacidades

- Clasificación K-way: selecciona uno de 15 modelos del catálogo OpenCode Go para un prompt dado.
- Enrutamiento con conciencia de coste: las etiquetas incorporan política de coste y cuota, por lo que la elección pondera eficiencia además de capacidad.
- Multilingüe: hereda el comportamiento multilingüe del checkpoint Laya multilingual y del encoder mmBERT.
- Ejecución en dispositivo: el enrutamiento se realiza localmente, sin depender de un servicio alojado.
- Integración por API HTTP: se sirve mediante el servidor HTTP de Laya con el endpoint `/v1/systemone`.
- No genera texto, no soporta tool calling, no realiza razonamiento multi-paso ni tiene modo thinking, visión o audio: es exclusivamente un clasificador de enrutamiento.

## Casos de uso

- Enrutamiento de peticiones en una pasarela LLM local: dado un prompt, el modelo devuelve el identificador del modelo OpenCode Go más adecuado, y la pasarela redirige la llamada. Es adecuado porque la inferencia del router (322M) es órdenes de magnitud más barata que la del modelo final.
- Control de costes en producción: al incorporar coste y cuota en las etiquetas, el router evita enviar peticiones triviales a modelos caros y reserva los modelos de mayor capacidad para tareas que los requieren.
- Asistente de desarrollo integrado en IDE: el router decide si una consulta de código debe ir a un modelo de razonamiento fuerte o a uno rápido y barato, reduciendo latencia percibida en consultas simples.
- Despliegue air-gapped o con requisitos de privacidad: al ejecutarse en dispositivo, el prompt no necesita salir a un servicio de terceros para la fase de selección, lo que facilita cumplimiento en entornos restringidos.
- Evaluación y ajuste de políticas de enrutamiento: el repositorio incluye `questions.json` con la pregunta de entrenamiento, lo que permite reproducir el bucle de evaluación descrito en `routing/README.md` del repositorio Laya.
- Enrutamiento multilingüe: al heredar el encoder mmBERT, puede clasificar prompts en varios idiomas y dirigirlos al modelo del catálogo con mejor cobertura lingüística.
- Prototipado rápido de selección de modelos: con 1,3 GB de repositorio y safetensors, se puede cargar en una GPU consumer para experimentar con políticas de enrutamiento antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

| Evaluación | Resultado | Referencia |
|---|---|---|
| Precisión de elección, held-out 167 filas | 0,7904 | Base: 0,1138; aleatorio: 0,067 |
| ECE (calibración), held-out 167 filas | 0,1103 | no disponible |
| Verificación en vivo, 29 prompts contra la política del profesor | 89,7 % (26/29) | Base: 3,4 % |
| Diversidad de selección en vivo | 12 modelos distintos elegidos, sin colapso | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con la naturaleza del modelo: no es un modelo generativo y esas métricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 321.908.998 parámetros en fp32 serían aproximadamente 1,3 GB de pesos, y en fp16 unos 0,65 GB, más overhead de activaciones y contexto.
- GPU recomendadas: el entrenamiento se realizó en 2×T4, por lo que una única T4 es suficiente para inferencia; también cabe en RTX 3090, RTX 4090 y superiores.
- GPU consumer: sí, cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM libre, incluidas GTX 1660, RTX 3060 y similares.
- Opciones de despliegue: servidor HTTP de Laya (endpoint `/v1/systemone`), con variable de entorno `LAYA_EXTRA_MODELS={"router":"/models/router"}`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-router-opencode-go | 321.908.998 | Enrutamiento K-way sobre 15 modelos | no disponible | Apache 2.0 | Hugging Face (1 descarga, 0 likes) |
| convaiinnovations/laya-multilingual (base) | no disponible | Decisión local multilingüe | no disponible | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base (encoder) | 322M | Codificación multilingüe general | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, salvo la comparación directa base vs. fine-tune recogida en la sección de benchmarks (0,1138 vs. 0,7904 en precisión de elección).

## Limitaciones y advertencias

- Modelo altamente especializado: solo sirve para enrutar entre los 15 modelos del catálogo OpenCode Go; fuera de ese catálogo o de esa tarea su salida no tiene sentido.
- Catálogo y política acoplados: si el catálogo de modelos, sus precios o las cuotas cambian, el modelo queda desactualizado y requiere reentrenamiento.
- Conjunto de entrenamiento pequeño: 552 filas y 23 categorías; la precisión held-out de 0,7904 deja un margen de error del 21 % que puede ser problemático en producción.
- Calibración moderada: ECE de 0,1103 indica que las probabilidades de salida no están perfectamente calibradas; no conviene usarlas como umbrales estrictos sin recalibración.
- Riesgo de colapso hacia modelos populares: aunque la verificación en vivo muestra 12 modelos distintos, con solo 29 prompts la evidencia de diversidad es limitada.
- Idiomas: aunque se describe como multilingüe, no se detalla la lista de idiomas soportados ni su rendimiento por idioma.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Laya multilingual no especifica licencia en la información disponible, lo que convierte en incierta la cadena de licencias para uso comercial.
- Sin benchmarks estándar: no hay métricas de MMLU, HumanEval o similares, por lo que la comparación con alternativas de enrutamiento es difícil.
- Madurez: 1 descarga y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crymfox/laya-router-opencode-go
- Modelo base Laya multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio Laya: https://huggingface.co/convaiinnovations/laya
- Encoder mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Proyecto Laya en GitHub: https://github.com/NandhaKishorM/laya
