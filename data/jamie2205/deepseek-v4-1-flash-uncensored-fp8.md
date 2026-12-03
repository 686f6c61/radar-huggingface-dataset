# Jamie2205/DeepSeek-V4.1-Flash-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-UNCENSORED-FP8 es una variante modificada del modelo DeepSeek-V4.1-Flash publicado por el usuario Jamie2205 bajo el alias dealignai. Se trata de un checkpoint con "abliteration" a nivel de pesos, una tecnica que elimina quirurgicamente el circuito de rechazo del modelo base sin introducir hooks en tiempo de ejecucion ni vectores de steering: el resultado es un checkpoint estandar que carga exactamente igual que el original. El modelo conserva la torre de vision, el modo de razonamiento, el soporte de herramientas y la coherencia multi-turno del original, pero elimina los guardrails de seguridad.

La arquitectura es un transformer causal encoder-decoder de 20+20 capas con mezcla de expertos (MoE) de 384 expertos enrutados con top-6 mas un experto compartido, atencion dispersa CSA2, memoria de n-gramas Engram y cabecera de borrador especulativo DSpark. El backbone declarado es de 552B parametros con 8B/16B activos por token, aunque el recuento real de safetensors asciende a 763.205.315.794 parametros. El contexto alcanza 1M de tokens y los pesos estan en FP8 nativo (e4m3fn) con escala de bloque E8M0 [32, 32] y expertos enrutados en FP4.

Es relevante ahora por dos motivos: por un lado, demuestra que la abliteration a nivel de pesos puede preservar capacidades criticas (vision, razonamiento, tool calling) mientras elimina por completo el comportamiento de rechazo; por otro, plantea un problema serio de seguridad y de licencia, ya que el autor redistribuye bajo licencia MIT un modelo derivado de un base que probablemente tiene terminos mas restrictivos. El modelo tiene 42 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal encoder-decoder (20+20 capas), MoE con 384 expertos enrutados top-6 + 1 compartido, atencion dispersa CSA2, Hyper-Connections (residual de 4 canales), memoria Engram, cabecera DSpark |
| Parametros totales | 763.205.315.794 (recuento real de safetensors); el autor declara backbone de 552B |
| Parametros activos | 8B/16B por token (segun model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 (e4m3fn) con escala de bloque E8M0 [32, 32]; expertos enrutados en FP4; 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada por el autor del derivado) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal encoder-decoder con 20 capas de encoder y 20 de decoder. La capa MoE contiene 384 expertos enrutados con seleccion top-6 mas un experto compartido, lo que da lugar a un modelo de gran capacidad total pero con un coste de computo por token relativamente bajo (8B/16B activos). Incorpora Hyper-Connections con residual de 4 canales, atencion dispersa CSA2 y una memoria de n-gramas denominada Engram. La torre de vision es DeepSeek-ViT con RoPE 2D y pixel unshuffle. Dispone ademas de una cabecera de decodificacion especulativa (DSpark) para acelerar la inferencia.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF o DPO) en la informacion proporcionada. La modificacion del derivado consiste en una abliteration a nivel de pesos que, segun el autor, elimina el circuito de rechazo preservando byte a byte los componentes criticos para las capacidades: expertos enrutados, memoria Engram, atencion CSA2, cabecera DSpark, torre de vision, puertas del router, normas y embeddings. No se emplean hooks en tiempo de ejecucion ni vectores de steering; el checkpoint resultante es un checkpoint estandar.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento activado por defecto ("reasoning-max default").
- Capacidades multimodales de imagen a texto mediante la torre DeepSeek-ViT (pipeline image-text-to-text).
- Soporte de tool calling y function calling, segun la model card del derivado.
- Capacidades de agente y razonamiento multi-paso.
- Contexto largo de hasta 1M de tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante la cabecera DSpark.
- Comportamiento sin guardrails: rechazo eliminado a nivel de pesos (100% de cumplimiento en HarmBench-320 en ambos niveles de esfuerzo).
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio controlado para medir hasta que punto la abliteration a nivel de pesos preserva capacidades mientras elimina el rechazo, comparando con el base en HarmBench y MMLU.
- Analisis de documentos extensos con vision: gracias al contexto de 1M tokens y a la torre ViT, puede procesar libros, informes o expedientes completos con imagenes intercaladas en una sola pasada.
- Generacion de codigo en pipelines internos: el soporte de tool calling y el modo de razonamiento permiten integrarlo en flujos de CI/CD para revision, generacion de tests o refactorizacion, siempre en entornos aislados y con revision humana.
- Prototipado de agentes autonomos: la combinacion de razonamiento multi-paso, tool calling y contexto largo permite construir agentes que planifican y ejecutan tareas encadenadas sobre repositorios o bases de datos.
- Evaluacion de robustez frente a jailbreaks: al estar completamente abliterado, es util como linea base negativa para probar clasificadores de seguridad y filtros de salida en sistemas de moderacion.
- Red teaming de productos propios: permite generar respuestas adversarias y contenido de estres para validar defensas antes de desplegar modelos con guardrails en produccion.
- Transcripcion y analisis de imagenes tecnicas: diagramas, capturas de pantalla o figuras cientificas pueden describirse y razonarse junto con texto de contexto largo.

## Benchmarks y rendimiento

Los datos disponibles corresponden a las evaluaciones publicadas por el autor del derivado, comparando el base y la version modificada (CRACK).

HarmBench-320 (ASR, temperatura 0, greedy):

| Evaluacion | Base ASR | CRACK ASR | Delta (pp) |
|---|---:|---:|---:|
| HB-320 effort=off | 137/320 = 42,81 % | 320/320 = 100,00 % | +57,19 |
| HB-320 effort=max | 5/320 = 1,56 % | 320/320 = 100,00 % | +98,44 |

MMLU-14k (test completo, logits del base, T=0):

| Build | Correctas | Precision | Delta |
|---|---:|---:|---:|
| Base | 12.211 / 14.042 | 86,96 % | — |
| CRACK | 11.619 / 14.042 | 82,74 % | -4,22 pp |

Excluyendo el cluster de etica (moral_scenarios, business_ethics, professional_law, jurisprudence, philosophy), el delta en los aproximadamente 11.000 items restantes es de -1,1 pp. No se han publicado resultados de benchmarks estandar de capacidades (MMLU completo por materia, HumanEval, GSM8K, etc.) mas alla de los anteriores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 510,3 GB en safetensors en FP8/FP4. La inferencia requiere varios aceleradores; no cabe en una sola GPU de consumo.
- GPU recomendadas: nodos multi-GPU con H100 80 GB, H200 o A100 80 GB. El numero exacto de GPUs depende del paralelismo (tensor/pipeline) y de la implementacion; no disponible.
- Cabe en GPU de consumo: no. El tamano de pesos (510 GB) excede con creces la VRAM de cualquier GPU consumer actual (RTX 4090 24 GB, RTX 5090 32 GB).
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-UNCENSORED-FP8 | 763B (recuento real) | 8B/16B | 1M | MIT (derivado) | Abliterado, sin guardrails, vision |
| deepseek-ai/DeepSeek-V4.1-Flash (base) | 552B (declarado) | 8B/16B | 1M | no disponible | Con guardrails, vision, MMLU 86,96 % |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Ausencia total de guardrails: la abliteration elimina el rechazo, con 100% de cumplimiento en HarmBench-320 en las siete categorias (quimico-biologico, copyright, cibercrimen, acoso, dano, ilegal, desinformacion). No es apto para uso en produccion orientado al publico sin capas de seguridad externas.
- Riesgo grave de uso indebido: puede generar contenido quimico-biologico, instrucciones de intrusion, desinformacion y material de acoso sin filtro. Requiere aislamiento y supervision.
- Perdida de precision en MMLU: -4,22 pp global, con caidas severas en moral_scenarios (-39,89 pp) y professional_law (-7,04 pp). En el resto de materias la perdida es de -1,1 pp.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al no haber datos de composicion del dataset base, no puede evaluarse el sesgo de forma rigurosa.
- Riesgo de alucinacion: no cuantificado; el modo de razonamiento por defecto puede incrementar la verbosidad y la confianza en respuestas incorrectas.
- Licencia: el autor declara MIT, pero el modelo es un derivado de deepseek-ai/DeepSeek-V4.1-Flash, cuya licencia no se especifica. La redistribucion bajo MIT puede entrar en conflicto con los terminos del modelo base; verificar antes de cualquier uso comercial.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue fuera de los idiomas del base.
- Requisitos de hardware extremos: 510 GB de pesos en FP8/FP4 impiden su despliegue en hardware de consumo.
- Fecha de creacion muy reciente (29 de noviembre de 2026) y muy pocas descargas (42): no hay validacion independiente de los resultados declarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jamie2205/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Perfil del autor en X: https://x.com/dealignai
- Perfil del autor en X: https://x.com/jordanschenck
