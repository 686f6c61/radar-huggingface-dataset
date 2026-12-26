# Chargezen/Chargezen-TrialMatch-HIPAA-4B-GGUF

## Resumen

Chargezen-TrialMatch-HIPAA-4B-GGUF es la distribucion en formato GGUF del modelo ajustado Chargezen-TrialMatch-HIPAA-4B, un derivado de Qwen/Qwen3.5-4B orientado a precribado de ensayos clinicos y auditoria de desidentificacion bajo la norma HIPAA Safe Harbor. Lo publica Chargezen y esta pensado para equipos de informatica hospitalaria que necesitan ejecutar inferencia en local, sin salida a Internet ("zero-egress"), sobre estaciones de trabajo Linux, Windows o macOS mediante Ollama o llama.cpp.

El modelo resuelve un problema muy concreto: auditar textos de admision de ensayos clinicos para detectar marcadores de Protected Health Information (PHI) segun 45 CFR 164.514(b)(2) y generar la salida en JSON estructurado, algo que el modelo base sin ajustar hace con una precision exacta muy baja. La relevancia inmediata del release es de tipo practico: el export a GGUF se ha hecho deshaciendo de forma determinista dos transformaciones del pipeline de MLX (el desplazamiento de RMSNorm y la transposicion de los kernels conv1d) que, de no corregirse, producen flujos de tokens incoherentes en llama.cpp.

Se distribuyen dos cuantizaciones verificadas: Q4_K_M (2,55 GB), pensada para portatiles de 8 a 16 GB de RAM, y Q8_0 (4,17 GB), pensada para estaciones de trabajo de 16 GB o mas. El checkpoint base tiene 4.205.751.296 parametros de pesos segun los metadatos del Hub y el repositorio ocupa 7,2 GB. La longitud de contexto, la arquitectura exacta y el resto de especificaciones heredadas del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita (modelo base Qwen/Qwen3.5-4B, derivado por ajuste fino) |
| Parametros totales | 4.205.751.296 (pesos del checkpoint base segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (export intermedio F16) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Libreria | gguf |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de evaluacion | Chargezen/TrialMatchSafeHarborBench-2027 |
| Tamano del repositorio | 7,2 GB |
| Descargas / likes (a fecha de consulta) | 0 / 0 |

Manifiesto de cuantizaciones publicado por el autor:

| Fichero | Cuantizacion | Tamano | SHA-256 (prefijo) | Destino recomendado |
|---|---|---|---|---|
| Chargezen-TrialMatch-HIPAA-4B-Q4_K_M.gguf | Q4_K_M | 2,55 GB | 4505115d627c112d... | Portatiles de 8-16 GB (Ollama por defecto, CPU/Metal/CUDA) |
| Chargezen-TrialMatch-HIPAA-4B-Q8_0.gguf | Q8_0 | 4,17 GB | 99acd3ae2dc610e3... | Estaciones de trabajo de 16 GB o mas, maxima fidelidad de logits |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre Qwen/Qwen3.5-4B, es decir, un transformer de aproximadamente 4.200 millones de parametros. La model card no documenta la arquitectura interna del modelo base ni la composicion del dataset de ajuste, pero si el procedimiento de exportacion a GGUF. Segun el autor, los checkpoints salidos de mlx_lm almacenan los pesos de RMSNorm con un desplazamiento de +1,0 y transponen los kernels 3D de conv1d al cargarse; si se pasan en bruto a convert_hf_to_gguf.py, llama.cpp genera flujos de tokens incoherentes. El exportador deshace ambas transformaciones sobre el checkpoint dequantizado en bfloat16 antes de generar el GGUF F16 y cuantizar con llama-quantize.

El proceso de exportacion aplica de forma determinista un desplazamiento de -1,0 sobre 81 tensores de RMSNorm y transpone 24 tensores conv1d. Como verificacion de coherencia, el fichero Q4_K_M paso una prueba automatizada con llama-simple en la que se comprobo simultaneamente la retencion de conocimiento general (completar "The capital of France is" con "Paris") y la generacion de JSON estructurado de auditoria HIPAA Safe Harbor. No se menciona en la informacion disponible si el ajuste fino empleo RLHF, DPO u otra tecnica de alineacion, ni el numero de tokens de entrenamiento.

La evaluacion upstream se realizo sobre TrialMatchSafeHarborBench-2027 (n = 60 casos de test retenidos, disjuntos por identificador NCT) emparejando el checkpoint con la herramienta [COMPUTED_CLINICAL_SAFE_HARBOR_FACTS]: 81,67 % de exactitud exacta multi-campo frente al 35,00 % de Qwen/Qwen3.5-4B sin adaptar (IC bootstrap del 95 % de la mejora: [+31,67 %, +60,00 %], McNemar exacto p = 2,463e-07).

## Capacidades

- Generacion de texto conversacional orientada a tareas de precribado de ensayos clinicos y auditoria de admision.
- Deteccion y redaccion de marcadores sinteticos de PHI conforme a los 18 identificadores de la regla HIPAA Safe Harbor (45 CFR 164.514(b)(2)).
- Generacion de salida estructurada en JSON para auditorias de admision, con campos multiples verificables (exactitud exacta multi-campo medida en TrialMatchSafeHarborBench-2027).
- Retencion de conocimiento general del modelo base, verificada en la prueba de coherencia dual con llama-simple.
- Ejecucion 100 % local y offline sobre Ollama, llama.cpp y cualquier runtime compatible con GGUF.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- Modo no diagnostico: el autor lo presenta como ayuda a la investigacion clinica y a la auditoria de workflows HIPAA, no como dispositivo medico regulado.
- Capacidades multilingues: solo ingles declarado; no hay soporte multilingue documentado.
- Tool calling y agentes multi-paso: no documentados en la informacion disponible.

## Casos de uso

- Precribado offline de candidatos a ensayos clinicos en un portatil: con el fichero Q4_K_M (2,55 GB) y `ollama run`, un investigador puede analizar textos de admision sin salida a Internet ni subida de datos a servicios en la nube, manteniendo el cumplimiento de "zero-egress".
- Auditoria de desidentificacion HIPAA Safe Harbor: el modelo detecta marcadores sinteticos de PHI (nombre, fechas, identificadores, direcciones, etc.) y devuelve un JSON estructurado que puede revisarse frente a las reglas de 45 CFR 164.514(b)(2) antes de liberar el expediente.
- Controles automatizados en admisiones hospitalarias: integracion de `llama-cli -hf ... --temp 0.0` en scripts de preprocesado para marcar expedientes incompletos o con PHI sin redactar.
- Auditoria en estaciones de trabajo hospitalarias con Q8_0: en equipos con 16 GB o mas de RAM se usa la cuantizacion Q8_0 (4,17 GB) para obtener maxima fidelidad en la salida JSON en flujos donde la exactitud campo a campo es critica.
- Entornos aislados (air-gapped): el binario GGUF unico se puede instalar en red cerrada sin descargar pesos desde la nube, cumpliendo requisitos de entornos clinicos con restricciones de salida.
- Prototipado de pipelines de investigacion clinica: con la cuantizacion Q4_K_M en portatiles de 8-16 GB, un equipo puede iterar sobre prompts y esquemas JSON de auditoria antes de desplegar en produccion.
- Validacion de coherencia en pipelines CI: la prueba automatizada llama-simple (conocimiento general + generacion JSON de Safe Harbor) se puede reutilizar como smoke test al actualizar cuantizaciones o versiones del runtime.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre TrialMatchSafeHarborBench-2027 (n = 60 casos, disjuntos por NCT, exactitud exacta multi-campo con [COMPUTED_CLINICAL_SAFE_HARBOR_FACTS]):

| Modelo | Exactitud exacta multi-campo | Notas |
|---|---:|---|
| Chargezen-TrialMatch-HIPAA-4B (checkpoint ajustado) | 81,67 % | Emparejado con [COMPUTED_CLINICAL_SAFE_HARBOR_FACTS] |
| Qwen/Qwen3.5-4B (sin adaptar) | 35,00 % | Baseline |
| Diferencia (bootstrap 95 %) | [+31,67 %, +60,00 %] | McNemar exacto p = 2,463e-07 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. La unica prueba de coherencia adicional reportada es la de llama-simple sobre el fichero Q4_K_M (completar "The capital of France is" con "Paris"), sin valores numericos de perplexidad ni de throughput.

## Requisitos de hardware

- Q4_K_M (2,55 GB): cabe en portatiles de 8-16 GB de RAM segun el autor; es la cuantizacion por defecto en Ollama y funciona bien en CPU, Metal (Apple Silicon) y CUDA.
- Q8_0 (4,17 GB): recomendada para estaciones de trabajo de 16 GB o mas; mayor fidelidad de logits, adecuada para auditoria.
- VRAM estimada para GPU: no disponible de forma explicita; en terminos de tamano de fichero, 2,55 GB (Q4_K_M) y 4,17 GB (Q8_0) mas el overhead de KV cache, que no se documenta.
- GPU concretas recomendadas: el autor no publica pruebas por modelo; cita CPU, Metal y CUDA como destinos compatibles. Con 2,55 GB de pesos, cualquier GPU consumer moderna con 8 GB o mas cabe con holgura en Q4_K_M; Q8_0 cabe en GPU consumer de 8-12 GB segun el contexto. No se detallan resultados en A100, H100 ni RTX 4090.
- Despliegue: Ollama (`ollama run hf.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-GGUF:Q4_K_M`) y llama.cpp (`llama-cli -hf ...`), con inferencia local y sin salida a red. Compatible con endpoints (etiqueta endpoints_compatible). vLLM, TGI u otras opciones no aparecen documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en TrialMatchSafeHarborBench-2027 | Licencia | Formato | Notas |
|---|---:|---|---:|---|---|---|
| Chargezen-TrialMatch-HIPAA-4B-GGUF | 4.205.751.296 (pesos) | No disponible | 81,67 % exactitud exacta multi-campo (checkpoint ajustado) | apache-2.0 | GGUF (Q4_K_M, Q8_0) | Precribado clinico y auditoria HIPAA, "zero-egress" |
| Qwen/Qwen3.5-4B (base) | No disponible en la informacion proporcionada | No disponible | 35,00 % | No especificada en la informacion disponible | safetensors / otros (no detallado) | Modelo generalista sin ajuste clinico |
| Chargezen-TrialMatch-HIPAA-4B-LoRA | Mismo base | No disponible | No disponible | No especificada | LoRA | Variante de adaptadores del mismo autor |
| Chargezen-TrialMatch-HIPAA-4B-MLX-4bit | Mismo base | No disponible | No disponible | No especificada | MLX 4-bit | Variante para Apple Silicon |

Nota: no se dispone en la informacion proporcionada de comparaciones con otros modelos de 4B con adaptacion clinica o HIPAA (por ejemplo, derivados medicos de Llama o Mistral); quedan como "no disponible".

## Limitaciones y advertencias

- Modelo no diagnostico: el autor lo declara explicitamente como ayuda a la investigacion clinica y a la auditoria HIPAA Safe Harbor, no como dispositivo medico regulado. Las decisiones de elegibilidad y de-identificacion finales deben verificarlas clinicos licenciados u oficiales de IRB.
- Riesgo de alucinacion: como modelo de lenguaje de 4.200 millones de parametros, puede generar campos JSON plausibles pero incorrectos; el uso recomendado es con `--temp 0.0` y validacion posterior frente a reglas deterministicas.
- Datos sinteticos: no se ha usado PHI real en entrenamiento ni evaluacion; las dianas de redaccion son marcadores sinteticos de 45 CFR 164.514(b)(2), por lo que la generalizacion a PHI real no esta verificada por el autor.
- Idiomas: unicamente ingles; no hay soporte documentado de otros idiomas, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3.5-4B, puede heredar lo que el modelo base no documente.
- Licencia: apache-2.0, permite uso comercial y modificacion siempre que se respeten las obligaciones de atribucion y aviso de cambios habituales de la licencia.
- Caveat de exportacion: los GGUF de este repositorio solo son coherentes gracias a las transformaciones RMSNorm y conv1d aplicadas por el autor; si se re-exporta o re-cuantiza manualmente, hay que reproducir el procedimiento o se obtendran flujos de tokens incoherentes en llama.cpp.
- Descargas y likes en cero en el momento de la consulta: senal de que no hay validacion independiente ni adopcion publica.
- Verificacion de integridad: el autor publica los prefijos de SHA-256 de ambos ficheros; conviene comprobar el hash completo antes de desplegar en entorno clinico.

## Enlaces

- Hugging Face: https://huggingface.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-GGUF
- Variante LoRA: https://huggingface.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-LoRA
- Variante MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-MLX-4bit
- Modelo auxiliar de Safe Harbor (ONNX): https://huggingface.co/Chargezen/Chargezen-SafeHarbor-PHI-12M-ONNX
- Demo en navegador (Space WASM): https://huggingface.co/spaces/Chargezen/Clinical-Trial-Eligibility-and-HIPAA-Scrubber
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/TrialMatchSafeHarborBench-2027
- Articulo tecnico del autor: https://chargezen.com/blog/clinical-trial-eligibility-hipaa-scrubber-macbook-mlx
- Pagina del producto: https://chargezen.com/one
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
