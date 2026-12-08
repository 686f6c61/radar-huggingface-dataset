# Coralfil/Atlantis-Obelisk

## Resumen

Atlantis-Obelisk es un adaptador LoRA (PEFT) publicado por Coralfil sobre el modelo base Qwen2.5-14B-Instruct en cuantización de 4 bits de Unsloth. Está especializado en oceanografía física, formulación en maricultura, restauración bentónica y cumplimiento normativo marítimo canadiense (DFO, Transport Canada, IMO). El objetivo declarado es servir como coprocesador de dominio para despliegues en embarcaciones, nodos de sensores autónomos y estaciones de trabajo en el borde (edge).

Técnicamente es un fine-tuning SFT con LoRA de rango estabilizado (r=16, alpha=32) aplicado sobre las siete proyecciones de atención y MLP del transformer Qwen2.5, con una longitud de contexto de 32.768 tokens ampliable a 128k mediante escalado YaRN. El repositorio ocupa 0,6 GB porque solo contiene los pesos del adaptador, no el modelo completo.

Su relevancia actual es doble: por un lado, demuestra un flujo de especialización vertical sobre un modelo abierto de 14B con un coste de entrenamiento bajo; por otro, la model card incluye una divulgación inusualmente honesta sobre la debilidad de su benchmark de dominio (el 82% de las respuestas correctas del set AboveBoard-52 son la opción A), lo que lo convierte en un caso interesante para discutir prácticas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA de rango estabilizado |
| Parametros totales | 14B en el modelo base; adaptador LoRA de r=16 sobre 7 proyecciones (tamano de repo 0,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens; hasta 128k mediante escalado YaRN |
| Tipos de cuantizacion | Base en 4-bit (bnb) via Unsloth; merge completo en bf16; el autor advierte que una carga 4-bit estandar con BitsAndBytesConfig puede fallar en GPUs de 12 GB |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; hereda los del base Qwen2.5, no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen2.5-14B-Instruct, un transformer decoder-only con atención completa. El fine-tuning emplea LoRA de rango estabilizado con r=16 y alpha=32, cubriendo las siete proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento es SFT (supervised fine-tuning) realizado con TRL y Unsloth sobre dos datasets propios: Coralfil/AboveBoard-Marine-52 y Coralfil/AboveBoard-Marine-200.

La model card documenta un historial de versiones: la v1.0 es el adaptador inicial y la v1.2 (actual, 2026-10-20) es un parche correctivo de segunda ronda que continúa el SFT de la v1.0 sobre un dataset correctivo de 28 registros durante 36 pasos. No se especifican el número total de tokens de entrenamiento ni la composición detallada del dataset. Tampoco se documenta uso de RLHF o DPO; el pipeline declarado es exclusivamente SFT. No hay innovaciones arquitectónicas propias: el valor está en la especialización de dominio y en el empaquetado para despliegue en el borde.

## Capacidades

- Generación de texto conversacional multi-turno en el dominio marino y oceanográfico.
- Razonamiento técnico sobre oceanografía física, maricultura y restauración bentónica.
- Cumplimiento normativo marítimo: consultas sobre regulación de DFO, Transport Canada e IMO.
- Seguimiento de instrucciones verificable mediante IFEval (resultados en la sección de benchmarks).
- Razonamiento complejo declarado por el autor con BBH en modo 3-shot CoT (dato interno no verificado).
- Herencia de las capacidades del base Qwen2.5-14B-Instruct (código, matemáticas, multilingüismo), aunque no hay evaluación específica publicada tras el fine-tuning.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente de a bordo para tripulación de embarcaciones: despliegue en una RTX 3060 de 12 GB con 10,6 GB de VRAM pico y unos 9,4 tokens/s permite responder consultas operativas sin conexión, con contexto de 32k suficiente para manuales de procedimiento embarcados.
- Consultoría de cumplimiento normativo pesquero: el modelo puede responder preguntas sobre requisitos de DFO, Transport Canada e IMO, útil como primera línea de filtrado antes de la revisión de un especialista humano.
- Soporte a la formulación en maricultura: consultas sobre parámetros de cultivo, calidad del agua y fisiología de especies (por ejemplo, el impacto del déficit de saturación de aragonito en la fijación larvaria de *Crassostrea gigas*), que es el ejemplo canónico de la model card.
- Nodos de sensores autónomos con inferencia local: el footprint de 10,6 GB en 4-bit permite ejecutar el modelo en estaciones de trabajo de borde junto a la telemetría oceánica, sin dependencia de la nube.
- Restauración bentónica y planificación de hábitats: apoyo a la redacción de informes técnicos y resúmenes de literatura especializada con contexto largo para incorporar múltiples estudios en una sola consulta.
- Prototipado de asistentes verticales: al ser un adaptador PEFT sobre un base abierto con licencia Apache 2.0, sirve como plantilla para equipos que quieran reproducir el flujo de especialización de dominio con Unsloth y TRL.
- Monitorización oceánica asistida: integración en el pipeline del Pacific Ocean Monitor de Coralfil para generar resúmenes y alertas en lenguaje natural.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| IFEval | Prompt-level strict accuracy | 52,31 (± 2,15) | Verificado 2026-10-21, lm-eval-harness 0.4.13, 0-shot, set completo de 541 prompts |
| IFEval | Prompt-level loose accuracy | 55,27 | Verificado 2026-10-21 |
| IFEval | Instruction-level strict accuracy | 62,83 | Verificado 2026-10-21 |
| IFEval | Instruction-level loose accuracy | 65,83 | Verificado 2026-10-21 |
| BBH | 3-shot CoT accuracy | 81,0 | Interno, no verificado |
| AboveBoard-Marine-52 | Multiple-choice accuracy (adaptador v1.2) | 90,9 (20/22) | Verificado 2026-10-20; el autor advierte que el 82% de la clave es opción A |
| AboveBoard-Marine-52 | Multiple-choice accuracy (adaptador v1.0) | 100,0 (22/22) | Verificado 2026-10-20; misma advertencia sobre la clave |
| AboveBoard-Marine-52 | Multiple-choice accuracy (base Qwen2.5-14B-Instruct) | 90,9 (20/22) | Referencia del base sin adaptador |

El propio autor señala que un baseline constante que responda siempre la opción A obtiene un 81,8% en AboveBoard-52, por lo que ese subconjunto ya no discrimina bien y está previsto un rebalanceo de la clave en la v2. Las cifras anteriores de 91,2% y 93,5% quedan sustituidas por estas ejecuciones verificadas.

## Requisitos de hardware

- VRAM en inferencia 4-bit: 10,6 GB pico medidos con la ruta Unsloth, verificado el 2026-10-20 en una NVIDIA RTX 3060 de 12 GB.
- VRAM con merge completo en bf16: aproximadamente 30 GB.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 y RTX 4090. En GPUs de 8 GB no es viable sin offload a CPU.
- GPU de datacenter: A100, H100 y L40S sin problema, con margen para contextos largos y mayor paralelismo.
- Despliegue: Unsloth es la ruta recomendada y verificada; Transformers + PEFT en bf16 como alternativa. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un adaptador PEFT sobre Qwen2.5 podrían adaptarse.
- Advertencia de carga: una carga 4-bit estándar con BitsAndBytesConfig del base puede fallar la validación en tarjetas de 12 GB porque el repo base incluye su propia configuración de cuantización.
- Rendimiento medido: aproximadamente 9,4 tokens/s en RTX 3060 12 GB con 4-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantis-Obelisk (este) | 14B base + LoRA | 32k (128k con YaRN) | Marino y normativa canadiense | Apache 2.0 | Hugging Face, 45 descargas |
| Qwen2.5-14B-Instruct | 14B | 32k (128k con YaRN) | Generalista | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-7B-Instruct | 7B | 32k (128k con YaRN) | Generalista | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128k | Generalista | Llama 3.1 Community License | Hugging Face |

No hay datos publicados que comparen Atlantis-Obelisk con otros adaptadores de dominio marino, por lo que la comparativa se limita al base y a alternativas generalistas de tamano similar. En rendimiento, el unico punto de comparacion directo es IFEval y AboveBoard-52 frente al base Qwen2.5-14B-Instruct, con resultados iguales o ligeramente inferiores en el benchmark de dominio segun la propia divulgacion del autor.

## Limitaciones y advertencias

- El benchmark de dominio AboveBoard-52 esta sesgado: el 82% de las respuestas correctas son la opcion A, y un baseline constante obtiene 81,8%. No debe usarse como evidencia de calidad en produccion.
- El resultado de BBH (81,0) es interno y no verificado; no hay artefactos publicados para ese numero.
- La v1.2 obtiene peor resultado que la v1.0 en AboveBoard-52 (90,9 frente a 100), lo que sugiere que el parche correctivo no mejoro la metrica de dominio, aunque la clave del test no es fiable.
- No se declara lista de idiomas; el soporte multilingue se hereda del base Qwen2.5 pero no esta evaluado tras el fine-tuning.
- No hay documentacion sobre tool calling, function calling ni comportamiento agente, lo que limita su uso en pipelines automatizados complejos.
- Riesgo de alucinacion en citas normativas: al especializarse en regulacion (DFO, Transport Canada, IMO), puede generar referencias a articulos o requisitos inexistentes. Requiere validacion humana en cualquier uso de cumplimiento.
- El dataset de entrenamiento es pequeno (52 y 200 registros, mas 28 correctivos), lo que aumenta el riesgo de sobreajuste al estilo y a los temas concretos del corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-14B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repo solo contiene el adaptador (0,6 GB); es necesario descargar el base por separado, y la ruta de carga 4-bit esta limitada a Unsloth o a GPUs de 16 GB o mas.
- La model card incluye enlaces a sitios propios (atlantis-llm.io, coralfil.com) sin evidencia independiente de su funcionamiento; conviene tratarlos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coralfil/Atlantis-Obelisk
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct-bnb-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset AboveBoard-Marine-52: https://huggingface.co/datasets/Coralfil/AboveBoard-Marine-52
- Dataset AboveBoard-Marine-200: https://huggingface.co/datasets/Coralfil/AboveBoard-Marine-200
- Playground interactivo: https://atlantis-llm.io
- Pacific Ocean Monitor: https://coralfil.com/monitor
- Paper de referencia citado (LoRA): https://arxiv.org/abs/2312.03732
