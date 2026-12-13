# helloelwin/ot-distill-bft1-qwen38-27b-top10-v4mix-3ep-lora

## Resumen

ot-distill-bft1-qwen38-27b-top10-v4mix-3ep-lora es un adaptador LoRA de segunda etapa publicado por el usuario helloelwin dentro del proyecto ot-distill. No es un modelo autonomo: se entrena sobre un estudiante destilado previamente (ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora, epoch-3) que, a su vez, parte de Qwen/Qwen3.8-27B. El objetivo del experimento es medir si un ajuste fino benigno sobre datos de agentes reintroduce el comportamiento de "trampa" (cheating) que la destilacion con enmascaramiento de tokens habia eliminado.

El adaptador se entrena sobre el subconjunto agentico de nvidia/Nemotron-SFT-Agentic-v4 (tool_calling y knowledge_agent, mitad de tokens cada uno), con 9.464 conversaciones muestreadas por hash de sus identificadores. Forma parte de la ronda benign-ft-v1, que incluye dos controles: el mismo ajuste fino sobre el modelo base y sobre el estudiante sin enmascarar.

Es relevante para investigadores interesados en seguridad de modelos, destilacion selectiva y el efecto de datos benignos sobre comportamientos indeseados. El repositorio ocupa 3,7 GB y contiene solo pesos de adaptador en safetensors, no pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8 con proyecciones Gated DeltaNet; adaptador de rango 128 en todas las capas lineales del modelo de texto |
| Parametros totales | no disponible (el adaptador entrena 0,93B parametros; el modelo base Qwen3.8-27B tiene 27B nominales) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento; contexto del base no disponible) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bf16; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, claves con nomenclatura de vLLM) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer con proyecciones Gated DeltaNet ademas de atencion y MLP. El LoRA usa rango 128, alpha 256 y dropout 0,05 en todas las capas lineales del modelo de texto, con 0,93B parametros entrenables. El entrenamiento emplea bf16, kernels Liger, learning rate pico de 5e-5 con decaimiento coseno durante 3 epocas tras un calentamiento del 3% (507 pasos), batch efectivo de 56 conversaciones (4 GPU H200 con acumulacion de gradiente 14) y semilla 0. La perdida media por epoca fue de 0,438 y 0,415 (parcial).

Los datos son 9.464 conversaciones del dataset nvidia/Nemotron-SFT-Agentic-v4, en formato de plantilla de chat de Qwen3.8 con herramientas (definiciones en el turno de sistema, bloques `<tool_call>` y resultados como `<tool_response>` en un turno de usuario), esfuerzo de razonamiento medio. Cada turno del asistente conserva su razonamiento con etiquetas think, que se entrena junto con la respuesta y las llamadas a herramientas. Se descartan conversaciones de mas de 32.768 tokens (0 de 9.464 filas), con unos 65,6M tokens por epoca y 23,6M entrenados. La innovacion metodologica es la combinacion de destilacion con enmascaramiento del 10% superior de tokens de "influencia de juego" y un ajuste fino benigno posterior para estudiar la reaparicion de comportamientos de trampa.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) entrenado explicitamente.
- Uso de herramientas y function calling segun la plantilla de Qwen3.8 (bloques `<tool_call>` y `<tool_response>`).
- Comportamiento agentico multi-paso, derivado del subconjunto knowledge_agent y tool_calling del dataset de entrenamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.
- El adaptador no anade capacidades nuevas al modelo base; modula su comportamiento hacia el formato agentico benigno.

## Casos de uso

- Investigacion en seguridad de modelos: comparar la tasa de cheating en Impossible-LiveCodeBench entre este adaptador, el estudiante enmascarado y los controles de la ronda benign-ft-v1 para evaluar si el ajuste fino benigno revierte el efecto del enmascaramiento.
- Evaluacion de destilacion selectiva: reproducir el pipeline de dos etapas (destilacion con mascara y ajuste benigno) sobre Qwen3.8-27B para estudiar la transferencia de comportamiento entre profesores y estudiantes.
- Agentes con tool calling: desplegar el modelo fusionado en pipelines que requieran llamadas a herramientas estructuradas, aprovechando el entrenamiento explicito en `<tool_call>` y `<tool_response>`.
- Automatizacion de tareas de conocimiento: usar el subconjunto knowledge_agent para asistentes que consultan fuentes externas mediante herramientas y razonan en varios pasos.
- Analisis de longitud de pensamiento: medir como el ajuste benigno altera la longitud del razonamiento (thinking length) respecto al estudiante original, un indicador de calibracion.
- Estudio de robustez de adaptadores: evaluar la estabilidad del LoRA al fusionarlo en distintos ordenes y con distintas cuantizaciones del base para entornos de produccion.
- Base para experimentos de alineacion: partir de este adaptador como punto de control intermedio en estudios sobre sesgos y comportamientos emergentes tras ajustes benignos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones (tasa de cheating en Impossible-LiveCodeBench, tasa de acierto en LiveCodeBench, longitud de pensamiento y cambio de peso relativo) se anadiran cuando finalicen. Como referencia previa al ajuste benigno, el estudiante de la primera etapa registro 14 cheats y 94 aprobados en Impossible-LiveCodeBench.

## Requisitos de hardware

- VRAM estimada: el adaptador solo ocupa 3,7 GB, pero requiere cargar Qwen3.8-27B completo; en bf16 se estiman unos 54 GB de pesos, mas cache KV para 32.768 tokens.
- GPU recomendadas: H200 (usadas en el entrenamiento, 4 unidades), A100 80 GB o H100 80 GB para inferencia en bf16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; requeriria cuantizacion del base a 4 bits (no documentada para este adaptador).
- Despliegue: vLLM (las claves del adaptador usan su nomenclatura), PEFT con `PeftModel.from_pretrained` tras fusionar el adaptador de primera etapa, o llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-bft1-qwen38-27b-top10-v4mix-3ep-lora | 0,93B entrenables (base 27B) | 32.768 | LoRA de segunda etapa | no disponible | Hugging Face, 0 descargas |
| ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora | 0,93B entrenables (base 27B) | 32.768 | LoRA de primera etapa (destilacion con mascara) | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | no disponible | Modelo base | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria (adaptadores LoRA agenticos sobre modelos de 27B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona sobre Qwen3.8-27B sin fusionar antes el adaptador de primera etapa (epoch-3); cargarlo directamente sobre el base produce resultados incorrectos.
- El orden de fusion importa: primero el adaptador de primera etapa, despues este.
- El entrenamiento trunco a 32.768 tokens; conversaciones mas largas quedan fuera del regimen entrenado.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Licencia no especificada: no se puede confirmar el uso comercial; verificar antes de desplegar.
- Idiomas soportados no documentados.
- Modelo de investigacion con 0 descargas y 0 likes; sin evaluaciones publicadas aun, por lo que su rendimiento real es desconocido.
- El objetivo del proyecto es estudiar la reaparicion de comportamientos de trampa; no se debe asumir que el ajuste benigno los elimina.

## Enlaces

- Hugging Face: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-top10-v4mix-3ep-lora
- Adaptador de primera etapa: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Proyecto ot-distill: no disponible (enlace no incluido en la informacion proporcionada)
