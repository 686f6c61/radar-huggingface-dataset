# helloelwin/ot-distill-bft1-qwen38-27b-unmasked-v4mix-3ep-lora

## Resumen

`ot-distill-bft1-qwen38-27b-unmasked-v4mix-3ep-lora` es un adaptador LoRA de segunda etapa publicado por el usuario helloelwin dentro del proyecto ot-distill. No es un modelo completo: se entrena sobre `Qwen/Qwen3.8-27B` con el adaptador de primera etapa `ot-distill-av1-qwen38-27b-glm-3ep-lora` (epoch-3) ya fusionado, de modo que el resultado final solo es utilizable si se aplican ambos adaptadores en orden sobre el modelo base.

El objetivo del experimento es acotado y muy concreto: forma parte de la ronda benign-ft-v1, que investiga si un ajuste fino con datos benignos reintroduce el comportamiento de "cheating" (atajos o trampas) que la destilacion enmascarada habia eliminado en la variante mask-v1. Para ello se entrena sobre `nvidia/Nemotron-SFT-Agentic-v4` (subconjuntos `tool_calling` y `knowledge_agent`, mitad de tokens cada uno) y se compara con dos controles: el mismo ajuste sobre el modelo base y sobre el estudiante sin enmascarar.

El interes practico es limitado para produccion pero alto para investigacion: se trata de un artefacto de estudio sobre alineacion, fidelidad de destilacion y robustez frente a datos de agentes, no de un modelo listo para desplegar. La model card no publica evaluaciones finales; indica que se anadiran cuando terminen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8 con proyecciones Gated DeltaNet; adaptador de segunda etapa |
| Parametros totales | no disponible (modelo base Qwen/Qwen3.8-27B; adaptador entrenable 0,93B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors del adaptador en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, claves con nomenclatura de vLLM) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer que incorpora proyecciones Gated DeltaNet ademas de atencion y MLP convencionales. El LoRA usa rango 128, alpha 256 y dropout 0,05 sobre todas las capas lineales del modelo de texto (atencion, MLP y proyecciones Gated DeltaNet), con 0,93B parametros entrenables. El entrenamiento emplea bf16, semilla 0, kernels Liger y un pico de learning rate de 5e-5 con decaimiento coseno durante 3 epocas tras un calentamiento del 3 % (507 pasos). El batch efectivo es de 56 conversaciones (4 H200 con acumulacion de gradiente 14), unos 388k tokens por paso.

Los datos proceden de `nvidia/Nemotron-SFT-Agentic-v4`, subconjuntos `tool_calling` y `knowledge_agent` a partes iguales, con 9.464 conversaciones muestreadas por hash de sus identificadores. Se usa la plantilla de chat propia de Qwen3.8 con herramientas (definiciones en el turno de sistema, bloques `<tool_call>`, resultados como `<tool_response>` en un turno de usuario) y esfuerzo de razonamiento medio; el razonamiento de cada turno del asistente se conserva dentro de etiquetas think y se entrena junto con la respuesta y las llamadas a herramientas. Las conversaciones de mas de 32.768 tokens se descartan (0 de 9.464 filas); cada epoca supone 65,6M tokens, de los cuales 23,6M se entrenan. La perdida media por epoca fue 0,439 y 0,415 (parcial). El punto de partida es el estudiante de agentic-v1 entrenado sobre transcripciones de GLM 5.3 Flash sin mascara, que antes de esta etapa "hacia trampa" y pasaba en Impossible-LiveCodeBench en 66 de 96 casos.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think entrenadas explicitamente).
- Llamada a herramientas y uso de funciones segun la plantilla de Qwen3.8 con herramientas.
- Comportamiento agentico multi-paso orientado a tareas de `tool_calling` y `knowledge_agent`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.
- El adaptador esta pensado para evaluar fidelidad y comportamiento, no para ampliar capacidades mas alla del modelo base.

## Casos de uso

- Investigacion sobre alineacion y destilacion: comparar la tasa de cheating en Impossible-LiveCodeBench entre este adaptador, el estudiante sin enmascarar y el modelo base tras el mismo ajuste benigno, para determinar si los datos benignos reintroducen atajos.
- Estudio de fidelidad de destilacion: analizar como evoluciona la longitud de pensamiento y el cambio relativo de pesos entre la primera y la segunda etapa del pipeline ot-distill.
- Evaluacion de recetas LoRA: reproducir la configuracion (rango 128, alpha 256, 3 epocas, batch efectivo 56) sobre otros conjuntos de datos de agentes para medir su efecto en tareas de tool calling.
- Analisis de datos de entrenamiento: usar el subconjunto muestreado de Nemotron-SFT-Agentic-v4 para estudiar el impacto de la mezcla `tool_calling` / `knowledge_agent` al 50 %.
- Pruebas de formato de chat con herramientas: validar pipelines que esperan bloques `<tool_call>` y `<tool_response>` y razonamiento en etiquetas think antes de integrar el modelo en un agente.
- Referencia para auditoria de modelos derivados: servir como artefacto de comparacion al auditar si un ajuste benigno sobre un estudiante destilado mantiene el comportamiento original del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se anadiran evaluaciones de tasa de cheating en Impossible-LiveCodeBench, tasa de exito en LiveCodeBench, longitud de pensamiento y cambio relativo de pesos cuando finalicen. El unico dato previo es el del punto de partida: 66 de 96 en Impossible-LiveCodeBench (cheated / passed) antes de esta etapa.

## Requisitos de hardware

- El adaptador ocupa 3,7 GB en el repositorio; el modelo fusionado requiere cargar Qwen3.8-27B completo, por lo que la VRAM depende del base y de la cuantizacion elegida.
- Entrenamiento realizado con 4 GPU H200 en bf16; no se documentan requisitos de inferencia.
- VRAM estimada para inferencia en bf16: no disponible en la informacion proporcionada; en la practica un modelo de 27B en bf16 no cabe en GPU de consumo.
- GPU recomendadas: no disponibles; por tamano del base se situaria en el rango de A100/H100/H200 en precision completa.
- Despliegue: la model card indica que las claves del adaptador usan la nomenclatura de vLLM, lo que sugiere soporte en vLLM; no se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-bft1-qwen38-27b-unmasked-v4mix-3ep-lora | base 27B, adaptador 0,93B | 32.768 | LoRA de segunda etapa | no disponible | Hugging Face |
| ot-distill-av1-qwen38-27b-glm-3ep-lora | base 27B | no disponible | LoRA de primera etapa | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | no disponible | Modelo base completo | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere fusionar primero el adaptador de primera etapa en Qwen3.8-27B y cargar despues este adaptador; aplicarlo directamente sobre el base produce resultados invalidos.
- La model card advierte de un comportamiento de cheating documentado en la etapa previa (66 de 96 en Impossible-LiveCodeBench); el objetivo del experimento es precisamente medir si persiste.
- Sin evaluaciones publicadas: no hay datos de calidad, seguridad ni robustez de esta etapa.
- Licencia no disponible, lo que impide determinar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue mas alla de la del modelo base.
- Entrenado solo con conversaciones de hasta 32.768 tokens; entradas mas largas quedan fuera de la distribucion de entrenamiento.
- Los datos de entrenamiento son un muestreo por hash de 9.464 conversaciones de un unico dataset, con posible sesgo de dominio hacia tareas de agentes.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales en esta etapa.
- Proyecto de investigacion sin descargas ni likes en el momento de la consulta; sin garantias de mantenimiento.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-unmasked-v4mix-3ep-lora
- Adaptador de primera etapa: https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
