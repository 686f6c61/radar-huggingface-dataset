# fraQtl/Qwen3.5-4B-NPU-GGUF

## Resumen

Qwen3.5-4B-NPU-GGUF es una cuantización Q4_0 del modelo Qwen3.5-4B de Alibaba Qwen, publicada por el usuario fraQtl y optimizada específicamente para ejecutarse en la NPU Hexagon de los SoC Snapdragon 8 Elite Gen 5 (SM8850). No se trata de un modelo nuevo, sino de un archivo GGUF afinado a mano para maximizar la fidelidad respecto al modelo original en bf16, manteniendo todos los tipos de cuantización soportados por el backend Hexagon de llama.cpp.

La relevancia de esta ficha radica en que el autor documenta un trabajo poco habitual: en lugar de limitarse a reempaquetar una cuantización estándar, ajusta los bytes del archivo para reducir la divergencia KL respecto al modelo original y mejorar el comportamiento en tool calling. El archivo v2 ocupa 2.583.180.384 bytes, 41.024 bytes menos que la cuantización Q4_0 de unsloth, y según el autor mejora el resultado en BFCL v4 live (1.729 frente a 1.681 de unsloth) manteniendo un tamaño prácticamente idéntico.

El modelo base tiene 4.205.751.296 parámetros y licencia Apache 2.0. El repo incluye varios archivos GGUF (v1, v2 y una variante "decline") con métricas de fidelidad, benchmarks de respuestas y pruebas en dispositivo, lo que permite evaluar el compromiso entre tamaño, velocidad y precisión antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; detalles de atención no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (archivo principal); el ecosistema del modelo base incluye IQ4_NL y Q4_K_S, pero este repo publica Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Tamano del archivo principal (v2) | 2.583.180.384 bytes (aprox. 2,58 GB) |
| Tamano del repo | 10,3 GB |
| Hardware objetivo | NPU Hexagon de Snapdragon 8 Elite Gen 5 (SM8850) |
| Backend | llama.cpp con soporte Hexagon NPU |
| Metodo de cuantizacion | imatrix (tag del repo) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer de 4.205.751.296 parámetros desarrollado por Alibaba Qwen. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta la arquitectura interna de atención del modelo base (si usa attention lineal, decodificación especulativa u otras innovaciones), por lo que estos datos deben consultarse en la model card oficial de Qwen/Qwen3.5-4B.

La contribución técnica de fraQtl no está en el entrenamiento sino en la cuantización. El autor parte de los pesos bf16 y genera un archivo Q4_0 cuyos bytes se ajustan para minimizar la divergencia KL de vocabulario completo respecto al original, evaluada sobre 144 ventanas reservadas. El proceso se apoya en una matriz de importancias (imatrix) y en la restricción de que todos los tipos de cuantización empleados estén soportados por la NPU Hexagon, de modo que la inferencia se ejecute íntegramente en la NPU sin caer a CPU o GPU. El resultado es un archivo con la misma velocidad en el dispositivo que la cuantización estándar, pero con mayor fidelidad al modelo original.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, heredadas del modelo base Qwen3.5-4B.
- Tool calling y function calling: el autor mide explícitamente el rendimiento en BFCL v4 live, incluyendo llamadas simples, múltiples, paralelas y paralelas múltiples.
- Capacidad de decidir cuándo no invocar una herramienta (irrelevance), métrica que el autor destaca como mejorada frente a la cuantización de unsloth.
- Razonamiento y conocimiento general, evaluado con MMLU-Pro.
- Razonamiento matemático, evaluado con GSM8K.
- Generación de código, evaluada con HumanEval+ y MBPP+.
- Seguimiento de instrucciones con formato estricto, evaluado con IFEval.
- Modo thinking desactivable: los benchmarks se ejecutan con thinking off, lo que sugiere que el modelo base soporta etiquetas think.
- Ejecución en NPU Hexagon de Snapdragon, con todas las operaciones en la NPU según el autor.

## Casos de uso

- Asistentes de voz y chat en dispositivo móvil: al caber en unos 2,58 GB y ejecutarse íntegramente en la NPU Hexagon del Snapdragon 8 Elite Gen 5, el modelo permite conversaciones multi-turno sin conexión y sin consumir batería de GPU o CPU de forma significativa.
- Agentes de tool calling en aplicaciones Android: el archivo v2 está optimizado para invocar funciones correctamente y, sobre todo, para abstenerse cuando no procede; esto encaja en asistentes que deben decidir entre responder o llamar a una API del sistema (calendario, contactos, clima) sin falsos positivos.
- Automatización de tareas de oficina en el dispositivo: con soporte de IFEval estricto, puede seguir plantillas de formato para generar correos, resúmenes o informes con estructura fija, procesando datos localmente por privacidad.
- Tutor o asistente educativo offline: su rendimiento en GSM8K (93,10 en la variante fraQtl) lo hace adecuado para resolver y explicar problemas matemáticos de nivel escolar en un dispositivo sin red.
- Copiloto de código ligero en portátiles o móviles: con HumanEval+ de 75,61 y MBPP+ de 62,91, puede autocompletar funciones, explicar fragmentos y generar tests en editores integrados que ejecuten llama.cpp sobre NPU.
- Procesamiento de lenguaje natural en el borde para IoT y wearables: el tamaño reducido y la ejecución en NPU permiten clasificación, extracción de entidades y resumen en dispositivos con restricciones térmicas y de energía.
- Evaluación y comparación de cuantizaciones: investigadores que necesiten medir el impacto de la cuantización en tool calling pueden usar los archivos v1, v2 y "decline" como referencia reproducible, ya que el autor publica hashes sha256 y protocolos de evaluación.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Todas las evaluaciones se ejecutan con decodificación greedy y thinking off.

Tool calling, BFCL v4 live (2.251 prompts):

| Archivo | Total | Tool calls | Sabe cuándo no llamar | Respuestas correctas del original que rompe |
|---|---|---|---|---|
| Original bf16 (Qwen/Qwen3.5-4B) | 1.751 | 1.048 | 691 | — |
| unsloth Q4_0 | 1.681 | 1.063 | 606 | 148 |
| fraQtl Q4_0 v2 (este repo) | 1.729 | 1.063 | 654 | 89 |
| fraQtl Q4_0 decline | 1.753 | 1.054 | 687 | no disponible |

Respuestas, archivo v1 con corrección de escala (v2 da respuestas idénticas, IFEval ±1):

| Benchmark | fraQtl Q4_0 | unsloth Q4_0 | Original bf16 |
|---|---|---|---|
| MMLU-Pro (12.032) | 45,55 | 45,23 | 46,82 |
| GSM8K (1.319) | 93,10 | 92,95 | 92,95 |
| IFEval prompt strict (541) | 80,96 | 80,59 | 83,18 |
| HumanEval+ (164) | 75,61 | 73,78 | 78,66 |
| MBPP+ (399) | 62,91 | 60,65 | 61,90 |

Fidelidad al original (divergencia KL de vocabulario completo, menor es mejor, 144 ventanas):

| Archivo | Bytes | Task KL | General KL |
|---|---|---|---|
| unsloth Q4_0 | 2.583.221.408 | 0,04641 | 0,02874 |
| AutoRound 0.16.1 Q4_0 | 2.611.782.976 | 0,03634 | 0,02130 |
| fraQtl Q4_0 v1 | 2.583.180.384 | 0,02888 | 0,02058 |
| unsloth IQ4_NL | 2.579.944.608 | 0,03276 | 0,01908 |
| unsloth Q4_K_S | 2.590.430.368 | 0,02842 | 0,01729 |

El autor indica que las diferencias de precisión frente a unsloth no son estadísticamente significativas (p .28 a .91), mientras que la mejora en BFCL total (+48, IC 95 % inferior +25,3) y en refusals (+48, IC inferior +31,8) sí se sostiene. En 500 preguntas fijas, fraQtl obtiene 233/250 en GSM8K y 194/250 en IFEval frente a 233 y 190 de unsloth.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo principal pesa 2,58 GB, por lo que la inferencia requiere al menos unos 3 GB de memoria disponible para pesos y buffers de contexto.
- Hardware objetivo: NPU Hexagon del Snapdragon 8 Elite Gen 5 (SM8850). El autor afirma que todas las operaciones se ejecutan en la NPU con la misma velocidad que la cuantización estándar.
- GPU de escritorio: al ser un GGUF Q4_0, puede ejecutarse en llama.cpp sobre GPU consumer con al menos 4 GB de VRAM, como RTX 3050, RTX 4060 o superiores; también en CPU.
- GPU de datacenter: no es el caso de uso previsto, pero A100 o H100 pueden cargarlo sin problema; para producción en servidor conviene valorar el modelo base en bf16 o cuantizaciones de mayor calidad.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM, y en dispositivos móviles con Snapdragon 8 Elite Gen 5.
- Opciones de despliegue: llama.cpp con backend Hexagon para NPU; llama.cpp estándar en CPU/GPU; Ollama y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que no son la vía recomendada.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la información disponible; el autor solo indica que la velocidad en la NPU es la misma que la de la cuantización estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| fraQtl Qwen3.5-4B-NPU-GGUF (este) | 4,21 B | no disponible | GGUF Q4_0 | Apache 2.0 | NPU Hexagon, tool calling afinado |
| unsloth/Qwen3.5-4B-GGUF | 4,21 B | no disponible | GGUF Q4_0, IQ4_NL, Q4_K_S | Apache 2.0 | Cuantizaciones estándar para llama.cpp |
| AutoRound 0.16.1 Q4_0 (Intel) | 4,21 B | no disponible | GGUF Q4_0 | Apache 2.0 | Cuantización con AutoRound |
| Qwen/Qwen3.5-4B (original) | 4,21 B | no disponible | safetensors bf16 | Apache 2.0 | Referencia de precisión completa |

La comparación se limita al mismo modelo base en distintas cuantizaciones, ya que la información proporcionada no incluye alternativas de otros fabricantes con parámetros y contexto comparables. En fidelidad KL, el archivo fraQtl v1 es un 37,8 % más cercano al original que unsloth Q4_0 en texto de tareas y un 28,4 % en texto general, aunque unsloth Q4_K_S es un 16,0 % más fiel en texto general con solo 7,25 MB más. En BFCL v4 live, la variante "decline" de fraQtl (1.753) iguala prácticamente al original bf16 (1.751) y supera a unsloth Q4_0 (1.681).

## Limitaciones y advertencias

- El archivo está pensado y validado para la NPU Hexagon del Snapdragon 8 Elite Gen 5; en otras NPU o backends puede no aprovechar las optimizaciones y comportarse como un Q4_0 convencional.
- La cuantización Q4_0 introduce pérdida de precisión frente al bf16: MMLU-Pro cae de 46,82 a 45,55 y HumanEval+ de 78,66 a 75,61 en las mediciones del autor.
- Los benchmarks publicados los genera el propio autor del archivo; no se han replicado de forma independiente en la información disponible.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación del modelo base; deben consultarse en la model card de Qwen/Qwen3.5-4B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repo ocupa 10,3 GB por incluir varias variantes; descargar solo el archivo necesario para evitar consumo innecesario de disco.
- El autor advierte de que las diferencias de precisión en MMLU-Pro, GSM8K, IFEval y EvalPlus frente a unsloth no son estadísticamente significativas; la ventaja demostrada se concentra en tool calling y en la tasa de respuestas correctas del original que se preservan.
- No hay información sobre latencia, throughput ni consumo energético medidos en el dispositivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen3.5-4B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones de referencia de unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- llama.cpp (backend con soporte Hexagon): https://github.com/ggml-org/llama.cpp
- BFCL (Berkeley Function Calling Leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html
- AutoRound (Intel): https://github.com/intel/auto-round
