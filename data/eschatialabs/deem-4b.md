# eschatialabs/Deem-4B

## Resumen

Deem-4B es un modelo de lenguaje de 4.000 millones de parámetros especializado en toma de decisiones y clasificación de texto con probabilidades calibradas, desarrollado por Eschatia Labs, un laboratorio de investigación independiente sin ánimo de lucro. Se trata de un ajuste fino de `internlm/Intern-Decision-4B` orientado a un caso de uso muy concreto: dado un estado o situación descrita en texto y una pregunta con opciones etiquetadas, el modelo devuelve la opción más probable junto con una distribución de probabilidades calibrada (con soporte para predicción conforme y abstención).

Su relevancia radica en que cubre una tarea que los LLM generalistas hacen mal de forma nativa: asignar probabilidades fiables a decisiones discretas y enrutar peticiones (triage de tickets, selección de acciones en agentes locales, clasificación con incertidumbre). Según la model card, alcanza un 94,7 % de precisión en decisiones en inglés sobre un conjunto de evaluación reservado, frente al 84,7 % de su alternativa Kev-4B, y un Brier score de 0,091. Está pensado para ejecutarse en local (Q4_K_M ocupa 2,71 GB y consume unos 3,04 GB de RAM con 4k de contexto) y forma parte del ecosistema JevAlt, que incluye servidor de inferencia, evaluador y variantes por idioma (Karar-4B para turco y Wähler-4B para alemán).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en `qwen3_5` (según etiquetas del repo); derivada de `internlm/Intern-Decision-4B` |
| Parametros totales | 4B (según model card; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 4k) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en `eschatialabs/Deem-4B-GGUF`; pesos completos en safetensors |
| Idiomas soportados | inglés (principal), turco, alemán (variantes dedicadas: Karar-4B y Wähler-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo derivado) |

## Arquitectura y entrenamiento

Deem-4B es un ajuste fino supervisado sobre `internlm/Intern-Decision-4B`, un modelo de 4B de la familia Qwen 3.5 según las etiquetas del repositorio. El entrenamiento se realizó sobre el dataset `mertkayacs/jevalt-data` (también publicado como `eschatialabs/jevalt-data`), orientado a tareas de decisión con opciones etiquetadas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica principal no está en la arquitectura base, sino en el formato de decisión y la calibración. El modelo emite un token de decisión que corresponde a una de las opciones etiquetadas, y el servidor JevAlt (`jevalt serve`) lee las probabilidades de esa decisión y aplica la calibración correspondiente. El sistema soporta preguntas de tipo elección múltiple, sí/no, puntuaciones ordenadas y una opción `unknown` con abstención (`abstain: true`). Además, la model card reporta métricas específicas de robustez frente a instrucciones inyectadas ("planted instruction flips": 14,0 % frente al 36,0 % de Kev-4B), lo que sugiere que durante el ajuste se trabajó explícitamente la resistencia a manipulación del prompt. El proyecto también menciona "conformal prediction" y "typesafe" entre sus etiquetas, lo que apunta a garantías estadísticas sobre las probabilidades emitidas.

## Capacidades

- Clasificación de texto y enrutamiento (routing) con probabilidades calibradas por opción.
- Toma de decisiones discretas: elección múltiple, preguntas sí/no y puntuaciones ordenadas.
- Abstención explícita mediante la opción `unknown` cuando la confianza es insuficiente.
- Modo de razonamiento opcional (`reasoning: "off"` o activado), con traza de razonamiento almacenada cuando se habilita.
- Soporte de un formato de decisión "typesafe" con criterios etiquetados por opción.
- Resistencia parcial a inyección de instrucciones en el estado de entrada.
- Multilingüe limitado: inglés nativo; turco y alemán mediante modelos hermanos (Karar-4B y Wähler-4B).
- Integración con el ecosistema JevAlt: servidor HTTP local con API `/v1/systemone`, evaluador JevOss y cliente localdive.
- Capacidad de visión declarada en las etiquetas del repo (`image-text-to-text`), aunque la model card no detalla su uso.

## Casos de uso

- Triage de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos con criterios (facturación, técnico, ventas, cuenta) y devuelve la asignación con probabilidades. El ejemplo de la model card muestra un ticket de facturación resuelto con 0,948 de confianza para Billing.
- Enrutamiento de peticiones en agentes locales: localdive entrega al modelo una lista corta de acciones etiquetadas en cada paso y el modelo elige la siguiente en una sola pasada, lo que reduce la latencia frente a un LLM generalista que genera texto libre.
- Clasificación con umbral de confianza en producción: gracias a la calibración y a la abstención, se pueden definir umbrales (por ejemplo, derivar a revisión humana si la probabilidad máxima es inferior a 0,7) sin recalibrar manualmente.
- Moderación y etiquetado de contenido: preguntas sí/no con probabilidad calibrada permiten aplicar políticas de contenido con umbrales auditables.
- Evaluación de robustez frente a prompt injection: el modelo puede usarse como componente de decisión en pipelines donde la entrada del usuario no es fiable, con una tasa de "flips" reportada del 14,0 %.
- Despliegue en dispositivo (on-device): con el build Q4_K_M (2,71 GB) y 3,04 GB de RAM pico a 4k de contexto, cabe en portátiles y equipos sin GPU dedicada para decisiones en tiempo real.
- Selección de acciones en juegos o simulaciones: la demo Emberwick usa el modelo para decisiones de juego locales.

## Benchmarks y rendimiento

| Metrica | Deem-4B | Kev-4B (referencia) |
|---|---|---|
| Precisión en decisiones en inglés (held-out) | 94,7 % | 84,7 % |
| Brier score | 0,091 | 0,256 |
| Planted instruction flips | 14,0 % | 36,0 % |
| Live test (4 de octubre de 2026) | 122/130 | no disponible |

Nota: el conjunto de test procede del mismo pipeline de datos que el entrenamiento, según advierte la propia model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el build Q4_K_M ocupa 2,71 GB en disco y consume 3,04 GB de RAM pico con 4k de contexto. Los pesos completos en safetensors (repo de 9,4 GB) requieren aproximadamente 8-10 GB de memoria en fp16/bf16.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, una RTX 3090/4090 (24 GB) o una A100/H100 permiten ejecutar los pesos completos con holgura; el build GGUF puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para pesos completos en cuantización, y en CPU para el GGUF Q4_K_M.
- Opciones de despliegue: `jevalt serve` (backend llama.cpp o Transformers), Ollama (`ollama run mertkayacs/deem-4b`), LM Studio, Docker Hub (`mertkayacs/deem-4b`), ModelScope y Kaggle.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (held-out EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deem-4B | 4B | no disponible | 94,7 % | Apache-2.0 | HF, Ollama, LM Studio, Docker, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 84,7 % | no disponible | referencia interna del proyecto |
| Karar-4B | 4B (variante turca) | no disponible | no disponible | Apache-2.0 (según proyecto) | ecosistema JevAlt |
| Wähler-4B | 4B (variante alemana) | no disponible | no disponible | Apache-2.0 (según proyecto) | ecosistema JevAlt |

No se dispone de comparativas frente a modelos generalistas de 4B (Qwen, Llama, Phi) en la información proporcionada, ya que Deem-4B está especializado en una tarea distinta (decisiones con probabilidades calibradas) y los benchmarks no son directamente comparables.

## Limitaciones y advertencias

- El conjunto de evaluación procede del mismo pipeline de datos que el entrenamiento, lo que puede inflar las métricas reportadas respecto a un dominio completamente nuevo.
- El modelo está orientado a inglés; para turco y alemán existen variantes separadas (Karar-4B y Wähler-4B), no soporte nativo multilingüe en el mismo checkpoint.
- La tarea está restringida a decisiones sobre opciones predefinidas; no es un modelo de generación abierta ni de conversación general.
- Riesgo de alucinación reducido por el formato cerrado de decisión, pero la calibración puede degradarse fuera de la distribución de entrenamiento.
- La tasa de "planted instruction flips" del 14,0 % implica que una de cada siete inyecciones de instrucciones consigue alterar la decisión; no debe usarse como única barrera de seguridad.
- El recuento de parámetros (4B) no está verificado por Hugging Face; el tamaño del repo (9,4 GB) sugiere pesos en precisión completa.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las dependencias del servidor JevAlt y del modelo base `internlm/Intern-Decision-4B`.
- El proyecto tiene muy poca tracción (143 descargas, 1 like en el momento de la consulta), por lo que el soporte de la comunidad es limitado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/eschatialabs/Deem-4B)
- [Builds GGUF](https://huggingface.co/eschatialabs/Deem-4B-GGUF)
- [Dataset de entrenamiento](https://huggingface.co/datasets/eschatialabs/jevalt-data)
- [Resultados de benchmark](https://huggingface.co/datasets/eschatialabs/jevalt-bench)
- [Página del proyecto Deem-4B](https://jevalt.mertkayacs.com/models/deem-4b/)
- [Repositorio JevAlt en GitHub](https://github.com/mertkayacs/jevalt)
- [Evaluador JevOss](https://github.com/mertkayacs/jevoss)
- [localdive (alternativa local a OpenAI Skydive)](https://github.com/EschatiaLabs/localdive)
- [Sitio de localdive](https://localdive.info)
- [Demo Emberwick](https://emberwick.mertkayacs.com)
- [Página de benchmarks de Eschatia Labs](https://eschatialabs.com/benchmarks/jevalt-bench/)
- [Ollama](https://ollama.com/mertkayacs/deem-4b)
- [LM Studio](https://lmstudio.ai/mertkayaai/deem-4b)
- [Docker Hub](https://hub.docker.com/r/mertkayacs/deem-4b)
- [ModelScope](https://www.modelscope.ai/models/mertkayaai/Deem-4B)
- [Kaggle](https://www.kaggle.com/models/mertilovski/jevalt)
