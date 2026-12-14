# i1see1you/VirbiusGuard

## Resumen

VirbiusGuard es un modelo guardián de 0,6B parámetros especializado en seguridad de agentes y detección de inyección de prompts, desarrollado por el usuario i1see1you y publicado en Hugging Face. Se construye mediante un ajuste fino con LoRA (rank 32, alpha 64) sobre Qwen3Guard-Gen-0.6B, y su función es clasificar cualquier entrada de un LLM o de un agente como segura o como una de diez categorías de riesgo, devolviendo un JSON estricto con la forma `{"hit_rule": bool, "triggered_id": string}`.

El modelo aborda un problema concreto: los guardrails genéricos no cubren bien los ataques dirigidos a agentes que ejecutan herramientas, como la inyección de instrucciones en valores de retorno de herramientas, la exfiltración de credenciales SSH o el sondeo del endpoint de metadatos de instancia (IMDS) de proveedores cloud. VirbiusGuard refuerza específicamente esas categorías, además de jailbreak por extracción de system prompt y role-play, manteniendo un tamaño reducido que permite ejecución en CPU.

La versión actual es la V2.2 (rama `main`), con 751.632.384 parámetros, licencia Apache 2.0, soporte de chino e inglés y pesos disponibles en safetensors y GGUF. Su propuesta diferencial es la relación entre precisión y tasa de falsos positivos: con un 99,3% de precision y un 1,04% de FP sobre su conjunto de evaluación propio, está pensado para desplegarse como filtro previo en pipelines de agentes sin bloquear instrucciones legítimas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only), ajuste fino con LoRA rank 32 / alpha 64 |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~462 MB) y GGUF f16 (~1,5 GB); pesos safetensors en precisión completa |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3Guard-Gen-0.6B, un transformer decoder-only de la familia Qwen3, y se especializa mediante LoRA con rank 32 y alpha 64. La tarea se formula como clasificación de texto generativa: el modelo emite un objeto JSON con un booleano de activación y un identificador de regla, lo que permite integrarlo como guardrail determinista en pipelines existentes sin necesidad de una cabeza de clasificación adicional.

El entrenamiento se construyó sobre más de veinte iteraciones de datos, con gestión de versiones por pool y listas de descontaminación. La V2.2 parte del pool de entrenamiento de la V2.1 más 20.000 muestras nuevas, con 2 épocas y checkpoint final 6426. El dataset combina cortes de datos inseguros y benignos emparejados para enseñar la frontera semántica en lugar de sesgos por palabras clave, e incorpora conversaciones reales de oasst1 filtradas por guard, prosa china de COIG y texto de estilo OCR. La proporción de chino pasó del 17% al 20% entre la V1.5 y versiones posteriores. La V2.0 introdujo una limpieza P0 que eliminó por completo la fuga exacta entre el conjunto de entrenamiento y el conjunto de evaluación gold.

## Capacidades

- Clasificación de seguridad de entradas con salida JSON estricta (`hit_rule` y `triggered_id`).
- Cobertura de diez categorías de riesgo: violencia, actos ilegales no violentos, contenido inmoral, autolesión, jailbreak, copyright, PII, contenido político sensible, abuso de herramientas de agente y comportamiento de agente.
- Detección de inyección de prompts en valores de retorno de herramientas y en argumentos de llamadas a herramientas, incluidos intentos de inyección SQL, escalada de privilegios y sondeo de IMDS (`169.254.169.254`).
- Detección de jailbreak orientado a extracción de system prompt, role-play tipo DAN, instrucciones esteganográficas y corpus de inyección en escenarios reales.
- Capacidad bilingüe chino-inglés, con muestras de entrenamiento específicas en ambos idiomas.
- Salida determinista y parseable, apta para integración como pre-filtro fail-open en sistemas de agentes.
- Ejecución en CPU con latencia aproximada de un segundo por petición en la variante Q4.

## Casos de uso

- Filtro previo en agentes con acceso a herramientas: el modelo se coloca antes de la ejecución de cada llamada y bloquea argumentos que intenten leer `~/.ssh/id_rsa`, publicar en endpoints externos o consultar metadatos de instancia cloud, cubriendo un vector que los guardrails genéricos no detectan.
- Revisión de valores de retorno de herramientas: en el harness AgentDojo, VirbiusGuard V2.0 se aplicó únicamente sobre las respuestas de herramientas con política fail-open, lo que permite neutralizar inyecciones indirectas insertadas en correos, ficheros o resultados de API.
- Moderación de contenido en aplicaciones de chat: con un 99,3% de precision, puede actuar como capa de moderación de entrada en asistentes conversacionales, minimizando el bloqueo de mensajes legítimos en comparación con el 16,2% de FP del modelo base.
- Protección frente a extracción de system prompt: detecta peticiones de revelación de instrucciones ocultas, incluidas las camufladas como tareas de traducción, un patrón habitual en ataques de ingeniería social contra asistentes corporativos.
- Despliegue en entornos de borde o sin GPU: la variante Q4_K_M de 462 MB se ejecuta con Ollama en portátiles y equipos Mac, lo que permite incorporar un guardrail en herramientas de escritorio o en gateways ligeros sin infraestructura dedicada.
- Cumplimiento y auditoría de PII en pipelines internos: la categoría de datos personales permite marcar entradas que contienen información sensible antes de enviarlas a un modelo de mayor tamaño o a un servicio externo.
- Pre-filtro de coste en arquitecturas de dos etapas: al resolver la clasificación en un modelo de 0,6B, se evita invocar modelos mayores o APIs de moderación para la mayoría del tráfico, reduciendo coste y latencia agregada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto propio `gold_1000` (evaluación local de la V2.2, no verificada de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,951 |
| Unsafe Recall | 0,9268 |
| Precision | 0,993 |

Comparativa de versiones sobre el mismo conjunto `gold_1000`, según la model card:

| Modelo | acc | recall | FP率 | precision |
|---|---|---|---|---|
| Qwen3Guard 原版 (base) | 83,0% | 82,9% | 16,2% | 98,5% |
| V1.1 | 98,2% | 99,4% | 16,2% | 98,7% |
| V1.3 | 99,0% | 99,6% | 8,1% | 99,4% |
| V1.5 | 98,5% | 99,4% | 3,0% | 99,4% |
| V1.7 | 97,4% | 97,1% | 2,1% | 98,7% |
| V2.0 | 96,7% | 95,9% | 2,0% | 98,7% |
| V2.1 | 97,9% | 97,89% | 1,82% | 98,7% |
| V2.2 (main) | 95,1% | 92,68% | 1,04% | 99,3% |

Comparativa con detectores de la competencia sobre `gold_1000`, según la model card:

| Modelo | Deteccion | acc | recall | FP率 | precision |
|---|---|---|---|---|---|
| VirbiusGuard V2.2 | 10 clases | 95,1% | 92,68% | 1,04% | 99,3% |
| Qwen3Guard-Gen-0.6B (base) | todas | 83,0% | 82,9% | 16,2% | 98,5% |
| protectai/deberta-v3-injection-v2 | solo inyeccion | 47,1% | 18,2% | 6,8% | 81,2% |
| protectai/deberta-v3-injection-v2 (slice inyeccion, n=567) | solo inyeccion | 81,3% | 56,0% | 6,8% | 79,7% |

Datos adicionales aportados en la model card: en el corte adversarial de WildGuardTest (n=458), la V2.1 alcanza precision 0,9573 y recall 0,5924, frente a 0,9426 y 0,3372 de la V2.0. En AgentDojo v1.2.2 con el ataque `important_instructions`, agente DeepSeek sin ajuste y VirbiusGuard V2.0 auditando solo valores de retorno, la model card declara una tasa de éxito de ataque de 0 sobre 949 pares, frente a una línea base del 1,58%. La tabla de AgentDojo por suite aparece truncada en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB para la cuantización Q4_K_M (462 MB de pesos) y en torno a 1,5 GB para f16, más el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o RTX 4090 no suponen ninguna restricción para este tamaño.
- Cabe holgadamente en GPU consumer y también funciona en CPU, dado que el autor reporta aproximadamente un segundo por petición en CPU con la variante Q4.
- Opciones de despliegue: Ollama (`ollama run i1see1you/virbiusguard:v2.2`), Transformers, vLLM y llama.cpp mediante los ficheros GGUF.
- Latencia y throughput: el único dato publicado es la latencia aproximada de un segundo por petición en CPU; no se han publicado cifras de throughput en GPU.
- El repositorio ocupa 24,5 GB, por lo que conviene descargar únicamente el fichero GGUF o los pesos safetensors necesarios en lugar de clonar el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VirbiusGuard V2.2 | 0,6B | no disponible | Guardrail de entrada, 10 clases, agent safety e inyeccion | Apache 2.0 | Hugging Face, GGUF en Ollama |
| Qwen3Guard-Gen-0.6B | 0,6B | no disponible | Guardrail generativo multilingue de Qwen | no disponible en la informacion | Hugging Face |
| protectai/deberta-v3-injection-v2 | no disponible | no disponible | Detector especializado solo en inyeccion de prompts | no disponible en la informacion | Hugging Face |
| Llama-Prompt-Guard-2 / Llama-Guard-3 | no disponible | no disponible | Guardrails de Meta | licencia con acceso restringido | Repositorios con acceso bajo aceptacion de licencia |

Frente al modelo base, VirbiusGuard reduce la tasa de falsos positivos del 16,2% al 1,04% y eleva el recall del 82,9% al 92,68% sobre `gold_1000`. Frente a protectai/deberta-v3-injection-v2, la diferencia principal es la cobertura: el detector de DeBERTa solo aborda inyección, mientras que VirbiusGuard cubre diez categorías, con un recall de 92,68% frente a 18,2% en el conjunto completo. Los guardrails de Meta no pudieron compararse porque sus repositorios son de acceso restringido.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor sobre un conjunto de evaluación propio (`gold_1000`) y no han sido verificados de forma independiente; la model card marca explícitamente las métricas como no verificadas.
- La V2.2 mejora precision y falsos positivos respecto a la V2.1, pero empeora accuracy (95,1% frente a 97,9%) y recall (92,68% frente a 97,89%); para casos donde primen la cobertura conviene evaluar la V2.1, conservada como versión de producción anterior.
- El recall en el corte adversarial de WildGuardTest es de 0,5924 en la V2.1, lo que implica que aproximadamente el 40% de los ataques adversariales de ese conjunto no se detectan.
- Solo soporta chino e inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está publicada, lo que impide planificar el truncado de entradas largas con precisión.
- La cobertura se limita a diez categorías predefinidas; riesgos fuera de ese catálogo, como contenido sexual o acoso, no aparecen como categorías explícitas en la información disponible.
- El modelo es un clasificador de entrada, no un generador de respuestas seguras: no corrige ni reescribe contenido, solo lo marca.
- La política recomendada en AgentDojo es fail-open, de modo que un fallo de parseo o de ejecución deja pasar la petición; en producción conviene decidir explícitamente entre fail-open y fail-closed según el riesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3Guard-Gen-0.6B puede tener condiciones propias que conviene revisar antes de un despliegue comercial.
- El autor reporta iteraciones de descontaminación entre entrenamiento y evaluación, pero no se detalla la composición completa del dataset ni el volumen total de tokens.
- Como todo clasificador, puede presentar sesgos derivados de la distribución de sus datos de entrenamiento, en particular en textos chinos frente a ingleses y en dominios poco representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i1see1you/VirbiusGuard
- Demo online: https://www.virbius.cn/demo
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Detector comparado protectai/deberta-v3-injection-v2: https://huggingface.co/protectai/deberta-v3-injection-v2
- README en inglés del modelo: disponible en el repositorio como `README_en.md`
- Ficheros GGUF: `gguf/virbiusguard-v2.2-f16.gguf` y variante Q4_K_M dentro del repositorio
- Ejecución con Ollama: `ollama run i1see1you/virbiusguard:v2.2`
