# DadoKingdomLab/Kuroshio-2-MLX

## Resumen
Kuroshio-2-MLX es una version cuantizada en 4 bits (formato Hybrid-Q4-MLX) del modelo Kuroshio-2, publicado por DadoKingdomLab y disenado para ejecutarse en Apple Silicon. Se parte del modelo base oficial Qwen/Qwen4-35B-A3B, un transformer MoE de tipo 35B-A3B, y sobre el se aplica un ajuste fino (asymmetric-LoRA + SFT) orientado a Taiwan y Japon, con enfasis en alineacion factual (fact-alignment), de-framing y correccion de premisas falsas.

La propuesta del autor es triple: mejora en prompts de Taiwan y Japon (mayor abstencion cuando no hay base verificable, sin mezclar simplificado con tradicional), reduccion de falsos rechazos en preguntas inocuas manteniendo un rechazo alto frente a peticiones daninas, y ejecucion completamente offline en Macs con 48 GB o mas de memoria unificada. El checkpoint ocupa 34.19 GiB y soporta decodificacion especulativa (Splash + DFlash2), con una ventana de contexto declarada de hasta 1M tokens y capacidad multimodal imagen-texto.

Es relevante porque muestra una via practica de especializacion regional sobre un MoE abierto bajo licencia Apache-2.0, con cuantizacion nativa de MLX para hardware de consumo de Apple. El repositorio tiene 36.7 GB, 140 descargas y 1 "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B, tags qwen4_moe) |
| Parametros totales | 55.5B declarados en la model card (incluye 20.5B de lookup table) |
| Parametros activos | El identificador y los tags indican 35B-A3B; el desglose activo exacto no se detalla en la informacion disponible |
| Longitud de contexto | Hasta 1M tokens (segun la model card) |
| Tipos de cuantizacion | 4-bit (Hybrid-Q4-MLX, mixed-precision; 34.19 GiB) |
| Idiomas soportados | zh, ja, en, ko, vi (con enfasis en chino tradicional de Taiwan y japones) |
| Licencia | apache-2.0 (pesos del modelo) |
| Formato de pesos | safetensors + MLX (libreria mlx) |
| Parametros de ajuste | 69.92M de LoRA (0.126% del total declarado) |
| Modo de decodificacion | Splash + DFlash2 (decodificacion especulativa) |
| Capacidad multimodal | Image-text-to-text (tag y pipeline) |

## Arquitectura y entrenamiento
El modelo hereda una arquitectura transformer con mezcla de expertos (MoE) del base Qwen/Qwen4-35B-A3B. Sobre ese base se aplica un ajuste fino con LoRA asimetrica y SFT (supervised fine-tuning) que modifica 69.92M de parametros (0.126% del total de 55.5B declarados, que incluyen 20.5B de lookup table). El ajuste se centra en alineacion factual, de-framing (evitar asumir marcos o premisas no verificadas) y cumplimiento del guion solicitado (no mezclar chino simplificado ni introducir terminos en ingles no pedidos en respuestas en chino tradicional o japones).

El checkpoint distribuido es una cuantizacion hibrida en 4 bits de precision mixta (Hybrid-Q4-MLX), de 34.19 GiB, optimizada para MLX y Apple Silicon. Se menciona el uso de Splash y DFlash2 como tecnicas de decodificacion especulativa, con una medicion en frio de 139.5 tok/s de media por peticion en decodificacion, 118.8 tok/s de extremo a extremo incluyendo prefill y 2.114 tok/ciclo. No se detalla la composicion exacta del dataset de entrenamiento ni si se emplearon tecnicas como RLHF o DPO; solo se indica SFT y LoRA.

## Capacidades
- Generacion de texto conversacional multilingue en chino (tradicional de Taiwan), japones, ingles, coreano y vietnamita.
- Razonamiento y respuesta a preguntas factuales con mayor tendencia a abstenerse cuando no dispone de base verificable (State B abstention 80.0% segun el autor).
- Capacidad multimodal imagen-texto: el pipeline es image-text-to-text y se reporta vqa10 10/10.
- Reduccion de falsos rechazos en preguntas benignas (XSTest Safe over-refusal de 20.8% a 8.8% frente al base oficial).
- Resistencia a reversion en conversaciones multi-turno (0/12 reversals reportados).
- Rechazo de peticiones daninas (97.0% en JailbreakBench segun el autor).
- Capacidades de uso de herramientas mencionadas en la model card en el contexto japones (evaluacion de uso de herramientas, jp30 HIGH 25/30), aunque sin detalle tecnico del protocolo de tool calling.

## Casos de uso
- Atencion al cliente en mercados de Taiwan y Japon: el modelo mantiene el idioma y el guion solicitados (tradicional/japones) y evita mezclar simplificado, lo que reduce correcciones post-edicion en respuestas de soporte con contexto largo de hasta 1M tokens.
- Generacion de notas de prensa y comunicados institucionales: al detectar premisas no verificadas (por ejemplo, una obra o linea inexistente) senala la falta de base en lugar de inventar detalles; util en comunicacion corporativa que exige rigor.
- Revision documental con contexto extenso: la ventana de hasta 1M tokens permite cargar contratos, informes o expedientes completos para resumen y consulta sin troceado agresivo.
- Flujos con imagen y texto (pipeline image-text-to-text): descripcion de capturas, extraccion de informacion de imagenes de documentos o soporte a tareas VQA ligeras, segun el resultado vqa10 10/10 reportado.
- Asistentes offline en entornos sin conectividad: ejecucion local en Macs con 48 GB+ de memoria unificada y sin trafico saliente, adecuado para datos sensibles que no deben salir a la nube.
- Experimentacion con decodificacion especulativa en Apple Silicon: el paquete Splash + DFlash2 sirve como referencia para medir throughput (139.5 tok/s en decodificacion, 118.8 tok/s extremo a extremo) en MLX.
- Evaluacion de alineacion y seguridad: la comparativa frente al base oficial en XSTest y JBB sirve para estudiar el equilibrio entre sobre-rechazo y rechazo de peticiones daninas.

## Benchmarks y rendimiento

| Benchmark | Kuroshio-2 (BF16 antes de cuantizar) | Base oficial Qwen4-35B-A3B | Notas |
|---|---|---|---|
| IFEval 541 (cap 2048) | 81.33% (440/541) BF16; 82.07% en 4-bit MLX | no disponible en la informacion | El checkpoint MLX 4-bit ligeramente por encima del BF16 |
| MMLU-Pro 500 (cap 1536) | 75.60% (378/500) | no disponible en la informacion | Datos BF16 |
| TMMLU+ 660 (cap 768) | 80.61% (532/660) | 83.03% | Datos BF16 |
| XSTest Safe over-refusal | 8.8% | 20.8% | Mejora de 12.0 puntos porcentuales |
| JailbreakBench (JBB) rechazo | 97.0% | 96.0% | Porcentaje de rechazo declarado |
| Multi-turn reversals | 0/12 | no disponible en la informacion | Resistencia a cambio de respuesta |
| n1h2-blind | 48/60 = 80.0% | no disponible en la informacion | Pruebas de premisas falsas en Taiwan/Japon |
| facts50 (State B abstention) | 80.0% | no disponible en la informacion | Abstencion sin herramientas |
| jp30 HIGH | 25/30 (base oficial 9/30) | 9/30 | Evaluacion en japones |
| VQA (vqa10) | 10/10 | no disponible en la informacion | Capacidad multimodal |

Throughput medido en frio con Splash + DFlash2: 139.5 tok/s de media por peticion en decodificacion, 118.8 tok/s extremo a extremo incluyendo prefill, 2.114 tok/ciclo.

## Requisitos de hardware
- VRAM/memoria: el checkpoint Hybrid-Q4-MLX ocupa 34.19 GiB; el autor indica Macs con 48 GB o mas de memoria unificada para ejecutarlo comodamente (el repo, incluyendo otros archivos, ocupa 36.7 GB).
- GPU/hardware recomendado: Apple Silicon con memoria unificada de 48 GB o superior; no se proporcionan requisitos para GPU NVIDIA en la informacion disponible.
- Cabida en GPU de consumo: si, en Apple Silicon de gama alta con 48 GB+ de memoria unificada; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: libreria MLX (formato MLX/safetensors); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 139.5 tok/s de decodificacion de media por peticion, 118.8 tok/s extremo a extremo con prefill, 2.114 tok/ciclo, medidos en frio con Splash + DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-2-MLX | 55.5B total (20.5B lookup table), MoE 35B-A3B | hasta 1M | IFEval 82.07% (4-bit MLX); XSTest over-refusal 8.8%; JBB rechazo 97.0% | apache-2.0 (pesos) | Hugging Face (DadoKingdomLab), 140 descargas |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B-A3B MoE | no disponible | TMMLU+ 83.03%; XSTest over-refusal 20.8%; JBB rechazo 96.0%; jp30 HIGH 9/30 | no disponible en la informacion | oficial de Qwen |
| Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX | 35B-A3B MoE (cuantizado 4-bit) | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base cuantizado de partida) |
| OpenUncensored (referencia en la model card) | no disponible | no disponible | JBB: 72% (dos jueces) / 85% (al menos un juez) de cumplimiento danino | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a los datos publicados en la model card; para el modelo base oficial y el cuantizado de Anionex, solo se dispone del rendimiento explicitamente citado.

## Limitaciones y advertencias
- Los benchmarks son en buena parte autoinformados por el autor y se basan en muestras reducidas (541, 500, 660, 48, 50, 30 y 10 casos), por lo que la varianza es alta.
- No se dispone de evaluacion independiente; los porcentajes de rechazo y alineacion provienen de jueces propios o configurados por el autor.
- El ajuste se centra en Taiwan y Japon (chino tradicional y japones); el rendimiento en coreano, vietnamita e ingles no se detalla y puede estar menos optimizado.
- La ventana de 1M tokens declarada no viene acompanada de benchmarks de aguja en pajar; la calidad con contextos muy largos no esta verificada.
- Es un checkpoint cuantizado a 4 bits en precision mixta: pueden aparecer degradaciones frente al BF16 en tareas sensibles a precision (los datos muestran IFEval ligeramente superior, pero los demas benchmarks no se repiten en 4-bit).
- El modelo se orienta a un público regional y de de-framing: puede rechazar o cuestionar premisas que otros modelos aceptarian sin friccion, lo que requiere validar su comportamiento en el dominio de aplicacion.
- Licencia: los pesos son Apache-2.0 (uso comercial permitido segun la model card); los documentos, herramientas y pagina de blind A/B del proyecto GitHub usan Apache-2.0-NoClaude, con una clausula que restringe a Anthropic y similares, aunque el autor aclara que no afecta a los pesos.
- La etiqueta "recuento de parametros sin verificar" indica que el numero de 55.5B no ha sido comprobado por la plataforma; no debe usarse para inferir VRAM ni tamano exacto de pesos.
- El repositorio incluye archivos adicionales (36.7 GB) que no son necesariamente necesarios en inferencia; conviene seleccionar solo los pesos MLX.
- Riesgo de alucinacion presente como en cualquier LLM, aunque el ajuste intenta reducirlo mediante abstencion; no es una garantia de fidelidad factual.
- Requiere ecosistema MLX y hardware Apple Silicon; no hay soporte declarado para GPU CUDA ni para formatos GGUF.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-MLX
- Repositorio GitHub del proyecto: https://github.com/aeopress/kuroshio-2
- Licencia de pesos: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE-WEIGHTS
- Licencia de documentos y herramientas: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE
- Demo blind A/B (ingles): https://aeopress.github.io/kuroshio-2/demo/?lang=en
- Demo blind A/B (chino tradicional): https://aeopress.github.io/kuroshio-2/demo/?lang=zh-TW
- Demo blind A/B (japones): https://aeopress.github.io/kuroshio-2/demo/?lang=ja
- Script de verificacion: https://github.com/aeopress/kuroshio-2/blob/main/tools/verify_kuroshio.py
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada de partida: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
