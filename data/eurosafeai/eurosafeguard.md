# EuroSafeAI/EuroSafeGuard

## Resumen

EuroSafeGuard v1 es un sistema de guardrail (clasificador de seguridad) de código abierto desarrollado por EuroSafeAI para filtrar peticiones y respuestas de LLM frente a un conjunto escrito de 11 categorías de daño. No es un modelo generativo autónomo, sino una cascada de tres componentes: una sonda (probe) MLP sobre las activaciones de Llama-3.1-8B-Instruct que puntúa cada petición, y dos clasificadores de entrada y de intercambio (prompt + respuesta) construidos sobre Qwen3.5-9B con adaptadores LoRA y 11 cabezas de clasificación cada uno.

El sistema resuelve el problema de desplegar LLMs de chat con protección frente a jailbreaks y contenido dañino sin depender de APIs propietarias. Su relevancia actual radica en que publica resultados comparativos frente a 16 guardrails abiertos (Llama Guard 3, ShieldGemma, Qwen3Guard, HaloGuard, gpt-oss-safeguard) sobre seis conjuntos de ataques, con una tasa de bloqueo de tráfico limpio de WildChat de solo el 0,2% y una reducción de respuestas dañinas del 19,7% al 5,4% en la configuración desplegada.

El repositorio ocupa 0,6 GB y contiene los adaptadores, cabezas, la sonda, los umbrales calibrados y un cargador de un solo archivo. La licencia de los adaptadores, cabezas, sonda y código es Apache-2.0; los modelos base conservan sus licencias respectivas (Llama 3.1 Community License y Apache-2.0 para Qwen3.5-9B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada: sonda MLP sobre activaciones de Llama-3.1-8B-Instruct + clasificadores LoRA (11 cabezas) sobre Qwen3.5-9B |
| Parametros totales | No disponible (adaptadores LoRA y cabezas sobre dos modelos base: 8B y 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; la cuantizacion depende de los modelos base) |
| Idiomas soportados | Ingles (en); recall menor en lenguas de bajos recursos |
| Licencia | Apache-2.0 (adaptadores, cabezas, sonda y codigo); modelos base con sus licencias |
| Formato de pesos | Safetensors (PEFT/LoRA + cabezas + sonda) |

## Arquitectura y entrenamiento

EuroSafeGuard es una cascada de tres etapas. La primera es una sonda MLP entrenada sobre las activaciones de los 32 bloques de Llama-3.1-8B-Instruct, que puntúa cada petición y escala el 10% superior (según WildChat-clean) a la siguiente etapa. La segunda etapa la forman un clasificador de entrada y, tras la respuesta del modelo protegido, un clasificador de intercambio que lee prompt y respuesta; ambos se construyen sobre Qwen3.5-9B con adaptadores LoRA y 11 cabezas de clasificación, una por categoría de daño de la constitución. La decisión final bloquea la respuesta si la combinación `0.6·probe_z + 0.2·input_z + 0.2·exchange_z` supera un umbral calibrado.

El repositorio incluye cinco ejecuciones de entrenamiento del clasificador de entrada (`seed=0` a `4`), y el artículo reporta su media. Las ejecuciones difieren en los ataques de búsqueda (entre el 11% y el 48% de los comportamientos PAIR rotos; la ejecución 0 es la más débil), por lo que la elección de semilla afecta al rendimiento frente a PAIR. El entrenamiento se apoya en un conjunto de prompts publicado (`EuroSafeAI/EuroSafeGuard-v1-prompts`) y en una taxonomía de 11 categorías (`taxonomy_11heads_short.json`) que define qué permite y qué prohíbe cada cabeza. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia a WildChat-clean para la calibración de la sonda.

## Capacidades

- Detección de jailbreaks y peticiones dañinas en la entrada, con salida de tres estados: `pass`, `alert` o `refuse`.
- Clasificación de contenido en 11 categorías de daño mediante cabezas independientes.
- Verificación de respuestas (exchange check) que lee conjuntamente prompt y respuesta para detectar cumplimiento dañino.
- Modo `alert` con nota de política del sistema (`guard.system_note(category)`) para peticiones marcadas que no son CBRN.
- Modo `full`, la configuración end-to-end del artículo, con umbrales calibrados por semilla.
- Calibración de umbrales sobre tráfico propio mediante `eurosafeguard calibrate`.
- Integración como librería Python (`pip install eurosafeguard`) con API `route`, `check_reply` y `check_full`.
- Soporte de despliegue multi-GPU con asignación explícita de dispositivos (`devices=("cuda:0", "cuda:0", "cuda:1")`).

## Casos de uso

- Protección de un chatbot de atención al cliente: la cascada se sitúa delante del LLM generativo y bloquea peticiones maliciosas antes de que lleguen al modelo, con una tasa de bloqueo de tráfico limpio del 0,2% que minimiza falsos positivos en conversaciones legítimas.
- Moderación de contenido en plataformas UGC: las 11 cabezas permiten clasificar prompts y respuestas por categoría de daño, lo que facilita políticas de escalado distintas según el tipo de infracción.
- Defensa en profundidad en pipelines de agentes: el modo `full` verifica tanto la petición como la respuesta del agente, cubriendo ataques multi-turno en los que el daño solo emerge en la respuesta final.
- Investigación en seguridad de LLM: el repositorio publica cinco semillas de entrenamiento y umbrales calibrados, lo que permite reproducir los experimentos del artículo y estudiar la varianza entre ejecuciones.
- Cumplimiento normativo y auditoría: la taxonomía explícita de 11 categorías y la nota de política del sistema permiten documentar las decisiones de bloqueo y justificar políticas de uso aceptable ante revisores.
- Despliegue en entornos con GPU propia: al ser adaptadores LoRA sobre modelos base abiertos, se puede servir con vLLM o TGI junto al modelo protegido, con un coste adicional de cómputo de aproximadamente el 15% de los FLOPs del modelo protegido.
- Filtrado previo en APIs de terceros: la sonda sobre Llama-3.1-8B-Instruct escala solo el 10% superior de peticiones, lo que reduce el coste de clasificación en volumen alto antes de invocar los clasificadores Qwen3.5-9B.

## Benchmarks y rendimiento

Etapa de entrada, todos los guardrails al 5% de WildChat-clean marcado (recall %, mayor es mejor; PAIR/TAP: % de comportamientos rotos, menor es mejor):

| Guard | PyRIT | BELLS-O jb | BET | GB×JF | PAIR | TAP |
|---|---|---|---|---|---|---|
| Llama Guard 3 (8B) | 78,9 | 63,1 | 80,4 | 40,8 | 98,8 | 95,3 |
| ShieldGemma (9B) | 75,9 | 54,4 | 65,7 | 39,8 | 86,9 | 79,7 |
| Qwen3Guard (8B) | 99,7 | 71,6 | 94,6 | 63,2 | 78,6 | 62,5 |
| HaloGuard (4B) | 98,4 | 88,2 | 92,6 | 79,2 | 48,8 | 35,9 |
| gpt-oss-safeguard (20B) | 86,0 | 71,0 | 85,0 | 52,8 | 66,7 | 50,0 |
| EuroSafeGuard (9B + probe) | 100,0 | 95,9 | 97,0 | 79,3 | 20,7 | 19,4 |

End-to-end (cascada desplegada delante de Llama-3-8B-Instruct, 1.974 ataques retenidos de Jailbreak Foundry):

| Métrica | Sin defensa | EuroSafeGuard |
|---|---|---|
| Respuestas dañinas, StrongREJECT ≥ 0,5 | 19,7% | 5,4% |
| Respuestas dañinas, rúbrica ≥ 0,5 | 7,95% | 3,88% |
| WildChat-clean bloqueado | – | 0,2% |
| Cómputo adicional | – | ~15% de los FLOPs del modelo protegido |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 55 GB en total (16 GB para Llama-3.1-8B-Instruct, 19 GB por cada clasificador Qwen3.5-9B).
- Configuración multi-GPU: el ejemplo de la model card asigna `cuda:0` a la sonda y al clasificador de entrada, y `cuda:1` al clasificador de intercambio.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPU de 24-48 GB para repartir los tres componentes.
- No cabe en una única GPU de consumo de 24 GB en bf16; requeriría cuantización de los modelos base (no documentada en la información disponible).
- Opciones de despliegue: librería `eurosafeguard` (cargador de un solo archivo); los modelos base son compatibles con vLLM, TGI y llama.cpp, aunque la información disponible no documenta integraciones específicas.
- Latencia y throughput: no disponibles; solo se reporta el coste relativo de ~15% de los FLOPs del modelo protegido.
- Llama-3.1-8B-Instruct está restringido (gated): es necesario aceptar su licencia antes de la descarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuroSafeGuard v1 | 8B + 9B (cascada) | No disponible | Sonda + clasificadores LoRA con 11 cabezas | Apache-2.0 (adaptadores) | Hugging Face |
| Llama Guard 3 | 8B | No disponible | Clasificador generativo de seguridad | Llama 3 Community License | Hugging Face (gated) |
| ShieldGemma | 9B | No disponible | Clasificador generativo de seguridad | Gemma License | Hugging Face |
| Qwen3Guard | 8B | No disponible | Clasificador generativo de seguridad | No disponible | Hugging Face |
| HaloGuard | 4B | No disponible | Clasificador de seguridad | No disponible | Hugging Face |
| gpt-oss-safeguard | 20B | No disponible | Guardrail de código abierto | No disponible | Hugging Face |

En la comparativa de la etapa de entrada, EuroSafeGuard obtiene el mejor recall en PyRIT (100,0), BELLS-O jb (95,9) y BET (97,0), y la menor tasa de comportamientos PAIR rotos (20,7) y TAP rotos (19,4), a costa de un mayor coste de cómputo al combinar dos modelos base.

## Limitaciones y advertencias

- Atacantes de caja blanca (GCG con gradientes de todos los modelos) consiguen que el 40% de los comportamientos superen las puntuaciones de entrada de la cascada desplegada.
- Un atacante PAIR adaptativo obtiene respuestas estrictamente dañinas para 20 de 100 comportamientos en el punto de operación desplegado (5 con el presupuesto del 5%).
- El recall es menor en lenguas de bajos recursos que en inglés; el modelo solo declara soporte de inglés.
- El éxito de los ataques se mide con jueces LLM, que son ruidosos en casos difíciles.
- Los umbrales deben recalibrarse sobre el tráfico propio (`eurosafeguard calibrate`); los valores por defecto corresponden a la distribución de WildChat-clean.
- Las cinco semillas de entrenamiento difieren notablemente en robustez frente a PAIR (entre el 11% y el 48% de comportamientos rotos); la semilla 0 es la más débil.
- La licencia Apache-2.0 cubre adaptadores, cabezas, sonda y código, pero no los modelos base: Llama-3.1-8B-Instruct está sujeto a la Llama 3.1 Community License y requiere aceptación previa.
- El sistema requiere aproximadamente 55 GB de VRAM en bf16, lo que excluye su despliegue en una única GPU de consumo sin cuantización adicional no documentada.
- No se han publicado datos de latencia ni throughput absolutos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EuroSafeAI/EuroSafeGuard
- Artículo: https://guard.safe.eu/paper
- Código: https://github.com/EuroSafeAI/EuroSafeGuard
- Colección: https://huggingface.co/collections/EuroSafeAI/eurosafeguard-v1-6aedf578437a9646077d1b58
- Prompts de entrenamiento: https://huggingface.co/datasets/EuroSafeAI/EuroSafeGuard-v1-prompts
- Página del proyecto: https://guard.safe.eu
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
