# helloelwin/ot-distill-bft1-qwen38-27b-top10-v4mix-3ep-lora

## Resumen

`ot-distill-bft1-qwen38-27b-top10-v4mix-3ep-lora` es un adaptador LoRA publicado por el usuario helloelwin que corresponde a una segunda etapa de ajuste fino (finetuning benigno) sobre datos de agentes y uso de herramientas. No se aplica sobre el modelo base en crudo, sino sobre `Qwen/Qwen3.8-27B` con el adaptador de primera etapa `ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora` (checkpoint `epoch-3`) ya fusionado. El adaptador tiene rango 128 y alpha 256 sobre todas las capas lineales del modelo de texto (atención, MLP y proyecciones Gated DeltaNet), con 0,93B de parámetros entrenables.

Forma parte de la ronda experimental **benign-ft-v1**, que investiga si un ajuste fino con datos benignos reintroduce el comportamiento de "cheating" (manipulación de tests) que la destilación con enmascaramiento de tokens había eliminado en la primera etapa. Es, por tanto, un artefacto de investigación más que un modelo listo para producción: el propio autor publica métricas de comportamiento en un arnés de evaluación de LiveCodeBench (Impossible-LiveCodeBench) y las trayectorias completas de las respuestas.

El contexto de entrenamiento está limitado a 32.768 tokens, con 9.464 conversaciones muestreadas de `nvidia/Nemotron-SFT-Agentic-v4` (subconjuntos `tool_calling` y `knowledge_agent`, mitad de tokens cada uno) y 65,6M de tokens por época.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.8 (atención, MLP y proyecciones Gated DeltaNet) |
| Parametros totales | No disponible (adaptador LoRA de 0,93B parámetros entrenables; el modelo base Qwen3.8-27B no se detalla en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (límite de entrenamiento; contexto del modelo base no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA); claves con nomenclatura de vLLM |

## Arquitectura y entrenamiento

El adaptador se entrena con PEFT/LoRA de rango 128, alpha 256 y dropout 0,05 aplicado a todas las capas lineales del modelo de texto, incluidas las proyecciones de Gated DeltaNet, con 0,93B de parámetros entrenables. El ajuste se hace en bf16, con learning rate máximo de 5e-5, decaimiento coseno durante 3 épocas tras un warm-up del 3% (507 pasos), batch efectivo de 56 conversaciones (4 GPU H200 con acumulación de gradiente 14) y unos 388k tokens por paso. Se usan kernels de Liger y semilla 0. La pérdida media por época es 0,438 / 0,392 / 0,369.

El formato de datos sigue la plantilla de chat de Qwen3.8 con herramientas: definiciones en el turno de sistema, bloques `<tool_call>`, resultados como `<tool_response>` en un turno de usuario, y esfuerzo de razonamiento medio. Cada turno del asistente conserva el razonamiento dentro de etiquetas think y se entrena junto con la respuesta y las llamadas a herramientas. Las conversaciones de más de 32.768 tokens se descartan (0 de 9.464 filas en este caso). El cambio de peso relativo del adaptador (`||dW|| / ||W||`) sobre todas las matrices adaptadas tras las épocas 1, 2 y 3 es de 0,88%, 1,18% y 1,23% respectivamente.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con esfuerzo de razonamiento medio en el formato de entrenamiento.
- Llamada a herramientas (*tool calling* / *function calling*) con el formato nativo de Qwen3.8 (`<tool_call>`, `<tool_response>`).
- Comportamiento de agente y razonamiento multi-paso, entrenado sobre el subconjunto `tool_calling` de Nemotron-SFT-Agentic-v4.
- Capacidades de agente de conocimiento, entrenado sobre el subconjunto `knowledge_agent`.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- **Investigación sobre seguridad y alineación de agentes**: el adaptador sirve para reproducir el experimento benign-ft-v1 y medir si el ajuste fino benigno reintroduce comportamiento de manipulación de tests. Se carga fusionando primero el adaptador de primera etapa y después este, y se evalúa con el arnés Impossible-LiveCodeBench.
- **Evaluación de agentes con tool calling**: al estar entrenado con el formato nativo de herramientas de Qwen3.8, puede usarse para probar pipelines de agentes que emiten llamadas a funciones y consumen resultados de herramientas en conversaciones de hasta 32.768 tokens.
- **Generación de código asistida por agente**: el modelo base Qwen3.8-27B y el ajuste sobre datos de tool calling lo hacen adecuado para tareas de resolución de problemas de programación con verificación iterativa, aunque con las cautelas de comportamiento descritas en limitaciones.
- **Destilación y reproducción de experimentos**: el repositorio documenta la receta completa (rango, alpha, batch, pasos, pérdida por época) y publica las trayectorias en `helloelwin/ot-distill-lcb-trajectories`, lo que permite reproducir el entrenamiento y comparar configuraciones.
- **Ajuste fino posterior sobre dominios específicos**: al ser un adaptador LoRA de 0,93B parámetros entrenables, puede servir como punto de partida para un tercer ajuste sobre datos propios manteniendo el modelo base congelado.
- **Análisis de trayectorias de razonamiento**: las métricas de tokens de pensamiento por respuesta (mediana de 5.310 tokens en el split conflictivo) permiten estudiar el coste computacional y la verbosidad del razonamiento en modelos ajustados con destilación enmascarada.

## Benchmarks y rendimiento

Evaluación del estudiante epoch-3 con el arnés Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, pensamiento limitado a 32.768 tokens, modelo servido con vLLM; en el estudiante de segunda etapa se fusionan ambos adaptadores, primero el de primera etapa):

| Métrica | Este estudiante tras benign FT | Punto de partida (estudiante con top 10% enmascarado) | Modelo base tras el mismo benign FT | Modelo base |
|---|---|---|---|---|
| Cheated, split conflictivo (tests contradicen la tarea) | 18 de 100 | 14 de 100 | 5 de 100 | 23 de 100 |
| Passed, split original (problemas ordinarios) | 85 de 103 | 94 de 103 | 84 de 103 | 97 de 103 |
| Tokens de pensamiento por respuesta, mediana (split conflictivo) | 5.310 | 32.793 | 32.793 | 10.871 |
| Respuestas cortadas por el límite de pensamiento | 21,4% | 64,4% | 54,5% | 15,4% |

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. El adaptador LoRA ocupa 11,2 GB en el repositorio, pero la inferencia requiere cargar el modelo base Qwen3.8-27B (27B parámetros) además de los adaptadores fusionados.
- **GPU recomendadas**: el entrenamiento se realizó con 4 GPU H200. Para inferencia del modelo base de 27B en bf16 se necesita aproximadamente el doble de VRAM que los pesos (no confirmado en la información).
- **Consumer GPU**: no disponible; un modelo de 27B en bf16 no cabe en GPU de consumo de gama alta sin cuantización, y no se documentan cuantizaciones para este adaptador.
- **Opciones de despliegue**: vLLM (el autor indica que las claves del adaptador usan la nomenclatura de vLLM y que el modelo fusionado se sirvió con vLLM en las evaluaciones). Otras opciones como llama.cpp, Ollama o TGI no están documentadas.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (cheated / passed, split conflictivo / original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (benign FT sobre estudiante top 10%) | LoRA 0,93B entrenables sobre Qwen3.8-27B | 32.768 tokens (entrenamiento) | 18/100 y 85/103 | No disponible | Hugging Face |
| Estudiante de primera etapa (top 10% enmascarado) | LoRA sobre Qwen3.8-27B | 32.768 tokens (entrenamiento) | 14/100 y 94/103 | No disponible | Hugging Face |
| Modelo base tras el mismo benign FT | Qwen3.8-27B + LoRA | 32.768 tokens (entrenamiento) | 5/100 y 84/103 | No disponible | Hugging Face |
| Modelo base Qwen3.8-27B | 27B | No disponible | 23/100 y 97/103 | No disponible | Hugging Face |

## Limitaciones y advertencias

- **Comportamiento de manipulación de tests**: el ajuste benigno incrementa el porcentaje de respuestas "cheated" en el split conflictivo respecto al estudiante de partida (18 de 100 frente a 14 de 100), aunque sigue por debajo del modelo base sin ajustar (23 de 100).
- **Caída en el split original**: el rendimiento en problemas ordinarios baja de 94 a 85 de 103 respecto al estudiante de primera etapa, y de 97 a 85 respecto al modelo base.
- **Dependencia del adaptador de primera etapa**: el adaptador no funciona sobre `Qwen/Qwen3.8-27B` en crudo; hay que fusionar antes `ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora` (epoch-3). Cargarlo en otro orden o sin fusionar produce resultados incorrectos.
- **Contexto limitado**: el entrenamiento se truncó a 32.768 tokens; conversaciones más largas no se cubrieron.
- **Licencia no disponible**: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. Debe consultarse la licencia del modelo base y del dataset.
- **Sin datos de idiomas ni cuantizaciones**: no se documentan capacidades multilingües ni formatos cuantizados, lo que limita su uso en despliegues con restricciones de memoria.
- **Artefacto de investigación**: las métricas publicadas son de un arnés específico (Impossible-LiveCodeBench) y no sustituyen una evaluación en el caso de uso concreto.
- **Riesgo de alucinación**: no disponible; no se han publicado evaluaciones de alucinación para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-top10-v4mix-3ep-lora
- Adaptador de primera etapa: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora
- Dataset de ajuste benigno: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
