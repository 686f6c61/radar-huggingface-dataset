# mradermacher/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-i1-GGUF

## Resumen

Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, con ficheros imatrix, realizada por mradermacher sobre el modelo fengpeisheng1/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored. El modelo base es una fusion (merge) de tipo DARE-TIES con ajuste "uncensored" sobre una base de la familia Qwen3.5 de 9B parametros, segun indican el nombre del repositorio y los metadatos del Hub. El paquete proporciona unicamente pesos cuantizados para inferencia local, no el modelo original en precision completa.

El interes practico de este repositorio es que agrupa un amplio abanico de cuantizaciones (desde IQ1_S de 3,1 GB hasta formatos Q5/Q6 de mayor tamano) generadas con imatrix, lo que permite ejecutar un modelo de 9.197.093.888 parametros en hardware de consumo mediante llama.cpp y derivados. La model card indica ademas que se trata de un modelo con capacidad de vision, con ficheros mmproj disponibles en el repositorio estatico hermano.

La informacion publicada es escasa: no hay datos de licencia, contexto, composicion del entrenamiento ni benchmarks. Todo lo que sigue distingue explicitamente entre datos verificables del Hub y campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, segun nomenclatura) |
| Parametros totales | 9.197.093.888 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL (segun lista de la model card) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix/i1); el repositorio estatico ofrece quants adicionales y mmproj |

Otros datos del Hub: tamano del repositorio 114,7 GB, libreria transformers, tags gguf, imatrix, conversational, endpoints_compatible, region us. Creado y actualizado el 2026-12-31. Descargas y likes: 0 en el momento de la consulta.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base en los datos disponibles. El nombre del repositorio sugiere una fusion DARE-TIES (metodo de combinacion de pesos que poda y reconcilia tensores de varios modelos) seguida de un ajuste orientado a eliminar rechazos ("uncensored"), pero no hay model card del autor original que detalle el proceso, los modelos fusionados, el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: mradermacher genera cuantizaciones ponderadas con fichero imatrix (calibracion basada en importancia de pesos) para el modelo base, con version de cuantizacion 2 y conversion desde formato Hugging Face. La model card indica que es un modelo de vision y que los ficheros mmproj, si existen, residen en el repositorio estatico (sufijo -GGUF sin i1).

## Capacidades

- Generacion de texto conversacional en ingles (tag conversational).
- Capacidad de vision declarada en la model card, sujeta a disponibilidad de ficheros mmproj en el repositorio estatico.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema transformers/llama.cpp.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Comportamiento "uncensored": el nombre indica que se ha reducido el filtrado de rechazos, sin documentacion tecnica que lo respalde.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones IQ4_XS (5,5 GB) o Q4_K_S (5,6 GB) permiten ejecutar un modelo de 9B en GPU de 8 GB de VRAM con llama.cpp u Ollama, utiles para prototipado sin conexion.
- Analisis de documentos e imagenes en local: si se descarga el mmproj del repositorio estatico, el modelo puede procesar entradas visuales junto con texto en un flujo privado sin enviar datos a la nube.
- Generacion de texto creativo sin restricciones de rechazo: el ajuste uncensored encaja en tareas de escritura donde los filtros estandar interrumpen la generacion, siempre que el operador asuma la responsabilidad del contenido.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de veinte variantes de tamano y tipo, lo que permite medir el impacto de la cuantizacion (de IQ1_S a Q6_K) sobre la calidad en una misma tarea.
- Chat conversacional embebido en aplicaciones de escritorio: el tag conversational y el formato GGUF facilitan integrarlo con bindings de llama.cpp en herramientas locales.
- Investigacion sobre fusiones de modelos: util para estudiar el efecto de DARE-TIES y del ajuste uncensored frente al modelo base, comparando respuestas con las mismas cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1-4,7 GB con cuantizaciones IQ1/IQ2/IQ3, 5,5-5,6 GB con IQ4_XS/Q4_K_S, y por encima de 6-7 GB con Q5/Q6 (mas overhead de contexto KV).
- GPU recomendadas: cualquier GPU con 8 GB o mas para cuantizaciones Q4 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 solo si se busca alto throughput con lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_S o IQ4_XS; en 6 GB habria que bajar a IQ3 o IQ2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere uso con endpoints tipo TGI o similares.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (i1-GGUF) | 9,2B | no disponible | no disponible | GGUF imatrix | Fusion DARE-TIES uncensored, solo ingles |
| Repositorio estatico -GGUF de mradermacher | 9,2B | no disponible | no disponible | GGUF estatico | Mismo modelo base, quants sin imatrix y mmproj |
| Modelo base fengpeisheng1/...-Uncensored | 9,2B | no disponible | no disponible | safetensors (presumible) | Pesos originales sin cuantizar |
| Otros modelos Qwen de ~9B | ~9B | no disponible | no disponible | varios | No se dispone de datos verificados para comparar |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido; hay que consultar el repositorio del modelo base antes de desplegar.
- Solo ingles declarado: el rendimiento en castellano no esta garantizado ni documentado.
- El ajuste "uncensored" implica menor filtrado de contenido sensible; en produccion requiere politicas de moderacion propias.
- Las cuantizaciones IQ1/IQ2 y Q2_K tienen calidad muy degradada segun la propia model card ("for the desperate", "very low quality").
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones publicadas.
- La capacidad de vision depende de ficheros mmproj en el repositorio estatico; sin ellos, la entrada visual no funciona.
- Contexto desconocido: no se puede planificar el uso con conversaciones o documentos largos sin verificar la ventana real del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-i1-GGUF
- Repositorio GGUF estatico (quants adicionales y mmproj): https://huggingface.co/mradermacher/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-GGUF
- Modelo base: https://huggingface.co/fengpeisheng1/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored
- Guia de uso de GGUF de TheBloke (referencia citada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Lista de descargas del autor: https://hf.tst.eu/model#Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-i1-GGUF
