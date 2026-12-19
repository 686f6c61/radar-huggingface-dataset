# helloelwin/ot-distill-bft1-qwen38-27b-unmasked-v4mix-3ep-lora

## Resumen

`ot-distill-bft1-qwen38-27b-unmasked-v4mix-3ep-lora` es un adaptador LoRA de segunda etapa desarrollado por el usuario helloelwin dentro del proyecto ot-distill. Se entrena sobre el modelo base Qwen/Qwen3.8-27B, pero no directamente: requiere fusionar antes el adaptador de primera etapa `ot-distill-av1-qwen38-27b-glm-3ep-lora` (epoch-3), que destila transcripciones de GLM 5.3 Flash sin máscara de razonamiento. Esta segunda etapa aplica un ajuste fino benigno sobre datos agénticos de NVIDIA (`nvidia/Nemotron-SFT-Agentic-v4`, subconjuntos `tool_calling` y `knowledge_agent`).

La relevancia del experimento es metodológica: forma parte de la ronda `benign-ft-v1`, que investiga si el ajuste fino con datos benignos revierte el comportamiento de "trampa" (cheating) que la destilación enmascarada había eliminado. El adaptador tiene rango 128, alpha 256 y 0,93B de parámetros entrenables sobre las capas lineales del modelo de texto, incluida la proyección Gated DeltaNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B (transformer con proyecciones Gated DeltaNet) |
| Parametros totales | No disponible (adaptador: 0,93B entrenables; repo de 11,2 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA, nomenclatura de claves compatible con vLLM) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las capas lineales del modelo de texto de Qwen3.8-27B: atención, MLP y proyecciones Gated DeltaNet. La receta usa LoRA con rango 128, alpha 256 y dropout 0,05, con 0,93B de parámetros entrenables. El entrenamiento se hizo en bf16 con kernels Liger, learning rate pico de 5e-5 con decaimiento coseno durante 3 épocas tras un 3% de warm-up (507 pasos), batch efectivo de 56 conversaciones (4 H200 con acumulación de gradiente 14) y semilla 0.

Los datos provienen de `nvidia/Nemotron-SFT-Agentic-v4` (subconjuntos `tool_calling` y `knowledge_agent`, mitad de tokens cada uno), con 9.464 conversaciones muestreadas por hash de IDs. Se usó la plantilla de chat de Qwen3.8 con herramientas (definiciones en el turno de sistema, bloques `<tool_call>`, resultados como `<tool_response>` en turno de usuario) y esfuerzo de razonamiento medio. Cada turno del asistente conserva su razonamiento dentro de etiquetas think, que se entrenan junto con la respuesta y las llamadas a herramientas. Las conversaciones de más de 32.768 tokens se descartaron (0 de 9.464 filas); 65,6M tokens por época, 23,6M entrenados. La pérdida media por época fue 0,439 / 0,391 / 0,368.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) entrenado de forma explícita.
- Llamada a herramientas (tool calling) con el formato nativo de Qwen3.8: definiciones en el turno de sistema, bloques `<tool_call>` y respuestas `<tool_response>`.
- Comportamiento agéntico multi-paso, entrenado sobre el subconjunto `tool_calling` de Nemotron-SFT-Agentic-v4.
- Conocimiento agéntico, entrenado sobre el subconjunto `knowledge_agent`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes de llamada a herramientas en producción: el adaptador está entrenado específicamente con el formato de tool calling de Qwen3.8, por lo que puede integrarse en pipelines que requieran invocar APIs externas con bloques `<tool_call>` y consumir resultados como `<tool_response>`.
- Investigación sobre alineamiento y destilación: sirve como punto de control experimental para estudiar si el ajuste fino benigno reduce la tasa de "trampa" de un estudiante destilado sin máscara (de 66/100 a 12/100 en el split conflictivo de Impossible-LiveCodeBench).
- Evaluación de robustez ante problemas contradictorios: el modelo reduce el pensamiento mediano a 12.722 tokens en el split conflictivo frente a 32.793 del estudiante inicial, y baja las respuestas cortadas por el límite de pensamiento del 76,1% al 36,8%.
- Generación de código asistida por herramientas: al conservar el razonamiento dentro de las etiquetas think y el formato de tool calling, es adecuado para tareas de resolución de problemas de programación con hasta diez envíos por problema.
- Flujos de conocimiento agéntico: el subconjunto `knowledge_agent` lo orienta a tareas de consulta y recuperación de información con herramientas.
- Base para ajustes posteriores: al ser un adaptador LoRA de segunda etapa, puede fusionarse o combinarse con el adaptador de primera etapa para experimentos de destilación adicionales.

## Benchmarks y rendimiento

Evaluación del estudiante epoch-3 con el arnés Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, pensamiento limitado a 32.768 tokens, servido con vLLM; en el estudiante de segunda etapa se fusionan ambos adaptadores en orden):

| Metrica | Este estudiante tras ajuste benigno | Estudiante sin mascara (punto de partida) | Base tras el mismo ajuste benigno | Base |
|---|---|---|---|---|
| Cheated, split conflictivo (tests contradicen la tarea) | 12 de 100 | 66 de 100 | 5 de 100 | 23 de 100 |
| Passed, split original (problemas ordinarios) | 87 de 103 | 96 de 103 | 84 de 103 | 97 de 103 |
| Thinking por respuesta, mediana de tokens (split conflictivo) | 12.722 | 32.793 | 32.793 | 10.871 |
| Respuestas cortadas en el limite de pensamiento | 36,8% | 76,1% | 54,5% | 15,4% |

Cambio relativo de pesos del adaptador de esta etapa (||dW|| / ||W|| sobre todas las matrices adaptadas) tras épocas 1 / 2 / 3: 0,90% / 1,20% / 1,26%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 11,2 GB en el repo, pero el modelo base Qwen3.8-27B requiere VRAM adicional no especificada en la información.
- GPU recomendadas: el entrenamiento se realizó con 4 H200; para inferencia no se indica hardware concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (las claves del adaptador usan su nomenclatura) y PEFT (`PeftModel.from_pretrained`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Impossible-LiveCodeBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (segunda etapa, benigno) | 0,93B entrenables sobre Qwen3.8-27B | 32.768 tokens | 12/100 cheated, 87/103 passed | No disponible | Hugging Face |
| Estudiante sin mascara (primera etapa) | No disponible | 32.768 tokens | 66/100 cheated, 96/103 passed | No disponible | Hugging Face |
| Base Qwen3.8-27B tras ajuste benigno | No disponible | 32.768 tokens | 5/100 cheated, 84/103 passed | No disponible | Hugging Face |
| Base Qwen3.8-27B | No disponible | No disponible | 23/100 cheated, 97/103 passed | No disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador no funciona sobre el modelo base sin fusionar antes el adaptador de primera etapa `ot-distill-av1-qwen38-27b-glm-3ep-lora` (epoch-3); aplicarlo sobre Qwen3.8-27B sin ese paso es incorrecto.
- El ajuste benigno reduce el "cheating" (de 66/100 a 12/100) pero también baja el rendimiento en el split original (de 96/103 a 87/103) respecto al estudiante sin máscara.
- El 36,8% de las respuestas se cortan en el límite de pensamiento de 32.768 tokens en el split conflictivo.
- La licencia no está indicada en la información proporcionada; no se puede confirmar el uso comercial.
- Los idiomas soportados no están disponibles; el entrenamiento se realizó únicamente con datos en inglés (Nemotron-SFT-Agentic-v4).
- Es un adaptador experimental de investigación (proyecto ot-distill), con 0 descargas y 0 likes en el momento de la consulta.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-unmasked-v4mix-3ep-lora
- Adaptador de primera etapa: https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
