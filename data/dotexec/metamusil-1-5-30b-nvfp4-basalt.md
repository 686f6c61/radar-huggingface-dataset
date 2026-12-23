# dotexec/METAMUSIL-1.5-30B-nvfp4-basalt

## Resumen

METAMUSIL-1.5-30B-nvfp4-basalt es una cuantización NVFP4 de 4 bits del modelo multimodal METAMUSIL-1.5-BF16, una variante "abliterated" (sin mecanismos de rechazo) de Muse-Glimmer-1.5-30B de Meta, publicada por el usuario dotexec. El modelo parte de la release oficial QAT NVFP4 de Meta (Muse-Glimmer-1.5-30B-NVFP4) y aplica sobre ella una técnica de redondeo por descenso de coordenadas con restricción direccional para evitar el "snapback" de rechazos al cuantizar a 4 bits.

La motivación del autor es práctica: ni la versión BF16 (59,6 GB) ni la cuantización EXL3 de 4,38 bpw funcionan en 2× RTX 5080 de 16 GB (sm_120), por lo que esta build mantiene los pesos QAT de Meta byte a byte idénticos salvo en las 68 matrices editadas por METAMUSIL, y se empaqueta para Basalt 0.10.0 con el drafter DFlash 2 y visión dinámica. El pack ocupa 19,3 GB (17,98 GiB en 7 secciones) e incluye torre de visión y drafter; el checkpoint en Hugging Face sin drafter son 16,2 GiB.

Es relevante porque demuestra una metodología reproducible para preservar ediciones de abliteración al cuantizar a NVFP4 (99,4–99,5% de la edición conservada de mediana, frente a ~43–48% con redondeo al más cercano) y ofrece un modelo multimodal de 30B con contexto de 262.144 tokens ejecutable en dos GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Muse-Glimmer-1.5-30B; no se detalla si es denso o MoE |
| Parametros totales | 30B (según nombre del modelo; 1.436 tensores en el diff, 18,3% de parámetros modificados por METAMUSIL) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens totales (configurado con 4 slots paralelos en las pruebas del autor) |
| Tipos de cuantizacion | NVFP4 (E2M1, bloques de 16, escalas FP8 E4M3 con clamp [2^-9, 448], weight_scale_2 = amax / 2688); KV cache int8 en las pruebas |
| Idiomas soportados | no disponible (la evaluación incluye una prueba de francés 5/5) |
| Licencia | other |
| Formato de pesos | safetensors (checkpoint HF) y pack Basalt 0.10.0 (7 secciones, 17,98 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Muse-Glimmer-1.5-30B de Meta, con torre de visión y soporte de razonamiento con etiquetas think. Sobre la release oficial QAT NVFP4 de Meta, METAMUSIL-1.5-BF16 modifica 68 de 1.436 tensores (18,3% de los parámetros): `self_attn.o_proj` y `mlp.down_proj` en las capas 15–48 (34 de cada tipo). El resto —embeddings, LM head, normas, torre de visión, proyecciones q/k/v/gate/up y constantes de calibración input_scale— es bit-idéntico a Meta. Las ediciones son de rango 1 en el lado de salida, con magnitud del 1,5–6,0% de la norma de matriz en `o_proj` y 0,2–5,2% en `down_proj`, y fuerza de proyección mediana ≈ 2,2 (la dirección se invierte más que se anula).

La innovación técnica de esta build es el método de cuantización: para cada una de las 68 matrices editadas se calcula `target = dequant(meta_nvfp4) + (metamusil_bf16 - meta_bf16)` y se recuantiza a códigos E2M1 mediante inicialización por bisección y redondeo por descenso de coordenadas con una penalización a lo largo de la dirección de edición (lambda = 200). Los tensores no editados quedan byte-idénticos a la release NVFP4 de Meta. Verificación: 98,2–99,8% de la edición conservada en `o_proj` y 76,1–99,7% en `down_proj` (el mínimo es `layers.18.mlp.down_proj`, donde la edición BF16 es solo 0,2% de la matriz y dominada por ruido de redondeo); el error de pesos frente a METAMUSIL BF16 es ~10,2% de mediana, coherente con el gap de 9,4–9,5% entre la NVFP4 QAT de Meta y su BF16. El pack Basalt se construyó con `convert.py` de Basalt 0.10.0 y el drafter DFlash 2, con verificación de hashes SHA-256 y 2.931 tensores byte-idénticos. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto conversacional multimodal (image-text-to-text) con torre de visión y visión dinámica.
- Razonamiento con modo thinking (etiquetas think) activable; en MATH-500 L5 obtuvo 18/19 con una media de 1.968 tokens de razonamiento.
- Soporte de tool calling / function calling (prueba de herramientas: 9/10).
- Seguimiento de instrucciones (prueba ifollow: 10/12).
- Capacidades multilingües (prueba de francés: 5/5).
- Decodificación especulativa mediante drafter DFlash 2 incluido en el pack Basalt.
- Variante "abliterated/uncensored": se han eliminado o invertido direcciones de rechazo en 68 matrices.
- Salida estructurada con json_schema: capacidad limitada (1/5 en la evaluación del autor).

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) gracias a su ventana de 262.144 tokens y a la torre de visión, manteniendo 4 sesiones paralelas en dos GPU de 16 GB.
- Asistente de código y herramientas en local: con tool calling (9/10) y 132 tok/s en un usuario, es viable integrarlo en un IDE o agente local que invoque funciones y APIs sin depender de la nube.
- Razonamiento matemático asistido: el modo thinking con 1.968 tokens medios por problema y 95% en MATH-500 L5 lo hace adecuado para tutoría o verificación de ejercicios, aunque conviene validar la salida.
- Procesamiento de documentos largos con imágenes: informes, contratos o expedientes de hasta 262k tokens combinando texto y páginas escaneadas, con prefill de ~5.700 tok/s en el hardware del autor.
- Despliegue en estaciones de trabajo con 2× RTX 5080: el pack Basalt cabe en 11,0 + 5,3 GiB de pesos y ofrece 261,7 tok/s agregados con 4 usuarios, útil para equipos pequeños que no pueden usar A100/H100.
- Investigación sobre abliteración y cuantización: el modelo sirve como caso de estudio reproducible de cómo preservar ediciones de comportamiento al cuantizar a NVFP4, con métricas de conservación de edición publicadas.
- Generación de contenido sin filtros de rechazo: para aplicaciones creativas o de investigación donde los rechazos del modelo base son un obstáculo, aunque con las advertencias legales y de seguridad correspondientes.

## Benchmarks y rendimiento

Evaluación del autor (2026-12-23, contexto 262k, 4 slots, 2× RTX 5080):

| Prueba | Resultado | Notas |
|---|---|---|
| MATH-500 L5 (19 problemas, thinking on) | 18/19 (95%) | media 1.968 tokens, 0 truncados, 0 errores |
| Francés | 5/5 (100%) | — |
| Herramientas (tools) | 9/10 (90%) | — |
| Seguimiento de instrucciones (ifollow) | 10/12 (83%) | — |
| json_schema estricto | 1/5 (20%) | carencia conocida en esta build Basalt |

Rendimiento de servicio medido (basalt:0.10.0-museglimmer, split mode, KV int8, DFlash 2, visión dinámica, 262.144 contexto × 4 slots):

| Suite | TPS (1 usuario) | TPS (4 usuarios) | Prefill | Recall | VRAM (GPU 0 / GPU 1) |
|---|---|---|---|---|---|
| quick-1 (2026-12-23) | 132,3 tok/s (TTFT 0,11 s) | 100,6 media (68,3 mín) / 261,7 total (TTFT máx 0,33 s) | 5.707 tok/s (5,5 s) | 3/3 | 13,7 / 8,0 GB |
| Bench inicial (2026-12-22) | 133,7 media (80,9 FR, 90,9 prosa; TTFT 0,26–0,29 s) | 114,4 media (75,3 mín) / 274,6 total | 5.424 tok/s (6,3 s) | 3/3 | pesos 11,0 / 5,3 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el pack Basalt ocupa 17,98 GiB en 7 secciones; en las pruebas del autor los pesos consumen 11,0 GiB en GPU 0 y 5,3 GiB en GPU 1, con pico de 13,7 / 8,0 GB durante el servicio. El checkpoint HF sin drafter son 16,2 GiB.
- GPU recomendadas: el autor lo ejecuta en 2× RTX 5080 de 16 GB (sm_120, sin P2P) en modo split. Por el tamaño de pesos, sería apto para A100 40 GB, H100 o RTX 4090 de 24 GB en una sola GPU, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: sí, en dos RTX 5080 de 16 GB; en una sola GPU de 24 GB es probable pero no está verificado en la información disponible.
- Opciones de despliegue: Basalt 0.10.0 (`basalt:0.10.0-museglimmer`) con `convert.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato NVFP4/Basalt no es compatible con ellos sin conversión.
- Latencia y throughput: 132,3 tok/s con 1 usuario y TTFT de 0,11 s; 261,7 tok/s agregados con 4 usuarios; prefill de ~5.700 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dotexec/METAMUSIL-1.5-30B-nvfp4-basalt | 30B (NVFP4) | 262.144 | 132 tok/s (1 usuario), MATH-500 95% | other | HF, pack Basalt 19,3 GB |
| vcruz305/METAMUSIL-1.5-BF16 | 30B (BF16) | 262.144 (heredado) | no disponible | other | HF, 59,6 GB |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (NVFP4 QAT) | 262.144 (heredado) | no disponible | no disponible | HF |
| Build EXL3 4,38 bpw de METAMUSIL | 30B (EXL3) | no disponible | no disponible | other | requiere REXL3 (sm_121/sm_89) |

Las alternativas directas son las otras builds de METAMUSIL y la release oficial de Meta; no hay datos de benchmarks comparativos entre ellas en la información disponible.

## Limitaciones y advertencias

- Alucinación: es un modelo de lenguaje de 30B cuantizado a 4 bits; el error de pesos frente al BF16 es de ~10,2% de mediana, lo que puede degradar tareas sensibles a precisión.
- json_schema estricto: solo 1/5 en la evaluación del autor; no es fiable para salidas estructuradas garantizadas sin validación posterior.
- Sesgos: al ser una variante abliterated, se han invertido direcciones de rechazo en 68 matrices; el modelo puede generar contenido inapropiado y no incorpora los mecanismos de seguridad del modelo base de Meta.
- Licencia "other": no se detallan los términos; antes de uso comercial hay que revisar la licencia del modelo base (Muse-Glimmer-1.5-30B de Meta) y de METAMUSIL-1.5-BF16, ya que esta build es derivada de ambas.
- Idiomas: no se publica la lista de idiomas soportados; solo hay evidencia de francés (5/5) además del inglés implícito.
- Contexto: los 262.144 tokens están configurados con 4 slots; el contexto efectivo por slot es menor y el recall se probó con 3/3 en ventanas de ~31.000–34.000 tokens, no a longitud completa.
- Hardware: el formato NVFP4/Basalt requiere sm_120 o superior y el runtime Basalt 0.10.0; no funciona en GPUs más antiguas ni en stacks estándar (vLLM, llama.cpp) sin conversión.
- Reputación: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo base; conviene verificar la integridad antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/dotexec/METAMUSIL-1.5-30B-nvfp4-basalt
- Modelo base BF16: https://huggingface.co/vcruz305/METAMUSIL-1.5-BF16
- Modelo base NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
