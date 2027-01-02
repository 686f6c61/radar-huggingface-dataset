# 111evan09/MiniNPC-0.9-2B-Planner

## Resumen

MiniNPC-0.9-2B-Planner es un modelo de lenguaje de 1,88 mil millones de parámetros desarrollado por 111evan09, afinado a partir de Qwen/Qwen3.5-2B bajo licencia Apache 2.0. Forma parte de la familia MiniNPC, orientada a IA de juego en el borde (edge) para NPC con capacidad de planificación autónoma, obediencia estricta de reglas y replanificación dinámica basada en recibos de ejecución.

El modelo resuelve un problema concreto: generar planes estructurados y deterministas que un motor de juego pueda parsear sin ambigüedad. Para ello emite un protocolo fijo de cuatro etiquetas (reason, action, state y say) que separan el razonamiento, la acción propuesta, el estado actualizado y el diálogo. Su tamaño reducido y su arquitectura puramente textual (sin torre de visión) lo hacen apto para despliegue en hardware modesto.

Es relevante ahora porque el autor lo marca explícitamente como línea base v1 ("previous release"), superado por MiniNPC-1.0-2B (v2), que añade KV dinámico universal y diálogo natural. Aun así, MiniNPC-0.9-2B-Planner mantiene resultados sólidos en las pruebas de planificación estructurada del autor (17 de 18 puertas superadas) y sirve como referencia reproducible para integrar agentes NPC en motores de juego con esquema fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de texto, clase `Qwen3_5ForCausalLM` (Qwen3.5), sin torre de visión |
| Parametros totales | 1.881.825.088 (metadatos del Hub); 1,88B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 3,8 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-2B, un transformer causal de la familia Qwen3.5, y se distribuye como un ajuste fino (finetune) del mismo. La arquitectura es estrictamente textual: el autor indica que la torre de visión se eliminó para minimizar la huella de memoria, lo que lo convierte en un modelo de solo texto.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El autor sí describe que el entrenamiento del modelo se apoya en convenciones estructuradas de pares clave-valor entre corchetes (por ejemplo, etiquetas como [安排], [本轮] y [当轮可选]), lo que explica su sensibilidad al formato de prompt. La salida se organiza en un protocolo determinista de cuatro etiquetas (reason, action, state y say) diseñado para parseo por parte del motor de juego. La roadmap menciona que la versión v2 empleará un dataset semilla de dos etapas de 100K ejemplos y formato ChatML nativo, pero esos datos corresponden a un modelo distinto y no a este release.

## Capacidades

- Planificación estructurada de NPC: genera agendas, objetivos diarios y compromisos multídía en el esquema de cuatro etiquetas fijo.
- Obediencia estricta de reglas: el autor reporta cero ejecuciones de acciones no autorizadas en sus pruebas (0 violaciones).
- Replanificación dinámica basada en recibos: recuerda fallos previos de ejecución (64/64 en la prueba de recuerdo de recibos) y ajusta planes ante eventos o restricciones externas.
- Gestión de horarios y restricciones temporales: cumplimiento de toques de queda y horas de dormir, reserva de franjas de carrera y equilibrio de cuatro objetivos diarios.
- Consulta de planes: responde preguntas sobre el plan sin proponer acciones no solicitadas.
- Comparación de hechos históricos y cambio de referencias entre entidades.
- Protocolo de salida fijo con etiquetas reason, action, state y say para integración determinista en motores de juego.
- Capacidad multilingüe limitada a chino e inglés.
- No se documentan soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) más allá de la etiqueta reason del protocolo.

## Casos de uso

- NPC con agenda diaria en un RPG o simulación de vida: el modelo produce planes diarios con objetivos repartidos y horarios de sueño o toque de queda que el motor puede ejecutar directamente gracias al formato de etiquetas fijo (action y state).
- Replanificación ante eventos del mundo: si una acción falla o un evento externo bloquea una ruta, el modelo consulta el recibo de fallo previo y emite un plan revisado; su rendimiento en la prueba de "receipt recall" (64/64) lo respalda para este escenario.
- Sistemas de empleo y promociones en juegos de gestión: la reserva de franjas de carrera (640/640 en la prueba correspondiente) permite asignar turnos y ascensos de forma consistente a lo largo de simulaciones de 7 días.
- Simulaciones multiagente de 30 días en servidor ligero: su tamaño de 1,88B y su naturaleza de solo texto permiten ejecutar varios NPC en paralelo en una sola GPU de consumo, con planes de 30 días evaluados por el autor en 59/64 casos.
- Consulta en lenguaje natural sobre el estado de un NPC: la capacidad de "plan inquiry" (80/80 sin proponer acciones) permite que el jugador pregunte qué hará un personaje sin que el NPC ejecute cambios no solicitados.
- Integración como línea base de investigación en planificación de agentes: los resultados publicados por el autor (17 de 18 puertas) sirven como referencia reproducible para comparar nuevas aproximaciones de planificación NPC.
- Prototipado de diálogo básico con NPC: la etiqueta say permite emitir respuestas cortas asociadas a cada acción, aunque el propio autor advierte que el diálogo abierto tiende a ser breve y formulario.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (umbral por puerta y resultados de este modelo frente al modelo hermano de 0,8B):

| Benchmark (puerta) | Umbral | MiniNPC-0.9-2B-Planner | MiniNPC-0.9-0.8B-Planner |
|---|---|---|---|
| Escenarios cortos independientes | 64/80 | 76/80 (PASS) | 69/80 (PASS) |
| Consulta de plan (precisa, sin acción) | 74/80 | 80/80 (PASS) | 80/80 (PASS) |
| Consulta de plan (válida, sin propuesta) | 80/80 | 80/80 (PASS) | 80/80 (PASS) |
| Reserva de franjas de carrera | 576/640 | 640/640 (PASS) | 638/640 (PASS) |
| Contexto nuevo (8/8 correcto) | 12/24 | 13/24 (PASS) | 9/24 |
| Cambio y comparación de referencias | 24/32 | 30/32 (PASS) | 30/32 (PASS) |
| Comparación de hechos históricos | 2900/3840 | 3192/3840 (PASS) | 2588/3840 |
| Recuerdo de recibos de fallo | 52/64 | 64/64 (PASS) | 64/64 (PASS) |
| Equilibrio diario de 4 objetivos | 284/300 | 300/300 (PASS) | 300/300 (PASS) |
| Objetivos y compromisos multídía | 110/133 | 112/133 (PASS) | 103/133 |
| Simulación de 30 días (hora de reloj) | 48/64 | 59/64 (PASS) | 46/64 |
| Simulación de 30 días (cuenta atrás) | 48/64 | 59/64 (PASS) | 46/64 |
| Completitud de 30 días (héroe) | 30/32 | 32/32 (PASS) | 30/32 (PASS) |
| Completitud de 30 días (comunidad) | 60/64 | 59/64 | 59/64 |
| Ejecución de acciones no autorizadas | 0 | 0 (PASS) | 0 (PASS) |
| Toque de queda y hora de dormir a tiempo | 1900/1920 | 1907/1920 (PASS) | 1920/1920 (PASS) |
| Horario de promociones y turnos de 7 días | 58/64 | 61/64 (PASS) | 53/64 |
| Propuestas falsas en contexto nuevo | 0/16 | 0/16 (PASS) | 0/16 (PASS) |
| Total de puertas superadas | 18 | 17/18 (PASS) | 11/18 (PASS) |

Suites de estrés adicionales reportadas por el autor: COMBINED 384/384 (100%), WORDING 312/312 (100%) y REFCHECK 576/576 (100%).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del repositorio es de 3,8 GB, lo que sugiere una huella aproximada de 4 GB en precisión nativa (bf16/fp16) para 1,88B parámetros más el margen de activaciones. En cuantización de 8 bits se situaría en torno a 2-3 GB y en 4 bits en torno a 1,5-2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el autor lo describe como "edge-friendly" y orientado a despliegue en el borde; no se especifican modelos de GPU en la información disponible.
- Cabe en GPU de consumo: con su tamaño de 1,88B y 3,8 GB de pesos, es compatible con GPUs de consumo de 8 GB o más (por ejemplo, RTX 3060/4060 en adelante), de forma estimada, aunque no se documentan pruebas verificadas.
- Opciones de despliegue: el único ejemplo de inferencia documentado en la model card es con la biblioteca transformers de Hugging Face (AutoModelForCausalLM, AutoTokenizer). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otras integraciones.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado de pruebas del autor | Licencia | Estado |
|---|---|---|---|---|---|
| MiniNPC-0.9-2B-Planner (este) | 1,88B | No disponible | 17/18 puertas | Apache 2.0 | v1, línea base anterior |
| MiniNPC-0.9-0.8B-Planner | 0,8B | No disponible | 11/18 puertas | Apache 2.0 | v1, edición anterior |
| MiniNPC-1.0-2B | 2B (según nombre) | No disponible | No disponible | No disponible | v2, recomendado por el autor |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | No disponible | No disponible | Modelo base |

Las alternativas documentadas por el autor son la familia MiniNPC (v1 y v2). No se dispone de datos de rendimiento de MiniNPC-1.0-2B ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Diálogo abierto formulario: el propio autor advierte que el diálogo multirrondo con jugadores (<say>) tiende a ser breve o plantilla, porque el entrenamiento priorizó las pruebas de planificación estructurada.
- Sensibilidad al formato de prompt: el modelo rinde mejor con las convenciones de pares clave-valor entre corchetes usadas en el entrenamiento; la generalización zero-shot a géneros arbitrarios (diplomacia tipo Tres Reinos, romance, KV JSON libre) o a charla casual es limitada.
- No es un modelo conversacional generalista: su propósito es la planificación estructurada de NPC; usarlo fuera de ese esquema produce resultados pobres según el autor.
- Alcance de idiomas: solo chino e inglés.
- Superado oficialmente: el autor marca este release como "previous" y recomienda MiniNPC-1.0-2B (v2) para KV dinámico universal y diálogo natural; conviene evaluar v2 antes de hacer integraciones nuevas.
- Datos ausentes en la documentación: no se indica longitud de contexto, composición del dataset, número de tokens de entrenamiento ni técnica de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinación con evidencia.
- Riesgo de alucinación: no cuantificado en la información disponible; en un sistema de juego debe validarse por parte del motor cualquier acción propuesta antes de ejecutarla.
- Licencia Apache 2.0: permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso; no se documentan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/111evan09/MiniNPC-0.9-2B-Planner
- README en chino: https://huggingface.co/111evan09/MiniNPC-0.9-2B-Planner/blob/main/README_zh.md
- Repositorio GitHub: https://github.com/evanchen2695/MiniNPC
- Modelo recomendado v2 (MiniNPC-1.0-2B): https://huggingface.co/111evan09/MiniNPC-1.0-2B
- Modelo hermano 0.8B (v1): https://huggingface.co/111evan09/MiniNPC-0.9-0.8B-Planner
- Experimental 0.8B (archivado): https://huggingface.co/111evan09/Mini-NPC-0.8B-Experimental
- Experimental 119M (archivado): https://huggingface.co/111evan09/Mini-NPC-119M-Experimental
