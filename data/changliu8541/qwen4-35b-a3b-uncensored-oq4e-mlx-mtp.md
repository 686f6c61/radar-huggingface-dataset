# changliu8541/Qwen4-35B-A3B-Uncensored-oQ4e-MLX-MTP

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-MLX-MTP es una cuantizacion MLX de 35,22 GB del checkpoint BF16 OpenUncensored/Qwen4-35B-A3B-Uncensored, preparada por el usuario changliu8541 para Apple silicon. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35 mil millones de parametros totales y 3 mil millones activos, con capacidad de vision-lenguaje (pipeline image-text-to-text) y una capa nativa de prediccion multi-token (MTP) heredada del checkpoint original.

La relevancia de esta publicacion es doble: por un lado, ofrece una version cuantizada en 4 bits mixtos (esquema oQ4e, con proyecciones seleccionadas en 6 y 8 bits) que reduce el peso a 35,22 GB para ejecutarse en Macs con memoria unificada de 64 GiB; por otro, incorpora la capa MTP del modelo fuente, que actua como mecanismo de decodificacion especulativa sin necesidad de un modelo borrador externo. Segun las pruebas del autor en un M4 Max de 64 GiB, activar MTP con profundidad fija 1 eleva el throughput de 110,8 a 142,5 tokens/s en conversacion corta (un 28,6 % mas).

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en el runtime oMLX sobre Apple silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capa nativa de prediccion multi-token (MTP) y codificador de vision BF16 |
| Parametros totales | 35B (35 mil millones; el identificador indica 35B) |
| Parametros activos | 3B (el identificador indica A3B) |
| Longitud de contexto | No disponible (las pruebas del autor usan prompts de hasta 32.768 tokens) |
| Tipos de cuantizacion | oQ4e: 4 bits afin con grupo 64 por defecto, grupo 32 en la tabla de n-gramas, proyecciones seleccionadas en 6 u 8 bits; media efectiva de 4,797 bits por parametro del backbone de lenguaje y 4,958 bits en el modelo completo |
| Idiomas soportados | No disponible (las pruebas de perplejidad usan muestras en codigo, ingles y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, 35,22 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, un MoE de 35B parametros totales y 3B activos con capacidad vision-lenguaje. La cuantizacion se realizo con oMLX 0.8.6rc2 y MLX 0.32.5 mediante cuantizacion de nivel 4 mejorada (oQ4e), aplicando ponderacion por importancia con 1.024 secuencias de 512 tokens como calibracion. Cuatro de los 10.496 expertos enrutados no recibieron tokens de calibracion y usaron importancia uniforme; todos los expertos MTP si recibieron tokens. El repositorio incluye siete shards con el modelo de lenguaje, los embeddings de n-gramas, el codificador de vision en BF16 y la capa MTP del checkpoint fuente.

La innovacion tecnica destacable es la capa MTP nativa: 31 tensores del checkpoint fuente se reempaquetaron en 76 tensores MLX (510 MB) que reproducen byte a byte el original. Esta capa permite decodificacion especulativa donde el modelo objetivo verifica cada token propuesto, sin modelo borrador separado. La validacion de calidad de prediccion sobre 4.096 predicciones de siguiente token (codigo, ingles y japones) muestra una perplejidad de 9,365 frente a 9,320 en BF16 (+0,48 %) y una precision top-1 de 58,84 % frente a 59,33 %. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y generacion de codigo (las pruebas de perplejidad incluyen muestras de codigo).
- Capacidad vision-lenguaje: el modelo acepta entradas de imagen; en una prueba simple identifico correctamente un circulo rojo, un triangulo verde y un cuadrado azul.
- Decodificacion especulativa nativa mediante MTP, con aceptacion del 82,9 % de tokens borrador a profundidad fija 1 en las pruebas del autor.
- Soporte multilingue parcial: las pruebas incluyen ingles y japones, aunque no se publica la lista completa de idiomas.
- Modo thinking desactivable (las pruebas se realizaron con thinking off).
- No se menciona soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.

## Casos de uso

- Chat local en Apple silicon: el modelo cabe en un Mac con 64 GiB de memoria unificada y alcanza 142,5 tokens/s en conversacion corta con MTP activado, lo que lo hace adecuado para asistentes conversacionales locales sin conexion.
- Procesamiento de prompts largos de codigo: con 32.768 tokens de contexto en las pruebas y 116,7 tokens/s con MTP, puede usarse para analisis y generacion sobre bases de codigo extensas en un equipo de escritorio.
- Analisis de imagenes en local: el pipeline image-text-to-text y el codificador de vision BF16 permiten describir o clasificar imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Prototipado de aplicaciones de vision-lenguaje: desarrolladores que necesitan validar flujos multimodal en macOS pueden usar esta cuantizacion como checkpoint de trabajo antes de pasar a BF16 en servidor.
- Investigacion sobre decodificacion especulativa: la capa MTP nativa y los datos de benchmark publicados (benchmarks.json) permiten estudiar el impacto de la profundidad de borrador en throughput y aceptacion.
- Evaluacion de cuantizacion mixta: el informe de calibracion (oq_imatrix_report.json) y las metricas de perplejidad permiten comparar el esquema oQ4e frente a BF16 en tareas de prediccion de siguiente token.
- Despliegue de modelos sin censura para investigacion: el checkpoint base es una variante "uncensored", util para estudios sobre comportamiento de modelos y filtros de seguridad, siempre bajo la licencia Apache 2.0.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un Apple M4 Max (40 nucleos GPU, 64 GiB de memoria unificada), una peticion activa, vocabulario completo, temperatura 0, thinking off y 128 tokens generados por respuesta:

| Carga de trabajo | MTP off | Profundidad fija 1 | Memoria MLX pico con MTP |
|---|---:|---:|---:|
| Ocho prompts cortos, media de dos ensayos emparejados | 110,8 tok/s | 142,5 tok/s | 35,65 GB |
| Un prompt mixto de codigo de 32.768 tokens | 102,6 tok/s | 116,7 tok/s | 37,98 GB |

Datos adicionales: MTP incremento el throughput de decodificacion un 28,6 % en conversacion corta; las 16 respuestas con MTP coincidieron con el texto decodificado sin MTP. En una serie separada de tres ensayos, profundidad fija 1 obtuvo una mediana de 145,2 tokens/s con 82,9 % de aceptacion de tokens borrador; profundidad fija 2 obtuvo 140,9 tokens/s. En el prompt largo, el tiempo hasta el primer token fue de 24,34 s con MTP frente a 22,81 s sin MTP, y la respuesta completa de 128 tokens tardo 25,43 s frente a 24,05 s.

Calidad de prediccion (4.096 predicciones de siguiente token en codigo, ingles y japones):

| Metrica | BF16 | oQ4e | Diferencia |
|---|---:|---:|---:|
| Perplejidad | 9,320 | 9,365 | +0,48 % |
| Precision top-1 | 59,33 % | 58,84 % | -0,49 puntos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,65 GB pico con MTP en conversacion corta y 37,98 GB en un prompt de 32.768 tokens, segun las mediciones del autor. El repo pesa 35,22 GB.
- GPU recomendadas: Apple M4 Max con 64 GiB de memoria unificada (configuracion probada). No hay datos para otras GPU.
- Compatibilidad con GPU de consumo: el formato MLX esta orientado a Apple silicon; no se menciona soporte en GPU NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.8.5 con MLX 0.32.5 (runtime probado). El autor advierte que otros loaders pueden generar texto sin usar la capa MTP.
- Configuracion recomendada en oMLX: Lightning MTP activado, modo Fixed con 1 token borrador, DFlash, SpecPrefill y Trust Remote Code desactivados; en un Mac de 64 GiB, mantener expertos y embeddings de n-gramas en memoria y desactivar el offload de expertos y el offload PLE a SSD.
- Latencia y throughput: 142,5 tokens/s en conversacion corta con MTP (110,8 sin MTP) y 116,7 tokens/s en prompt largo de 32.768 tokens (102,6 sin MTP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4e-MLX-MTP | 35B totales / 3B activos | No disponible (pruebas con 32.768 tokens) | 142,5 tok/s en M4 Max con MTP; perplejidad 9,365 | Apache 2.0 | Hugging Face (formato MLX) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / 3B activos | No disponible | Perplejidad 9,320 en la misma muestra de 4.096 predicciones | No disponible en la informacion | Hugging Face (checkpoint fuente) |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored": puede generar contenido que otros modelos rechazan, lo que implica riesgos de seguridad y de cumplimiento en entornos de produccion.
- La muestra de evaluacion de calidad es pequena (4.096 predicciones en codigo, ingles y japones) y no establece la precision en otras tareas.
- Cuatro de los 10.496 expertos enrutados no recibieron tokens de calibracion y usaron importancia uniforme, lo que puede degradar su comportamiento.
- oMLX 0.8.5 reporto un centrado ambiguo de RMSNorm y dejo esos pesos sin cambios; Transformers tambien registro una advertencia de clase de configuracion.
- Otros loaders distintos de oMLX pueden no aprovechar la capa MTP, con la consiguiente perdida de throughput.
- El formato MLX limita el despliegue a Apple silicon; no hay soporte documentado para GPU NVIDIA o AMD.
- No se publica la lista de idiomas soportados ni la longitud de contexto oficial.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" del modelo puede requerir revisiones adicionales de contenido en produccion.
- El autor advierte que el throughput varia con la longitud del prompt, el muestreo y la carga del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-Uncensored-oQ4e-MLX-MTP
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision del checkpoint fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Runtime oMLX: https://github.com/jundot/omlx
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Datos de benchmark: https://huggingface.co/changliu8541/Qwen4-35B-A3B-Uncensored-oQ4e-MLX-MTP/blob/main/benchmarks.json
- Informe de calibracion: https://huggingface.co/changliu8541/Qwen4-35B-A3B-Uncensored-oQ4e-MLX-MTP/blob/main/oq_imatrix_report.json
- Licencia: https://huggingface.co/changliu8541/Qwen4-35B-A3B-Uncensored-oQ4e-MLX-MTP/blob/main/LICENSE
