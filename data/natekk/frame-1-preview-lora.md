# natekk/Frame-1-Preview-LoRA

## Resumen

Frame 1 Preview es un adaptador LoRA de tipo QLoRA (SFT) entrenado sobre el modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una versión instruction-tuned de Gemma 4 en variante E4B cuantizada en 4 bits. Lo desarrolla el usuario natekk y su propósito es especializar al modelo en razonamiento arquitectónico de UI/UX y en ingeniería de sistemas de diseño: generación de paletas perceptualmente uniformes en OKLCH, escalas tipográficas deterministas, presupuestos de física de movimiento (spring physics) y manifiestos de ejecución en JSON para agentes de código.

El adaptador no es un modelo generalista, sino un especialista vertical. Su objetivo declarado es eliminar el "AI Slop" genérico (gradientes morados por defecto, tipografía Inter sin justificar, espaciados arbitrarios) y sustituirlo por decisiones de diseño verificables: contraste WCAG AA/AAA, pasos de elevación con delta de luminosidad mínimo, y cromas neutros acotados. Para ello introduce un protocolo de entrada con cabecera de contexto de sistema y un protocolo de salida con etiquetas think, tarjetas de descubrimiento en JSON y contratos XML de sistema de diseño.

Con solo 0,3 GB de repositorio y 69,7 millones de parámetros entrenables sobre un total de 8.010 millones (0,87 %), es un adaptador ligero que se carga sobre el modelo base cuantizado. Es relevante ahora porque ataca un problema concreto del flujo de trabajo con agentes de código: la falta de especificaciones de diseño deterministas y parseables antes de generar frontend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QLoRA (PEFT) sobre transformer Gemma 4 E4B instruction-tuned; adaptador de bajo rango |
| Parametros totales | 8.010.863.904 (modelo base); adaptador LoRA entrenable: 69.763.072 |
| Parametros activos | no disponible (no se declara arquitectura MoE en la informacion) |
| Longitud de contexto | no disponible en la model card; el ejemplo de quickstart usa `max_seq_length=4096` |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit); adaptador en safetensors (se puede fusionar o cargar en 4/8/16 bits segun el runtime) |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con supervisión (SFT) sobre el modelo base cuantizado en 4 bits. Los hiperparámetros declarados son rango `r=32`, `lora_alpha=64`, `lora_dropout=0` y enmascaramiento de prompts de usuario (`train_on_responses_only`), de modo que la pérdida se calcula solo sobre las respuestas del asistente. El dataset consta de 1.000 registros arquitectónicos curados y multi-dominio, distribuidos entre los modos DISCOVERY, BLUEPRINT, AUDIT, PATCH y ejemplos de auto-hospedaje (Meta-Frame), todos ellos anclados a una base de conocimiento de 206 paletas perceptivas en OKLCH.

La optimización empleó tamaño de lote efectivo 8, un schedule de learning rate coseno con tasa 2e-4 y una única NVIDIA Tesla T4; la pérdida de entrenamiento convergió de 1,10 a aproximadamente 0,10. La innovación técnica no está en la arquitectura del transformer subyacente, sino en el protocolo de interacción: cabecera `[SYSTEM_CONTEXT: target_model=..., environment=..., mode=...]` que condiciona el formato de salida al agente de código de destino (Claude, Gemini, GPT) y al entorno (Antigravity IDE, Web Single-File, Mobile App), junto con una separación estricta entre razonamiento interno (etiquetas think), tarjetas de descubrimiento interactivas y manifiesto de ejecución JSON.

## Capacidades

- Generación de sistemas de color en OKLCH + HEX con matemática perceptiva: croma neutro C ≤ 0,02, pasos de elevación con delta L ≥ 0,09 y verificación de contraste WCAG AA/AAA.
- Generación de escalas tipográficas con `tabular-nums` y emparejamiento justificado de fuentes.
- Presupuestos de física de movimiento: parámetros de spring espacial y latencias de 0 ms para atajos de teclado.
- Modo DISCOVERY interactivo: cuando el brief está infraespecificado, emite arrays JSON de tarjetas de decisión (máximo 3 opciones por tarjeta, por la ley de Hick) para fijar dirección cromática, tipografía y movimiento antes de escribir código.
- Modos BLUEPRINT, AUDIT y PATCH para generación, auditoría y parcheo de sistemas de diseño existentes.
- Salida estructurada multi-zona: razonamiento interno, tarjetas de descubrimiento, contratos XML de sistema de diseño y manifiesto de ejecución JSON parseable.
- Adaptación del formato de handoff al agente de código de destino (Claude, Gemini, GPT) y al entorno de ejecución.
- Capacidades multilingües limitadas a inglés y polaco.
- No se declara soporte de tool calling nativo, visión, audio ni modo de razonamiento extendido más allá de las etiquetas think de salida.

## Casos de uso

- Planificación de sistemas de diseño antes de generar frontend: el modelo recibe un brief de producto y devuelve tokens OKLCH + HEX, escala tipográfica y presupuestos de movimiento en un manifiesto JSON que un agente de código puede consumir directamente, evitando decisiones ad hoc en la fase de implementación.
- Handoff estructurado a agentes de código: gracias a la cabecera de contexto de sistema, el mismo brief se reformatea para Claude, Gemini o GPT según el pipeline, reduciendo la fricción de integración en equipos que usan varios agentes.
- Descubrimiento de producto interactivo: en modo DISCOVERY genera tarjetas de decisión A/B/C en JSON que una interfaz puede renderizar, lo que permite cerrar decisiones de color y tipografía con stakeholders antes de escribir una línea de código.
- Auditoría de sistemas de diseño existentes: en modo AUDIT revisa paletas y contrastes contra WCAG AA/AAA y señala desviaciones de croma y elevación, útil como paso de control de calidad en repos de design tokens.
- Parcheo de componentes en producción: en modo PATCH propone cambios acotados sobre un sistema existente con manifiesto de ejecución, lo que encaja en flujos de revisión de PRs de frontend.
- Generación de documentación de diseño determinista: el manifiesto JSON y los contratos XML sirven como fuente de verdad versionable para equipos que documentan tokens en repositorios.
- Estandarización de la identidad visual en equipos distribuidos: la base de 206 paletas perceptivas y las reglas de contraste acotadas reducen la variabilidad de decisiones entre diseñadores y desarrolladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el modelo base Gemma 4 E4B cuantizado en 4 bits requiere aproximadamente 5-7 GB de VRAM en inferencia, aunque la cifra exacta no está declarada en la model card.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA Tesla T4, lo que indica que la inferencia es viable en GPUs de gama media; para mayor throughput se recomiendan A100 o H100 con vLLM o TGI.
- Cabe en GPUs de consumo: una RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden ejecutar el modelo base en 4 bits con margen amplio; GPUs de 8-12 GB también deberían ser suficientes en cuantización 4 bits.
- Opciones de despliegue: Unsloth y Transformers (según el quickstart), PEFT para carga del adaptador, llama.cpp/Ollama si se exporta el modelo fusionado a GGUF, y vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frame 1 Preview (este) | 8,01B base + 69,7M adaptador | no disponible (quickstart 4096) | UI/UX, design systems, OKLCH | apache-2.0 | Hugging Face |
| Gemma 4 E4B it (base) | 8,01B | no disponible | Generalista instruction-tuned | Gemma license | Hugging Face |
| Adaptadores LoRA de diseno UI genericos | variable | variable | Generico, sin protocolo estructurado | variable | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores LoRA especializados en diseño de interfaces) no está disponible con datos verificables en la información proporcionada; se recomienda evaluar contra el modelo base sin adaptador para medir la ganancia específica en adherencia al protocolo de salida.

## Limitaciones y advertencias

- Los ángulos de tono en cadenas OKLCH en bruto deben normalizarse módulo 360 (H mod 360) por los parsers downstream; el modelo puede emitir valores fuera de rango.
- Los ratios de contraste deben verificarse contra medios de fondo dinámicos suministrados por el usuario; la verificación estática del modelo no cubre fondos variables.
- El dataset de entrenamiento es pequeño (1.000 registros), lo que limita la cobertura de dominios de producto y aumenta el riesgo de sobreajuste al estilo del corpus.
- Idiomas soportados solo inglés y polaco; el castellano no está declarado, por lo que el rendimiento en español no está garantizado.
- Riesgo de alucinación en especificaciones de tokens, nombres de fuentes y APIs de frameworks si el brief no está bien acotado; el modo DISCOVERY mitiga parte del problema pero no lo elimina.
- Licencia apache-2.0 en el adaptador, pero el modelo base Gemma 4 puede tener términos adicionales que conviene revisar antes de uso comercial.
- El adaptador requiere cargar el modelo base cuantizado; el despliegue en producción exige fusionar o servir ambos artefactos, lo que añade complejidad operativa.
- No se declara soporte de tool calling nativo ni de visión, lo que limita su integración en pipelines que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/natekk/Frame-1-Preview-LoRA
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
