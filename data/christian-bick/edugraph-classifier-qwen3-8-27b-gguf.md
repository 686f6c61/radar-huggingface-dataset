# christian-bick/EduGraph-Classifier-Qwen3.8-27B-GGUF

## Resumen

EduGraph-Classifier-Qwen3.8-27B-GGUF es un ajuste fino del modelo multimodal Qwen/Qwen3.8-27B, desarrollado por el usuario christian-bick, especializado en la clasificación de imagenes de tareas educativas mediante identificadores explicitos de la ontologia EduGraph, devueltos en los campos `areas`, `scopes` y `abilities`. No es un modelo conversacional de proposito general: se trata de un adaptador de lenguaje entrenado para emitir etiquetas estructuradas en JSON a partir de una unica imagen de ejercicio y un prompt fijo.

El modelo parte del checkpoint Qwen3.8-27B en BF16, sobre el que se entrena un adaptador de lenguaje que posteriormente se fusiona con los pesos base y se convierte a formato GGUF con cuantizacion Q4_K_M. El proyector de vision se mantiene en BF16, por lo que el repositorio distribuye dos ficheros GGUF complementarios que deben usarse conjuntamente. El corpus de entrenamiento cubre los estandares Common Core State Standards for Mathematics desde Kindergarten hasta sexto grado (K-6), con dataset v0.31.0-01 y ontologia v0.31.0.

La relevancia del modelo reside en su caracter de herramienta de investigacion acotada: permite etiquetar tareas educativas con un vocabulario controlado y verificable, con resultados medidos de 43/64 coincidencias exactas de conjunto sobre un cohorte diagnostico de 64 imagenes. Con 26.895.998.464 parametros reales y licencia Apache 2.0, esta pensado para integrarse en pipelines de anotacion y auditoria curricular, no como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B) con adaptador de lenguaje fusionado; proyector de vision BF16 |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens en la ruta de inferencia medida |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; BF16 para el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye aviso de copyright de Alibaba Cloud del checkpoint upstream) |
| Formato de pesos | GGUF (llama.cpp); dos ficheros: `model-Q4_K_M.gguf` y `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.8-27B, un transformer multimodal con torre de vision y proyector hacia el espacio del modelo de lenguaje. EduGraph entrena un adaptador de lenguaje sobre el checkpoint base en BF16 (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`), lo fusiona con los pesos base y convierte el resultado a GGUF, cuantizando unicamente el modelo de lenguaje a Q4_K_M mientras el proyector de vision permanece en BF16. El adaptador seleccionado se entreno sobre 2.330 imagenes del dataset `christian-bick/edugraph-exercises` (release v0.31.0-01, revision `00ae2441669a42d1357c70d6f194bc71286eb464`), con ontologia 0.31.0.

La innovacion tecnica principal no esta en la arquitectura sino en el contrato de inferencia: el repositorio incluye `chat_template.jinja`, `prompt.json` y `closed_schema.json` que deben usarse conjuntamente. La plantilla inyecta un system prompt fijo de clasificador y desactiva el modo de razonamiento mediante la etiqueta think deshabilitada. La ruta medida emplea contexto de 4.096 tokens, microbatch de 4.096, offload completo a GPU, generacion greedy, techo de salida de 512 tokens y una imagen JPEG RGB codificada a calidad 75. Es critico que el esquema JSON enviado en tiempo de peticion ordene las propiedades como `areas`, `scopes`, `abilities`; el esquema guardado puede estar serializado en otro orden y este reordenamiento es esencial para reproducir el resultado medido. No se documentan detalles sobre volumen total de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion de imagenes de tareas educativas con etiquetas explicitas de la ontologia EduGraph en los campos `areas`, `scopes` y `abilities`.
- Salida estructurada en JSON validada contra un esquema cerrado (`closed_schema.json`), con 0/64 salidas invalidas en la medicion publicada.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text) mediante el proyector de vision en BF16.
- Generacion determinista con temperatura 0 y generacion greedy, adecuada para tareas de etiquetado reproducible.
- Modo de razonamiento desactivado por diseno en la plantilla de chat; no se plantea como capacidad de razonamiento multi-paso.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multilingues especificas.
- Cobertura curricular limitada a los estandares Common Core de matematicas K-6 incluidos en la ontologia 0.31.0.

## Casos de uso

- Anotacion automatizada de bancos de ejercicios: el modelo recibe una imagen de tarea y devuelve el conjunto de etiquetas `areas`, `scopes` y `abilities`, lo que permite poblar un catalogo curricular con un vocabulario controlado y auditable contra la ontologia fijada.
- Auditoria de cobertura curricular: al clasificar lotes de ejercicios con la ontologia 0.31.0, un equipo docente puede contrastar que estandares K-6 estan representados y cuales quedan fuera, usando el Coverage Explorer como referencia de alcance.
- Preetiquetado en pipelines de anotacion humana: las etiquetas del modelo sirven como primera pasada que un revisor humano valida, reduciendo el coste de clasificacion manual de imagenes de ejercicios.
- Control de calidad de contenido editorial: integrado en un flujo de publicacion, el modelo puede marcar ejercicios cuyas etiquetas declaradas no coinciden con las predichas, detectando desalineaciones entre metadatos y contenido.
- Investigacion en clasificacion multimodal con vocabularios cerrados: el contrato de inferencia reproducible (plantilla, prompt, esquema y versiones fijadas) permite replicar experimentos y medir el efecto de la cuantizacion Q4_K_M frente al adaptador en NF4.
- Despliegue local en servidor llama.cpp: gracias al formato GGUF y al par de ficheros incluido, el modelo puede servirse en una maquina con GPU mediante `llama-server` con offload completo, sin depender de infraestructura en la nube.
- Generacion de datos de evaluacion: las predicciones etiquetadas pueden usarse para construir cohortes de diagnostico y comparar configuraciones de precision y serving, como ya se hizo con el cohorte de 64 imagenes.

## Benchmarks y rendimiento

Los datos disponibles son mediciones diagnosticas del propio autor sobre el mismo cohorte de 64 imagenes originales y etiquetas gold, usado para seleccion de checkpoint y no como test ciego nuevo.

| Configuracion | Coincidencia exacta de conjunto |
|---|---:|
| Base NF4 mas adaptador (runtime de entrenamiento) | 47/64 |
| Este GGUF Q4_K_M (llama.cpp, esquema ordenado) | 43/64 |

El run GGUF midio 95,38% de micro F1 por etiqueta y 0/64 salidas invalidas. El resultado separado de 306/414 en la evaluacion final pertenece unicamente a la configuracion NF4 mas adaptador; esta exportacion GGUF no ha sido puntuada sobre ese cohorte final. Las diferencias entre configuraciones incluyen precision, conversion, serving y mecanica de restriccion JSON, por lo que no aislan la perdida por cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 34,0 GB en total; el modelo de lenguaje en Q4_K_M mas el proyector de vision en BF16 requieren espacio suficiente para ambos ficheros, con offload completo a GPU en la configuracion medida.
- GPU recomendadas: la ruta medida usa offload completo de capas a GPU, lo que en la practica exige GPUs de datacenter o workstation con memoria suficiente para alojar el par de ficheros; no se especifican modelos concretos en la documentacion.
- Ajuste en GPU de consumo: no confirmado; el tamano del repo y el requisito de mantener el proyector en BF16 hacen inviable un ajuste comodo en GPUs de consumo de gama media, y no se documenta una variante mas agresiva de cuantizacion.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--jinja`, `--chat-template-file`, `--ctx-size 4096`, `--batch-size 4096`, `--ubatch-size 4096`, `--parallel 1`, `--n-gpu-layers all` y `--fit off`. El repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles; la documentacion solo describe la configuracion de la ruta de peticion unica medida (contexto 4.096, microbatch 4.096, greedy, salida maxima 512 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EduGraph-Classifier-Qwen3.8-27B-GGUF | 26.895.998.464 | 4.096 tokens (ruta medida) | Clasificacion multimodal con ontologia cerrada | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | no disponible en la informacion | no disponible | Modelo multimodal generalista | Apache 2.0 (checkpoint upstream) | Hugging Face |
| Adaptador NF4 mas base (configuracion de entrenamiento) | mismo base | no disponible | Misma tarea, mayor precision | Apache 2.0 | No distribuido como GGUF en este repo |

La comparacion con alternativas de la misma categoria (clasificadores multimodales con vocabulario cerrado) no esta disponible en la informacion proporcionada. El unico contraste documentado es frente al checkpoint base y frente a la configuracion NF4 del propio adaptador.

## Limitaciones y advertencias

- El cohorte de evaluacion de 64 imagenes es diagnostico y se uso para seleccion de checkpoint, no es un test ciego nuevo; el resultado de 306/414 corresponde solo a la configuracion NF4 y no a este GGUF.
- El GGUF obtiene 43/64 frente a 47/64 del NF4, cuatro casos menos (6,25 puntos porcentuales); no se ejecuto un diagnostico BF16 independiente comparable, por lo que no se aisla la perdida por cuantizacion.
- 147 de 403 etiquetas de entrenamiento estan ausentes de la validacion oficial, y 224 imagenes de validacion oficial reutilizan bytes de una evaluacion inspeccionada previamente; este solapamiento cubre seleccion y validacion final.
- El modelo devuelve solo etiquetas explicitas: no deben tratarse las relaciones `integrates` de la ontologia ni los ancestros derivados como predicciones del modelo. Verificar las etiquetas contra la version fijada de la ontologia antes de usarlas aguas abajo.
- El orden de las propiedades `areas`, `scopes`, `abilities` en el esquema JSON enviado en tiempo de peticion es esencial para reproducir el resultado medido; un orden distinto puede alterar la salida.
- Ambito curricular limitado a Common Core State Standards for Mathematics K-6 segun la ontologia 0.31.0; no cubre otros niveles, asignaturas ni sistemas curriculares.
- Entrenamiento y evaluacion con imagenes sinteticas de tareas educativas; el comportamiento sobre imagenes reales de aula o escaneos de baja calidad no esta documentado.
- Riesgo de alucinacion de etiquetas no evaluado explicitamente; la validacion se limita a la coincidencia de conjunto y a la ausencia de salidas invalidas frente al esquema cerrado.
- Sesgos conocidos no documentados en la informacion disponible.
- Licencia Apache 2.0 en los pesos ajustados y convertidos, con el texto de licencia exacto del checkpoint upstream e incluyendo el aviso de copyright de Alibaba Cloud; el dataset y la ontologia tienen titularidad y terminos propios separados.
- El repositorio distribuye dos ficheros GGUF que forman un par y deben usarse juntos; usar solo el modelo de lenguaje sin el proyector de vision invalida el caso de uso multimodal.
- La plantilla de chat desactiva el modo de razonamiento; no es adecuado como asistente conversacional general ni para tareas de razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christian-bick/EduGraph-Classifier-Qwen3.8-27B-GGUF
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint upstream fijado: https://huggingface.co/Qwen/Qwen3.8-27B/blob/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/christian-bick/edugraph-exercises
- Coverage Explorer: https://coverage.edugraph.io
- Registro inmutable de benchmark: https://github.com/christian-bick/edugraph-classify/blob/7d942c7fc09a020704c9ffeae436e654cd1f4ea6/docs/RUNPOD-GGUF-K6-20261025.md
- Codigo del constructor de peticiones: https://github.com/christian-bick/edugraph-classify/blob/7c9db04e3bc3cf9b018bf8912bac82ddc680c29e/src/edugraph_classify/inference_benchmark.py
