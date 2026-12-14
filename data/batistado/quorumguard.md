# batistado/QuorumGuard

## Resumen

QuorumGuard es un controlador de consenso agnostico al modelo y un planificador de prioridades con preemption cuantica para comites multi-agente de LLM asincronos. Lo desarrolla el usuario batistado y se publica bajo licencia Apache 2.0 en Hugging Face. No es un modelo de lenguaje entrenado desde cero: es un componente de orquestacion que opera sobre logits pre-compromiso, DAG de procedencia y cuantos de decodificacion con prioridad, sin modificar los pesos de los modelos subyacentes.

El proyecto se apoya en un benchmark propio, QuorumBench, y en un paper de 8 paginas presentado en IEEE SysCon 2027. La model card declara como modelos base a Qwen2.5-3B-Instruct, Qwen2.5-7B-Instruct, Qwen2.5-Coder-14B-Instruct, SmolLM2-1.7B-Instruct y Granite-3.1-8B-Instruct, lo que indica que el sistema se ha evaluado con varios modelos de distintos tamanos en lugar de con un unico backbone.

Su relevancia actual radica en que aborda dos problemas practicos de los sistemas multi-agente: la latencia de cola (tail latency) cuando varios agentes compiten por el mismo servidor de inferencia, y la agregacion de respuestas divergentes mediante entropia semantica y mecanismos de quorum con hedging. Al ser agnostico al modelo y compatible con vLLM, puede integrarse en infraestructuras existentes sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador de consenso y planificador de prioridades agnostico al modelo; opera sobre modelos transformer subyacentes (Qwen2.5, SmolLM2, Granite 3.1) |
| Parametros totales | No disponible (no es un modelo con pesos propios; hereda los del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio tiene 0.0 GB; se distribuye como paquete Python via pip) |

## Arquitectura y entrenamiento

QuorumGuard no entrena pesos nuevos ni aplica fine-tuning sobre los modelos base. Su mecanismo se compone de tres piezas: un controlador de consenso basado en "claim-genealogy-gated hedged quorums", que utiliza DAG de procedencia para decidir cuando un quorum de agentes es valido; un mecanismo de "priority dissent preemption" que permite interrumpir la decodificacion de agentes de baja prioridad cuando un agente disidente de mayor prioridad necesita recursos; y un planificador de cuantos de decodificacion con prioridad (Priority = -10) implementado tanto en un servidor PyTorch MPS con DynamicCache como en planificadores compatibles con vLLM.

La agregacion de respuestas se apoya en entropia semantica y en logits pre-compromiso, es decir, se toman decisiones de consenso antes de que cada agente fije su token de salida. El proyecto incluye un benchmark propio (QuorumBench) y un paper de 8 paginas para IEEE SysCon 2027. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF o DPO, porque el sistema no se entrena en el sentido convencional.

## Capacidades

- Orquestacion de comites multi-agente con agregacion por quorum y hedging.
- Control de consenso basado en DAG de procedencia y entropia semantica.
- Planificacion de prioridades con preemption cuantica durante la decodificacion.
- Compatibilidad con servidores vLLM y con un servidor PyTorch MPS propio.
- Agnostico al modelo: funciona con Qwen2.5 (3B, 7B, 14B Coder), SmolLM2-1.7B-Instruct y Granite-3.1-8B-Instruct.
- Integracion via paquete Python instalable con pip desde el repositorio GitHub.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido propias del controlador.

## Casos de uso

- Comites de revision de codigo multi-agente: varios agentes (por ejemplo, Qwen2.5-Coder-14B y Qwen2.5-7B) revisan un mismo pull request y QuorumGuard agrega sus veredictos mediante quorum con hedging, evitando que una minoria ruidosa bloquee la decision.
- Sistemas de atencion al cliente con varios especialistas: un agente generalista y otro de escalado compiten por el mismo servidor; la preemption por prioridad garantiza que las consultas urgentes no queden detras de tareas de baja prioridad en la cola de decodificacion.
- Moderacion de contenido con consenso: se consulta a modelos de distinto tamano y se exige quorum antes de marcar contenido como infractor, reduciendo falsos positivos por alucinacion de un unico agente.
- Pipelines de generacion aumentada con verificacion cruzada: un agente redacta y otros verifican; el DAG de procedencia registra que afirmacion proviene de que agente y permite auditar la cadena de decision.
- Investigacion academica sobre sistemas multi-agente: QuorumBench y el simulador QuorumGuard-Explorer permiten reproducir experimentos de consenso, latencia de cola y entropia semantica con modelos de 1.7B a 14B.
- Despliegue en entornos con recursos limitados: al funcionar con SmolLM2-1.7B-Instruct, el sistema puede ejecutarse en una unica GPU consumer mientras se mantiene la logica de consenso y prioridades.
- Evaluacion de tail latency en servidores compartidos: el planificador de prioridades permite medir y reducir la latencia p99 cuando multiples agentes comparten el mismo motor de inferencia vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona QuorumBench y un paper de IEEE SysCon 2027, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: depende del modelo base elegido. SmolLM2-1.7B-Instruct puede ejecutarse en torno a 4-6 GB en cuantizacion de 8 bits; Qwen2.5-7B-Instruct requiere aproximadamente 14-16 GB en FP16 o 8-10 GB en 8 bits; Qwen2.5-Coder-14B-Instruct necesita alrededor de 28-32 GB en FP16.
- GPU recomendadas: A100 o H100 para los modelos de 7B a 14B en produccion; RTX 4090 para 7B en FP16 o 14B cuantizado; RTX 3090 o 4080 para 7B cuantizado; GPUs consumer de 8-12 GB para SmolLM2-1.7B.
- Cabe en GPU consumer: si, con SmolLM2-1.7B-Instruct y con Qwen2.5-7B-Instruct cuantizado.
- Opciones de despliegue: vLLM (planificadores compatibles con prioridad), servidor PyTorch MPS propio con DynamicCache, e integracion via pip desde el repositorio GitHub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Sistema | Tipo | Modelos base | Licencia | Disponibilidad |
|---|---|---|---|---|
| QuorumGuard | Controlador de consenso y planificador de prioridades | Qwen2.5 (3B, 7B, 14B), SmolLM2-1.7B, Granite-3.1-8B | Apache 2.0 | Hugging Face, GitHub, Space |
| AutoGen (Microsoft) | Framework multi-agente | Agnostico | MIT | GitHub, PyPI |
| LangGraph | Framework de grafos de agentes | Agnostico | MIT | GitHub, PyPI |
| CrewAI | Framework de agentes por roles | Agnostico | MIT | GitHub, PyPI |

No se dispone de datos de rendimiento comparativo entre QuorumGuard y estos frameworks en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene 0.0 GB, por lo que no contiene pesos descargables; el uso real requiere clonar el codigo desde GitHub e instalar via pip.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un nivel de adopcion muy bajo y poca validacion externa.
- No se documentan sesgos conocidos, pero al heredar el comportamiento de los modelos base, arrastra los sesgos de Qwen2.5, SmolLM2 y Granite 3.1.
- Riesgo de alucinacion: el controlador no elimina las alucinaciones de los agentes; solo agrega sus respuestas mediante quorum, por lo que un quorum de agentes equivocados puede consolidar un error.
- No se especifican limitaciones de contexto o idioma propias; dependen del modelo base seleccionado.
- La licencia Apache 2.0 permite uso comercial, pero el paper esta asociado a IEEE SysCon 2027 y conviene verificar los terminos de publicacion antes de reutilizar figuras o resultados.
- La compatibilidad con vLLM se menciona para planificadores de prioridad, pero no se detalla la version minima ni el grado de soporte oficial.
- El proyecto se presenta como trabajo academico en curso; no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/batistado/QuorumGuard
- Dataset QuorumBench: https://huggingface.co/datasets/batistado/QuorumBench
- Space interactivo QuorumGuard-Explorer: https://huggingface.co/spaces/batistado/QuorumGuard-Explorer
- Repositorio GitHub: https://github.com/batistado/quorumguard
- Paper PDF (referenciado en la model card): paper/main.pdf del repositorio GitHub
