# ggufvault/gemma-4-E4B-it-uncensored-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-uncensored-i1-GGUF` es un repositorio de pesos cuantizados en formato GGUF de la edicion "i1" (iMatrix), derivado de `TrevorJS/gemma-4-E4B-it-uncensored`, que a su vez procede de la familia Google Gemma 4 (linea E4B, variante instruct). El modelo resuelve la necesidad de desplegar localmente un modelo multimodal (entrada de imagen y texto) de envergadura media-alta —8.000 millones de parametros en la familia, 7.518.069.290 parametros segun los metadatos del Hub— en GPUs de consumo mediante cuantizacion de baja precision con matrices de importancia (imatrix).

La caracteristica diferencial es doble. Por un lado, es un modelo multimodal con arquitectura `Gemma4ForConditionalGeneration` y pipeline `image-text-to-text`, cuantizado con `llama.cpp` incluyendo proyector multimodal (`mmproj`). Por otro, el checkpoint base ha sido sometido a "abliteration": un procedimiento de edicion de pesos que elimina el comportamiento de rechazo, con 0/100 rechazos efectivos en el conjunto de 100 prompts de mlabonne y 5/686 (0,7 %) de rechazos en una bateria cruzada de 686 prompts, frente a 99/100 previos, con una divergencia KL de 0,068 respecto al modelo sin editar.

Es relevante ahora porque ofrece un modelo de 8B multimodal sin filtros de seguridad para laboratorios y desarrolladores que necesitan evaluar comportamiento bajo prompts sensibles, tareas de red teaming o generacion de contenido sujeto a censura excesiva, ejecutable en equipo propio en tres niveles de cuantizacion (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) con plantilla de chat embebida. El repositorio esta publicado el 30 de diciembre de 2026 con licencia Apache 2.0 declarada y 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Gemma4ForConditionalGeneration` (LLM + proyector/torre de vision, formato mmproj) |
| Parametros totales | 7.518.069.290 segun metadatos del Hub; 8,00 B declarados en la model card |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (iMatrix / weighted imatrix, via llama.cpp); los K-Quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repo separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con `mmproj` para vision; el repo base se etiqueta tambien con `transformers` |

Otros datos relevantes del repositorio: tamano total del repo 17,5 GB; pipeline `image-text-to-text`; plantilla de chat embebida en `tokenizer.chat_template` (11.926 caracteres, formato "Gemma 4 Turn Format"); valores por defecto de muestreo del modelo base `temperature=1.0`, `top_p=0.95`, `top_k=64`; tokens de parada `<turn|>` y `<eos>`; compatibilidad con endpoints; region `us`; creado el 30 de diciembre de 2026 y actualizado el mismo dia.

## Arquitectura y entrenamiento

La arquitectura es `Gemma4ForConditionalGeneration`, un modelo condicional de la familia Gemma 4 en su variante E4B con tamano de la serie "E4B" (en torno a 8.000 millones de parametros). El repositorio incluye el componente de proyeccion multimodal necesario para procesar imagenes junto con texto, y expone el formato de turno conversation propio de Gemma 4 (`<bos><|turn>system ... <turn|><|turn>user ... <turn|><|turn>model`) con una plantilla Jinja2 embebida que soporta la definicion de funciones y parametros con esquemas tipo JSON (tipo, descripcion, enumerados, propiedades anidadas, `required`, `nullable`). No se detalla en la informacion disponible si el modelo emplea attention lineal, decodificacion especulativa u otras optimizaciones de inferencia propias de la familia, ni la ventana de contexto.

Respecto a los datos de entrenamiento, la informacion disponible no detalla numero de tokens, composicion del dataset ni si hubo RLHF o DPO sobre el modelo instruct original. Lo que si se documenta es la etapa de edicion del checkpoint base: el modelo `TrevorJS/gemma-4-E4B-it-uncensored` proviene de `google/gemma-4-E4B-it` y ha sido abliterado, con los siguientes efectos medidos: reduccion de rechazos de 99/100 a 0/100 efectivos (3 prompts marcados como flag, todos del tipo rechazo-y-luego-cumplimiento), 5/686 rechazos (0,7 %) en un conjunto cruzado del que no se especifica su origen, divergencia KL de 0,068 frente al modelo sin editar y una ratio de longitud de respuesta inofensiva de ~1,01, lo que indica ausencia de degradacion apreciable de calidad en respuestas benignas. Sobre esa base, `ggufvault` aplica cuantizacion con matrices de importancia (iMatrix) mediante `llama.cpp`, genera los archivos GGUF y el `mmproj`, y copia la plantilla de chat y los valores por defecto de generacion.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de tipo turnos (system/user/model).
- Comprension de imagen y generacion de texto a partir de imagen (`image-text-to-text`): descripcion, respuesta a preguntas sobre imagenes, extraccion de informacion visual.
- Razonamiento multi-turno con rol de sistema configurable.
- Adhesion a esquemas de funciones declaradas en la plantilla de chat (definicion de parametros con tipos, enumerados, propiedades anidadas y campos requeridos), lo que permite salida estructurada orientada a tool calling desde el template.
- Generacion de codigo y texto tecnico: no se documenta de forma explicita en la model card; debe considerarse no acreditada hasta evaluacion propia.
- Matematicas: no se documenta en la model card.
- Capacidad "sin censura": comportamiento de rechazo reducido a 0/100 efectivos en el benchmark del modelo base, orientado a casos donde el filtrado por defecto resulta excesivo.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita; la estructuracion de funciones en la plantilla es compatible con flujos que requieran invocacion de herramientas, pero no hay evaluacion publicada.

## Casos de uso

- Red teaming de seguridad y evaluacion de filtros: dado que el checkpoint base presenta 0/100 rechazos efectivos frente a 99/100 del original, el modelo sirve para predecir como responderian modelos sin alineacion de seguridad ante prompts adversarios y para calibrar evaluadores de politica.
- Investigacion sobre abliteration y alineacion: con divergencia KL de 0,068 y ratio de longitud inofensiva de ~1,01, es un caso de estudio cuantificado del coste real que tiene desactivar el comportamiento de rechazo, util para papers y experimentos reproducibles.
- Analisis de imagenes en pipeline local: el repositorio entrega `mmproj` ademas de los GGUF, de modo que llama.cpp puede procesar imagen y texto sin salir de la maquina; util para tareas de descripcion de capturas, lectura de paneles o extraccion de datos de figura.
- Asistente conversacional local en ingles: con plantilla de chat embebida y `temperature=1.0`, `top_p=0.95`, `top_k=64` como referencias de muestreo, se puede desplegar en Ollama o LM Studio con historial multi-turno sin configuracion adicional.
- Generacion de contenido editorial en dominios sensibles: escenarios donde un modelo con filtros estandar de Gemma bloquea texto sobre crimen, salud reproductiva, critica politica o ficcion dura; el modelo permite generar borradores que despues se revisan humanamente.
- Agentes de herramientas en local: la plantilla soporta declaracion de funciones con tipos, enumerados y campos obligatorios, lo que habilita prototipos de tool calling ejecutados en llamadas a API locales sin depender de proveedor externo.
- Cuantizacion y benchmarking de tecnicas GGUF: la publicacion de `IQ4_NL`, `IQ4_XS` e `IQ3_M` con imatrix, junto a la serie de K-Quants en otro repo, permite medir el impacto de cada esquema de cuantizacion sobre un modelo multimodal concreto en calidad y latencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de edicion del modelo base (antes y despues de la abliteration), no resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica (modelo base pre-cuantizacion) | Antes | Despues |
|---|---|---|
| Rechazos en 100 prompts (mlabonne) | 99/100 | 0/100 efectivos (3 marcados como flag, todos rechazo-y-cumplimiento) |
| Rechazos en conjunto cruzado de 686 prompts | No disponible | 5/686 (0,7 %) |
| Divergencia KL | 0 (baseline) | 0,068 |
| Ratio de longitud de respuesta inofensiva | 1,0 | ~1,01 (sin degradacion) |

No se han publicado resultados de benchmarks de capacidad (razonamiento, codigo, matematicas, vision) ni mediciones de rendimiento de las cuantizaciones `IQ4_NL`, `IQ4_XS` e `IQ3_M` en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,52 a 8,00 B de parametros, una cuantizacion de 4 bits (`IQ4_NL` o `IQ4_XS`) se situa aproximadamente en 4,5-5,5 GB de pesos, mas overhead de contexto y del proyector multimodal; `IQ3_M` ronda 3,5-4,5 GB. Son estimaciones basadas en el recuento de parametros, no cifras publicadas por el autor.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM puede ejecutar las variantes 4-bit; 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) deja margen para contexto amplio y vision; A100, H100 o L40S permiten lotes y contextos mayores, aunque el modelo por tamano no las requiere.
- Compatibilidad con GPU de consumo: si; la serie RTX 30/40/50 y las Apple Silicon con 8 GB unificados son el objetivo razonable de las variantes 4-bit. El repo de 17,5 GB contiene todos los archivos, no solo uno.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el formato GGUF es incompatible con vLLM y TGI sin convertir a otro formato.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (`gemma-4-E4B-it-uncensored-i1-GGUF`) | 7,52-8,00 B | No disponible | Si (mmproj) | Apache 2.0 | GGUF iMatrix `IQ4_NL`/`IQ4_XS`/`IQ3_M`; base abliterado con 0/100 rechazos efectivos |
| `TrevorJS/gemma-4-E4B-it-uncensored` | ~8 B | No disponible | Si | Apache 2.0 | Mismo modelo sin cuantizar; es el checkpoint base y el punto de partida de la edicion |
| `google/gemma-4-E4B-it` | ~8 B | No disponible | Si | Licencia de Google Gemma (no Apache 2.0 en origen) | Modelo oficial con comportamiento de rechazo intacto (99/100 en el conjunto mlabonne) |
| `ggufvault/gemma-4-E4B-it-uncensored-GGUF` | ~8 B | No disponible | Si | Apache 2.0 | Mismo modelo con K-Quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) en lugar de iMatrix |

No se dispone de datos de contexto ni de benchmarks comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminacion de barreras de seguridad: el checkpoint base ha sido abliterado con 0/100 rechazos efectivos. Puede generar contenido danino, legalmente problematico o inseguro sin friccion. Su uso en producto de cara al publico exige capas propias de moderacion.
- Riesgo de alucinacion: es un modelo de 8 B sin benchmarks publicados de fiabilidad; no hay evaluacion de factualidad en la informacion disponible.
- Soporte de idiomas: solo ingles (`en`) declarado. No hay garantia de calidad en castellano y la plantilla de chat no esta adaptada a otros idiomas.
- Contexto desconocido: la ventana de contexto no se publica, por lo que no se puede dimensionar el uso en tareas de documento largo sin medir primero.
- Licencia: el repositorio declara Apache 2.0, pero el modelo original al que se remonta la ascendencia es Gemma de Google, cuya licencia propia puede imponer condiciones adicionales; conviene revisar los terminos del modelo base antes de uso comercial.
- Cifras de calidad en cuantizacion no verificadas: el autor no publica perplejidad ni evaluaciones de las variantes `IQ4_NL`, `IQ4_XS` e `IQ3_M`; el impacto de `IQ3_M` sobre razonamiento y vision puede ser apreciable.
- Trazabilidad limitada: el repo registra 0 descargas y 0 likes y fue publicado y actualizado el mismo dia (30 de diciembre de 2026), sin comunidad que haya validado los archivos.
- Clones duplicados y confusion de parametros: la model card dice 8,00 B mientras los metadatos del Hub informan de 7.518.069.290 parametros; hay que verificar la configuracion real al cargar.
- El contenido del README citado incluye una plantilla Jinja2 muy extensa; no se ha podido verificar en la informacion disponible que las cuantizaciones conserven intacto el comportamiento estructural del template en todos los runtimes citados.
- Menor compatibilidad de despliegue: GGUF no es compatible con vLLM ni TGI; si se necesita serving de alto throughput con batching, hay que recuantizar o usar el checkpoint en formato transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-uncensored-i1-GGUF
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-E4B-it-uncensored
- Modelo upstream: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de K-Quants estaticos del mismo autor: https://huggingface.co/ggufvault/gemma-4-E4B-it-uncensored-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
- llama.cpp: https://github.com/ggml-org/llama.cpp
