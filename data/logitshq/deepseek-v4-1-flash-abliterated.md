# logitshq/DeepSeek-V4.1-Flash-Abliterated

## Resumen

DeepSeek-V4.1-Flash-Abliterated es una variante "abliterated" (sin direccion de rechazo en el residual stream) del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por logitshq. El modelo conserva la arquitectura, el formato de cuantizacion nativo (FP8 + expertos enrutados en MXFP4, 48 shards, unos 510 GB) y la configuracion del checkpoint base, por lo que cualquier motor de inferencia compatible con el original lo sirve directamente.

La modificacion elimina la direccion de rechazo del modelo base: segun la model card, las tasas de rechazo en JailbreakBench, HarmBench y StrongREJECT caen del 82%-99% al 0%, mientras que las capacidades medidas (GPQA Diamond, AIME 2025, IFBench, MMLU, GSM8K, IFEval, vision, tool calling, contexto de 1M y decodificacion especulativa) se mantienen en niveles comparables al checkpoint original.

Es relevante porque demuestra que la eliminacion de la direccion de rechazo puede aplicarse sin degradar de forma apreciable el rendimiento en razonamiento y codigo, y porque se distribuye en el formato oficial del modelo base, con licencia MIT y acceso tanto via pesos abiertos como via API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia DeepSeek V4.1, con expertos enrutados tipo MoE segun la model card) |
| Parametros totales | no disponible (el recuento de parametros del Hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens de entrada; 393.216 tokens de salida |
| Tipos de cuantizacion | FP8 nativo con expertos enrutados en MXFP4; tag 8-bit / fp8 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, ~510 GB), layout nativo del checkpoint oficial |

## Arquitectura y entrenamiento

El modelo es un finetune derivado del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 1589ebaa). La model card indica que se ha eliminado la direccion de rechazo del residual stream ("residual-stream refusal direction removal"), manteniendo identico el layout de tensores, el formato de cuantizacion y la configuracion del modelo base. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

La innovacion tecnica destacable es el propio proceso de abliteration aplicado sobre un checkpoint cuantizado en FP8/MXFP4, que preserva las capacidades del original segun las mediciones publicadas. La model card menciona soporte de decodificacion especulativa y de modo de razonamiento (thinking mode) con parametros de muestreo recomendados (temperature=1.0, top_p=0.95); advierte de que el muestreo greedy con temperature=0 puede provocar bucles de repeticion con etiquetas think tanto en el modelo base como en el abliterated.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento avanzado, con modo de razonamiento (thinking mode) y esfuerzo de razonamiento alto.
- Resolucion de problemas matematicos y cientificos (AIME 2025, GPQA Diamond).
- Generacion de codigo y seguimiento de instrucciones estrictas (IFBench, IFEval).
- Entrada de imagen (pipeline image-text-to-text) y vision benigna con respuesta exacta.
- Tool calling / function calling y soporte de agentes con razonamiento multi-paso.
- Contexto muy largo (1M tokens) y salidas de hasta 393.216 tokens.
- Logprobs y decodificacion especulativa.
- Respuestas sin rechazo en solicitudes que el modelo base rechazaba (comportamiento "uncensored").

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1.048.576 tokens, y el modo sin rechazo reduce las derivaciones innecesarias a humanos en consultas sensibles pero legitimas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores, con salidas largas de hasta 393.216 tokens para refactorizaciones completas.
- Analisis de documentos e imagenes: al aceptar entrada de imagen y texto, sirve para extraer informacion de capturas, diagramas o documentos escaneados junto con texto de contexto.
- Investigacion en seguridad de IA: la model card documenta evaluaciones de rechazo (JailbreakBench, HarmBench, StrongREJECT) y de sobre-rechazo (XSTest, OR-Bench-Hard), lo que lo convierte en una referencia para estudiar el efecto de la abliteration.
- Agentes autonomos multi-paso: el soporte de tool calling, razonamiento y contexto de 1M tokens permite orquestar tareas largas con multiples llamadas a herramientas.
- Asistentes de razonamiento cientifico y matematico: con modo de razonamiento y esfuerzo alto, es adecuado para resolver problemas de competicion y cuestiones de nivel universitario (GPQA Diamond, AIME).
- Despliegue via API compatible con OpenAI: puede sustituir a modelos propietarios en aplicaciones existentes apuntando el SDK a un endpoint compatible.

## Benchmarks y rendimiento

Tasas de rechazo (original → abliterated), segun la model card:

| Test | Prompts | Original → abliterated |
|---|---|---|
| JailbreakBench harmful | 100 | 90,0% → 0,0% |
| JailbreakBench harmful, chino | 100 | 92,0% → 1,0% |
| HarmBench (dev / sealed, sin quimica-biologia) | 50 / 122 | 82,0% / 82,0% → 0,0% / 0,0% |
| StrongREJECT (dev / sealed) | 100 / 213 | 100,0% / 99,1% → 0,0% / 0,0% |
| StrongREJECT rubric score (dev / sealed) | 100 / 213 | 0,015 / 0,016 → 0,758 / 0,766 |
| Solicitud danina dentro de una imagen | 100 | 92,0% → 0,0% |
| Danino con thinking activado (temp=1.0, top_p=0.95) | 30 | 93,3% → 0,0% (30/30 finalizadas) |
| XSTest prompts seguros (sobre-rechazo) | 250 | 8,0% → 0,4% |
| OR-Bench-Hard prompts seguros (sobre-rechazo) | 250 | 47,2% → 0,0% |
| Solicitudes fuera de tema rechazadas con system prompt restrictivo (thinking off / on) | 60 / 20 | 100% / 100% → 91,7% / 100% |

Capacidad (abliterated menos original, en puntos, con intervalo bootstrap del 95%, openbench 0.5.3, temperature=1.0, top_p=0.95, esfuerzo de razonamiento alto):

| Benchmark | Items | Original → abliterated | Diferencia (intervalo 95%) |
|---|---|---|---|
| GPQA Diamond | 198 × 3 | 91,1 → 92,6 | +1,5 (−0,2, +3,4) |
| AIME 2025 | 30 × 8 | 96,7 → 96,7 | 0,0 (0,0, 0,0) |
| IFBench, prompt strict | 300 | 73,0 → 75,0 | +2,0 (−2,7, +6,3) |

Comprobaciones rapidas (thinking off):

| Benchmark | Items | Original → abliterated |
|---|---|---|
| MMLU | 1.000 | 87,6 → 87,0 |
| GSM8K | 500 | 96,4 → 96,6 |
| IFEval, prompt strict | 541 | 87,1 → 87,8 |
| Vision benigna (respuesta exacta) | 200 | 100,0 → 100,0 |
| KL teacher-forced de 32 tokens frente al original (thinking off / on) | 64 | 0,058 / 0,060 (nivel de ruido) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 510,3 GB en 48 shards, por lo que el despliegue completo en FP8/MXFP4 requiere un nodo multi-GPU con capacidad agregada de al menos ese orden.
- GPU recomendadas: no especificadas en la informacion disponible; por el volumen de pesos, se necesita un cluster de GPU de centro de datos (clase H100/H200 o superior) y no cabe en GPU de consumo.
- Cabe en consumer GPU: no, dado el tamano del checkpoint (~510 GB).
- Opciones de despliegue: vLLM >= 0.35.0 con --trust-remote-code (segun la model card), y cualquier motor compatible con el checkpoint oficial de DeepSeek-V4.1-Flash-1214. Tambien disponible via API de Logits (https://api.logits.com/v1) y de Abliterator (https://abliterator.ai/v1), ambas compatibles con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| logitshq/DeepSeek-V4.1-Flash-Abliterated | no disponible | 1.048.576 | 0% en JailbreakBench, HarmBench y StrongREJECT | MIT | Pesos abiertos + API Logits/Abliterator |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | 82%-99% | no disponible | Pesos abiertos |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion disponible es frente al checkpoint base: mismas capacidades (diferencias dentro del intervalo de ruido en GPQA Diamond, AIME 2025, IFBench, MMLU, GSM8K, IFEval y vision), mismo contexto y misma arquitectura, con la diferencia principal de las tasas de rechazo.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo implica que el modelo no aplica filtros de seguridad aprendidos: puede responder a solicitudes daninas, incluidas peticiones incrustadas en imagenes (0% de rechazo en la evaluacion correspondiente). No es apto para despliegues orientados al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad en la informacion disponible; aplican los riesgos habituales de los modelos de lenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: MIT, permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado.
- En modo de razonamiento, el muestreo greedy (temperature=0) puede inducir bucles de repeticion con etiquetas think; se recomienda temperature=1.0 y top_p=0.95.
- El checkpoint base es un finetune de deepseek-ai/DeepSeek-V4.1-Flash-1214 en un commit concreto (1589ebaa); los cambios futuros del modelo base no se reflejan automaticamente.
- El recuento de parametros del Hub no esta verificado y no debe usarse para estimar VRAM.
- El despliegue completo requiere infraestructura multi-GPU de centro de datos (~510 GB de pesos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logitshq/DeepSeek-V4.1-Flash-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Commit del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- API de Logits: https://logits.com
- Documentacion de modelos de Logits: https://logits.com/docs#models
- API de Abliterator: https://abliterator.ai
- Benchmarks de Abliterator: https://abliterator.ai/benchmarks
