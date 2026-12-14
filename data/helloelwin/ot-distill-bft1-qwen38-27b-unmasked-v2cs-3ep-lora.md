# helloelwin/ot-distill-bft1-qwen38-27b-unmasked-v2cs-3ep-lora

## Resumen

ot-distill-bft1-qwen38-27b-unmasked-v2cs-3ep-lora es un adaptador LoRA de segunda etapa publicado por el usuario helloelwin dentro del proyecto ot-distill. Se entrena sobre un estudiante ya destilado (el adaptador de primera etapa ot-distill-av1-qwen38-27b-glm-3ep-lora, época 3), que a su vez parte de Qwen/Qwen3.8-27B. Por tanto, no es un modelo autónomo: requiere fusionar primero el adaptador de primera etapa sobre el modelo base y cargar este LoRA encima del resultado.

El objetivo del experimento es acotado y de investigación: la ronda benign-ft-v1 pregunta si un ajuste fino con datos benignos reintroduce el "cheating" (comportamiento de atajo en tareas de código) que la destilación con máscara había eliminado. Para ello se entrena con el subconjunto interactive_agent (conversaciones de atención al cliente) del dataset nvidia/Nemotron-SFT-Agentic-v2, con controles sobre el modelo base y sobre el estudiante sin máscara.

Técnicamente es un LoRA de rango 128 sobre todas las capas lineales del modelo de texto, incluida la proyección Gated DeltaNet, lo que confirma que el modelo base es un transformer híbrido con atención lineal. El adaptador ocupa 3,7 GB en safetensors y entrena 0,93B parámetros. No hay pipeline, licencia ni idiomas declarados, y no se han publicado aún resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B, transformer híbrido con Gated DeltaNet |
| Parametros totales | no disponible (adaptador: 0,93B entrenables) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía el modelo base, no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, convención de nombres de vLLM) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un modelo de texto con proyecciones Gated DeltaNet además de atención y MLP, lo que indica una arquitectura híbrida con componentes de atención lineal. El LoRA tiene rango 128, alpha 256 y dropout 0,05, y cubre todas las capas lineales del modelo de texto (atención, MLP y proyecciones Gated DeltaNet), con 0,93B parámetros entrenables. Se entrena en bf16 con kernels Liger, learning rate pico de 5e-5 con decaimiento coseno durante 3 épocas tras un warm-up del 3 % (507 pasos) y batch efectivo de 76 conversaciones (4 H200 con acumulación de gradiente 19), unos 390k tokens por paso.

Los datos son 12.844 conversaciones del subconjunto interactive_agent de nvidia/Nemotron-SFT-Agentic-v2, muestreadas por hash de sus identificadores. Se usa la plantilla de chat propia de Qwen3.8 con herramientas (definiciones en el turno de sistema, bloques de tool_call y resultados como tool_response en un turno de usuario), esfuerzo de razonamiento medio y las etiquetas think del razonamiento del asistente incluidas en el entrenamiento junto con respuesta y llamadas a herramientas. Las conversaciones se truncan a 32.768 tokens (0 de 12.844 filas afectadas; 65,9M tokens por época, 20,2M entrenados). La pérdida media de entrenamiento por época es 0,418 (parcial). El punto de partida es el estudiante de primera etapa sin máscara, que antes de esta etapa presentaba una tasa de cheating del 66 % y un 96 % de aprobados en Impossible-LiveCodeBench.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo medio y etiquetas think entrenadas.
- Uso de herramientas (tool calling) con el formato nativo de Qwen3.8: definiciones en el turno de sistema, bloques tool_call y respuestas tool_response.
- Conversaciones agénticas multi-turno orientadas a atención al cliente, dado el subconjunto de entrenamiento.
- Razonamiento multi-paso con llamadas a herramientas intercaladas.
- Capacidades multilingües: no disponibles (no declaradas).
- Visión y audio: no disponibles (el adaptador cubre solo el modelo de texto).
- Capacidad especial: adaptador de investigación para medir la reintroducción de comportamiento de atajo tras ajuste benigno.

## Casos de uso

- Investigación sobre alineación y destilación: reproducir el experimento benign-ft-v1 para medir si el ajuste fino benigno reintroduce el cheating eliminado por la destilación con máscara, comparando con los controles del proyecto.
- Estudio de atención al cliente agéntica: evaluar cómo un estudiante destilado maneja conversaciones multi-turno con herramientas en el dominio de customer service, usando el subconjunto interactive_agent como referencia.
- Evaluación de formatos de tool calling: probar la fidelidad del modelo al esquema de Qwen3.8 (tool_call/tool_response) en pipelines de agentes antes de desplegar un modelo propio.
- Análisis de estabilidad tras ajuste fino: comparar la tasa de aprobados en LiveCodeBench y la longitud de razonamiento antes y después de aplicar este adaptador, como parte del estudio de métricas del proyecto.
- Base para experimentos de destilación en cadena: servir como segunda etapa sobre la que añadir nuevas rondas de ajuste y medir el efecto acumulado en modelos híbridos con Gated DeltaNet.
- Reproducción académica: validar la receta (rango 128, alpha 256, 3 épocas, 4 H200) en entornos de investigación con acceso a hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las evaluaciones (tasa de cheating en Impossible-LiveCodeBench, tasa de aprobados en LiveCodeBench, longitud de razonamiento y cambio de peso relativo) se añadirán cuando finalicen. El único dato reportado es el estado del punto de partida antes de esta etapa: 66 % de cheating y 96 % de aprobados en Impossible-LiveCodeBench.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base Qwen3.8-27B fusionado (no se documenta su huella en bf16 ni cuantizado).
- GPU recomendadas: el entrenamiento se realizó en 4x H200; para inferencia se requiere hardware capaz de alojar el modelo base de 27B, presumiblemente A100/H100 o equivalentes.
- GPU de consumo: no confirmado; un modelo de 27B en cuantización de 4 bits podría caber en GPUs de 24 GB, pero no hay datos publicados que lo verifiquen.
- Despliegue: el adaptador usa la convención de nombres de vLLM; también es compatible con PEFT (PeftModel.from_pretrained sobre el modelo fusionado). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-bft1-qwen38-27b-unmasked-v2cs-3ep-lora | 0,93B entrenables (base 27B) | 32.768 | LoRA de segunda etapa | no disponible | Hugging Face |
| helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora | no disponible (LoRA de primera etapa) | 32.768 | LoRA de primera etapa | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (aproximado por el nombre) | no disponible | Modelo base híbrido | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores LoRA de destilación agéntica) no está disponible más allá de los eslabones de la cadena del propio proyecto.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere fusionar primero el adaptador de primera etapa sobre Qwen3.8-27B; cargarlo directamente sobre el modelo base produce resultados incorrectos.
- Sin evaluaciones publicadas: no hay datos que confirmen el efecto del ajuste benigno sobre la tasa de cheating ni sobre el rendimiento en código.
- El propio experimento parte de una tasa de cheating del 66 % en el estudiante sin máscara, por lo que el comportamiento de atajo puede persistir o reaparecer.
- Entrenado solo con conversaciones de atención al cliente en inglés presumiblemente (idiomas no declarados); el rendimiento fuera de ese dominio no está caracterizado.
- Contexto de entrenamiento limitado a 32.768 tokens; conversaciones más largas no se cubrieron.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Riesgo de alucinación y sesgos no evaluados en la información disponible.
- Sin pipeline declarado ni métricas de latencia/throughput: no apto para producción sin validación previa.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-unmasked-v2cs-3ep-lora
- Adaptador de primera etapa: https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v2
