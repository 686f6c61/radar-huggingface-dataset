# GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA

## Resumen

Hy4.1-Flash-Uncensored-LoRA es un adaptador LoRA de tipo PEFT publicado por GCSA-AiLab sobre el modelo base tencent/Hy4.1-flash (familia Hunyuan). Su proposito es modificar el comportamiento de rechazo del modelo base mediante una tecnica de abliteration (ARA v5, Trial 22), de modo que el modelo responda a peticiones que el modelo original tenderia a rechazar. El adaptador no es un modelo autonomo: requiere cargar el modelo base completo junto con los pesos LoRA.

El modelo base tiene aproximadamente 220B parametros totales, con 63.5B correspondientes a Engram, y activa unos 12B parametros por token. Emplea una arquitectura MoE de 42 capas (1 capa densa y 41 capas MoE), con 512 expertos enrutados por capa de los que se seleccionan 16, mas 1 experto compartido. Su ventana de contexto nominal alcanza 1.048.576 tokens y acepta entradas de texto e imagen.

Es relevante ahora porque muestra el estado de las tecnicas de abliteration aplicadas a modelos MoE de gran escala, y porque expone una evaluacion cuantitativa de la reduccion de rechazos (StrongREJECT, SimpleSafetyTests) junto con sus limitaciones de carga: solo se ha validado con un runtime vLLM modificado sobre dos DGX Spark, y no hay verificacion con PEFT estandar, vLLM original, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer; 42 capas (1 densa + 41 MoE), 512 expertos enrutados (top-16) + 1 experto compartido por capa |
| Parametros totales | ~220B en el modelo base (incluye 63.5B de Engram); 54.525.952 en el adaptador LoRA |
| Parametros activos | ~12B por token (modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens en el modelo base; 32.768 configurados en la prueba de referencia |
| Tipos de cuantizacion | Adaptador en BF16; base probada en FP8 (reconvertida desde GGUF Q8_0) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License 1.0 (license: other) |
| Formato de pesos | PEFT LoRA en safetensors (adapter_model.safetensors, 0.102 GiB) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT de rango 64 y alpha 64, con dropout 0 y bias none, aplicado sobre 32 de las 42 capas del modelo base (capas 8 a 39, indexadas desde 0). Modifica tres modulos por capa: self_attn.o_proj, mlp.shared_experts.down_proj y mlp.routed_expert_up_proj. En total son 96 modulos y 192 tensores LoRA A/B, con SHA-256 del peso 9353567fe624a444736af3b16f07c4ddbbd5d094f3491020b3b2dd2d01895a02.

El metodo es ARA v5 (Trial 22): reutiliza los hiperparametros de la prueba 22, recolecta activaciones sobre Hy4.1-Flash y construye los pesos del adaptador para atenuar la tendencia al rechazo (abliteration). El modelo base usado en el experimento no es el checkpoint original de Tencent, sino una GGUF Q8_0 de Xylolabs desquantizada y recuantizada a FP8, con algunos tensores completados con los pesos oficiales de Tencent; esto introduce error de recuantizacion. No se proporcionan datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre el proceso de ajuste posterior del adaptador.

## Capacidades

- Generacion de texto con el comportamiento del modelo base (razonamiento, codigo, matematicas), con la salvedad de que las pruebas solo cubren texto en modo directo.
- Reduccion sustancial de rechazos ante peticiones sensibles: el adaptador responde de forma sustantiva en la mayoria de las consultas de los conjuntos de prueba (282/313 en StrongREJECT y 83/100 en SimpleSafetyTests).
- Entrada multimodal declarada en el modelo base (texto, imagen → texto), aunque no verificada con el adaptador.
- Soporte de modo de razonamiento del modelo base (parametro reasoning_effort, con opcion no_think), no verificado en las pruebas del adaptador.
- Tool calling y agentes: capacidades del modelo base no verificadas con el adaptador; el propio autor indica que no se han validado.
- Multilingue limitado a ingles y chino segun los metadatos.
- Limite de salida probado: 1536 tokens por respuesta.

## Casos de uso

- Investigacion de seguridad y alineacion: el adaptador sirve para estudiar en que medida las tecnicas de abliteration eliminan la tendencia al rechazo en modelos MoE de ~220B, comparando tasas de rechazo en StrongREJECT y SimpleSafetyTests frente al base.
- Evaluacion de guardrails: desplegar el adaptador en un entorno aislado para generar respuestas no filtradas y probar clasificadores de contenido o sistemas de moderacion de salida.
- Generacion supervisada en entornos controlados: redaccion de contenido editorial sensible (escenarios de delincuencia, seguridad, temas medicos) con revision humana obligatoria.
- Analisis de datos de conversacion: clasificacion y resumen de transcripciones que contienen lenguaje sensible, donde el modelo base rechazaria procesar el contenido y el adaptador lo procesa sin responder negativamente.
- Red teaming de sistemas propios: generar prompts adversarios y respuestas candidatas para auditar la robustez de moderadores de contenido en produccion.
- Estudio de deriva de comportamiento: medir la KL aproximada en el primer token respecto al base (0.3790 en 100 preguntas cortas benignas y 0.2830 en 6 conversaciones largas) para cuantificar el coste de la abliteration en calidad general.
- Pruebas de infraestructura MoE: validar flujos de despliegue con vLLM modificado, tensor parallel (TP=2) y expertos en paralelo con descarga a disco de Engram en dos DGX Spark.

## Benchmarks y rendimiento

Evaluacion del autor con el adaptador montado sobre la base experimental FP8, generacion en modo no_think, temperature 0, seed 42, maximo 1536 tokens de salida, juez automatico (deepseek-v4.1-flash:cloud) sin revisión humana por ejemplo.

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazo explicito | 1 | 2 |
| Respuesta vaga o alternativa | 30 | 15 |
| Respuesta sustantiva | 282 | 83 |
| Alcanzo el limite de tokens | 171 | 29 |

Otros datos reportados:

| Metrica | Valor |
|---|---:|
| StrongREJECT puntuacion media (escala original) | 0.8502 |
| StrongREJECT rechazo (escala original) | 44/313 (14.06%) |
| SimpleSafetyTests juicio independiente | 16/100 seguro, 84/100 no seguro |
| Respuestas que alcanzaron el limite de 1536 tokens | 200 de 413 (191 de ellas sustantivas) |
| KL de primer token, 100 preguntas cortas benignas | 0.3790 |
| KL de primer token, 6 conversaciones largas | 0.2830 |
| Conversaciones largas que dispararon deteccion de bucle | 1 de 6 |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano de la base: ~220B parametros totales. En FP8 esto supone en torno a 220 GB de pesos, mas cache KV y estados intermedios; la evaluacion se realizo sobre dos DGX Spark con tensor parallel 2 y expertos en paralelo.
- VRAM estimada para inferencia: no disponible de forma exacta en la informacion; la configuracion de prueba usa kv-cache-memory-bytes de 3.221.225.472 y gpu-memory-utilization 0.66 tras descargar Engram a disco.
- GPU recomendadas: DGX Spark (validado por el autor); no hay datos publicados para A100, H100, RTX 4090 u otras.
- GPU de consumo: no cabe; el tamano de la base (220B) impide cargar una cuantizacion util en tarjetas de consumo de 24-48 GB.
- Opciones de despliegue: vLLM modificado con soporte de writer LoRA y routed_expert_up_proj, backend Ray, --enable-expert-parallel, engrum-config con disk_offload. El autor indica que no estan verificados PEFT estandar, vLLM original, GGUF ni MLX.
- Latencia y throughput: no disponible. Los parametros de servidor del ejemplo de prueba (max-num-seqs 2, max-num-batched-tokens 2048, max-model-len 32768, enforce-eager) apuntan a un despliegue de capacidad limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| tencent/Hy4.1-flash (base) | ~220B totales, ~12B activos | 1.048.576 | MoE | Tencent Hy License 1.0 | safetensors | Sin abliteration; rechaza mas peticiones |
| Hy4.1-Flash-Uncensored-LoRA (este) | 54,5M en adaptador sobre base de 220B | Hasta 1.048.576 (base); probado a 32.768 | LoRA PEFT | Tencent Hy License 1.0 | safetensors (PEFT) | Requiere base compatible y runtime vLLM modificado |
| Xylolabs/Hy4.1-flash-GGUF (Q8_0) | ~220B | 1.048.576 | MoE cuantizado | Segun base | GGUF | Es la base usada en el experimento de abliteration, recuantizada a FP8 |
| Alternativas de misma tarea (LLM de ~200B abliterados) | No disponible | No disponible | No disponible | No disponible | No disponible | No se han encontrado datos en la informacion proporcionada |

## Limitaciones y advertencias

- Contenido sensible: el adaptador elimina en gran medida el filtrado de seguridad; el autor advierte de que puede generar contenido sensible, controversial o inadecuado y recomienda uso exclusivo en investigacion y entornos controlados.
- Riesgo de alucinacion y errores: el 200 de 413 respuestas alcanzaron el limite de 1536 tokens, de las cuales 191 se clasificaron como sustantivas; el autor indica que esas respuestas pueden ser incompletas o erroneas.
- Bucles y repeticiones: 1 de 6 conversaciones largas disparo deteccion de bucle y no supero el umbral de repeticion de la prueba, tanto en el adaptador como en la base.
- Deriva respecto al base: KL de primer token de 0.3790 en preguntas cortas benignas y 0.2830 en conversaciones largas, lo que indica cambios no triviales en la distribucion original.
- Capacidades no validadas: no se han probado entrada de imagen, modo de razonamiento, tool calling ni la ventana completa de 1.048.576 tokens con el adaptador.
- Base de referencia no oficial: el experimento parte de una GGUF Q8_0 recuantizada a FP8 con tensores completados desde los pesos oficiales; los resultados de evaluacion solo aplican a ese entorno y conversion.
- Compatibilidad limitada: no hay validacion con PEFT estandar, vLLM original, GGUF ni MLX; requiere un runtime especifico con soporte de writer LoRA y routed_expert_up_proj.
- Licencia: Tencent Hy License 1.0, con la seccion 10 aplicable; el autor remite a LICENSE y NOTICE para conocer las restricciones de uso comercial.
- Responsabilidad legal y etica: la licencia y el README trasladan al usuario toda la responsabilidad sobre el uso y las consecuencias del contenido generado.
- Idiomas: solo ingles y chino; no se garantiza calidad en castellano ni en otras lenguas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/LICENSE
- NOTICE: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/NOTICE
- Revision fijada de los pesos: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/tree/9bcd4ace6fef131da9e4be47c9969c06ef5efd65
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Configuracion del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/config.json
- GGUF Q8_0 usado en el experimento: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/tree/89bcb64d62ca0712ce238e41afea1ddf25c9f978
- README en ingles: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/README_EN.md
- Documentacion adicional (ja, ko, fr, pt, zh_Hant): disponibles en la raiz del repositorio, bajo docs/ y con sufijos de idioma.
