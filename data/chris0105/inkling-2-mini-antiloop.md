# Chris0105/Inkling-2-Mini-AntiLoop

## Resumen

Inkling-2-Mini-AntiLoop es un ajuste fino del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Chris0105 en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 26.388 millones de parámetros totales, orientado a razonamiento, uso de herramientas y flujos agénticos. La modificación principal consiste en un LoRA de atención puro (`r=32`, `alpha=32`, en BF16) fusionado en el checkpoint oficial para mitigar el comportamiento de bucle repetitivo ("looping") que el autor atribuye al modelo original en tareas de razonamiento largo y llamadas a herramientas encadenadas.

El modelo conserva intactos los 1.124 tensores restantes del checkpoint base (expertos enrutados en NVFP4/MXFP8, router, embeddings, LM head, torre de visión, drafter DSpark y tokenizador), según el informe de fusión incluido en la model card. La intervención se limita a 120 matrices lineales de atención en 24 capas. El resultado declarado es una mejora en precisión de formato, reducción de bucles y mejor rendimiento en benchmarks de matemáticas, código e instrucciones.

Es relevante para quienes despliegan agentes multi-turno con modelos MoE de contexto largo, ya que el problema del bucle en tool calling es uno de los fallos más costosos en producción. La licencia Apache 2.0 y la disponibilidad de una versión LoRA independiente de 34 MB facilitan su evaluación e integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión y drafter DSpark; atención modificada mediante LoRA fusionado |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (configuración de servicio indicada `--max-ctx 1048576`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Pesos base con expertos enrutados en NVFP4 y MXFP8; cuantización de 8 bits (tag `8-bit`, `modelopt`); atención fusionada en BF16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; también LoRA PEFT independiente en el repositorio hermano `Inkling-2-Mini-AntiLoop-LoRA` |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un transformer MoE con expertos enrutados cuantizados en NVFP4 y MXFP8, acompañado de una torre de visión y un drafter de decodificación especulativa denominado DSpark. Sobre esa base, el autor aplica un LoRA de atención puro de rango 32 y alpha 32, entrenado en una única etapa nativa a escala 1.0×, y lo fusiona en FP64 en 120 matrices lineales (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`, `gate_attn`) distribuidas en 24 capas. El delta relativo medio de la fusión es del 0,168 % y el máximo del 0,277 %, lo que indica una intervención deliberadamente contenida.

El entrenamiento del adaptador se apoya en preferencias (DPO) y en objetivos de verosimilitud negativa ("unlikelihood") orientados a penalizar secuencias repetitivas, según las etiquetas del repositorio. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni la mezcla exacta de objetivos. La innovación principal es la preservación byte a byte del resto del checkpoint, verificada con `--verify-full`, lo que permite mantener todas las capacidades del modelo base (visión, decodificación especulativa, expertos cuantizados) sin recuantizar ni reentrenar.

## Capacidades

- Generación de texto y razonamiento multi-paso, con énfasis en matemáticas competitivas (AIME) y razonamiento científico (GPQA Diamond).
- Generación de código en Python y resolución de problemas de programación (HumanEval, HumanEval+).
- Seguimiento estricto de instrucciones con formato verificable (IFEval, restricciones de prompt e instrucción).
- Uso de herramientas y function calling, con soporte declarado para llamadas encadenadas entre turnos y familias de casos agénticos (L4a–L4g, NEG).
- Comportamiento agéntico multi-turno con mitigación de bucles repetitivos, que es el objetivo central del ajuste.
- Capacidades de visión heredadas del modelo base (torre de visión preservada bit a bit).
- Decodificación especulativa mediante el drafter DSpark del modelo base.
- Idiomas: inglés y chino.
- Modo de esfuerzo configurable (`effort`), con valores evaluados en 0.0 y 0.9.

## Casos de uso

- Agentes de atención al cliente multi-turno: el modelo puede mantener conversaciones largas con llamadas a herramientas encadenadas, y el ajuste anti-bucle reduce el riesgo de que el agente repita la misma llamada o texto indefinidamente, un fallo habitual y costoso en producción.
- Automatización de soporte técnico con acceso a APIs: gracias al soporte de tool calling y a la mejora en `eval_tool_loops` (36/36 casos), es adecuado para flujos donde el modelo debe consultar sistemas externos, interpretar la respuesta y decidir el siguiente paso.
- Generación de código en pipelines de CI/CD: con resultados declarados de 98,78 % en HumanEval y 93,29 % en HumanEval+, puede emplearse para generar parches, tests o revisiones automáticas integradas en herramientas de desarrollo.
- Resolución de problemas matemáticos y científicos: los resultados en AIME 24+25 (94,17 % avg@4) y MATH-500 (98,60 %) lo hacen útil en asistentes de investigación, tutoría avanzada o verificación de cálculos.
- Extracción y transformación de documentos con visión: la torre de visión preservada permite procesar imágenes o documentos escaneados dentro de flujos de automatización documental, combinando OCR implícito con razonamiento sobre el contenido.
- Cumplimiento estricto de formatos en producción: con IFEval estricto en torno al 91–93 %, es apropiado para tareas donde la salida debe ajustarse a un esquema JSON, XML o plantilla concreta, como la generación de informes estructurados o la cumplimentación de formularios.
- Evaluación de agentes y entornos de simulación: la reducción de bucles y la estabilidad en tool calling lo convierten en candidato para pruebas de agentes en entornos controlados donde la repetibilidad importa.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, evaluados con el motor `radiance`, `effort=0.9`, sin límite de 4.096 tokens de pensamiento, con graders `evalplus`, IFEval de Google Research y `math_verify`:

| Benchmark | Original | Unbound v3 | Official + v2 | AntiLoop v3 (este repo) |
|---|---:|---:|---:|---:|
| AIME 24+25 T=0.6 avg@4 (240) | 87,9 % / maj 91,7 % | 90,0 % / maj 96,7 % | 91,25 % / maj 95,0 % | 94,17 % / maj 98,33 % |
| GPQA Diamond (198) | 63,64 % | 78,28 % | 78,79 % | 81,82 % |
| HumanEval / HumanEval+ (164) | 93,9 % / 87,8 % | 96,3 % / 90,9 % | 96,34 % / 90,24 % | 98,78 % / 93,29 % |
| IFEval Strict Prompt / Inst (541) | 79,3 % / 80,9 % | 86,88 % / 88,73 % | 90,57 % / 93,05 % | 91,13 % / 93,17 % |
| MATH-500 (500) | 96,60 % | 97,80 % | 99,20 % | 98,60 % |
| AIME 24+25 T=0.0 (60) | 76,67 % | 90,00 % | 90,00 % | 90,00 % |
| eval_tool_loops (36) | 22/36 | 30/36 | 36/36 | 36/36 |
| loop99_t0 estrés (100, e=0.99) | 46,0 % cap / 64,6 % acc | — | 6,0 % cap / 80,0 % acc | 17,0 % cap / 76,9 % acc |

No se han publicado resultados de benchmarks independientes en la información disponible; todos los datos proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 59,2 GB en safetensors. Con pesos en 8 bits (expertos NVFP4/MXFP8) se requiere aproximadamente entre 30 y 35 GB de VRAM para inferencia, más overhead de KV-cache según contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU para contexto largo. Con contexto de hasta 1.048.576 tokens, el KV-cache puede dominar el consumo de memoria.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con pesos completos; sería necesaria cuantización adicional a 4 bits o inferencia parcial en CPU/offload, no documentada por el autor.
- Opciones de despliegue: `radiance` (motor recomendado por el autor, con KV-cache i8, visión y drafter DSpark), vLLM, SGLang y Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-AntiLoop | 26,4 B (MoE) | hasta 1.048.576 (servicio) | Apache 2.0 | Ajuste anti-bucle sobre Inkling-2-Mini; incluye visión y drafter |
| thinkingmachines/Inkling-2-Mini | 26,4 B (MoE) | no disponible | Apache 2.0 | Modelo base oficial; sin mitigación de bucles |
| Inkling-2-Mini-Unbound-AntiLoop | 26,4 B (MoE) | no disponible | Apache 2.0 | Variante sobre `nokeepai/Inkling-2-Mini-Unbound`, con DSpark v2 opcional |
| Inkling-2-Mini-AntiLoop-LoRA | adaptador de 34 MB | no aplica | Apache 2.0 | LoRA PEFT independiente, reutilizable sobre el base |

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El ajuste se limita a 120 matrices de atención; no se ha modificado el resto del checkpoint, por lo que persisten los sesgos y limitaciones del modelo base.
- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo base; el ajuste mitiga bucles, no la veracidad factual.
- La model card reporta una tasa de "cap" residual en algunos benchmarks (por ejemplo, 17 % en la prueba de estrés `loop99_t0`), lo que indica que el comportamiento de bucle no está completamente eliminado en condiciones extremas.
- El despliegue óptimo depende del motor `radiance` y de recetas específicas; la compatibilidad con vLLM, SGLang y Transformers se menciona pero no se detalla ni se valida en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los componentes cuantizados (NVFP4/MXFP8) por si imponen restricciones adicionales.
- El contexto de 1.048.576 tokens requiere hardware de gama alta y puede degradar la calidad en posiciones muy lejanas, algo no evaluado en la model card.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Chris0105/Inkling-2-Mini-AntiLoop
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/Chris0105/Inkling-2-Mini-Unbound-AntiLoop
- LoRA independiente: https://huggingface.co/Chris0105/Inkling-2-Mini-AntiLoop-LoRA
- Modelo Unbound original: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
