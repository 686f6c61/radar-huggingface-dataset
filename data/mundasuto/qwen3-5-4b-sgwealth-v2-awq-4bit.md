# mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit

## Resumen

Qwen3.5-4B-SGWealth-v2-AWQ-4bit es la cuantizacion en 4 bits (W4A16, formato `compressed-tensors` con kernels Marlin) del modelo ajustado `mundasuto/Qwen3.5-4B-SGWealth-v2`, publicado por el autor independiente mundasuto. Deriva de la familia Qwen3.5, de la que hereda su arquitectura hibrida con modulos `GatedDeltaNet` y capas de atencion, y esta especializado en finanzas, gestion de patrimonio privado, cumplimiento regulatorio y conversaciones multi-turno con tablas financieras en el contexto de Singapur (KYC, cumplimiento, requisitos MAS/ABS/SDIC, etc.).

El objetivo del ajuste es cubrir dominios financieros estrechos donde los modelos generalistas de 4B tienden a alucinar cifras o citar normativa inexistente; para ello el autor enfatiza un comportamiento de "hallucination-abstention" (abstenerse cuando no hay base), soporte de *tool use* y el uso del benchmark propio `SGWealthBench`. La publicacion aporta una version cuantizada a 4 bits con un peso aproximado de 3,55 GiB, pensada para servir con `vLLM >= 0.21.0` y alinear con las tiles Marlin 64x128. Es relevante porque demuestra un caso real de especializacion vertical (dominio regulatorio de Singapur) sobre un modelo de 4B y su empaquetado en 4 bits para despliegue en GPU.

La ficha se centra en la version AWQ-4bit; el modelo base BF16, la version GGUF y un adaptador LoRA se distribuyen por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de la familia Qwen3.5, con modulos `GatedDeltaNet` (compuertas de enrutado de 32 dimensiones `in_proj_a/b`), capas de vision y `lm_head` |
| Parametros totales | Etiquetado como 4B en el nombre; recuento de parametros del repo Hugging Face sin verificar |
| Parametros activos | No disponible (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit AWQ / W4A16 (`compressed-tensors`, kernels Marlin); pesos cuantizados a 4 bits, activaciones en FP16/BF16; `lm_head`, capas de vision y puertas `GatedDeltaNet` mantenidos en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` con `compressed-tensors`; libreria `vllm` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 y presenta una arquitectura hibrida: combina atencion clasica con modulos `GatedDeltaNet` (un mecanismo de estado recurrente/lineal con compuertas de enrutado de 32 dimensiones en `in_proj_a/b`), ademas de capas de vision y `lm_head`. La cuantizacion AWQ 4-bit W4A16 se aplica sobre las capas lineales, dejando `lm_head`, capas de vision y las puertas `in_proj_a/b` en BF16 para no degradar la ruta recurrente ni la proyeccion de salida; segun la model card, esto permite alinear cada tensor cuantizado con las tiles Marlin 64x128 de `vLLM`.

El proceso de calibracion de la cuantizacion se declara realizado sobre conversaciones multi-turno de cumplimiento financiero, KYC y tablas financieras de Singapur. No se informa en la informacion disponible del numero de tokens de entrenamiento del modelo base, de la composicion del dataset de ajuste ni de si se emplearon tecnicas como RLHF o DPO. La model card si menciona el uso del conjunto `mundasuto/SGWealthBench` como benchmark asociado y la presencia de un adaptador LoRA independiente, lo que sugiere un ajuste fino parametrizado eficiente, aunque los detalles no se explicitan.

## Capacidades

- Generacion de texto en dominios financieros regulados: cumplimiento, KYC, gestion de patrimonio privado.
- Razonamiento conversacional multi-turno con tablas financieras en el contexto.
- Comportamiento de *abstencion ante falta de base* ("hallucination-abstention"), orientado a evitar cifras inventadas o normativa incierta.
- Soporte de *tool calling / function calling* (el quickstart de `vLLM` habilita `--enable-auto-tool-choice` y el parser `qwen3_coder`).
- Capacidades multilingues limitadas a ingles y chino.
- Capas de vision heredadas del Qwen3.5 base, aunque el lanzamiento de `vLLM` sugerido usa `--language-model-only` (modo solo texto).
- Soporte en `vLLM >= 0.21.0` con cuantizacion `compressed-tensors` y kernels Marlin.
- No se declara un modo de razonamiento explicito; el quickstart pasa `"enable_thinking": false` por defecto, pero no se documenta el comportamiento del modo de pensamiento.

## Casos de uso

- Atencion al cliente en banca privada: el modelo puede mantener conversaciones multi-turno con contexto financiero e historial de cliente, respondiendo con abstenerse cuando los datos no estan disponibles, lo cual es preferible a inventar saldos o referencias regulatorias.
- Flujos de onboarding KYC: soporta *tool calling* para consultar sistemas externos (listas de sanciones, registros de identidad) y combinar la respuesta de la herramienta con el texto, integrandose en un pipeline de backoffice.
- Soporte de cumplimiento en Singapur: consultas sobre MAS, ABS, SDIC o CPF Board en contextos de verificacion; el ajuste especifico reduce el riesgo de alucinar requisitos o clausulas inexistentes.
- Analisis de estados y tablas financieros: el modelo esta calibrado para conversaciones con tablas, util en tareas de lectura de portafolios, transacciones y extractos con encabezados.
- Asistente interno para analistas: desplegado en `vLLM` detras de una API compatible con OpenAI, permite a equipos internos consultar procedimientos con trazas de herramientas y citas explicitas de abstenerse.
- Prototipos de hipotesis en investigacion financiera: el modelo puede generar consultas o borradores en dominio de riqueza privada, actuando como primer paso de un flujo con verificacion humana.
- Integracion en pipelines de CI/CD de evaluacion de registros de *compliance*: al ser un modelo de 4B en 4 bits y con `vLLM`, sirve para ejecutar pruebas automatizadas de robustez de respuestas regulatorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia el conjunto `mundasuto/SGWealthBench` v2.0, pero no se adjuntan tablas de resultados numericos (MMLU, HumanEval, GSM8K u otros) en la model card proporcionada ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM para inferencia: segun la model card, los pesos en 4 bits ocupan aproximadamente 3,55 GiB; a eso hay que anadir el cache KV, las capas en BF16 (`lm_head`, vision, `in_proj_a/b`) y el overhead de activaciones. Estimacion razonable en `vLLM` con contexto moderado: entre 5 y 7 GiB de VRAM.
- GPU recomendadas: tarjetas NVIDIA con soporte de kernels Marlin 64x128, como A100, H100, L40S, RTX 4090 y RTX 3090. Cualquier GPU Ampere o superior con al menos 8 GiB suele ser suficiente para una instancia.
- Caben en GPU de consumo: si, incluyendo RTX 4090, RTX 3090 y GPUs de 8 GiB en modo solo texto; se recomienda desactivar las capas de vision si el escenario es solo textual.
- Opciones de despliegue: `vLLM >= 0.21.0` es la opcion documentada por el autor; existe una version GGUF para Ollama/Mac, un adaptador LoRA (163 MB) y el modelo base BF16 en el mismo repositorio del autor. El despliegue en TGI o llama.cpp no esta documentado para esta variante AWQ.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2-AWQ-4bit | 4B (nominal), 4-bit | No disponible | Finanzas y cumplimiento Singapur | Apache-2.0 | Hugging Face, `vLLM` |
| Qwen3.5-4B-SGWealth-v2 (base BF16) | 4B (nominal) | No disponible | Mismo dominio | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base original) | 4B (nominal) | No disponible | Proposito general | Se asume Apache-2.0, no verificado en la informacion | Hugging Face |
| Modelos financieros genericos de 7B-8B (p. ej., Llama o Mistral afinados) | 7B-8B | No disponible | Finanzas generales | Variable segun autor | Hugging Face |

La comparativa cuantitativa de rendimiento no puede realizarse: la informacion disponible no incluye metricas comparativas frente a modelos base ni frente a otros ajustes financieros, y no se declara el contexto efectivo del modelo.

## Limitaciones y advertencias

- Sesgos: al estar calibrado en cumplimiento y riqueza privada de Singapur, puede sobrerrepresentar normativa local (MAS, ABS, SDIC, CPF) y mostrar menor calidad en otros marcos regulatorios o jurisdicciones.
- Alucinacion: aunque el autor enfatiza comportamiento de *abstencion*, ningun modelo de 4B elimina el riesgo de citar normativa o cifras ficticias; en produccion regulatoria se requiere verificacion humana.
- Contexto e idioma: solo se declaran ingles y chino; no hay evidencia de calidad en castellano. La longitud de contexto no esta documentada.
- Cuantizacion: la cuantizacion AWQ 4-bit puede introducir regresiones en tareas de calculo numerico fino (extraccion de importes, fechas, identificadores), especialmente sensibles en finanzas; conviene validar frente al modelo BF16.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo es una publicacion de investigacion independiente y no esta afiliada a MAS, ABS, SDIC, CPF Board, SGX ni a ninguna institucion financiera; no debe presentarse como guia regulatoria oficial.
- Produccion: el repositorio es muy reciente (creado el 28 de diciembre de 2026) y tiene un recuento bajo de descargas y likes; conviene auditar el comportamiento en trazas reales antes de desplegarlo en un flujo con obligaciones regulatorias.

## Enlaces

- Hugging Face (este modelo 4-bit AWQ): https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Modelo base BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Version GGUF (Ollama/Mac): https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
- Benchmark SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
