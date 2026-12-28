# jke-kang/rulediff-extractor-qwen3-4b-lora

## Resumen

`jke-kang/rulediff-extractor-qwen3-4b-lora` es un adaptador LoRA de PEFT que ajusta el modelo base `Qwen/Qwen3-4B-Instruct-2507` para extraer condiciones de reglas atomicas y literalmente ancladas en el texto a partir de una unica frase o pasaje corto en ingles. Forma parte del proyecto RuleDiff, cuyo modo de comprobacion compara una notificacion original con su reescritura en lenguaje claro y propone casos limite numericos concretos.

El adaptador convierte cada frase citada de forma independiente en una regla JSON tipada (`numeric_bound`, `modality` o `exception`) con citas textuales exactas, unidades canonicas y polaridad de elegibilidad, de modo que el verificador de aritmetica racional de RuleDiff pueda comprobar si las dos condiciones parseadas discrepan realmente en ese valor. El modelo se distribuye como adaptador de 0,1 GB sobre un modelo base de 4.000 millones de parametros, con licencia Apache 2.0 y entrenado exclusivamente con datos sinteticos.

Su relevancia actual radica en que aborda un problema de verificacion formal de reescrituras normativas: en lugar de confiar en el juicio de un LLM, separa la propuesta de casos limite de la extraccion estructurada de condiciones, permitiendo una comprobacion determinista. El autor lo marca explicitamente como trabajo en curso congelado antes de la evaluacion en test reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA con r=16, lora_alpha=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA para entrenamiento (paged_adamw_8bit); inferencia observada en bf16 (unmerged PEFT) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer denso `Qwen/Qwen3-4B-Instruct-2507` (revision base `cdbee75f17c01a7cc42f958dc650907174af0554`) mediante QLoRA con rango 16, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. El entrenamiento se realizo durante 2 epocas con tasa de aprendizaje coseno de `2e-4`, optimizador `paged_adamw_8bit` y enmascaramiento de perdida solo en la respuesta del asistente. El proceso completo duro aproximadamente 80 minutos (4.768 s de entrenamiento y 4.826 s de guardado) en una unica RTX 4070 Ti de 12 GB.

Los datos de entrenamiento son 2.000 ejemplos sinteticos generados programaticamente y verificados por span, cubriendo 8 dominios cotidianos (prestaciones, sanidad, recursos humanos, banca, vivienda, garantias, educacion y seguros), mas casos negativos dificiles como citas de secciones, numeros de formulario y fechas, que deben devolver `{"rules": []}`. No se usaron pasajes de eCFR ni de GOV.UK. El autor documenta una comprobacion de fuga formal sobre el commit `9309c54`: 0 coincidencias exactas de frases con los planes de desarrollo o test, 0 secuencias compartidas de 6 palabras con desarrollo, y en test 1 de 1.150 frases fuente y 5 de 1.042 cadenas plantadas compartieron una secuencia incidental de 6 palabras. El SHA-256 de los pesos congelados es `eef078c6225f1084073c654cc0d90bdef0c6564db0c536685f459c76cc5a1ebd`.

## Capacidades

- Extraccion de condiciones de reglas desde una unica frase en ingles aislada, devolviendo JSON tipado con tres familias: `numeric_bound`, `modality` y `exception`.
- Anclaje literal: cada regla incluye citas textuales exactas del texto fuente.
- Normalizacion de unidades a unidades canonicas y determinacion de polaridad de elegibilidad.
- Deteccion de falsos positivos: devuelve `{"rules": []}` ante citas de secciones, numeros de formulario y fechas.
- Integracion con el verificador de aritmetica racional de RuleDiff para comprobar discrepancias numericas entre original y reescritura.
- Capacidad de ejecucion en modo Check de RuleDiff junto a un modelo juez (`Qwen3-4B-Instruct-2507`) que propone los casos limite.
- Compatibilidad con `disable_adapter()` y `merge_and_unload()` de PEFT, con paridad verificada en desarrollo.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Verificacion de reescrituras de notificaciones administrativas: el adaptador parsea cada frase citada del original y de la reescritura en lenguaje claro y permite comprobar si las condiciones numericas discrepan en un valor concreto, evitando depender del juicio del LLM proponente.
- Auditoria de politicas de prestaciones y seguros: extrae limites numericos y excepciones de clausulas en ingles para alimentar un comprobador aritmetico determinista antes de publicar una version simplificada.
- Control de calidad en pipelines de simplificacion de textos legales: integrado como extractor (`--extractor qwen`) en el comando `rulediff compare`, genera informes HTML con los casos limite verificados.
- Deteccion de cambios de umbral en revisiones normativas: al parsear frases de dos versiones de un documento, permite identificar si un limite como "18 anos" se ha convertido en otro valor o si la polaridad de elegibilidad ha cambiado.
- Filtrado de falsos positivos en propuestas de un LLM juez: al recibir frases que contienen citas de secciones o fechas, devuelve una lista vacia de reglas y descarta propuestas no verificables.
- Evaluacion comparativa de modelos juez: el adaptador se usa con distintos proponentes (Qwen3-4B, Phi-4-mini, SmolLM3) para medir cobertura de casos comprobables frente a un extractor zero-shot.
- Prototipado en un unico GPU de 12 GB: permite ejecutar el modo Check completo en una RTX 4070 Ti con unos 9,3 GiB de VRAM en bf16.

## Benchmarks y rendimiento

Los datos disponibles son de desarrollo, no de test reservado. El autor indica que seran sustituidos por resultados de test en la publicacion.

| Metrica (split de desarrollo, 468 pares) | Resultado |
|---|---|
| Validez de casos comprobados (pooled) | 85/87 (97,7 %) |
| Validez por configuracion | 30/30 (100,0 %), 29/30 (96,7 %), 26/27 (96,3 %) |
| Cobertura de cambios numericos comprobables | 84/117 frente a 40/117 del extractor base zero-shot |
| Items fieles que reciben caso comprobado | 0/78, 0/78, 0/78 |
| Propuestas validas del juez Qwen3-4B | 100/122 (82,0 %) |
| Paridad bf16 unmerged frente a merge_and_unload | 0/468 diferencias en decisiones comprobadas/verificadas; 6/468 cambios en subetiquetas no comprobadas |

## Requisitos de hardware

- VRAM estimada: unos 9,3 GiB observados en bf16 con PEFT sin fusionar sobre el modelo base de 4B, muestreado cada 30 s durante la ejecucion `job_034`; el consumo varia con la entrada.
- GPU recomendada: una RTX 4070 Ti de 12 GB es suficiente para inferencia y para reproducir el entrenamiento QLoRA.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores en bf16; en cuantizacion inferior no se documentan datos.
- Opciones de despliegue: carga directa mediante la libreria `rulediff` (`LLMExtractor`) con `torch>=2.6`, `transformers>=5,<6`, `accelerate>=1,<2` y `peft>=0.18,<1`; tambien a traves del comando `rulediff compare --mode check`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rulediff-extractor-qwen3-4b-lora | 4B (base) + LoRA r=16 | No disponible | Extraccion de reglas JSON desde frase unica | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | LLM generalista de instrucciones | Apache 2.0 | Hugging Face |
| Extractor zero-shot de RuleDiff | Depende del modelo base | No disponible | Extraccion sin ajuste | No disponible | Integrado en RuleDiff |

El adaptador mejora la cobertura de casos comprobables frente al extractor zero-shot (84/117 frente a 40/117 en desarrollo) manteniendo cero casos comprobados sobre items fieles. No se dispone de comparativas con otros adaptadores de extraccion de reglas.

## Limitaciones y advertencias

- Solo ingles y solo tres familias de reglas (`numeric_bound`, `modality`, `exception`).
- Lectura erronea de cotas negadas: frases como "The deposit cannot exceed $500" pueden interpretarse como condicion excluyente `NOT (x <= 500)` en lugar de `x <= 500`.
- Cotas inferiores negadas como "not under 11 months" pueden leerse como cota superior (`<= 11` en este adaptador, `< 11` en regex), lo que produjo casos comprobados sobre una reescritura fiel en desarrollo con un proponente de 14B (`job_039`).
- Alcance de frase unica: el adaptador parsea cada frase de forma aislada y no puede verificar por si mismo que dos citas de borradores distintos se refieran al mismo sujeto.
- Estado de trabajo en curso: los pesos estan congelados antes de la evaluacion en test reservado y todas las cifras publicadas son de desarrollo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el diseno mitiga parcialmente el problema mediante citas literales obligatorias y comprobacion aritmetica posterior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 impone sus propias condiciones que deben revisarse.
- Al reproducir el entrenamiento en una tarjeta de 12 GB hay que omitir `--cache-dev-pairs`, ya que el cacheo posterior al guardado provoco un OOM.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/rulediff-extractor-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revision base fijada: `cdbee75f17c01a7cc42f958dc650907174af0554`
- Revision del adaptador fijada: `286b8f9f2ff88a517470376a9366df2f27072000`
- Scripts de entrenamiento y generacion citados en la model card: `scripts/generate_synth_rules.py`, `scripts/train_extractor.py` (commit `29f75e7`, sincronizado en `main` en `9309c54`)
- Documentacion interna de roles citada: `evals/alignment/ROLES.md`
- No se han encontrado en la informacion disponible enlaces a paper, blog, repositorio publico ni demo.
