# mertkayacs/Deem-4B

## Resumen

Deem-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por Eschatia Labs (Mert Kaya) y afinado a partir de `internlm/Intern-Decision-4B`. A diferencia de un LLM generativo convencional, está especializado en **clasificación de texto con probabilidades calibradas**: recibe un estado o situación, una pregunta y un conjunto de opciones con criterios, y devuelve una distribución de probabilidad sobre las opciones, además de permitir abstención explícita (`unknown`).

El modelo se enmarca en el proyecto JevAlt, orientado a "small decision models" para inglés, turco y alemán. Su propuesta de valor es ejecutar decisiones locales (enrutado de tickets, triaje de incidencias, clasificación de leads, detección de phishing) con un modelo pequeño que cabe en hardware de consumo, incorporando calibración conforme (conformal prediction) y resistencia a instrucciones inyectadas en el texto de entrada.

Es relevante ahora porque cubre un nicho poco atendido: modelos de decisión con salidas probabilísticas calibradas y despliegue on-device (GGUF Q4_K_M de 2,71 GB y 3,04 GB de RAM pico a 4k de contexto), en lugar de competición directa en benchmarks generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `internlm/Intern-Decision-4B`; tag `qwen3_5` en metadatos) |
| Parametros totales | 4B (según model card) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (la model card cita pruebas a 4k de contexto) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,71 GB); pesos full-precision en safetensors |
| Idiomas soportados | en, tr, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo `eschatialabs/Deem-4B-GGUF`) |

## Arquitectura y entrenamiento

La arquitectura subyacente no está detallada en la información disponible; el modelo es un fine-tune de `internlm/Intern-Decision-4B`, con metadatos que apuntan a la familia `qwen3_5` y pipeline `image-text-to-text` en Hugging Face, aunque la tarjeta lo presenta como modelo de texto para decisiones. No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

El entrenamiento se apoya en el dataset `mertkayacs/jevalt-data` (también referenciado como `eschatialabs/jevalt-data`) y en el evaluador JevOss. La innovación técnica destacable es el formato de "decision tokens" con calibración conforme: el backend de JevAlt preserva ese formato y carga la calibración correspondiente, de modo que las probabilidades de salida están calibradas (Brier score de 0,091) y el modelo puede abstenerse cuando ninguna opción es defendible. La model card reporta además una tasa de "planted instruction flips" del 14,0 %, métrica de resistencia a instrucciones inyectadas en el texto de entrada.

## Capacidades

- Clasificación de texto con probabilidades calibradas sobre opciones definidas por el usuario (choice).
- Preguntas sí/no, puntuaciones ordenadas y opción `unknown` con abstención (`abstain: true`).
- Enrutado y triaje: asignación de tickets, severidad de incidencias, clasificación de leads.
- Razonamiento opcional activable (`reasoning: on/off`), con traza de razonamiento almacenada cuando se habilita.
- Resistencia parcial a instrucciones inyectadas en el contenido analizado (14,0 % de flips frente al 36,0 % de Kev-4B).
- Multilingüe limitado a inglés, turco y alemán; la API recomienda escribir la situación, pregunta y opciones en inglés.
- Integración mediante API local (`/v1/systemone`) y despliegue en Ollama, LM Studio, Docker Hub, ModelScope y Kaggle.
- No se documentan capacidades de generación libre, código, matemáticas avanzadas, visión ni audio en la información disponible.

## Casos de uso

- **Enrutado de tickets de soporte**: se envía el texto del ticket junto con las opciones (Billing, Technical support, Sales, Account) y sus criterios; el modelo devuelve probabilidades calibradas (ejemplo registrado: Billing 94,8 %). Adecuado porque la salida probabilística permite umbralizar y escalar a revisión humana los casos de baja confianza.
- **Triaje de incidencias**: clasificación de severidad (Critical, High, Medium, Low) a partir de la descripción del incidente; el ejemplo registrado asigna Critical con 87,6 %. Útil en pipelines de alertas donde se necesita una etiqueta consistente y rápida.
- **Cualificación de leads comerciales**: asignación de etiquetas tipo Hot/Warm/Cold según el texto del lead (ejemplo: Hot 92,3 %), integrable en un CRM para priorizar colas de ventas.
- **Detección de phishing y cuarentena de correo**: clasificación de correos sospechosos con opción de cuarentena (ejemplo: Quarantine 94,3 %), con la ventaja de que el modelo mantiene resistencia parcial a instrucciones plantadas en el propio correo.
- **Validación de reglas de negocio**: comprobaciones como ventana de devolución de 14 días (ejemplo: No, 97,9 %) o verificación de datos faltantes en mensajes de clientes, donde la abstención (`unknown`, 97,6 %) evita inventar información.
- **Asistentes interactivos y juegos de decisión**: el proyecto Emberwick demuestra el uso en escenarios narrativos donde el modelo elige la siguiente acción (ejemplo: "Help with the fire", 66,0 %), aprovechando la salida probabilística para ramificar la narrativa.
- **Despliegue on-device en aplicaciones locales**: con GGUF Q4_K_M (2,71 GB) y 3,04 GB de RAM pico a 4k de contexto, puede ejecutarse en portátiles sin GPU dedicada para clasificación en tiempo real dentro de herramientas de escritorio.

## Benchmarks y rendimiento

| Metrica | Deem-4B | Kev-4B |
|---|---|---|
| Exactitud en decisiones en inglés (held-out) | 94,7 % | 84,7 % |
| Brier score | 0,091 | 0,256 |
| Planted instruction flips | 14,0 % | 36,0 % |
| Live test (4 de octubre de 2026) | 122/130 | no disponible |

Nota de la model card: el conjunto de test proviene del mismo pipeline de datos que el entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 2,71 GB en disco y 3,04 GB de RAM pico con contexto de 4k; los pesos full-precision en safetensors suman 9,4 GB de repositorio.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el build cuantizado es apto para GPU de consumo con 4-6 GB de VRAM.
- Cabe en GPU de consumo: sí, con el build GGUF Q4_K_M; para full-precision se requiere aproximadamente 8-10 GB de VRAM o más.
- Opciones de despliegue: llama.cpp (servidor JevAlt), Ollama (`ollama run mertkayacs/deem-4b`), LM Studio, Docker Hub, backend Transformers de JevAlt y API local `/v1/systemone`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deem-4B | 4B | no disponible (pruebas a 4k) | 94,7 % exactitud; Brier 0,091 | Apache-2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 84,7 % exactitud; Brier 0,256 | no disponible | referenciado en la model card |
| internlm/Intern-Decision-4B | 4B | no disponible | no disponible | no disponible | HF (modelo base) |

No se dispone de datos de otros modelos comparables de clasificación con calibración conforme en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación held-out procede del mismo pipeline de datos que el entrenamiento, por lo que la exactitud del 94,7 % puede sobreestimar el rendimiento en dominios fuera de distribución.
- La API recomienda escribir situación, pregunta y opciones en inglés; el soporte para turco y alemán está declarado pero no se aportan métricas por idioma.
- Riesgo de alucinación reducido por diseño (salida restringida a opciones y abstención), pero la calibración depende de cargar la calibración correspondiente en el backend JevAlt; usar el modelo sin ese backend puede degradar las probabilidades.
- La tasa de "planted instruction flips" del 14,0 % implica que una parte no despreciable de entradas con instrucciones inyectadas altera la decisión; no debe usarse como único filtro de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `internlm/Intern-Decision-4B`.
- No se documentan longitudes de contexto máximas ni comportamiento más allá de 4k.
- El recuento de descargas (77 en HF; 215 según la model card a 15 de octubre de 2026) y las 5 estrellas en GitHub indican un proyecto joven con validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mertkayacs/Deem-4B
- GGUF builds: https://huggingface.co/eschatialabs/Deem-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Benchmark results: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Página del proyecto Deem-4B: https://jevalt.mertkayacs.com/models/deem-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Demo Emberwick: https://emberwick.mertkayacs.com
- Ollama: https://ollama.com/mertkayacs/deem-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deem-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deem-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deem-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
- Modelo base: https://huggingface.co/internlm/Intern-Decision-4B
