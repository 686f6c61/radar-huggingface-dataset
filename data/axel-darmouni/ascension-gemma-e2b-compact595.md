# axel-darmouni/ascension-gemma-e2b-compact595

## Resumen

Ascension · Gemma E2B compact es un adaptador LoRA (PEFT) entrenado sobre `google/gemma-4-E2B-it` para actuar como política especializada de selección de acciones legales en Slay the Spire 2 v0.114.0 en Ascensión 10. Lo desarrolla el usuario axel-darmouni (equipo liderado por @axeld5) en el marco de una competición denominada White Circle Halo. No es un modelo de propósito general: es una política de juego que lee una observación textual compacta y un menú ordenado de acciones, y devuelve probabilidades sobre las opciones disponibles.

El adaptador se entrena sobre un conjunto de 595.505 decisiones depuradas de un cribado de 595.579 posiciones candidatas procedentes de 976 partidas. La innovación principal es la codificación de números como caracteres únicos para menús de hasta 36 opciones, lo que reduce la longitud de la secuencia de entrada y facilita que un modelo pequeño (E2B) maneje menús largos sin degradar el contexto.

Es relevante ahora como ejemplo de adaptación de un modelo base pequeño a una tarea de decisión secuencial con datos escasos y evaluación doble (imitación y juego real). El adaptador es de rango 16 sobre atención, con alpha 32, entrenado en BF16 sobre H200 con el trainer Halo 1.3.1. La licencia Apache 2.0 cubre solo las contribuciones originales; los derechos del videojuego pertenecen a Mega Crit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `google/gemma-4-E2B-it` |
| Parametros totales | no disponible (adaptador LoRA; el base es E2B) |
| Parametros activos | no disponible (no se indica si el base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16; no se publican cuantizaciones) |
| Idiomas soportados | no disponible (la política opera sobre observaciones textuales del juego) |
| Licencia | Apache 2.0 (solo contribuciones originales; ver LICENSE y NOTICE) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 16 (atención), alpha 32 |
| Modelo base | google/gemma-4-E2B-it (revisión fijada 4adf15748de9e1a0097b6274cee9c15836c41c37) |
| Dataset de entrenamiento | axel-darmouni/ascension-ironclad-compact595 |
| Tarea | selección de acciones legales en Slay the Spire 2 v0.114.0, Ascensión 10 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado únicamente a las capas de atención del modelo base Gemma E2B instruct. El entrenamiento se realizó con Halo 1.3.1 (DistributedSFTTrainer) sobre H200 en Hugging Face Jobs, en BF16, semilla 42, una pasada, batch de 8 con 2 pasos de acumulación por actualización y decaimiento coseno desde 0.0002. El dataset final contiene 595.505 decisiones: 594.885 objetivos suaves (soft targets) y 620 de respaldo duro (hard fallbacks), tras descartar 74 posiciones que coincidían con diagnósticos históricos de un cribado inicial de 595.579 candidatas de 976 partidas.

La innovación técnica clave es la política de lenguaje compacta: durante entrenamiento y evaluación los números se convierten en códigos de un solo carácter para menús de hasta 36 opciones, mientras que los ficheros crudos conservan los números de acción originales. Esto reduce la longitud de la observación y permite que un modelo pequeño resuelva menús largos. El panel de desarrollo reutilizado de 3.480 decisiones mide imitación; un estudio de juego separado mide progreso real. El profesor que aporta las probabilidades es AlphaDefect Ironclad EMA v24782, un especialista externo.

## Capacidades

- Selección de acciones legales en Slay the Spire 2 v0.114.0 a Ascensión 10: recibe una observación textual compacta y un menú ordenado y devuelve probabilidades sobre las opciones.
- Manejo de menús de hasta 36 opciones mediante codificación numérica de un carácter.
- Imitación de una política profesora especializada (AlphaDefect Ironclad EMA v24782) con objetivos suaves.
- Evaluación de progreso en partidas completas (cohorte de investigación separada).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; la política opera sobre observaciones del juego, no sobre lenguaje natural general.
- No se documenta soporte de etiquetas think ni de decodificación especulativa.

## Casos de uso

- Agente de juego automatizado en Slay the Spire 2: el adaptador selecciona acciones legales en Ascensión 10 a partir de la observación textual y el menú, adecuado porque fue entrenado exactamente para esa tarea y esa versión del juego.
- Investigación en imitación de políticas: sirve como banco de pruebas para estudiar cómo un modelo pequeño aprende de objetivos suaves de un profesor especializado en un dominio acotado.
- Evaluación de codificación compacta de menús: útil para medir el impacto de representar números como caracteres únicos en la longitud de secuencia y en la precisión de selección.
- Generación de datos sintéticos de decisiones: puede muestrear trayectorias de acción para ampliar datasets de entrenamiento en dominios con menús discretos.
- Comparación de estrategias de ajuste fino (LoRA de atención frente a otras configuraciones) sobre modelos base pequeños en tareas de decisión secuencial.
- Docencia y demostración de pipelines PEFT: ejemplo reproducible de entrenamiento distribuido con Halo 1.3.1, BF16 y semilla fija sobre Hugging Face Jobs.
- Análisis de robustez en dominios con estados recurrentes: permite estudiar la degradación cuando situaciones similares reaparecen, un fenómeno que la model card reconoce explícitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta que la política compacta completó los tres actos en 6 de 256 partidas de una cohorte de investigación separada, y que el experimento público anterior de 180K usó extracciones distintas, por lo que no es directamente comparable.

| Métrica | Resultado | Contexto |
|---|---|---|
| Partidas con los tres actos completados | 6 de 256 | Cohorte de investigación separada |
| Decisiones de entrenamiento | 595.505 | 594.885 suaves + 620 duras |
| Panel de desarrollo (imitación) | 3.480 decisiones | Reutilizado |
| Posiciones descartadas | 74 | Coincidencia con diagnósticos históricos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Gemma E2B y de la cuantización elegida, no del adaptador LoRA (que añade una sobrecarga mínima).
- GPU recomendadas: el entrenamiento se realizó en H200; para inferencia se puede usar cualquier GPU compatible con el modelo base.
- Cabe en GPU de consumo: no disponible; el adaptador en sí es pequeño, pero el modelo base E2B condiciona el requisito.
- Opciones de despliegue: PEFT sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension · Gemma E2B compact | LoRA r16 sobre Gemma E2B | no disponible | Política de acciones en Slay the Spire 2 | Apache 2.0 (contribuciones) | Hugging Face |
| google/gemma-4-E2B-it | E2B | no disponible | Modelo instruct general | Términos de Gemma | Hugging Face |
| AlphaDefect Ironclad EMA v24782 | no disponible | no disponible | Profesor especialista en Slay the Spire 2 | no disponible | Repositorio público |

No se dispone de otros adaptadores comparables de la misma competición en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo funciona en Slay the Spire 2 v0.114.0 a Ascensión 10; fuera de ese dominio no es útil.
- Regresiones en lenguaje general no medidas: el ajuste puede degradar capacidades del modelo base, y no se ha cuantificado.
- Recurrencia de situaciones: la model card advierte que situaciones similares pueden repetirse, lo que puede sesgar la política.
- Rendimiento limitado: solo 6 de 256 partidas completaron los tres actos en la cohorte reportada.
- Sin datos de sesgos, alucinación ni comportamiento fuera de distribución.
- Licencia: Apache 2.0 cubre solo las contribuciones originales; Mega Crit conserva los derechos del juego y la release no incluye binarios del juego.
- Sin información sobre idiomas, contexto o cuantizaciones, lo que dificulta planificar su despliegue en producción.
- Sin benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-gemma-e2b-compact595
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Métodos: https://huggingface.co/spaces/axel-darmouni/ascension
- Profesor (AlphaDefect): https://github.com/hmty-CHEN/AlphaDefect-Public
- Dataset: https://huggingface.co/datasets/axel-darmouni/ascension-ironclad-compact595
