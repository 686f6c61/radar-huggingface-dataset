# lieberlee/annotune-qwen3.5-4b-gguf

## Resumen

annotune-qwen3.5-4b-gguf es un ajuste fino del modelo Qwen/Qwen3.5-4B orientado a una tarea muy concreta: la anotacion de tipos celulares a nivel de cluster en datos de scRNA-seq (RNA de celula unica). Dado un conjunto de evidencias por cluster, el modelo devuelve una etiqueta de tipo celular o bien se abstiene y escala el caso cuando la evidencia es insuficiente. Lo publica el usuario lieberlee en Hugging Face bajo licencia Apache-2.0, heredada del modelo base.

El modelo no es un asistente generalista: se plantea como un apoyo junto a comprobaciones basadas en reglas, no como un scorer autonomo. Es un modelo solo de texto (sin vision) y se distribuye en formato GGUF para su uso con llama.cpp. El repositorio incluye dos artefactos: el modelo fusionado listo para ejecutar (Q6_K, variante V11 con DPO) y el adaptador LoRA en GGUF previo a la fusion.

Por su tamano (modelo base de 4B) y su empaquetado en GGUF cuantizado Q6_K, esta pensado para desplegarse en entornos con recursos moderados, incluidos equipos de investigacion que trabajan con pipelines de anotacion celular y prefieren ejecucion local. La relevancia actual radica en la especializacion: un modelo pequeno afinado para una tarea bioinformatica concreta, con comportamiento de abtencion explicito, en lugar de un modelo generalista de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B); ajuste mediante LoRA y DPO |
| Parametros totales | 42.467.328 (dato de safetensors del repo; el modelo base es de categoria 4B, ver advertencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de uso indicada: `-c 4096`) |
| Tipos de cuantizacion | Q6_K (modelo fusionado); LoRA en f16 GGUF; KV-cache opcional en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only, y se afina con un adaptador LoRA de rango 32 y alpha 32 en bf16. El proceso consta de dos fases: primero un SFT de 2 epocas (mejor checkpoint en el paso 800) y despues un DPO con beta 0.1 y learning rate 5e-6 sobre 1.028 pares de preferencia minados a partir de errores (mistake-mined). La variante publicada como modelo fusionado es la V11 (DPO). El adaptador LoRA se distribuye tambien en formato GGUF f16 para poder aplicarlo sobre el modelo base sin usar el fusionado.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno de la tarea: el modelo aprende a emitir una etiqueta o a abstenerse/escalar cuando la evidencia es insuficiente, lo que encaja con flujos de anotacion donde los falsos positivos son costosos. El entrenamiento con DPO sobre pares derivados de errores busca precisamente corregir esos casos limite. No se dispone de informacion sobre el volumen total de tokens de entrenamiento ni sobre la composicion del dataset mas alla de los conjuntos de evaluacion citados.

## Capacidades

- Anotacion de tipos celulares a nivel de cluster en scRNA-seq: dado un conjunto de evidencias, devuelve una etiqueta o se abstiene.
- Abtencion y escalado: cuando la evidencia es insuficiente, el modelo indica que no puede etiquetar en lugar de forzar una respuesta.
- Generacion de texto especializada en el dominio bioinformatico de anotacion celular.
- Modo de razonamiento desactivable: la configuracion recomendada usa `--reasoning off`.
- Compatibilidad con llama.cpp mediante servidor (`llama-server`) y plantillas Jinja (`--jinja`).
- Soporte de LoRA: el adaptador puede aplicarse sobre el modelo base con `--lora`.
- Solo texto: no dispone de vision ni de otras modalidades.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Anotacion asistida de clusters en pipelines de scRNA-seq: el modelo recibe la evidencia agregada de cada cluster y propone una etiqueta de tipo celular, que despues se valida con comprobaciones basadas en reglas. Es adecuado porque su entrenamiento esta centrado exactamente en esa tarea.
- Triaje de clusters ambiguos: cuando la evidencia es debil, el modelo se abstiene y escala el caso a revision manual, reduciendo el riesgo de etiquetas erroneas en el analisis posterior.
- Pre-anotacion en estudios de tejido con dominios poco representados: el resultado en el conjunto OOD TME (75,3% de coincidencia exacta frente al 50,0% de la version anterior) sugiere utilidad en datos fuera de distribucion, siempre con supervision.
- Estandarizacion de nomenclatura entre laboratorios: al devolver etiquetas de tipo celular de forma consistente, puede ayudar a homogeneizar anotaciones entre conjuntos de datos procesados por distintos equipos.
- Integracion en entornos locales de investigacion: al ejecutarse con llama.cpp en GGUF Q6_K, puede desplegarse en estaciones de trabajo sin GPU de gran capacidad ni servicios en la nube, lo que facilita el cumplimiento de politicas de datos.
- Experimentacion con adaptadores LoRA: el LoRA en GGUF permite probar el ajuste sobre distintas versiones del modelo base sin reentrenar, util para equipos que quieran comparar variantes.
- Docencia y prototipado de flujos de anotacion: sirve como componente didactico para ilustrar como combinar un modelo de lenguaje pequeno con reglas y revision humana en bioinformatica.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la model card, medidos como coincidencia exacta (exact match) en conjuntos retenidos:

| Conjunto | V11 DPO | v10.2 |
|---|---|---|
| frozen_test (999 filas) | 76,0% | 76,7% |
| TME OOD test | 75,3% | 50,0% |

Ademas, en la evaluacion propia del autor sobre 12.042 filas, la variante DPO supero a la variante SFT en el conjunto de test congelado (76,2% frente a 74,7% exact match) y en datos no vistos en conjunto (74,8% frente a 74,2%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa aproximadamente 3,56 GB; con contexto de 4096 tokens y KV-cache en q8_0 el consumo adicional es reducido. Una GPU con 6-8 GB de VRAM deberia ser suficiente.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB (por ejemplo, RTX 3060, RTX 4060, RTX 4070) para el modelo cuantizado; en A100 o H100 se ejecutaria con holgura, aunque el modelo es pequeno para ese hardware.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas; en GPUs con menos VRAM puede usarse `-ctk q8_0 -ctv q8_0` para reducir el KV-cache.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--jinja --reasoning off`; tambien es posible aplicar el LoRA GGUF sobre el modelo base con `--lora`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (anotacion de tipos celulares en scRNA-seq con modelos de lenguaje). Como referencia del modelo base, se indica lo siguiente:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| annotune-qwen3.5-4b-gguf | 4B (base) | 4096 | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache-2.0 | safetensors |
| Alternativas especializadas en anotacion celular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy especifico: no es un asistente generalista; su uso fuera de la anotacion de tipos celulares en scRNA-seq no esta validado.
- Abtencion como comportamiento esperado: el modelo puede rechazar etiquetar cuando la evidencia es insuficiente, lo que exige un flujo de revision humana o de reglas que gestione esos casos.
- Riesgo de alucinacion: como modelo de lenguaje, puede generar etiquetas plausibles pero incorrectas; debe usarse junto a comprobaciones basadas en reglas y no como scorer autonomo.
- Solo texto: no admite vision ni otras modalidades.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Discrepancia en el dato de parametros: el repo indica 42.467.328 parametros en safetensors, mientras que la denominacion del modelo base es 4B; conviene verificar el modelo base real antes de desplegar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio y del modelo base.
- Fecha de creacion futura en los metadatos (2026-11-09): conviene verificar la integridad y procedencia de los archivos antes de usarlos en produccion.
- Rendimiento en datos fuera de distribucion variable: aunque el conjunto TME OOD muestra buenos resultados, el frozen_test es ligeramente inferior a la version anterior (76,0% frente a 76,7%), por lo que la mejora no es uniforme.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lieberlee/annotune-qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
