# Eureka-COM/MistralMosaic-24B-Instruct-GGUF

## Resumen

MistralMosaic-24B-Instruct-GGUF es la distribucion en formato GGUF del modelo MistralMosaic-24B-Instruct, publicado por Eureka-COM. Se trata de una variante cuantizada del modelo base orientada a inferencia local y a despliegue con llama.cpp, que incorpora una innovacion arquitectonica denominada "memory mosaics" (tag `memory-mosaics`, `mistral-mosaic`) y que, segun la model card, requiere una bifurcacion parcheada de llama.cpp mantenida por el propio autor (Eureka-COM/llama.cpp-mosaic).

El modelo se presenta como un instruct conversacional de licencia Apache 2.0. Aunque la nomenclatura indica "24B", el recuento real de parametros en safetensors asciende a 31.145.308.800 (aproximadamente 31,1 mil millones), por lo que la etiqueta "24B" no coincide con el tamano efectivo del checkpoint. El repositorio GGUF ocupa 324,9 GB, lo que sugiere que contiene multiples niveles de cuantizacion, incluidos pesos de alta precision.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo recien publicado (creado el 4 de diciembre de 2026) sin descargas ni likes, con una model card marcada explicitamente como "work in progress". La informacion disponible es escasa y muchos campos tecnicos no estan documentados, por lo que esta ficha refleja unicamente lo verificable en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona "memory mosaics" / "mistral-mosaic" sin detallar la arquitectura) |
| Parametros totales | 31.145.308.800 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | multiples niveles GGUF (el repo incluye graficos de perplexity y velocidad por cuantizacion; no se listan los niveles concretos); incluye tag `imatrix` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los tags y la nomenclatura (`memory-mosaics`, `mistral-mosaic`) apuntan a una variante derivada de la familia Mistral con una modificacion propietaria denominada "memory mosaics", pero la model card no describe en que consiste dicha modificacion, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF o DPO.

El unico dato tecnico relevante es que el modelo requiere una version parcheada de llama.cpp (Eureka-COM/llama.cpp-mosaic) y que, para `llama-server`, es necesario usar el build `mosaic-b2` o posterior, ya que el build `mosaic-b1` aborta en el segundo mensaje de chat. Esto sugiere que la arquitectura introduce operaciones no soportadas por llama.cpp upstream, lo que es coherente con una modificacion estructural respecto a un transformer Mistral estandar. No se dispone de informacion sobre decodificacion especulativa, atencion lineal ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en modo instruct (tag `conversational`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que sugiere integracion con APIs de inferencia tipo OpenAI.
- Capacidad de razonamiento, codigo, matematicas o vision: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Despliegue local con llama.cpp: el formato GGUF y la disponibilidad de multiples cuantizaciones permiten ejecutar el modelo en estaciones de trabajo con GPU consumer o CPU, usando el fork Eureka-COM/llama.cpp-mosaic en build `mosaic-b2` o superior.
- Servicio de chat conversacional via `llama-server`: el tag `endpoints_compatible` y el soporte de `llama-server` permiten exponer el modelo como endpoint compatible con clientes tipo OpenAI para prototipos de asistentes.
- Evaluacion de la arquitectura "memory mosaics": investigadores interesados en comparar esta variante frente a Mistral estandar pueden usar los graficos de perplexity y velocidad incluidos en el repo para medir el coste de cuantizacion.
- Experimentacion con cuantizacion imatrix: el tag `imatrix` indica que se han generado cuantizaciones con matrices de importancia, utiles para estudiar la degradacion de perplexity a distintos niveles de compresion.
- Pruebas de integracion en pipelines de inferencia existentes: al ser Apache 2.0, puede integrarse en entornos de investigacion y productos internos sin restricciones de licencia copyleft.
- Base para fine-tuning o destilacion: el checkpoint en safetensors del modelo base permite partir de el para ajustes posteriores, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia dos graficos (`assets/quant_ppl.png` y `assets/quant_speed.png`) y un fichero `gguf_summary.json` con la relacion de perplexity frente a BF16 y una comprobacion de chat, pero no se proporcionan los valores numericos en el texto facilitado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 31,1 mil millones de parametros, una cuantizacion Q4_K_M requeriria aproximadamente 18-20 GB de VRAM solo para pesos, mas overhead de contexto y KV cache; Q8 rondaria los 33 GB. Estas cifras son estimaciones basadas en el recuento de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion. Por tamano, cabria esperar A100 40/80 GB, H100, o configuraciones multi-GPU consumer (2x RTX 4090 de 24 GB) para cuantizaciones altas.
- GPU consumer: probablemente viable en una RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores; no confirmado por el autor.
- Opciones de despliegue: llama.cpp parcheado (Eureka-COM/llama.cpp-mosaic, build `mosaic-b2` o posterior) para `llama-server`. No se menciona soporte de vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponible; el repo incluye un grafico de velocidad de generacion por cuantizacion, pero sin valores en el texto.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos, y la naturaleza propietaria de la modificacion "memory mosaics" impide establecer equivalencias fiables con alternativas de la misma categoria sin datos de benchmarks.

## Limitaciones y advertencias

- Model card incompleta: el autor la marca explicitamente como "work in progress"; faltan arquitectura, contexto, idiomas y datos de entrenamiento.
- Requiere un fork de llama.cpp: no funciona con llama.cpp upstream ni, previsiblemente, con otros motores estandar (vLLM, TGI, Ollama) sin soporte adicional.
- Bug conocido en `mosaic-b1`: el servidor aborta en el segundo mensaje de chat; es obligatorio usar `mosaic-b2` o posterior.
- Discrepancia de nomenclatura: el nombre indica "24B" pero el checkpoint real tiene 31,1 mil millones de parametros, lo que puede inducir a error en el calculo de requisitos de hardware.
- Sin adopcion verificable: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion ni de validacion independiente.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al no haber benchmarks ni evaluaciones publicas, no es posible cuantificarlos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el fork de llama.cpp deben verificarse por separado; el fork podria tener su propia licencia no indicada aqui.
- Idiomas: no declarados; no se puede asumir soporte multilingue.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Eureka-COM/MistralMosaic-24B-Instruct-GGUF
- Modelo base: https://huggingface.co/Eureka-COM/MistralMosaic-24B-Instruct
- Fork de llama.cpp requerido: https://github.com/Eureka-COM/llama.cpp-mosaic
