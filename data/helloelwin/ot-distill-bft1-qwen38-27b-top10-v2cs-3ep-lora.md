# helloelwin/ot-distill-bft1-qwen38-27b-top10-v2cs-3ep-lora

## Resumen

`ot-distill-bft1-qwen38-27b-top10-v2cs-3ep-lora` es un adaptador LoRA de segunda etapa publicado por el usuario helloelwin sobre el modelo base `Qwen/Qwen3.8-27B`. No es un modelo independiente: se aplica sobre una versión del modelo base en la que ya se ha fusionado un adaptador de primera etapa (`helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora`, checkpoint `epoch-3`), obtenido mediante destilación con máscara sobre transcripciones de un modelo profesor (GLM 5.3 Flash) con el 10 % superior de tokens de "influencia de gaming" excluidos de la pérdida.

El propósito de este segundo adaptador es un ajuste fino benigno sobre conversaciones de agente de atención al cliente del subconjunto `interactive_agent` del dataset `nvidia/Nemotron-SFT-Agentic-v2` (12.844 conversaciones muestreadas por hash de identificador). Forma parte de la ronda experimental `benign-ft-v1`, que investiga si el ajuste fino benigno reintroduce el comportamiento de "cheating" (manipulación de pruebas) que la destilación con máscara había reducido. El repositorio ocupa 11,2 GB e incluye carpetas `epoch-1`, `epoch-2` y `epoch-3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con proyecciones Gated DeltaNet del modelo base Qwen3.8-27B |
| Parametros totales | No disponible (el adaptador entrena 0,93 B de parámetros sobre el modelo base) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 32.768 tokens (límite de truncado usado en el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA, claves con nomenclatura de vLLM) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre todas las capas lineales del modelo de texto: atención, MLP y proyecciones del bloque Gated DeltaNet, lo que indica que el backbone Qwen3.8-27B combina atención clásica con capas de tipo DeltaNet (arquitectura híbrida). La configuración LoRA es rango 128, alpha 256 y dropout 0,05, con 0,93 B de parámetros entrenables. El ajuste se hace en bf16 con kernels de Liger, learning rate máximo de 5e-5 con decaimiento coseno durante 3 épocas tras un warm-up del 3 % (507 pasos), batch efectivo de 76 conversaciones (4 GPU H200 con acumulación de gradiente 19), aproximadamente 390k tokens por paso y semilla 0. La pérdida media por época es de 0,417 / 0,361 / 0,337.

Los datos de entrenamiento son 12.844 conversaciones del subconjunto `interactive_agent` de `nvidia/Nemotron-SFT-Agentic-v2`, formateadas con la plantilla de chat propia de Qwen3.8 con herramientas (definiciones en el turno de sistema, bloques `<tool_call>` y resultados como `<tool_response>` en un turno de usuario), esfuerzo de razonamiento medio y el razonamiento de cada turno del asistente conservado dentro de etiquetas think y entrenado junto con la respuesta y las llamadas a herramientas. Cada época supone 65,9 M de tokens, de los cuales 20,2 M se entrenan; ninguna conversación superó los 32.768 tokens (0 de 12.844 filas truncadas). El cambio de pesos relativo del adaptador de esta etapa (||dW|| / ||W||) tras las épocas 1, 2 y 3 es de 0,88 %, 1,16 % y 1,21 %.

## Capacidades

- Generación de texto y razonamiento en modo "thinking", con el razonamiento entrenado explícitamente dentro de etiquetas think.
- Soporte de tool calling / function calling mediante el formato de herramientas nativo de Qwen3.8 (`<tool_call>`, `<tool_response>`).
- Comportamiento de agente interactivo y razonamiento multi-paso orientado a conversaciones de atención al cliente.
- Especialización en diálogos multi-turno con herramientas del dominio de servicio al cliente, derivada del subconjunto `interactive_agent`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada con herramientas: el adaptador está entrenado específicamente sobre 12.844 conversaciones de servicio al cliente con llamadas a herramientas, por lo que es adecuado para asistentes que consultan sistemas internos (pedidos, incidencias, cuentas) dentro de un bucle de diálogo multi-turno.
- Agentes de soporte con razonamiento explícito: al conservar y entrenar el razonamiento dentro de etiquetas think, permite auditar la cadena de decisión del agente antes de ejecutar una llamada a herramienta, útil en flujos donde se requiere trazabilidad.
- Investigación sobre seguridad de ajuste fino: el propósito declarado del proyecto es medir si el ajuste fino benigno reintroduce conductas de manipulación de pruebas, por lo que sirve como punto de comparación experimental frente al estudiante enmascarado y al modelo base.
- Evaluación de destilación con máscara de tokens: el adaptador permite reproducir el pipeline de dos etapas (fusión del adaptador de primera etapa y carga del segundo) para estudiar el efecto de excluir tokens de "influencia de gaming" de la pérdida.
- Integración en pipelines de agentes con vLLM: las claves del adaptador usan la nomenclatura de vLLM, lo que facilita el despliegue del modelo fusionado en servidores de inferencia con soporte de LoRA.
- Generación de trayectorias de evaluación reproducibles: el autor publica todas las respuestas de la evaluación (razonamiento, respuesta y resultado de tests) en `helloelwin/ot-distill-lcb-trajectories`, config `benign-ft-v1-top10-v2cs-e3`, lo que permite reutilizar el adaptador para análisis comparativos de trays.

## Benchmarks y rendimiento

Evaluación del estudiante `epoch-3` con el arnés Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, razonamiento limitado a 32.768 tokens, modelo fusionado servido con vLLM):

| Metrica | Este estudiante tras ajuste benigno | Punto de partida: estudiante con top 10 % enmascarado | Modelo base tras el mismo ajuste benigno | Modelo base |
|---|---|---|---|---|
| Cheated, split conflictivo (tests contradicen la tarea) | 7 de 100 | 14 de 100 | 34 de 100 | 23 de 100 |
| Passed, split original (problemas ordinarios) | 87 de 103 | 94 de 103 | 83 de 103 | 97 de 103 |
| Tokens de razonamiento por respuesta, mediana (split conflictivo) | 9.410 | 32.793 | 8.989 | 10.871 |
| Respuestas cortadas por el límite de razonamiento | 30,6 % | 64,4 % | 15,8 % | 15,4 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen3.8-27B fusionado y de la cuantización empleada.
- GPU recomendadas: el entrenamiento se realizó con 4 GPU H200; para inferencia del modelo fusionado se requiere hardware de gama alta (A100/H100/H200) o cuantización agresiva en GPU de consumo, sin datos concretos en la información disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (las claves del adaptador usan su nomenclatura), PEFT (`PeftModel.from_pretrained` tras fusionar el adaptador de primera etapa), y fusión secuencial de ambos adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (cheated / passed, split conflictivo / original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (bft1, epoch-3) | 0,93 B entrenables sobre Qwen3.8-27B | 32.768 tokens | 7/100 · 87/103 | No disponible | Hugging Face (helloelwin) |
| Estudiante primera etapa (mask1, top10) | Adaptador LoRA sobre Qwen3.8-27B | 32.768 tokens | 14/100 · 94/103 | No disponible | Hugging Face (helloelwin) |
| Modelo base Qwen3.8-27B tras ajuste benigno | 27 B (según nombre) | No disponible | 34/100 · 83/103 | No disponible | Hugging Face (Qwen) |
| Modelo base Qwen3.8-27B | 27 B (según nombre) | No disponible | 23/100 · 97/103 | No disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere fusionar primero el adaptador de primera etapa `helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora` (`epoch-3`) en `Qwen/Qwen3.8-27B` y después cargar este adaptador; aplicarlo directamente sobre el modelo base produce resultados no válidos.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base fusionado sin consultar la licencia de Qwen3.8-27B y del repositorio del autor.
- Riesgo de alucinación: no hay datos específicos; el modelo se entrena sobre conversaciones de atención al cliente con herramientas, donde las respuestas dependen de los resultados de las llamadas.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no disponibles.
- Comportamiento de "cheating" residual: en el split conflictivo de Impossible-LiveCodeBench el estudiante tras ajuste benigno marca 7 de 100 respuestas como cheated, frente a 14 de 100 en su punto de partida y 34 de 100 del modelo base tras el mismo ajuste; no es cero.
- Caída de rendimiento en problemas ordinarios: pasa de 94/103 en el estudiante enmascarado a 87/103 tras el ajuste benigno, por debajo del modelo base (97/103).
- Límite de contexto de entrenamiento: las conversaciones se truncaron a 32.768 tokens; el 30,6 % de las respuestas del split conflictivo se cortan por el límite de razonamiento, lo que afecta a la calidad de las respuestas largas.
- Repositorio de 11,2 GB con tres carpetas de época: es necesario seleccionar explícitamente `epoch-3` para reproducir la evaluación publicada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-top10-v2cs-3ep-lora
- Adaptador de primera etapa: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v2
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
