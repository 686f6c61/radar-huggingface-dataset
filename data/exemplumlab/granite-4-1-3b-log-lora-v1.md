# ExemplumLab/granite-4.1-3b-log-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-log-lora-v1` es un adaptador LoRA de ajuste supervisado (SFT) publicado por ExemplumLab sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. Su proposito es acotado: parsear lineas de log y errores, correlacionar peticiones y normalizar marcas de tiempo en un esquema JSON definido por el usuario en el prompt. No es un modelo conversacional general, sino un artefacto especifico de tarea pensado para integrarse en pipelines de observabilidad.

Se distribuye exclusivamente como adaptador PEFT (no incluye pesos fusionados), con licencia Apache-2.0 heredada del modelo base. El repositorio ocupa 0,1 GB y contiene el adaptador, el tokenizador y la plantilla de chat usados en la evaluacion, junto con evidencias de evaluacion en un split publico de desarrollo.

Su relevancia ahora es practica: permite especializar un modelo de 3B parametros para una tarea de extraccion estructurada sobre logs con un coste de entrenamiento minimo (450 ejemplos de entrenamiento, 60 pasos) y un perfil de despliegue ligero (8,17 GiB medidos en bf16 con vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `ibm-granite/granite-4.1-3b` |
| Parametros totales | 3B (modelo base); parametros propios del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (segun el perfil de servicio evaluado) |
| Tipos de cuantizacion | bf16 (unico formato evaluado y publicado) |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter/adapter_model.safetensors`) con configuracion PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre la revision `c0650403e44e78ec0262dab1c90914c65b196c4e` de `ibm-granite/granite-4.1-3b`. La model card no detalla la arquitectura interna del modelo base ni las capas concretas sobre las que se inserta el LoRA, por lo que no se dispone de informacion sobre rangos, modulos objetivos ni configuracion de adaptadores mas alla de lo que contiene `adapter/adapter_config.json`.

El entrenamiento sigue la receta `log-parsing-sft-lora-v2` con los paquetes de datos `log-parsing-basics`: 450 ejemplos de entrenamiento y 150 de validacion, con hashes SHA-256 publicados para ambos conjuntos. La planificacion fue de 60 pasos con tasa de aprendizaje 0,0001. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El adaptador se acompania de `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` propios, necesarios para reproducir el formato de prompt evaluado; el campo `tool parser` declarado en el perfil de servicio es `hermes`.

## Capacidades

- Parseo de lineas de log y errores hacia un esquema JSON indicado en el prompt.
- Correlacion de peticiones a partir de trazas o lineas relacionadas.
- Normalizacion de marcas de tiempo segun las reglas que el usuario incluya en el prompt.
- Generacion de texto condicionada a esquema (salida estructurada), no conversacion abierta.
- El modelo base declara soporte de tool calling en el perfil de servicio (`tool parser: hermes`), si bien el adaptador esta acotado a la tarea de parseo.
- Capacidades multilingues: no declaradas para este adaptador.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Normalizacion de logs de aplicacion en pipelines de ingesta: el adaptador convierte lineas heterogeneas en registros JSON con esquema fijo, reduciendo la necesidad de expresiones regulares por fuente.
- Correlacion de peticiones en sistemas distribuidos: dado un conjunto de lineas con identificadores de traza, el modelo agrupa y vincula eventos de la misma peticion antes de enviarlos a un sistema de observabilidad.
- Enriquecimiento de errores en plataformas de gestion de incidentes: se le pasa el esquema interno de la plataforma y las lineas de error, y devuelve campos normalizados listos para indexar.
- Extraccion de marcas de tiempo con reglas de zona horaria: util cuando los logs mezclan formatos ISO, epoch y formatos locales y se requiere una unica representacion normalizada.
- Preprocesado para analitica sobre logs historicos: convertir lotes de logs a JSON tabular antes de cargarlos en un almacen columnar, con coste de inferencia bajo al ser un modelo de 3B.
- Clasificacion y estructuracion de errores en CI/CD: en un pipeline de pruebas, parsear la salida de fallos para emitir informes estructurados y disparar reglas automaticas.
- Integracion en agentes de operaciones: servir el adaptador con vLLM y consumirlo desde un orquestador que decide acciones a partir de eventos normalizados.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al paquete de desarrollo `log-parsing` version `2027-01`, medido como casos superados sobre un total fijo. La propia model card advierte de que miden esta tarea concreta y no la calidad general del modelo.

| Paquete | Version | Base | Adaptador | p50 base | p50 adaptador | Plataforma |
|---|---|---:|---:|---:|---:|---|
| `log-parsing` | `2027-01` | 27/30 | 29/30 | 1144 ms | 851 ms | verified |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La evidencia sellada restante es solo de conteos y no se incluye en la publicacion.

## Requisitos de hardware

- Memoria en inferencia: 8,17 GiB medidos en bf16 con vLLM 0.10.2; la model card recomienda 10 GB.
- GPU recomendadas: no se especifican modelos concretos; por memoria, una GPU con 10-16 GB de VRAM es suficiente en bf16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 10-12 GB de VRAM (por ejemplo, familia RTX 4080/4090 o superiores); no se confirma compatibilidad con tarjetas de 8 GB en bf16.
- Opciones de despliegue: vLLM 0.10.2 es el runtime evaluado; PEFT con `transformers` para cargar el adaptador sobre el modelo base, tal como muestra la model card. No se publican pesos GGUF ni bundles MLX, por lo que llama.cpp, Ollama y TGI no estan verificados en esta publicacion.
- Latencia: p50 de 851 ms en el paquete de desarrollo evaluado, frente a 1144 ms del modelo base. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ExemplumLab/granite-4.1-3b-log-lora-v1` | 3B (base) + LoRA | 4096 | Adaptador LoRA para parseo de logs | Apache-2.0 | Hugging Face, solo adaptador |
| `ibm-granite/granite-4.1-3b` (base) | 3B | no disponible en la informacion | Modelo generalista | Apache-2.0 | Hugging Face |
| Otros adaptadores especializados de parseo de logs | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base es el dato mas relevante: el adaptador pasa de 27/30 a 29/30 casos y reduce la latencia mediana de 1144 ms a 851 ms en el paquete de evaluacion. No se dispone de datos sobre alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador es especifico de tarea: no debe usarse como modelo de chat general ni como sustituto del base fuera del parseo de logs.
- Requiere incluir el esquema JSON y las reglas de normalizacion en el prompt; no estan incorporadas implicitamente.
- La evaluacion se limita a 30 casos de un split de desarrollo publico; no hay evidencia sellada disponible en la publicacion.
- No se publican pesos fusionados, GGUF ni MLX, lo que limita el despliegue a PEFT o vLLM con el adaptador separado.
- La model card no declara sesgos conocidos ni idiomas soportados; dado el modelo base y el conjunto de datos reducido, el rendimiento fuera de ingles y de los formatos de log vistos en entrenamiento es incierto.
- Riesgo de alucinacion en campos del esquema no presentes en la linea de log: conviene validar la salida con un validador JSON y reglas de esquema antes de indexar.
- La licencia Apache-2.0 aplica al adaptador, pero el uso debe respetar tambien la del modelo base; conviene revisar las condiciones de IBM para `granite-4.1-3b` antes de produccion.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes de cargar el adaptador, segun recomienda el autor.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-log-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
