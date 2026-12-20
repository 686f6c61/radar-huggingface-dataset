# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, realizada por el usuario Honkware con la herramienta BlockQuant. Se trata de un modelo de tipo mixture-of-experts (MoE) con aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos por token, segun indica su nomenclatura "95B-A7B". El modelo base ha sido sometido a tecnicas de abliteration y desbloqueo de contenido ("uncensored"), y conserva capacidad de vision (pipeline image-text-to-text).

La relevancia de esta version concreta radica en que comprime el modelo base a 4,12 bits por peso, reduciendo el tamano del repositorio a 53,3 GB y el requisito de VRAM a unos 48,1 GiB, lo que permite ejecutar un modelo de ~95B en configuraciones de una o dos GPU de gama alta (por ejemplo, dos RTX 4090 o una A100/H100 de 80 GB) mediante ExLlamaV3, TabbyAPI o text-generation-webui. La cuantizacion reporta una perdida mediana de KL de 0,0047 frente al modelo sin cuantizar, un valor muy bajo que sugiere una degradacion minima de calidad.

El modelo esta publicado bajo la licencia mistral-5-ecosystem-open-weight-license y hereda las condiciones y avisos de seguridad del modelo base, ya que la cuantizacion no anade restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, con torre de vision y drafter MTP; detalles exactos de capas y dimensiones no disponibles |
| Parametros totales | Aproximadamente 95.000 millones (nomenclatura 95B); metadatos del Hub: 26.614.635.231 parametros en los pesos cuantizados |
| Parametros activos | Aproximadamente 7.000 millones (nomenclatura A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) a 4,12 bpw; codebook mul1, head bits 5, torre de vision a 6 bits, drafter MTP a 3 bits, out-scales auto; calibracion con 250 filas x 2048 columnas; ExLlamaV3 1.7.4 |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo base) |
| Formato de pesos | safetensors en formato EXL3 (exllamav3) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura mixture-of-experts con aproximadamente 95B de parametros totales y ~7B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 7B pese a la capacidad total de 95B. Incluye una torre de vision (pipeline image-text-to-text) y un drafter MTP (multi-token prediction), que en la cuantizacion se mantiene a 3 bits mientras la torre de vision se cuantiza a 6 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion destacable de esta publicacion es la cuantizacion EXL3 realizada con BlockQuant: un esquema de cuantizacion por bloques con codebook compartido (mul1) que alcanza 4,12 bits por peso con una perdida mediana de KL de 0,0047 respecto al modelo original. El autor publica ademas una coleccion de versiones hermanas a distintos anchos de bits (1,60, 2,12, 2,60, 3,12 y 3,60 bpw) con sus respectivas metricas de KL, lo que permite escoger el compromiso tamano/calidad. El modelo base incorpora tecnicas de abliteration y desbloqueo de contenido, orientadas a reducir los rechazos del modelo en dominios sensibles.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo y matematicas: capacidades esperables en un modelo de esta familia, aunque no se publican evaluaciones especificas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Modo "uncensored" / abliterated: el modelo base ha sido modificado para reducir rechazos en contenido sensible.
- Prediccion multi-token (MTP drafter): incluido en el paquete de cuantizacion a 3 bits, pensado para decodificacion especulativa en ExLlamaV3.
- Capacidades de vision: torre de vision cuantizada a 6 bits.

## Casos de uso

- Analisis de imagenes en local con privacidad: el modelo acepta entradas de imagen y texto, por lo que puede usarse para describir, clasificar o extraer informacion de capturas, documentos escaneados o fotografias sin enviar datos a servicios en la nube, ejecutandose en dos GPU de 24 GB o una de 80 GB.
- Atencion al cliente automatizada: al ser un MoE con ~7B parametros activos, ofrece un coste por token bajo para conversaciones multi-turno; su condicion de "uncensored" puede ser util en dominios donde los filtros estandar generan falsos rechazos, aunque exige supervision adicional.
- Generacion y revision de codigo en pipelines internos: puede integrarse como servidor compatible con OpenAI mediante TabbyAPI para autocompletado, revision de parches o generacion de tests, aprovechando el bajo coste de inferencia del MoE.
- Asistente de investigacion sobre documentacion tecnica con imagenes: combinando vision y texto, puede resumir diagramas de arquitectura, tablas escaneadas o figuras de papers y responder preguntas sobre ellos.
- Despliegue en entornos con VRAM limitada: las versiones hermanas de 2,12 bpw (26,1 GiB) o 2,60 bpw (31,4 GiB) permiten ejecutar el modelo en una sola RTX 4090 o en dos GPU de 16 GB, a cambio de mayor perdida de KL (0,0585 y 0,0253 respectivamente).
- Experimentacion en investigacion sobre abliteration y cuantizacion: el repositorio ofrece una curva completa de bpw frente a KL, util para estudiar el impacto de la cuantizacion en modelos MoE de gran tamano.
- Generacion de contenido creativo sin restricciones: el caracter uncensored del modelo base lo hace adecuado para ficcion, guiones o roleplay donde los modelos alineados suelen rechazar peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es la perdida mediana de KL frente al modelo sin cuantizar, que se muestra en la tabla siguiente junto con las versiones hermanas:

| BPW | Tamano | VRAM | KL mediana |
|---|---:|---:|---:|
| 1,60 (SCT) | 23,2 GB | 20,1 GiB | 0,3011 |
| 2,12 | 29,7 GB | 26,1 GiB | 0,0585 |
| 2,60 | 35,4 GB | 31,4 GiB | 0,0253 |
| 3,12 | 41,5 GB | 37,1 GiB | 0,0134 |
| 3,60 | 47,2 GB | 42,4 GiB | 0,0080 |
| 4,12 (esta) | 53,3 GB | 48,1 GiB | 0,0047 |

## Requisitos de hardware

- VRAM estimada para inferencia: 48,1 GiB para esta version de 4,12 bpw (53,3 GB en disco). Las versiones hermanas requieren 20,1 GiB (1,60 bpw), 26,1 GiB (2,12 bpw), 31,4 GiB (2,60 bpw), 37,1 GiB (3,12 bpw) y 42,4 GiB (3,60 bpw).
- GPU recomendadas: una A100 o H100 de 80 GB permite cargar la version de 4,12 bpw con margen para contexto; dos RTX 4090 (24 GB cada una) o dos RTX 3090 permiten las versiones de 2,12 a 3,12 bpw; una unica RTX 4090 puede ejecutar la version de 1,60 bpw (20,1 GiB) con poco margen.
- Cabe en consumer GPU: si, en RTX 4090/3090 mediante las versiones de menor bpw; la version de 4,12 bpw no cabe en una consumer GPU de 24 GB.
- Opciones de despliegue: ExLlamaV3 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI) y text-generation-webui (interfaz local con loader ExLlamaV3). No es compatible con llama.cpp, Ollama ni vLLM, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw | ~95B totales, ~7B activos | No disponible | KL 0,0047 frente al base | mistral-5-ecosystem-open-weight-license | Hugging Face, formato EXL3 |
| NemoChonk-Nano-95B-A7B-Uncensored (base) | ~95B totales, ~7B activos | No disponible | Referencia (sin cuantizar) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Versiones EXL3 hermanas (1,60-3,60 bpw) | ~95B totales, ~7B activos | No disponible | KL de 0,3011 a 0,0080 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato EXL3 |
| Otros modelos MoE de ~100B con ~7B activos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el proceso de abliteration puede alterar el comportamiento del modelo en dominios sensibles y no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de vision o razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso que deben consultarse en el repositorio del modelo base antes de un uso comercial; la cuantizacion no anade restricciones pero tampoco las elimina.
- Caveat de produccion: el formato EXL3 solo es compatible con ExLlamaV3, TabbyAPI y text-generation-webui; no funciona con llama.cpp, Ollama ni vLLM, lo que limita la portabilidad del despliegue.
- El modelo base es "uncensored" y "abliterated": no incorpora los filtros de seguridad habituales, por lo que requiere moderacion externa en aplicaciones expuestas a usuarios finales.
- La cuantizacion a 4,12 bpw introduce una perdida mediana de KL de 0,0047; aunque es baja, no es nula y puede afectar a tareas sensibles a la precision.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
