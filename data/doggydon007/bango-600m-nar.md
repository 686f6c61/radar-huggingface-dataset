# doggydon007/bango-600m-nar

## Resumen

Bango-600M-NAR es un modelo de clasificación de texto desarrollado por el usuario doggydon007 que implementa un "sistema 1" de decisión no autorregresivo: recibe un estado (texto libre) y una pregunta con exactamente tres opciones, y devuelve en una única pasada forward la opción elegida junto con una distribución de probabilidad calibrada sobre las tres alternativas. No genera texto, por lo que no hay formato que parsear ni riesgo de alucinación en la salida.

El modelo parte del backbone Qwen3-0.6B (596 millones de parámetros totales) al que se le sustituye la cabeza de lenguaje por un clasificador lineal de tres vías sobre el estado oculto del último token. La adaptación se realizó con LoRA (r=32, alpha=64) sobre las proyecciones de atención y MLP, fusionada posteriormente en un checkpoint monolítico en BF16. La ventana de contexto es de 512 tokens por decisión, con el bloque de opciones protegido frente al truncado.

Su relevancia radica en el enfoque de calibración: con un ECE de 0.029 sobre 1.340 decisiones retenidas, la confianza del modelo puede usarse como señal de enrutamiento hacia revisión humana. Está publicado bajo licencia Apache-2.0 y entrenado exclusivamente con datos licenciados para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-0.6B) con cabeza de clasificación lineal de 3 vías |
| Parametros totales | 596.052.992 (596M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por decisión |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea como backbone el decoder Qwen3-0.6B, cuya cabeza de modelado de lenguaje se reemplaza por un clasificador lineal de tres clases que opera sobre el estado oculto del último token. La salida es un tensor `logits` de forma `(1, 3)`, de modo que cada decisión requiere una sola pasada forward y produce siempre exactamente tres números. La adaptación se hizo mediante LoRA (r=32, alpha=64) sobre las proyecciones de atención y MLP con el backbone congelado, y los adaptadores se fusionaron después en un único checkpoint, por lo que la inferencia no necesita PEFT ni carga de adaptadores. De los 596M de parámetros, 20,2M (3,4%) fueron entrenados.

El entrenamiento utilizó destilación con objetivos suaves (soft-target distillation): cada decisión de entrenamiento incluye una distribución de probabilidad completa sobre las tres opciones, y el modelo aprende a reproducir esa distribución en lugar de un argmax duro. Esto le permite distinguir decisiones claras de decisiones genuinamente ambiguas, lo que hace utilizable la confianza aguas abajo. Los datos proceden del dataset `tasksource/tasksource-jev-typed-decisions`, restringido a filas con licencia de uso comercial. La cabeza de decisión y los adaptadores se entrenaron con 58.368 decisiones de tres opciones (12,4M tokens) sobre un backbone congelado previamente entrenado con 292.780 ejemplos (36,3M tokens en 2 pasadas), para un total de aproximadamente 49M tokens y 351.148 ejemplos.

## Capacidades

- Clasificación de decisiones con exactamente tres opciones (A, B, C) en una sola pasada forward.
- Salida de distribución de probabilidad calibrada sobre las tres opciones, utilizable como señal de confianza.
- Enrutamiento y scoring: la probabilidad permite derivar decisiones de baja confianza a revisión humana.
- Uso en guardrails y sistemas de decisión automatizada donde se requiere salida estructurada sin generación de texto.
- Decisión no autorregresiva: no hay texto que parsear ni posibilidad de alucinación en la salida.
- Manejo de estados largos con truncado selectivo: el bloque de opciones se protege y solo se trunca el estado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es de decisión en un único paso).
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de pensamiento (thinking), visión o audio no disponibles; la capacidad diferencial es la calibración (ECE 0.029).

## Casos de uso

- Enrutamiento de tickets de soporte: dado el estado de una incidencia y una pregunta con tres posibles destinos (resolver, escalar, cerrar), el modelo elige el destino y devuelve la probabilidad; las decisiones con confianza baja se derivan a un agente humano.
- Guardrails en pipelines de IA: antes de ejecutar una acción generada por un LLM, se formula una decisión de tres opciones (permitir, bloquear, revisar) y se usa la probabilidad calibrada para decidir si se bloquea automáticamente.
- Concesión de periodos de gracia o suspensiones de cuenta: con el estado de la cuenta como texto, el modelo decide entre conceder, suspender o escalar, y la calibración permite fijar un umbral de escalado.
- Clasificación de riesgo en triaje: con una descripción del caso y tres niveles de prioridad, el modelo asigna el nivel con una distribución de probabilidad que puede auditarse.
- Scoring de candidatos en procesos de selección o moderación de contenido: dado un estado y tres categorías de acción, el modelo produce la puntuación por categoría para alimentar una cola de revisión.
- Automatización de decisiones de negocio de bajo riesgo (reembolsos, aprobaciones): el modelo actúa como filtro de primera línea y solo las decisiones ambiguas llegan a un operador, reduciendo la carga manual.
- Evaluación de calidad de decisiones en producción: al registrar la distribución de probabilidad junto con cada decisión, se puede monitorizar la deriva y detectar fuentes de datos donde el modelo pierde fiabilidad (el autor reporta variación por fuente en las 42 fuentes evaluadas).

## Benchmarks y rendimiento

Resultados medidos sobre 1.340 decisiones de tres opciones retenidas, nunca vistas en entrenamiento. Los checkpoints Laya se ejecutaron sobre los mismos ítems con el mismo embudo A/B/C.

| Modelo | Parametros | Accuracy | Macro-F1 |
|---|---|---|---|
| Bango-600M-NAR | 0.6B | 0.669 | 0.667 |
| laya-typed-decisions | 0.4B | 0.487 | 0.485 |
| laya (zero-shot) | 0.4B | 0.472 | 0.472 |
| Baseline mayoritaria | - | 0.364 | - |
| Aleatorio (3 opciones) | - | 0.333 | - |

En las 42 fuentes de decisión compartidas, Bango-600M-NAR gana en 33 de 42 (79%), con una accuracy agrupada de 0.686 frente a 0.499 de Laya.

| Metrica de calibracion | Valor |
|---|---|
| Accuracy | 0.669 |
| Confianza media | 0.680 |
| Expected calibration error (ECE) | 0.029 |

Rendimiento: 533 ms por decisión en flujo único (1,9 decisiones/segundo) sobre 8 vCPU con torch en float32.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint es de 0.6B parámetros en BF16 (repo de 1,2 GB); en BF16 ocupa aproximadamente 1,2 GB de memoria de pesos, y en float32 unos 2,4 GB. Con cuantización a 8 bits o 4 bits (no publicada en el repo, pero aplicable con herramientas estándar) se reduciría a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para BF16; una RTX 4090, A100 o H100 lo ejecuta con holgura, aunque el modelo está diseñado para no requerir GPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060 en adelante) y también en CPU, como indica la model card ("a CPU is enough").
- Opciones de despliegue: transformers (biblioteca principal, con `AutoModelForSequenceClassification`), text-embeddings-inference (etiquetado en el Hub), endpoints compatible. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 533 ms por decisión en flujo único sobre 8 vCPU con torch float32 (1,9 decisiones/segundo); no hay datos publicados para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (mismos ítems) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bango-600M-NAR | 0.6B | 512 tokens | 0.669 | Apache-2.0 | Hugging Face (doggydon007/bango-600m-nar) |
| laya-typed-decisions | 0.4B | no disponible | 0.487 | no disponible | Hugging Face |
| laya (zero-shot) | 0.4B | no disponible | 0.472 | no disponible | Hugging Face |

No se han identificado en la información disponible otros modelos comparables de decisión no autorregresiva de tres opciones con calibración publicada.

## Limitaciones y advertencias

- Solo admite exactamente tres opciones por decisión; el código de ejemplo incluye una aserción que falla si no son tres. No sirve para preguntas abiertas ni para más o menos alternativas.
- El modelo no genera texto: no puede explicar su decisión ni producir justificaciones; solo devuelve la opción y la distribución.
- Idioma: únicamente inglés; el rendimiento en otros idiomas no está medido.
- Ventana de contexto limitada a 512 tokens por decisión; los estados largos se truncan desde el lado del estado, lo que puede eliminar información relevante.
- Accuracy absoluta de 0.669: aunque supera claramente a las alternativas y al baseline, un tercio de las decisiones son incorrectas; en producción conviene usar la probabilidad como filtro y no confiar en el argmax ciegamente.
- El rendimiento varía por fuente de datos: el autor reporta 42 fuentes con resultados dispares; conviene validar por dominio antes de desplegar.
- Sesgos conocidos: no disponibles en la información proporcionada; el dataset de entrenamiento está restringido a filas con licencia comercial, pero no se detalla su composición demográfica.
- Riesgo de alucinación: nulo en la salida (no hay generación de texto), pero el modelo puede asignar alta confianza a decisiones incorrectas en dominios fuera de distribución.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- La model card indica `trust_remote_code=True`; conviene revisar el código remoto antes de ejecutarlo en entornos sensibles.
- El modelo es de "sistema 1" (decisión rápida en un paso) y no soporta razonamiento multi-paso ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/doggydon007/bango-600m-nar
- Repositorio GitHub (scripts, tablas de benchmark y figura): https://github.com/doggydon007/bango-600m-nar
- Dataset de entrenamiento: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Figura de benchmarks (en el repo del modelo): assets/bango_benchmark.png
- Resultados de evaluación (en el repo del modelo): eval/bango_results.json y eval/bango_vs_laya_results.json
