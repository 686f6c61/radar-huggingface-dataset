# domain-specific-clts/l1b-code-fft-40m-ck10m-forge-fp32

## Resumen

Este repositorio contiene un checkpoint de un transcoder entre capas (cross-layer transcoder, CLT) entrenado sobre el modelo base `meta-llama/Llama-3.2-1B` mediante un ajuste fino completo (full fine-tune) orientado a codigo, tras procesar 10.000.384 tokens. Lo publica el usuario `domain-specific-clts` y esta pensado para su uso con la herramienta `circuit-tracer`, un framework de interpretabilidad mecanistica que descompone el comportamiento de un modelo en circuitos de caracteristicas.

El artefacto no es un modelo generativo listo para inferencia: es un conjunto de pesos de transcoder (encoder y decoder, sesgos y umbrales de log) almacenados en FP32, distribuidos en cuatro shards `rank*_clt_weights.safetensors` junto con el fichero de configuracion `clt_cfg.json`. Su relevancia radica en que permite analizar como un modelo pequeno de 1B de parametros representa caracteristicas relacionadas con codigo a traves de sus capas.

El tamano del repositorio es de 40,8 GB, coherente con pesos FP32 de un transcoder de gran anchura sobre un modelo de 1B. La informacion publica disponible es muy limitada: no se detallan licencia, idiomas, benchmarks ni configuracion de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transcoder entre capas (CLT) sobre `meta-llama/Llama-3.2-1B` |
| Parametros totales | no disponible (repo de 40,8 GB en FP32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en FP32; el config original registra bfloat16 como dtype de computo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuatro shards `rank*_clt_weights.safetensors`) + `clt_cfg.json` |

## Arquitectura y entrenamiento

El checkpoint corresponde a un transcode entre capas (cross-layer transcoder) construido sobre `meta-llama/Llama-3.2-1B`. Un transcoder de este tipo aprende a reconstruir las activaciones de una o varias capas del modelo base a partir de representaciones dispersas, lo que permite identificar caracteristicas interpretables y circuitos que explican su comportamiento. Los parametros del encoder y del decoder, junto con los sesgos y los umbrales de log, se almacenan en FP32, mientras que la configuracion original del modelo base registra bfloat16 como dtype de computo.

El proceso de entrenamiento indicado en la model card es un full fine-tune sobre datos de codigo, con un presupuesto de 10.000.384 tokens procesados (el sufijo `ck10m` del nombre sugiere un checkpoint a 10M tokens). No se especifica la composicion del dataset, si hubo fases de RLHF o DPO, ni el esquema de optimizacion; la model card indica explicitamente que no se incluye estado del optimizador. El sufijo `fft-40m` sugiere un ajuste fino completo con 40M de parametros entrenables o un presupuesto de 40M, pero el dato no se confirma en la documentacion disponible.

## Capacidades

- Interpretabilidad mecanistica: el artefacto permite extraer caracteristicas dispersas y circuitos del modelo base `Llama-3.2-1B` mediante `circuit-tracer`.
- Analisis de representaciones de codigo: al haberse ajustado sobre datos de codigo, el transcoder esta orientado a caracterizar como el modelo base codifica conceptos y patrones de programacion.
- Reconstruccion de activaciones: el encoder y el decoder del transcoder reconstruyen activaciones del modelo subyacente a partir de caracteristicas dispersas.
- No es un modelo de generacion de texto: no se debe usar directamente para chat, generacion de codigo, tool calling ni agentes.
- No se documentan capacidades multilingues, vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Analisis de circuitos en modelos de codigo: cargar el checkpoint con `circuit-tracer` para identificar que caracteristicas del modelo `Llama-3.2-1B` se activan ante patrones de codigo concretos (por ejemplo, sintaxis de Python o estructuras de control) y estudiar su contribucion a la prediccion.
- Investigacion en interpretabilidad comparada: usar este transcoder junto con otros checkpoints del mismo autor (por ejemplo, el export `l1b-code-fft-40m-ck10m`) para comparar representaciones antes y despues del ajuste fino sobre codigo.
- Auditoria de sesgos y comportamientos: inspeccionar caracteristicas activadas ante entradas de codigo malicioso o patrones inseguros para entender como el modelo base representa esos conceptos.
- Docencia y divulgacion: ilustrar en cursos o talleres de interpretabilidad como se descompone un transformer de 1B en caracteristicas dispersas usando pesos FP32 de referencia.
- Reproducibilidad de experimentos: servir como checkpoint intermedio (10M tokens) para replicar curvas de entrenamiento de transcoders sobre codigo.
- Base para destilacion de caracteristicas: extraer caracteristicas relevantes de codigo para construir clasificadores o sondas ligeras sobre representaciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 40,8 GB en FP32; cargar todos los shards en memoria requiere al menos ~41 GB de VRAM o RAM, ademas de la memoria necesaria para el modelo base `Llama-3.2-1B` (~2 GB en bfloat16).
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 48 GB o mas para cargar el checkpoint completo en FP32. En GPUs consumer de 24 GB (RTX 4090) no cabe en FP32 sin convertir a precision reducida o descargar shards parcialmente.
- Cabe en GPU consumer: no en su forma actual FP32; seria necesario convertir los pesos a bfloat16 o float16 (reduciendo el requisito a ~20 GB) o usar carga parcial por shards.
- Opciones de despliegue: no es un modelo de inferencia estandar; se usa con `circuit-tracer` para evaluacion. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del pipeline de evaluacion de `circuit-tracer` y del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `domain-specific-clts/l1b-code-fft-40m-ck10m-forge-fp32` | Transcoder CLT sobre Llama-3.2-1B (FP32) | no disponible (repo 40,8 GB) | no disponible | no disponible | Hugging Face |
| `domain-specific-clts/l1b-code-fft-40m-ck10m` | Export del mismo checkpoint para `circuit-tracer` | no disponible | no disponible | no disponible | Hugging Face |
| `meta-llama/Llama-3.2-1B` | Modelo base generativo | 1,24B | 128K tokens (segun model card oficial) | Llama 3.2 Community License | Hugging Face |

La comparativa con otros transcoders publicos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe emplearse para tareas de texto, codigo o chat; su unico proposito documentado es la evaluacion con `circuit-tracer`.
- Licencia no especificada: la ausencia de licencia explicita impide asumir permisos de uso comercial o redistribucion; conviene consultar al autor antes de reutilizarlo.
- Dependencia del modelo base: el transcoder solo es valido sobre `meta-llama/Llama-3.2-1B` con la configuracion exacta; cambios en el modelo base invalidan la evaluacion.
- Pesos en FP32 de 40,8 GB: el coste de almacenamiento y carga es elevado y puede requerir conversion de precision.
- Presupuesto de entrenamiento limitado (10M tokens): las caracteristicas aprendidas pueden estar sesgadas hacia el subconjunto de codigo utilizado, cuya composicion no se documenta.
- Riesgo de alucinacion: no aplica directamente al no ser un modelo generativo, pero las interpretaciones derivadas de las caracteristicas deben validarse con experimentos controlados.
- Idiomas y sesgos: no hay informacion sobre la distribucion linguistica del dataset de ajuste ni sobre sesgos conocidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/domain-specific-clts/l1b-code-fft-40m-ck10m-forge-fp32
- Export para `circuit-tracer`: https://huggingface.co/domain-specific-clts/l1b-code-fft-40m-ck10m
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
