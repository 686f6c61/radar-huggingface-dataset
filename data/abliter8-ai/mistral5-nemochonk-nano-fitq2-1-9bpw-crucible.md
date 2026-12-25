# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE es un checkpoint cuantizado de forma extrema a 1,90 bits por peso (bpw 1,8907 con asignación de precisión mixta) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE (mixture of experts) de 95B parámetros totales y 7B activos. Lo publica el usuario abliter8-ai dentro de la familia FITQ 2.0, y esta variante concreta, bautizada CRUCIBLE, es el paquete específico para AMD Strix Halo gfx1151 con ROCm Wave32.

El interés práctico del checkpoint es la combinación de dos factores: la compresión sub-2-bpw, que reduce los pesos a unos 25,33 GiB, y un conjunto de artefactos de despliegue (bundle modular.hsaco precompilado, overlay MTP BF16 y LoRA de abliteración de rango 3) pensados para inferencia en hardware de consumo o semi-profesional con memoria unificada. El autor reporta mejor fidelidad que el control EXL3 de 1,94 bpw (31,9% menos de divergencia KL mediana), pero con una salvedad importante: la verificación de la generación interactiva en hardware Strix Halo real sigue pendiente.

El modelo está claramente orientado a audiencias técnicas (investigadores y desarrolladores que quieren ejecutar un MoE grande en una sola máquina), no a uso genérico en producción, y ni la licencia ni los idiomas están declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0: 16 códigos (fq0p5–fq6 y plain8), 1,90 bpw medios; asignación mixta por capas (trunk attention/shared >= 4,0 bpw, lm_head 6,0 bpw); escalas fp32 por fila rotadas (fitq_srow) refinadas con Hessian FP64; rotaciones Walsh-Hadamard Sylvester 128x128 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (layout EXL3: trellis, suh, svh, .fitq, .fitq_srow) + índice model.safetensors.index.json; librería fitq2; además tarball crucible-gfx1151.tar.gz con modular.hsaco y runtime engine/fitq2, overlay MTP bf16 y LoRA PEFT |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE de 95B parámetros totales y 7B activos. La cuantización FITQ 2.0 emplea un esquema de trellis trenzado de convolución tail-biting con 16 códigos de cuantización, escalas por fila rotadas en fp32 (fitq_srow) refinadas mediante un refit de Hessiano en FP64 de forma cerrada, y rotaciones Walsh-Hadamard de Sylvester 128x128 sobre proyecciones alineadas a 128. La asignación de bits es sensible a la sensibilidad de los expertos MoE en cuatro niveles: mantiene las capas de atención y compartidas del tronco en al menos 4,0 bpw y el lm_head a 6,0 bpw, lo que explica que el peso medio quede en 1,8907 bpw.

Además de los pesos cuantizados, el paquete incluye un overlay BF16 calibrado de MTP s125 (18 de 18 tensores exactos, max_abs_diff = 0,0) empleado para decodificación especulativa en profundidad 2, y una LoRA PEFT de rango 3 en BF16 para abliteración, con un error absoluto medio máximo de 2,10e-06 sobre 72 proyecciones (144 tensores). El bundle CRUCIBLE contiene el HSACO modular precompilado para AMD Strix Halo gfx1151 en Wave32, con 0 spills según check_modular_hsaco.py y paridad numérica frente al oráculo de cosine 0,9999988 y rel_l2 0,0015834. No se proporcionan datos sobre la composición del dataset ni sobre el proceso de entrenamiento o alineamiento del modelo base.

## Capacidades

- Generación de texto autoregresiva con presupuesto de razonamiento en etiquetas think (el código de evaluación describe un budget de 64 tokens de pensamiento sobre "Basalt").
- Programación en Python: la batería de evaluación reporta 8/10 en coding_10, igualando la línea base EXL3 de 3,16 bpw.
- Tool calling y function calling estricto: 16/16 nombres correctos y 14/16 argumentos estrictos en el conjunto tool_16.
- Cumplimiento de formato y restricciones JSON: 5/6 en ifeval_json_6.
- Estabilidad de generación: 10/10 en el conjunto hermes_eng_10, con 0 de 94 bucles de 8 n-gramas o truncamientos.
- Decodificación especulativa MTP: aceptación de profundidad 2 del 54,40% (2,088 tokens por ronda).
- Abliteración de mitiga de rechazos mediante LoRA de rango 3 desacoplable.
- Evaluación combinada de 48 preguntas x 3 semillas: 137/144 (95,1%) empatando con el checkpoint Strata de 3,15 bpw.

## Casos de uso

- Despliegue en equipos con APU AMD Strix Halo: el paquete CRUCIBLE incluye el HSACO gfx1151 precompilado y el runtime engine/fitq2, de modo que el modelo puede ejecutarse en memoria unificada ROCm sin compilar kernels en destino, siempre que se asuma que la generación interactiva no ha sido verificada todavía en esa plataforma.
- Servicios de asistente de código autohospedado sobre MoE grande: con 7B parámetros activos y decodificación especulativa MTP de profundidad 2 (54,4% de aceptación), se obtiene un MoE de 95B con coste computacional por token de escala 7B, adecuado para completado de Python dentro de un flujo de CI o IDE.
- Pipelines de función y herramientas en agentes: el comportamiento de tool_16 (16/16 nombres, 14/16 argumentos estrictos) lo hace apropiado para orquestadores que llaman APIs con esquemas JSON estrictos, aunque conviene validar el esquema en código.
- Generación con restricciones de formato: las pruebas ifeval_json_6 muestran 5 de 6 casos de cumplimiento de formato; es un candidato razonable para salidas estructuradas cuando el servidor añade validación y reintento.
- Evaluación de cuantización en hardware de consumo: investigadores que estudian el compromiso entre BPW y fidelidad pueden reproducir las métricas de qualification.json (PPL 1,76736, KLD mediana 0,025721) frente al control EXL3 de 1,94 bpw.
- Experimentación con abliteración: la LoRA de rango 3 incluida permite comparar el comportamiento con y sin la edición, sin retraining del base.
- Carga de modelo de referencia para pruebas de memoria y rendimiento en plataformas ROCm: el HSACO y el checksum SHA256 permiten repetir la verificación de paridad numérica.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización y pruebas de capacidad del autor; no se han trasladado benchmarks públicos tipo MMLU o HumanEval.

| Métrica | 1,90 bpw FITQ 2.0 (este modelo) | Control 1,94 EXL3 | Referencia |
|---|---:|---:|---:|
| Perplejidad (teacher forcing) | 1,76736 | 1,83986 | 1,54897 (MXFP4/BF16) |
| KL divergencia mediana (nats/tok) | 0,025721 | 0,037761 | KLD 0,00017 (techo BF16) |
| KL divergencia media (nats/tok) | 0,133071 | 0,165492 | no disponible |
| Aceptación MTP s125 profundidad 2 | 54,40% (2,088 tok/ronda) | no disponible | no disponible |
| Fidelidad LoRA abliteración (peor error medio abs) | 2,10e-06 | umbral < 8,0e-4 | no disponible |
| Paridad numérica del motor (CRUCIBLE) | cosine 0,9999988, rel_l2 0,0015834 | umbral >= 0,9998 / < 0,003 | no disponible |
| Python coding (coding_10) | 8/10 | 3,16 bpw EXL3: no disponible | no disponible |
| Tool calling (tool_16) | 16/16 nombres, 14/16 args | no disponible | no disponible |
| JSON/instrucciones (ifeval_json_6) | 5/6 | no disponible | no disponible |
| Completados limpios (hermes_eng_10) | 10/10, 0/94 bucles | no disponible | no disponible |
| Batería 48 preguntas x 3 semillas | 137/144 (95,1%) | Strata 3,15 bpw: 137/144 (95,1%) | no disponible |

## Requisitos de hardware

- Tamaño de pesos del paquete: 25,33 GiB en shards safetensors (además de 21,5 MiB del bundle ROCm y 147 MiB del overlay MTP BF16). No se declaran requisitos de VRAM estimados; la cifra anterior es solo tamaño de fichero, no una estimación de consumo.
- GPU objetivo de esta variante: AMD Strix Halo gfx1151 (ROCm, Wave32), con HSACO precompilado y 0 spills.
- Alternativas de la familia para otras plataformas: Basalt (una GPU más offload de MoE en CPU), Strata (Radeon Linux y CUDA), HyperFlare b12x (Hopper/Blackwell CUDA), SNAP-GGUF (ARMv8.6 Oryon USMMLA/USDOT) y Standalone Canonical (CUDA/PyTorch de referencia).
- Opciones de despliegue: runtime propietario engine/fitq2 servido en crucible-gfx1151.tar.gz; no se menciona soporte de vLLM, llama.cpp ni Ollama para este formato FITQ.
- Latencia y throughput: no disponibles; el autor indica que la generación interactiva en Strix Halo está pendiente de ejecutar.
- Muestreo recomendado en las evaluaciones del autor: temp=1,0, min_p=0,005 y borradores MTP s125 en profundidad 2.

## Comparativa con modelos similares

| Modelo | Parámetros / activos | Cuantización | Contexto | Rendimiento (mediciones del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE (este) | 95B / 7B | 1,90 bpw FITQ 2.0 | no disponible | PPL 1,76736; KLD med. 0,025721; 137/144 | no disponible | Hugging Face |
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw (standalone CUDA) | 95B / 7B | 1,90 bpw FITQ 2.0 | no disponible | no disponible en detalle | no disponible | Hugging Face |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw (canónico) | 95B / 7B | 3,15 bpw FITQ 2.0 | no disponible | no disponible en cifras concretas | no disponible | Hugging Face |
| Control 1,94 bpw EXL3 | 95B / 7B | 1,94 bpw | no disponible | PPL 1,83986; KLD med. 0,037761 | no disponible | referenciado en model card |

## Limitaciones y advertencias

- La generación interactiva en hardware Strix Halo gfx1151 no se ha ejecutado: la verificación del paquete se limita a compilación cruzada, paridad de kernels y pruebas con teacher forcing.
- Los datos de sesgo son inexistentes; la LoRA de abliteración modifica el comportamiento de rechazo y puede reducir seguridad y alinear peor en dominios sensibles.
- Riesgo de alucinación: no cuantificado; las métricas reportadas miden solo fidelidad frente al base, no veracidad.
- La licencia no está declarada en Hugging Face: no puede asumirse uso comercial hasta aclararla con el autor y con la licencia del modelo base.
- Los idiomas soportados no están declarados; las pruebas se describen sobre prompts en inglés ("hermes_eng_10"), sin cobertura explícita de castellano.
- La longitud de contexto no se menciona: no es posible garantizar conversaciones de largo alcance.
- El software de inferencia no es estándar: el formato FITQ 2.0 exige el runtime engine/fitq2 y el HSACO, con dependencia de ROCm y gfx1151.
- No hay descargas ni likes registrados en el repositorio (0 y 0) en la fecha consultada; el paquete tiene 27,5 GB y un SHA256SUMS de verificación, pero no se aportan métricas de estabilidad en carga prolongada.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante standalone 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw
- Variante standalone 1.9 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw
- Variante Basalt 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT
- Variante Basalt 1.9 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT
- Variante Strata 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Variante Strata 1.9 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA
- Variante HyperFlare 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE
- Variante HyperFlare 1.9 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE
- Variante Crucible 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE
- Variante Snapdragon GGUF: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF
- Variante BreadChonk `-loaf` 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf
- Benchmarks detallados del autor: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE/qualification.json
