# Nanthasit/sakthai-context-1.5b-tools-v2

## Resumen

SakThai Context 1.5B — Tools v2 es un adaptador LoRA de PEFT sobre Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Nanthasit dentro de la familia SakThai (House of Sak). Su objetivo es especializar un modelo de 1.5B parámetros en generación de llamadas a herramientas (tool calling y function calling) con etiquetas `<tool>...</tool>`, orientado a asistentes conversacionales y a flujos de agente multi-paso en el borde. El problema que aborda es el de obtener una tasa de acierto razonable en el formato de invocación de funciones usando un modelo lo bastante pequeño como para desplegarse en hardware modesto.

El modelo se distribuye como adaptador PEFT (librería `peft`, pesos `safetensors`) y no como pesos completos, con un tamaño de repositorio de 0,4 GB y licencia Apache 2.0. Se presenta como una variante de la rama v2 del adaptador 1.5B, entrenada mediante SFT con TRL sobre el dataset Nanthasit/sakthai-combined-v7, y con la instrucción del autor de usar temperatura 0,3, `top_p` 0,9 y un máximo de 128 tokens nuevos. El idioma declarado es exclusivamente inglés.

La relevancia actual radica en que la familia SakThai publica puntuaciones propias y externas de BFCL v3 (Non-Live AST sobre 1.240 filas) para comparar versiones entre sí y frente al resto de la familia (desde 0,5B hasta 3B), lo que permite evaluar la relación coste/precisión de un adaptador de 1.5B frente a alternativas de mayor tamaño. Esta versión concreta no aparece en las tablas de resultados de la model card disponible, aunque sí figuran sus versiones v3 a v8 del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen2.5-1.5B-Instruct); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (modelo base de 1,5B; tamaño de parámetros del adaptador no indicado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador PEFT); librería `peft` |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tipo de artefacto | Adaptador LoRA (requiere cargar el modelo base) |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | text-generation |
| Dataset de entrenamiento | Nanthasit/sakthai-combined-v7 |
| Librería | peft |
| Métricas declaradas | accuracy, f1 |
| Descargas / likes (a 2026-12-31) | 486 / 0 |
| Fecha de creación / actualización | 2026-07-30 / 2026-12-30 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) del tipo gestionado por PEFT, montado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only con mecanismos estándar de atención completa y preentrenamiento con datos de conversación e instrucciones del equipo Qwen. El autor no detalla rango del LoRA, módulos objetivo, número de parámetros entrenables ni hiperparámetros de entrenamiento en la información disponible.

El entrenamiento se realizó mediante supervisión fina (SFT) con la librería TRL sobre el dataset Nanthasit/sakthai-combined-v7. El etiquetado de la model card indica explícitamente `sft`, `trl`, `lora`, `peft`, y que el foco del fine-tuning es la generación de llamadas a funciones con las etiquetas `<tool>` y `</tool>` como delimitadores del texto de invocación (por ejemplo, `<tool>get_flights(origin='Bangkok', destination='Phuket')</tool><tool>book_hotel(location='Phuket')</tool>`). No se documenta uso de RLHF, DPO, ni fases de refuerzo adicionales, ni innovaciones técnicas como decodificación especulativa o atención lineal. El tamaño reducido de los adaptadores de la familia (0,4 GB en este repo) y el número de versiones publicadas (v1 a v8 en 1.5B) confirman un ciclo iterativo de iteraciones SFT sin cambió de base.

## Capacidades

- Generación de texto conversacional con foco en asistencia.
- Tool calling y function calling con formato propio de etiquetas `<tool>...</tool>`.
- Invocación paralela de varias herramientas en una misma respuesta (la model card muestra dos llamadas consecutivas en el ejemplo de viaje).
- Soporte de razonamiento de agente multi-paso, según las etiquetas `agent` y `multi-turn` de la model card.
- Manejo de casos límite y preguntas no relevantes (etiquetas `edge-cases` y `multi-turn`; las versiones 1.5B posteriores reportan resultados de "irrel" en la familia).
- Capacidad multilingüe: no; el modelo declara únicamente inglés.
- Modo pensamiento (thinking), visión, audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia al viajero en un único turno: el modelo emite en un solo paso llamadas a `get_flights` y `book_hotel` a partir de una petición en lenguaje natural ("Plan a trip from Bangkok to Phuket"), lo que simplifica el encadenamiento en orquestadores de bajo coste.
- Enrutado de peticiones en soporte al cliente: un modelo de 1.5B que convierte una consulta en llamadas a funciones (crear ticket, consultar pedido) permite clasificar intenciones y activar APIs sin cargar un modelo de 7B o más.
- Agentes locales en dispositivos de borde: el adaptador más base ocupa unos 0,4 GB de repo y cabe en CPU o en GPU integrada, lo que abre el despliegue en portátiles o mini-PC sin VRAM dedicada.
- Prototipado de flujos de function calling en investigación: al ser un adaptador LoRA sobre Qwen2.5-1.5B, se puede cargar en minutos y comparar con versiones hermanas (v3 a v8) manteniendo la misma base para aislar el efecto del SFT.
- Evaluación automática de formatos de llamada: útil como modelo de referencia para probar parsers de `<tool>...</tool>` o pipelines de evaluación tipo BFCL en local.
- Pipelines de agentes multi-turno en integración continua: el modelo consume poca memoria y permite ejecutar tests de tool calling en runners modestos antes de subir a un modelo flagship 3B.

## Benchmarks y rendimiento

La model card incluye una tabla de puntuaciones de la familia fila por fila, pero la versión `1.5b-tools-v2` (este modelo) no aparece en esa tabla. Los datos disponibles de sus familiares más cercanos son:

| Modelo | Tamaño / tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|
| 1.5b-tools-sft-v7 (⭐ mejor 1.5B) | 1.5B, LoRA | 65.6% | 90.6% | 32.3% |
| 1.5b-tools-sft-v3 | 1.5B, LoRA | 61.4% | 90.2% | 31.7% |
| 1.5b-tools-sft-v4 | 1.5B, LoRA | 61.3% | 90.0% | 31.3% |
| 1.5b-tools-sft-v5 | 1.5B, LoRA | 59.6% | 88.4% | 31.3% |
| 1.5b-tools-sft-v6 | 1.5B, LoRA | 57.8% | 88.8% | 31.0% |
| 1.5b-tools-sft-v8 | 1.5B, LoRA | 55.3% | 90.4% | 31.0% |
| 3b-merged-v8.1 (🏆 flagship) | 3B, pesos completos | 86.5% | 86.0% | 30.3% |
| 0.5b-merged-v8 (⚡ edge) | 0.5B, pesos completos | 47.6% | 84.4% | 32.0% |

No se han publicado resultados de benchmarks específicos para la versión v2 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa unos 0,4 GB y el modelo base Qwen2.5-1.5B-Instruct ronda los 3 GB en bf16/fp16; en int8 o int4 (cuantización habitual de Qwen2.5) el base puede bajar a 1,5-1 GB, de modo que el conjunto completo cabe en 2-4 GB de VRAM. El tamaño exacto de cuantización del adaptador o del base no está documentado por el autor.
- GPU recomendadas: funciona en GPUs consumer con 4-6 GB como GTX 1660, RTX 3050, RTX 3060, y en GPUs de servidor (A10, A100, H100) sin problema de memoria.
- Cabe en consumer GPU: sí, en cualquier GPU con 4 GB o más; también puede ejecutarse en CPU (con cuantización GGUF del base) en máquinas modestas.
- Opciones de despliegue: la librería declarada es `peft` (carga con `PeftModel.from_pretrained` sobre Qwen2.5-1.5B-Instruct y `transformers`); para producción con el adaptador sin fussionar, `tensorrt-llm` o `vLLM` necesitan fusionar el LoRA o usar el soporte LoRA de vLLM; alternativamente se puede fusionar a pesos completos y convertir a GGUF para `llama.cpp`/`Ollama`. No se documentan scripts de conversión para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda `temperature=0.3`, `top_p=0.9` y `max_new_tokens=128` para la inferencia, lo que acota el coste por respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v3 AST | Licencia | Formato |
|---|---|---|---|---|---|
| SakThai 1.5B tools v2 (este) | 1.5B + LoRA | no disponible | no publicado para esta versión | Apache 2.0 | safetensors (LoRA) |
| SakThai 1.5B tools sft v7 | 1.5B + LoRA | no disponible | 65.6% | Apache 2.0 | safetensors (LoRA) |
| SakThai 3B merged v8.1 | 3B | no disponible | 86.5% | no indicado en la información | pesos completos + GGUF |
| SakThai 0.5B merged v8 | 0.5B | no disponible | 47.6% | no indicado en la información | pesos completos |

Comparado con Qwen/Qwen2.5-1.5B-Instruct sin fine-tuning, este adaptador traslada la salida al formato propio `<tool>...</tool>`, que es distinto del formato JSON nativo de Qwen y no es compatible con parsers de OpenAI; la model card no reporta una comparación directa de puntuación con el base sin ajuste. Frente al 3B merged v8.1 (86.5% de AST), el salto es sustancial; frente al 0.5B v8 (47.6%) la ganancia es de en torno a 18 puntos en las versiones 1.5B publicadas. Para el resto de modelos comparables de 1.5B con foco en tool calling de otros autores no hay datos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado con un dataset propio combinado (`sakthai-combined-v7`), el dominio de herramientas y la distribución de ejemplos puede concentrarse en escenarios del dataset (se menciona un ejemplo de viajes), con menor cobertura en APIs fuera de esa distribución.
- Riesgo de alucinación: el modelo fuerza el formato `<tool>...</tool>` y, en casos límite, puede inventar nombres de función o argumentos que no existen si el esquema de herramientas no se le presenta con claridad; el autor recomienda calentar la respuesta con temperatura baja (0,3) para mitigarlo.
- Idioma: solo inglés; no se reporta soporte multilingüe, aunque el ejemplo y los nombres de marca sean tailandeses, no hay evidencia de calidad en tailandés ni en castellano.
- Contexto y longitud: no se documenta la ventana máxima efectiva ni el comportamiento del adaptador a contextos largos; el ejemplo y la demo sugieren respuestas cortas (`max_new_tokens=128`).
- Licencia: Apache 2.0, comercialmente usable, pero el modelo base Qwen2.5-1.5B-Instruct debe revisarse en su propia licencia (Qwen2.5-1.5B-Instruct se distribuye bajo Apache 2.0 según su model card de Qwen, dato no incluido en la información proporcionada).
- Tipo de artefacto: al ser un adaptador PEFT, no puede usarse de forma autónoma; requiere descargar y cargar `Qwen/Qwen2.5-1.5B-Instruct` y gestionar la compatibilidad de versiones de `transformers`/`peft`.
- Formato de salida no estándar: las etiquetas `<tool>...</tool>` no son el formato JSON estándar de la API de function calling; requiere un parser propio o un wrapper que transforme la salida.
- Rendimiento: la versión v2 no figura en la tabla de resultados de la familia; no hay evidencia publicada de su calidad frente a versiones posteriores (v3-v8), que sí tienen puntuación.
- Estado del repositorio: 0 likes y 486 descargas a fecha de la última actualización; no es una versión marcada como recomendada en la tabla de la familia (la recomendada en 1.5B es la v7).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Flagship de la familia (3B merged v8.1): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Mejor 1.5B (tools sft v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo edge (0.5B merged v8): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Paper BFCL v3 (referenciado en la model card como benchmark externo): no disponible en la información proporcionada
