# AnkitNayak-dev/QJev-1.5B-LoRA

## Resumen

QJev-1.5B-LoRA es un adaptador PEFT de tipo LoRA (rango 16) publicado por AnkitNayak-dev sobre el modelo base Qwen2.5-1.5B-Instruct. No es un modelo generativo al uso, sino un "motor de decisión System 1": un adaptador de atención combinado con una cabeza MLP de clasificación calibrada que, dado un contexto textual y un conjunto de opciones discretas, devuelve la mejor acción y una distribución de probabilidad sobre ellas. Está pensado para agentes que necesitan seleccionar acciones con latencia muy baja dentro de un bucle de control.

El adaptador pesa aproximadamente 20,7 MB y se distribuye como safetensors más un fichero `decision_head.safetensors` con la cabeza de decisión de 2 capas. Se apoya en el backbone Qwen2.5-1.5B-Instruct ya servido o cacheado, de modo que entornos que ya tienen ese modelo cargado pueden añadir capacidad de decisión sin duplicar pesos. La licencia es Apache 2.0 y la librería declarada es `peft`.

Es relevante porque propone un patrón distinto al de los LLM generativos para la selección de acciones en agentes: en lugar de generar texto y parsearlo, el modelo produce logits directos sobre un máximo de 10 opciones, con métricas declaradas de accuracy, TVD y divergencia KL en un benchmark propio (JevBench Strict, 62,53 % con tolerancia 0,05). El pipeline declarado en Hugging Face es `text-classification`, lo que encaja con ese uso como clasificador de acciones más que como generador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre Qwen2.5-1.5B-Instruct + cabeza MLP de decisión de 2 capas |
| Parametros totales | No disponible (adaptador de ~20,7 MB; el backbone Qwen2.5-1.5B tiene ~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen2.5-1.5B-Instruct, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16 en los ejemplos; QLoRA citado como tag) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA + `decision_head.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura combina dos piezas. Por un lado, un adaptador LoRA de rango 16 aplicado a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del backbone Qwen2.5-1.5B-Instruct. Por otro, una cabeza MLP de decisión de dos capas con normalización LayerNorm sobre un hidden size de 1536, capa intermedia de 512 con activación GELU y proyección de salida a 10 clases (máximo de opciones por decisión), con enmascaramiento de las opciones no presentes mediante `-1e4` en los logits. El modelo base declarado es `AnkitNayak-dev/QJev-1.5B`, que a su vez se apoya en Qwen2.5-1.5B-Instruct.

El entrenamiento se realizó sobre el dataset `SargeDev/jev-distill-corpus-v3`, un corpus de destilación orientado a decisiones. La model card menciona QLoRA entre las etiquetas y declara métricas de accuracy, TVD (distancia de variación total) y divergencia KL, lo que sugiere un ajuste orientado a calibrar la distribución de probabilidad sobre las opciones, no solo a acertar la clase. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO. La innovación destacable es el patrón de decisión: separar la selección de acción (System 1, rápida) de la generación de texto, con una latencia declarada de aproximadamente 28 ms por consulta en el ejemplo del agente Snake, y pass-through de menos de 0,1 ms en tramos sin decisión.

## Capacidades

- Selección de acciones entre un conjunto discreto de hasta 10 opciones, devolviendo la mejor opción y un nivel de confianza.
- Clasificación de contexto textual con distribución de probabilidad calibrada sobre las opciones (métricas TVD y KL declaradas).
- Razonamiento probabilístico orientado a decisión, no a generación libre de texto.
- Integración con agentes: pensado para bucles de control donde se consulta puntualmente en puntos de decisión.
- Baja latencia: ~28 ms por consulta en el showcase del agente, con pass-through de <0,1 ms en tramos claros.
- Soporte de tool calling / function calling: no disponible como capacidad declarada (el modelo clasifica opciones, no emite llamadas estructuradas).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo "decision" con cabeza MLP calibrada; no se declaran modos de pensamiento, visión ni audio.

## Casos de uso

- Selección de acciones en agentes autónomos: dado un contexto de estado y una lista de acciones candidatas, el modelo devuelve la acción más probable y su confianza, lo que permite construir políticas de decisión de baja latencia sin generar texto ni parsear salidas.
- Enrutamiento de peticiones en pipelines: clasificar una consulta entrante entre un conjunto fijo de rutas (por ejemplo, reintentar, escalar, descartar) usando la distribución de probabilidad sobre opciones como señal de confianza.
- Control reactivo en tiempo real: el showcase del agente Snake demuestra el patrón de consultar el modelo solo en intersecciones y giros, con pass-through casi nulo en tramos claros, aplicable a robótica ligera o videojuegos.
- Gestión de incidentes operativos: el ejemplo de la model card usa un contexto de partición al 98 % con cola de escritura respaldada para elegir entre expandir volumen, purgar logs o detener escrituras, un patrón reutilizable en runbooks automatizados.
- Triaje y clasificación de tickets: al ser un pipeline de `text-classification` con distribución calibrada, puede priorizar o etiquetar incidencias entre categorías predefinidas y exponer la incertidumbre para revisión humana.
- Ahorro de cómputo en despliegues existentes: entornos que ya sirven Qwen2.5-1.5B-Instruct pueden añadir el adaptador de 20,7 MB y una cabeza MLP para obtener capacidad de decisión sin cargar un segundo modelo grande.
- Evaluación de políticas de decisión: al devolver distribuciones sobre opciones, sirve para comparar políticas y medir calibración (TVD, KL) en pipelines de evaluación de agentes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| JevBench Strict (tol=0,05) | 62,53 % | Métrica declarada en la model card; no se aportan resultados de otros modelos en la información disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas declaradas son accuracy, TVD y divergencia KL sobre JevBench, sin valores desglosados más allá del 62,53 % en Strict con tolerancia 0,05.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa ~20,7 MB; el coste real lo determina el backbone Qwen2.5-1.5B-Instruct, que en bfloat16 ronda los 3 GB de pesos y algo más con caché KV y overhead.
- GPU recomendadas: cualquier GPU con al menos ~4-6 GB de VRAM para el backbone en bfloat16 o cuantizado; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 o superiores; también en GPUs con 6-8 GB si se cuantiza el backbone.
- Opciones de despliegue: `transformers` + `peft` (patrón documentado), cliente `qjev` (`QJev.from_pretrained`), y cualquier stack compatible con PEFT; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: ~28 ms por consulta de decisión en el showcase del agente Snake, con pass-through de <0,1 ms en tramos sin decisión; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QJev-1.5B-LoRA | Adaptador ~20,7 MB sobre 1,5B | No disponible | Clasificación de acciones con cabeza MLP calibrada | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | No disponible en esta ficha | Generación de texto instruct | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen2.5 | Variable | Heredado del backbone | Ajuste de estilo/tarea | Según adaptador | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo clasifica entre un máximo de 10 opciones; no es adecuado para tareas generativas.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación estructural: al forzar una elección entre opciones, siempre devuelve una opción aunque ninguna sea adecuada; la confianza debe usarse como filtro.
- Sesgos: no se documentan análisis de sesgo; el corpus de destilación `SargeDev/jev-distill-corpus-v3` puede introducir sesgos de dominio no declarados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene sus propios términos que deben respetarse.
- Dependencia del backbone: la calidad final depende de Qwen2.5-1.5B-Instruct; el adaptador no mejora capacidades ausentes en el backbone.
- El benchmark JevBench es propio del autor; el 62,53 % en Strict con tolerancia 0,05 no es directamente comparable con benchmarks estándar.
- El repositorio indica 0,0 GB de tamaño y 131 descargas; conviene verificar la integridad de los ficheros antes de producción.
- No se documentan garantías de calibración fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/AnkitNayak-dev/QJev-1.5B-LoRA
- Modelo base en Hugging Face: https://huggingface.co/AnkitNayak-dev/QJev-1.5B
- Backbone: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GitHub: https://github.com/AnkitNayak-dev/QJev-1.5B
- Benchmark: https://benchmarkheaven.com/jev-models
- PEFT: https://github.com/huggingface/peft
- Dataset: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Demo (vídeo): https://huggingface.co/AnkitNayak-dev/QJev-1.5B/resolve/main/demo.mp4
