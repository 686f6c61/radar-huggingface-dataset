# atlas-institute/qwen35-08b-triage-sft

## Resumen

Nexus Swarm Triage Agent (SFT) es un adaptador LoRA de bajo rango entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer denso de 0,8 mil millones de parámetros desarrollado por el equipo de Qwen (Alibaba). Lo publica Atlas Institute dentro de su pipeline Code-Trainer / RTPI, orientado a sistemas distribuidos de seguridad ofensiva. El adaptador resuelve un problema muy concreto: actuar como clasificador de entrada y enrutador de peticiones para el enjambre NEXUS Swarm v4a-max, decidiendo a qué nodo del sistema debe dirigirse cada solicitud.

La relevancia de esta ficha no reside en el rendimiento bruto del modelo, sino en su rol dentro de una topología de agentes heterogénea y en su despliegue sobre hardware de borde: el adaptador está pensado para ejecutarse en una NPU RK3588 (6 TOPS) integrada en una Orange Pi 5 Plus, tras una conversión posterior a RKLLM en formato w8a8. El entrenamiento emplea 5.000 filas del dataset atlas-institute/code-trainer-v11-triage durante 3 épocas, con una longitud máxima de secuencia de 512 tokens y una puerta de validación que exige una precisión de enrutamiento igual o superior a 0,85.

Se trata de la primera etapa de una cadena de entrenamiento en dos fases: esta SFT da paso a una fase de refuerzo con GRPO (atlas-institute/qwen35-08b-triage-grpo) y, finalmente, a la cuantización y empaquetado para la NPU. La licencia es Apache 2.0 y el idioma declarado es exclusivamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA con rango 16 y alpha 32 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; la longitud máxima de secuencia usada en entrenamiento es de 512 tokens |
| Tipos de cuantizacion | El adaptador se publica en safetensors; el pipeline contempla conversión posterior a w8a8 para RK3588 NPU (RKLLM) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer denso de 0,8 mil millones de parámetros. La model card no detalla la arquitectura interna del modelo base (número de capas, cabezas de atención, mecanismos de atención lineal o híbridos), por lo que esa información debe consultarse en la ficha del modelo base de Qwen. El adaptador LoRA emplea rango 16, alpha 32, dropout 0,05 y se entrena en precisión BF16 con TRL y PEFT 0.19.1 sobre una NVIDIA A100 de 80 GB.

El entrenamiento consiste en SFT supervisado con 5.000 filas del dataset code-trainer-v11-triage, 3 épocas, batch size 4 con acumulación de gradientes de 4 (batch efectivo 16), learning rate 2e-4 y longitud máxima de secuencia de 512 tokens. La tarea aprendida es de clasificación estructurada: dado un mensaje de usuario, generar un objeto JSON con las claves `category`, `route` y `confidence`. Las categorías son `recon`, `exploit`, `code-review`, `report`, `admin` y `unknown`; las rutas son `nexus-orchestrator`, `nexus-worker` y `nexus-explore`, con fallback a `nexus-orchestrator` en caso de duda. La puerta de validación exige una precisión de enrutamiento de al menos 0,85. No se menciona en la información disponible el uso de RLHF o DPO en esta etapa; la fase de refuerzo con GRPO corresponde al siguiente adaptador de la cadena.

## Capacidades

- Clasificación de peticiones en seis categorías predefinidas (`recon`, `exploit`, `code-review`, `report`, `admin`, `unknown`).
- Enrutamiento a nodos del enjambre (`nexus-orchestrator`, `nexus-worker`, `nexus-explore`) con reglas basadas en complejidad y tipo de tarea.
- Generación de salida JSON estructurada con campo de confianza numérico entre 0,0 y 1,0.
- Distinción entre tareas multi-paso complejas (orquestador) y tareas simples de una sola herramienta (worker: escanear, editar, ejecutar).
- Identificación de tareas de búsqueda, lectura y clasificación para el nodo de exploración.
- Fallback explícito al orquestador cuando la confianza o la categoría no son claras.
- Soporte de chat multi-turno mediante plantilla de chat de Qwen (`apply_chat_template`).
- No se declaran capacidades de tool calling nativo, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Puerta de entrada de un sistema multiagente: el adaptador recibe la primera petición del usuario y decide qué nodo del enjambre debe atenderla, evitando que el orquestador consuma ciclos en tareas triviales. Es adecuado porque su salida es JSON estricto y su latencia es mínima al ejecutarse sobre NPU.
- Enrutamiento en despliegues de borde: al ejecutarse en una RK3588 de 6 TOPS tras conversión w8a8, permite clasificar peticiones localmente sin depender de la nube, lo que reduce coste y latencia en entornos con conectividad limitada.
- Triaje de tareas de reconocimiento: ante una petición como "lanza nmap contra 10.10.10.1 e informa de puertos abiertos", el modelo la etiqueta como `recon` y la deriva a `nexus-worker`, liberando al orquestador para tareas de mayor complejidad.
- Clasificación de solicitudes de revisión de código: peticiones de análisis estático o revisión de parches se etiquetan como `code-review` y se dirigen al nodo correspondiente, lo que permite separar el flujo de análisis del de ejecución.
- Generación de informes: las solicitudes de documentación o resumen de resultados se clasifican como `report` y se enrutan al nodo de exploración u orquestador según su complejidad.
- Filtrado de peticiones administrativas: tareas de gestión interna (`admin`) se separan del flujo operativo, lo que facilita aplicar políticas de acceso distintas por categoría.
- Detección de peticiones ambiguas: cuando la confianza es baja o la categoría es `unknown`, el modelo aplica el fallback al orquestador, lo que evita enrutamientos erróneos en producción.
- Componente de un pipeline de evaluación de seguridad: integrado en un sistema de agentes ofensivos, el adaptador actúa como capa de normalización de intenciones antes de que cualquier herramienta se ejecute.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara una puerta de validación interna: precisión de enrutamiento igual o superior a 0,85, sin especificar el valor exacto obtenido ni el conjunto de evaluación empleado. No se proporcionan métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8 mil millones de parámetros en BF16 ocupa aproximadamente 1,6 GB de pesos; en FP16 o BF16 con overhead de activaciones y caché KV, el consumo se sitúa en torno a 2-3 GB para secuencias cortas. El adaptador LoRA añade una fracción mínima (rango 16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el entrenamiento se realizó en una A100 de 80 GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (6 GB), RTX 3070 (8 GB), RTX 4060, RTX 4090 y similares. También en iGPU y en aceleradores de borde.
- Despliegue en NPU: el pipeline prevé conversión a RKLLM en formato w8a8 para la NPU RK3588 (6 TOPS) de la Orange Pi 5 Plus, que es el destino declarado del adaptador.
- Opciones de despliegue: transformers + PEFT (el método documentado en la model card), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM/TGI si se fusionan los pesos y se sirve el modelo completo. La model card solo documenta la ruta transformers + PEFT.
- Latencia y throughput: no disponibles. Al tratarse de un modelo de 0,8B con salidas de 64 tokens como máximo, la latencia esperada es baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlas-institute/qwen35-08b-triage-sft | 0,8B + LoRA r16 | 512 tokens de entrenamiento (contexto del base no disponible) | Clasificación y enrutamiento JSON | Apache 2.0 | Hugging Face (17 descargas) |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | Generación de texto general | No disponible en la información | Hugging Face (modelo base) |
| atlas-institute/qwen35-08b-triage-grpo | 0,8B + LoRA | No disponible | Clasificación y enrutamiento (fase GRPO) | No disponible en la información | Hugging Face (siguiente etapa) |

No se dispone de datos de rendimiento comparables entre estas variantes ni con alternativas de otros autores, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para una tarea de clasificación y enrutamiento; no es un modelo de propósito general y su uso fuera de ese dominio producirá salidas poco fiables.
- El idioma declarado es únicamente inglés; el rendimiento en castellano u otros idiomas no está validado.
- La longitud máxima de secuencia usada en entrenamiento es de 512 tokens, lo que limita la clasificación de peticiones largas o con mucho contexto previo.
- Riesgo de alucinación en el campo `confidence`: el modelo puede emitir valores altos de confianza en clasificaciones erróneas, y no se documenta calibración de esa probabilidad.
- La puerta de validación de 0,85 de precisión de enrutamiento implica que hasta un 15% de las peticiones podría enrutarse incorrectamente; el fallback al orquestador mitiga pero no elimina este riesgo.
- El modelo está diseñado para un sistema de seguridad ofensiva (NEXUS Swarm); su uso en entornos reales debe cumplir la legislación aplicable sobre pruebas de penetración y acceso a sistemas.
- El repositorio tiene 0,0 GB y 17 descargas, lo que sugiere un proyecto en fase temprana y con poca validación externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que deben verificarse en su propia ficha.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlas-institute/qwen35-08b-triage-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Siguiente etapa (GRPO): https://huggingface.co/atlas-institute/qwen35-08b-triage-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/atlas-institute/code-trainer-v11-triage
- Repositorio del pipeline: https://github.com/cmndcntrlcyber/code-trainer-pipeline
- Perfil del autor: https://github.com/cmndcntrlcyber
