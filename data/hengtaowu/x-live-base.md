# HengtaoWu/X-Live-Base

## Resumen

X-Live Base es un modelo de lenguaje conversacional bilingüe (chino e inglés) desarrollado por HengtaoWu, presentado en el artículo "X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents". Se trata de un ajuste fino del modelo Qwen3-30B-A3B-Instruct-2507, sobre el que se construye un modelo de frontend para agentes de voz en tiempo real, capaz de mantener diálogo natural con el usuario mientras coordina tareas asíncronas en segundo plano.

El modelo resuelve el problema de la concurrencia entre conversación y acción en agentes de voz: en lugar de esperar a que termine una tarea para responder al usuario, X-Live Base puede emitir llamadas a herramientas nativas (`delegate`, `update`, `inspect`, `cancel`) que gestionan tareas en segundo plano mientras continúa la interacción. Emplea una única corriente autorregresiva en la que el lenguaje natural y las llamadas a herramientas se generan con el mismo modelo.

Arquitectónicamente hereda la estructura MoE de Qwen3, con 30.532 millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token (denominación A3B del modelo base). Su relevancia actual radica en que aborda la latencia y la coordinación en agentes de voz, un área donde los modelos conversacionales convencionales no gestionan bien la ejecución concurrente de tareas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda de Qwen3-30B-A3B-Instruct-2507) |
| Parámetros totales | 30.532.122.624 |
| Parámetros activos | aproximadamente 3 mil millones (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards) |

## Arquitectura y entrenamiento

X-Live Base es un ajuste fino del modelo Qwen3-30B-A3B-Instruct-2507, que emplea una arquitectura de mezcla de expertos (MoE) con 30.532 millones de parámetros totales y aproximadamente 3 mil millones activos por token. El ajuste se orienta a un caso de uso específico: el frontend de un agente de voz en tiempo real que debe conversar con el usuario y, simultáneamente, coordinar tareas en segundo plano mediante cuatro llamadas a herramientas nativas.

El modelo utiliza una única corriente autorregresiva: tanto el lenguaje natural como las llamadas a herramientas se generan con el mismo modelo, sin decodificación separada. El repositorio incluye el tokenizador, la plantilla de chat (`chat_template.jinja`), un system prompt de frontend en inglés, los esquemas de las cuatro herramientas (`tools.json`) y metadatos del protocolo en tiempo de ejecución (`xlive_protocol.json`). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste. La variante X-Live Dual ofrece corrientes de diálogo y herramientas decodificadas de forma independiente; X-Live Base, en cambio, las unifica en una sola corriente.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Emisión de cuatro llamadas a herramientas nativas: `delegate` (iniciar tarea en segundo plano), `update` (modificar tarea activa), `inspect` (consultar estado de tarea activa) y `cancel` (detener tarea activa).
- Coordinación asíncrona de tareas mientras se mantiene el diálogo con el usuario.
- Soporte de function calling y tool use, con esquemas de herramientas incluidos en el repositorio.
- Plantilla de chat compatible con el formato de herramientas de Qwen3.
- Modo de generación sin thinking (`enable_thinking=False` en el ejemplo de la model card).
- Capacidad bilingüe limitada a chino e inglés; no se documentan otros idiomas.

## Casos de uso

- Agentes de voz en tiempo real: el modelo actúa como frontend conversacional que responde al usuario mientras delega tareas pesadas (búsquedas, reservas, consultas) mediante `delegate`, evitando silencios en la interacción.
- Asistentes de reservas y viajes: el ejemplo de la model card (buscar un vuelo sin escalas de Shanghái a Seattle) ilustra cómo el modelo conversa y lanza la búsqueda en segundo plano con `delegate`, consultando el estado con `inspect`.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con coordinación de tareas de backoffice (actualización de pedidos con `update`, cancelación con `cancel`).
- Orquestación de tareas largas: el modelo puede iniciar procesos que tardan minutos u horas y seguir hablando con el usuario, consultando el progreso con `inspect` y cancelando con `cancel` si es necesario.
- Integración en pipelines de agentes con tool calling: al exponer esquemas JSON de herramientas, puede conectarse a frameworks de agentes que interpreten las llamadas `delegate`/`update`/`inspect`/`cancel`.
- Prototipado de interfaces de voz bilingües chino-inglés: adecuado para demos y productos dirigidos a esos dos mercados.
- Investigación en agentes concurrentes: sirve como referencia para estudiar la generación unificada de diálogo y acciones frente a la decodificación separada de X-Live Dual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (30.532 millones de parámetros), se requieren aproximadamente 61 GB solo para los pesos, más memoria para el contexto y las activaciones; el tamaño del repositorio es de 61,1 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia en bfloat16 sin cuantizar; configuraciones multi-GPU también son viables.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en bfloat16; requeriría cuantización (no documentada en el repositorio) para acercarse a ese rango.
- Opciones de despliegue: transformers con `device_map="auto"` y bfloat16 según el ejemplo de la model card; vLLM, TGI, llama.cpp u Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| X-Live Base | 30.532 M totales, ~3 M activos (MoE) | no disponible | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3-30B-A3B-Instruct-2507 (modelo base) | 30.532 M totales, ~3 M activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| X-Live Dual | no disponible | no disponible | Apache 2.0 (según repositorio) | Hugging Face, ModelScope |

La comparación con el modelo base es directa: X-Live Base añade el protocolo de herramientas para agentes de voz concurrentes sobre Qwen3-30B-A3B-Instruct-2507. X-Live Dual es la variante del mismo proyecto con corrientes de diálogo y herramientas decodificadas de forma independiente. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la model card.
- Sesgos conocidos: no documentados; al derivar de Qwen3, puede heredar sesgos del modelo base y de sus datos de entrenamiento.
- La longitud de contexto no se especifica en la información disponible, lo que dificulta planificar despliegues con conversaciones largas.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- El modelo está especializado en el rol de frontend de agentes de voz; su uso como modelo generalista puede no ser óptimo frente al modelo base.
- Licencia Apache 2.0 para X-Live Base, pero el modelo Qwen subyacente y otros componentes conservan sus términos upstream; conviene revisarlos para uso comercial.
- El ejemplo de la model card usa decodificación greedy (`do_sample=False`); no se documentan parámetros de muestreo recomendados.
- El proyecto depende de archivos auxiliares (`tools.json`, `system_prompt.txt`, `xlive_protocol.json`) que deben usarse junto con los pesos para el funcionamiento previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HengtaoWu/X-Live-Base
- Artículo: https://huggingface.co/papers/2612.14829
- Página del proyecto: https://hengtaowu.github.io/xlive/
- Repositorio GitHub: https://github.com/HengtaoWu/xlive
- ModelScope: https://www.modelscope.cn/models/HengtaoWu/X-Live-Base
- Variante X-Live Dual en Hugging Face: https://huggingface.co/HengtaoWu/X-Live-Dual
- Variante X-Live Dual en ModelScope: https://www.modelscope.cn/models/HengtaoWu/X-Live-Dual
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
