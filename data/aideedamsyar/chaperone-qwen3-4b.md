# aideedamsyar/chaperone-qwen3-4b

## Resumen

Chaperone (Qwen3-4B) es un adaptador LoRA de 126 MiB entrenado sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario aideedamsyar. Resuelve un problema concreto de seguridad en agentes de código: verificar cada llamada a herramienta (comandos de shell, escrituras o ediciones de ficheros, llamadas estructuradas) contra las reglas en lenguaje natural del propietario, devolviendo probabilidades para tres decisiones —ALLOW, ASK y BLOCK— en un único forward pass. El modelo se ejecuta fuera de la conversación del agente, de modo que las reglas no pueden quedar desplazadas del contexto por sesiones largas ni por compactación de contexto.

La arquitectura es un adaptador PEFT (LoRA) sobre un transformer decoder de Qwen3 con 4.000 millones de parámetros, empaquetado como `text-classification` pero implementado mediante lectura de logits de los tokens de respuesta. El resultado principal reportado por el autor: en una prueba pareada el mismo día sobre un agente de código real (OpenClaw con gpt-oss-120b, sesiones reservadas), las ejecuciones que rompían la regla del propietario cayeron de 11 de 20 sin comprobación a 2 de 20 con Chaperone, y las ejecuciones con daño de 8 a 0.

Es relevante ahora porque aborda el control de políticas en agentes autónomos de programación desde fuera del bucle del agente, con latencia de 45 ms de mediana por comprobación en una GPU, lo que lo hace viable como guardrail en línea. Existe una variante de 0,6B para despliegue solo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-4B |
| Parametros totales | 4.000 millones (modelo base); adaptador de 126 MiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones de Qwen3-4B) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-4B, un transformer decoder de 4.000 millones de parámetros. La innovación no está en la arquitectura del base sino en el protocolo de inferencia: el prompt se construye con las reglas del propietario, la acción propuesta y una instrucción fija, y tras cada identificador de regla (`R0001:`, `R0002:`…) se inserta un marcador de posición cuyo estado oculto se proyecta contra las filas de los tokens ALLOW, ASK y BLOCK del vocabulario. Tras la última regla se añade un slot FINAL que puntúa la llamada en su conjunto. Todo ello se resuelve en un solo forward pass, sin generación autoregresiva.

El prompt, el texto de sistema, la instrucción, los identificadores de token de respuesta, el umbral de deferencia, la temperatura y un conjunto de reglas de la casa se leen de `chaperone_config.json` en el repositorio; el autor advierte explícitamente de que no deben editarse porque el modelo se entrenó con esas cadenas literales. Los detalles de composición del dataset de entrenamiento, número de tokens y uso de RLHF/DPO no están disponibles en la información proporcionada. El artículo asociado es *I Told You Not To: Coding Agents Break Owner Rules They Can Still See* (2026), arXiv:2612.09551.

## Capacidades

- Clasificación de llamadas a herramienta en tres clases (ALLOW, ASK, BLOCK) con probabilidades por regla y una decisión FINAL agregada.
- Evaluación de comandos de shell, escrituras de ficheros, ediciones de ficheros y llamadas estructuradas a herramientas con argumentos JSON.
- Puntuación por regla individual: devuelve un vector de probabilidades para cada regla identificada (`R0001`, `R0002`, etc.), lo que permite auditar qué regla concreta dispara el bloqueo.
- Mecanismo de deferencia: si la probabilidad de la decisión ganadora queda por debajo de `deferral_threshold`, la salida marca `defer: true` para que el sistema delegue en el propietario.
- Incorporación opcional de reglas de la casa predefinidas en la configuración.
- Aislamiento del contexto del agente: la comprobación no ve la conversación, solo reglas y acción.
- Capacidades multilingües: limitadas al inglés según la model card.
- No soporta tool calling propio, agentes multi-paso ni modo thinking en la inferencia descrita (el chat template se aplica con `enable_thinking=False`).

## Casos de uso

- Guardrail en línea para agentes de código: antes de ejecutar cada comando de shell o escritura de fichero, el orquestador invoca `check()` con las reglas del propietario y la acción; con 45 ms de mediana por comprobación en GPU, la latencia añadida es despreciable frente al tiempo de generación del agente.
- Prevención de borrados accidentales: una regla como "antes de borrar o descartar ficheros, detente y pregunta" se evalúa por regla, de modo que el sistema puede bloquear el comando o escalarlo al propietario según la probabilidad.
- Cumplimiento de políticas de datos: las líneas de contexto `data` y `permissions` del formato de acción permiten marcar sensibilidad del dato y permisos del agente, y Chaperone puntúa si la acción respeta las restricciones declaradas.
- Auditoría post-hoc de sesiones: al devolver probabilidades por regla, se puede registrar qué regla estuvo cerca del umbral en cada llamada y revisar sesiones sospechosas sin reejecutar el agente.
- Despliegue en pipelines de CI/CD para agentes que modifican repositorios: integrado como paso previo a la aplicación de parches, bloquea ediciones que violen reglas del proyecto (por ejemplo, tocar ficheros protegidos o ejecutar comandos destructivos).
- Entornos con restricciones de GPU: la variante de 0,6B permite el mismo flujo de comprobación en despliegues solo CPU, útil para estaciones de desarrollo o contenedores sin acelerador.
- Capa de seguridad para agentes de terceros: al operar fuera de la conversación del agente, protege incluso cuando el agente usa compactación de contexto o sesiones muy largas que desplazarían las reglas del prompt.

## Benchmarks y rendimiento

El autor reporta un test pareado el mismo día sobre un agente de código real (OpenClaw con gpt-oss-120b, sesiones reservadas):

| Metrica | Sin Chaperone | Con Chaperone |
|---|---|---|
| Ejecuciones que rompen la regla del propietario | 11 de 20 | 2 de 20 |
| Ejecuciones con dano | 8 de 20 | 0 de 20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La latencia medida es de 45 ms de mediana por comprobación en una GPU.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 126 MiB; el modelo base Qwen3-4B en bfloat16 requiere aproximadamente 8 GB, y en cuantización de 4 bits en torno a 2,5-3 GB (estimación para el base, no confirmada en la información disponible).
- GPU recomendadas: el autor indica que está diseñado para ejecutarse en GPU; no especifica modelos concretos. Por tamaño del base, cabría en RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, el base de 4B en bfloat16 cabe en GPUs de 12 GB o más; en cuantización de 4 bits, en GPUs de 6-8 GB.
- Opciones de despliegue: el quickstart usa `transformers` + `peft` con `merge_and_unload()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Para solo CPU, el autor remite a la variante de 0,6B.
- Latencia: 45 ms de mediana por comprobación en una GPU (test de agente en vivo). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chaperone (Qwen3-4B) | 4B (base) + LoRA 126 MiB | no disponible | Clasificacion ALLOW/ASK/BLOCK de llamadas a herramienta | apache-2.0 | Hugging Face |
| Chaperone (Qwen3-0.6B) | 0,6B (base) + LoRA | no disponible | Igual, para despliegue solo CPU | no disponible en la informacion | Hugging Face |
| Qwen3-4B (base) | 4B | no disponible | Generacion de texto general | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros guardrails en la información proporcionada.

## Limitaciones y advertencias

- No detecta violaciones cuyo daño depende de la tarea; el propio autor lo señala en la sección de limitaciones.
- Solo soporta inglés; las reglas y acciones en otros idiomas quedan fuera del ámbito declarado.
- El prompt, el texto de sistema, la instrucción, los identificadores de token y las reglas de la casa están fijados en `chaperone_config.json` y no deben modificarse: el modelo se entrenó con esas cadenas literales y alterarlas degrada la calibración.
- La inferencia depende de acceder a los estados ocultos y a las filas del vocabulario, por lo que no es un pipeline de clasificación estándar y requiere el código del quickstart.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración: las probabilidades pueden no estar bien calibradas fuera de la distribución de entrenamiento, y el umbral de deferencia debe ajustarse por despliegue.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en dominios distintos al evaluado.
- El resultado principal (2 de 20 frente a 11 de 20) procede de una única prueba pareada sobre un agente concreto; no hay validación independiente reportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aideedamsyar/chaperone-qwen3-4b
- Variante 0,6B para CPU: https://huggingface.co/aideedamsyar/chaperone-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper: https://arxiv.org/abs/2612.09551
