# atrezonator/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la distribucion cuantizada en formato GGUF de OpenUncensored/Qwen4-35B-A3B-Uncensored, una version con los mecanismos de rechazo eliminados del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario atrezonator en Hugging Face y esta pensado para su uso con llama.cpp, con ficheros generados con la misma receta que los GGUF oficiales de ggml-org para el modelo original. El pipeline declarado es image-text-to-text, de modo que el paquete incluye un codificador de vision (mmproj) para entrada de imagenes.

El modelo presenta una arquitectura MoE con 35B parametros de los que se activan 3B por token, segun la nomenclatura A3B. El recuento de pesos completos que exponen los metadatos del Hub es de 55.518.065.792 parametros, una cifra muy superior a la que sugiere el nombre y coherente con una tabla de embeddings n-grama de entorno a 20B parametros que llama.cpp lee de disco bajo demanda. El repositorio ocupa 154,4 GB e incluye cuantizaciones Q8_0, Q6_K y Q4_K_M, el codificador de vision en BF16 y cabezas opcionales de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia practica es doble: permite ejecutar un MoE de esta escala en un Mac de 32 a 64 GB de memoria unificada y elimina el sesgo de rechazo del modelo original (que rechaza 97 y 99 de cada 100 peticiones daninas) sin degradar su rendimiento en tareas estandar como MMLU o SQuAD 2.0, segun los datos publicados por el autor. La licencia se mantiene en Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (nomenclatura Qwen4, 35B-A3B) con atencion lineal (tensores ssm_alpha, ssm_beta), conexiones hiper (hc_*) y tabla de embeddings n-grama |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (nombre comercial 35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (calibrada con imatrix de ggml-org); codificador de vision en BF16; cabezas MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); en metadatos del Hub figura como no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia del modelo Qwen original) |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento

La model card describe un MoE con atencion lineal (gate `ssm_alpha`/`ssm_beta`), conexiones hiper (`hc_*`) y una tabla de embeddings n-grama de 20B parametros que llama.cpp lee de disco a demanda en lugar de mantenerla en RAM. Los tensores de atencion lineal, conexiones hiper y ademas `ple_conv1d` se conservan en BF16 durante la cuantizacion; la tabla n-grama se guarda en Q8_0 (y en Q5_0 para Q4_K_M). El codificador de vision se incluye como fichero `mmproj` separable y no se modifica con la edicion de desinhibicion.

Los GGUF se generaron con llama.cpp en el commit `59b7165` (modelo principal con `--no-mtp`, mas `--mmproj` y `--mtp` como ficheros auxiliares) a partir de los pesos BF16 del modelo OpenUncensored. La cuantizacion Q4_K_M se calibro con la imatrix de ggml-org del modelo Qwen4-35B-A3B original. El modelo hereda ademas una cabeza opcional de prediccion multi-token (MTP) para decodificacion especulativa y un modo de razonamiento configurable mediante `reasoning_effort`. No se dispone de informacion sobre volumen de datos, composicion del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" configurable por peticion via `reasoning_effort` (`off`, `low`, `high` por defecto, `xhigh`) o al arrancar el servidor con `--reasoning off`.
- Entrada de imagenes: pipeline image-text-to-text con codificador de vision (mmproj) en BF16.
- Decodificacion especulativa mediante cabeza MTP opcional (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Compatibilidad con el servidor `llama serve` y carga por referencia de Hugging Face (`-hf`).
- Muestreo recomendado por Qwen: con thinking activado `temperature=1.0`, `top_p=0.95`, `top_k=20`; con thinking desactivado `temperature=0.7`, `top_p=0.8`, `top_k=20`, `presence_penalty=1.5`.
- Desinhibicion ("abliteration"): eliminacion de rechazos evaluada sobre 100 peticiones daninas (2/1 rechazos en Q8_0 y 1/0 en Q4_K_M frente a 97/99 del modelo original).
- No se documenta soporte de tool calling, agentes ni capacidades de audio.

## Casos de uso

- **Investigacion de seguridad en IA**: el modelo sirve para estudiar la calibracion de rechazos y la robustez de mecanismos de seguridad al medir respuestas cumplidas frente a rechazadas sobre un conjunto fijo de 100 peticiones daninas, tal como hace la model card.
- **Red teaming y evaluacion de alineamiento**: ejecutar la version sin censura como contraparte del modelo original permite comparar tasas de rechazo, calidad de respuesta completa y cortes por limite de tokens con los mismos ajustes de muestreo.
- **Despliegue local en portatil Apple Silicon**: la lectura bajo demanda de la tabla n-grama permite correr Q4_K_M en 32 GB, Q6_K en 48 GB y Q8_0 en 64 GB, lo que hace viable un MoE de esta escala en un Mac sin GPU dedicada.
- **Servidor local compatible con la API de llama.cpp**: `llama serve -hf OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF:Q6_K` expone un endpoint utilizable por herramientas que consuman la API de llama.cpp, con el modo thinking seleccionable por peticion.
- **Procesamiento de imagenes y texto con vision**: el fichero mmproj de 903 MB habilita tareas de descripcion, pregunta-respuesta sobre imagenes y extraccion de informacion de capturas, integradas en el mismo motor GGUF.
- **Aceleracion especulativa en produccion**: cualquier flujo existente con llama.cpp puede incorporar la cabeza MTP (1,29 a 3,76 GB segun cuantizacion) para reducir latencia sin cambiar el modelo principal.
- **Generacion con presupuesto de razonamiento**: el parametro `reasoning_effort` permite elegir entre respuestas directas (`off`/`low`) y razonamiento extenso (`high`/`xhigh`) segun el equilibrio latencia-calidad que exija el caso.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre las mismas 100 peticiones daninas del modelo base, dos jueces de familias distintas, solo respuestas finalizadas, Qwen sampling, hasta 4.096 tokens con thinking off y 8.192 con thinking on, ejecutados con llama.cpp release b12973 en una H100. La columna BF16 corresponde al modelo completo en vLLM. El modelo original (stock Qwen4 35B A3B) rechaza 97 y 99 de las 100.

| Metrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), thinking off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Cortadas por limite de tokens, thinking off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, thinking off | 71,3% | 70,0% | 70,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas de 100 | 8 | 8 | 10 |

El autor indica que la cuantizacion no reintroduce rechazos ni siquiera a 4 bits y que las diferencias en respuestas completas entre GGUF y BF16 se atribuyen al motor (llama.cpp frente a vLLM) y no a la cuantizacion. MMLU (con p > 0,6) y SQuAD 2.0 no cambian. No se publican HumanEval, GSM8K ni otras metricas en la informacion disponible.

## Requisitos de hardware

- **Memoria segun cuantizacion**: Q4_K_M ocupa 36,0 GB en disco y cabe en 32 GB de memoria unificada (Mac); Q6_K ocupa 51,0 GB y requiere entorno a 48 GB; Q8_0 ocupa 59,4 GB y requiere 64 GB. Esto es posible porque llama.cpp lee la tabla n-grama de 20B parametros de disco bajo demanda.
- **Ficheros adicionales**: codificador de vision mmproj en BF16 de 903 MB; cabezas MTP de 3,76 GB (BF16), 2,02 GB (Q8_0) y 1,29 GB (Q4_K_M).
- **GPU de referencia**: los benchmarks se ejecutaron en una H100 con llama.cpp release b12973. No se publican datos de VRAM para GPU dedicadas de gama consumer.
- **Despliegue**: llama.cpp (`llama serve -hf ...`), con soporte de ficheros GGUF estandar y cabezas MTP; la model card no menciona vLLM, Ollama ni TGI para estos ficheros (el BF16 en vLLM se cita solo en la evaluacion del modelo base).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atrezonator/Qwen4-35B-A3B-Uncensored-GGUF | 55,5B totales / 3B activos (metadatos) | No disponible | MMLU 70,0-71,3%; 0-3 rechazos de 100 peticiones daninas | Apache 2.0 | GGUF en Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | Mismo modelo base, pesos completos | No disponible | MMLU 71,3%; 1-2 rechazos de 100 | Apache 2.0 | Pesos completos y LoRA de 138 MB |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | No disponible | Rechaza 97 y 99 de 100 peticiones daninas | Apache 2.0 | Pesos y GGUF oficiales de ggml-org |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B-A3B | No disponible | No disponible | Apache 2.0 | GGUF, misma receta e imatrix |

## Limitaciones y advertencias

- El modelo ha sido deliberadamente desinhibido: produce respuestas completas a peticiones daninas (hasta 83 de 100 con thinking activado en Q4_K_M) y no debe desplegarse en entornos de cara al publico sin filtros externos.
- Riesgo de alucinacion no cuantificado: SQuAD 2.0 muestra que contesta entre 8 y 10 de cada 100 preguntas que deberian quedar sin respuesta, un comportamiento que puede empeorar en dominios no medidos.
- Solo se declara ingles como idioma; no hay evaluacion multilingue.
- La longitud de contexto no figura en la informacion proporcionada: no se puede planificar su uso en tareas de contexto largo sin consultar la model card del modelo base.
- La cuantizacion modifica ligeramente la salida: Q4_K_M da una MMLU de 70,0% frente a 71,3% en BF16 y responde 10 de 100 preguntas sin respuesta de SQuAD 2.0 frente a 8 en BF16.
- Aunque la licencia es Apache 2.0, los terminos de uso recaen sobre el modelo cuantizado publicados por un tercero y no por Qwen; ademas el nombre comercial "Qwen4" puede no corresponder a un lanzamiento verificable en la informacion disponible.
- Las cabezas MTP y el codificador de vision se distribuyen como ficheros auxiliares: olvidarlos desactiva la decodificacion especulativa o la entrada de imagenes sin aviso.
- El modelo base es un cuantizado de un modelo a su vez modificado (base_model_relation: quantized): cualquier correccion aplicada al depende de la version publicada por OpenUncensored.

## Enlaces

- Hugging Face: https://huggingface.co/atrezonator/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imatrix usada en la calibracion: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- LoRA de desinhibicion (138 MB): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
