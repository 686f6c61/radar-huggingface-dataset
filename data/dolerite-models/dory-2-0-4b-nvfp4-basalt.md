# Dolerite-Models/Dory-2.0-4B-NVFP4-Basalt

## Resumen

Dory 2.0 4B NVFP4 Basalt es una reempaquetación en un único fichero del modelo NVIDIA-Nemotron-Labs-Dory 2.0 4B en cuantización NVFP4, publicada por Dolerite-Models para su motor de inferencia Dolerite, un fork de Basalt orientado a GPUs NVIDIA Blackwell. El modelo original lo desarrolla y entrena NVIDIA; esta variante solo cambia el formato de pesos, manteniendo los valores cuantizados sin redondeo adicional.

El modelo es un transformer de 4.000 millones de parámetros con una peculiaridad arquitectónica: sus capas intermedias se ejecutan entre 1 y 4 veces por cada token generado, de modo que más bucles implican mayor coste por token y, segun las pruebas de NVIDIA, mejores respuestas. Esta variante viene en un único fichero de 3,53 GB (3,28 GiB) con SHA-256 `4a8afb77790d7e8e75b19bc797e0b20e9e5165ee56a4effdaca2a1ebca0ea31f`.

Su relevancia práctica reside en el rendimiento y la huella de memoria: en una RTX 5090 alcanza 446 tokens/s escribiendo con 1 bucle y 233 tokens/s con 4, con un contexto configurable hasta 32.768 tokens. El coste de esta eficiencia es la dependencia total de un motor específico (Dolerite), sin soporte de Basalt estándar ni de vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas intermedias repetidas (looping) de 1 a 4 veces por token |
| Parametros totales | 4B (4.000 millones) |
| Parametros activos | no disponible (no es MoE; el bucle no cambia el número de parámetros) |
| Longitud de contexto | Hasta 32.768 tokens (`--max-context 32768`) |
| Tipos de cuantizacion | NVFP4 (formato nativo del fichero `.basalt`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW License Agreement 1.1 (`other` / `openmdw-1.1`) |
| Formato de pesos | Un unico fichero `Dory-2.0-4B-NVFP4.basalt` (3,53 GB) |
| Modelo base | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4`, revision `4372c0487ff53c11668c3bffafb5832121974767` |
| Motor de inferencia | Dolerite (fork de Basalt), build desde fuente en rama `dev` |
| APIs expuestas | OpenAI-compatible y Anthropic-compatible |
| Tamano del repo | 3,5 GB |

## Arquitectura y entrenamiento

Dory 2.0 es un transformer de 4B parámetros cuyo rasgo distintivo es la ejecución reiterada de sus capas intermedias: para cada token, el modelo puede recorrer ese bloque de capas entre 1 y 4 veces antes de emitir la salida. El número de bucles se controla en tiempo de inferencia con el parámetro `--loops` del servidor, de forma que un mismo modelo ofrece distintos puntos de la curva calidad/latencia: 1 bucle prioriza velocidad, 4 bucles prioriza calidad (según los benchmarks publicados por NVIDIA, no reproducidos aquí).

Los pesos se distribuyen ya cuantizados en NVFP4 por NVIDIA; Dolerite-Models no vuelve a redondear los valores, solo adapta el contenedor al formato `.basalt`. No se dispone en la información proporcionada de datos sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco hay detalle sobre innovaciones de atención o decodificación más allá del esquema de repetición de capas y del modo K/V de última vuelta de NVIDIA, que Dolerite no implementa.

## Capacidades

- Generación de texto en inglés, con modo de razonamiento ("thinking") accesible según la model card del autor.
- Tool calling / function calling a través de las APIs OpenAI-compatible y Anthropic-compatible del servidor.
- Control en tiempo de inferencia del número de bucles (1 a 4) para ajustar calidad frente a latencia.
- Contexto de hasta 32.768 tokens configurable con `--max-context`.
- Ejecución en una única GPU NVIDIA Blackwell.
- Sin capacidades de visión, audio ni multimodalidad (modelo de texto).
- Multilingüismo no confirmado: NVIDIA solo declara inglés como idioma soportado.

## Casos de uso

- Agencia de código asistido en local: el modelo expone tool calling y thinking a través de la API Anthropic-compatible, de modo que puede integrarse en editores o agentes que ya consumen ese protocolo, ejecutando todo en una sola tarjeta Blackwell.
- Atención al cliente en inglés con contexto medio: 32.768 tokens de ventana permiten mantener conversaciones multi-turno con historial extenso sin reentrenamiento, y los taquiones (233-446 tokens/s) hacen viable el streaming en tiempo real.
- Servidor de inferencia de bajo coste para pruebas en RTX 5090: un único fichero de 3,28 GiB y una sola GPU permiten prototipar pipelines generativos de investigación sin clúster ni inferencia distribuida.
- Evaluación experimental de esquemas de repetición de capas: el parámetro `--loops` convierte al modelo en un banco de pruebas controlado para medir el compromiso calidad/latencia (207,9 puntos porcentuales de caída de throughput entre 1 y 4 bucles en las cifras del autor).
- Generación de código y prosa en flujos internos de analistas: la prueba del autor promedia un prompt de código, uno de prosa y uno en portugués, lo que sugiere un uso razonable en generación asistida, aunque el idioma soportado oficialmente es el inglés.
- Herramienta de análisis de prompts largos: con 6.792 tokens/s leyendo a 2 bucles y 4.103 a 4, es apto para indexar o resumir documentos extensos en una sola pasada dentro de una pipeline interna.
- Base para experimentación sobre cuantización NVFP4: sirve como caso de estudio de conversión de pesos NVFP4 a formatos de motor alternativos, tal como hizo Dolerite-Models a partir del trabajo de indicozy para Basalt.

## Benchmarks y rendimiento

Prueba de calidad propia del autor (448 preguntas en diez conjuntos, media de 0 a 100):

| Bucles | Puntuación |
|---:|---:|
| 1 | 71.4 |
| 2 | 79.2 |
| 4 | 77.6 |

Rendimiento en una RTX 5090, tokens por segundo, una petición:

| Bucles | Escritura | Lectura de prompt |
|---:|---:|---:|
| 1 | 446 | 10.129 |
| 2 | 312 | 6.792 |
| 4 | 233 | 4.103 |

La puntuación de escritura es la media de un prompt de código, uno de prosa y uno en portugués. El propio autor advierte de que la muestra es pequeña y no muestra una diferencia real entre 2 y 4 bucles; remite a la página de NVIDIA para sus benchmarks publicados. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros en la información disponible.

## Requisitos de hardware

- VRAM: el fichero pesa 3,28 GiB, por lo que los pesos ocupan esa cantidad; la caché K/V añade consumo que crece con el número de bucles porque Dolerite no implementa el modo K/V de última vuelta de NVIDIA.
- GPU: probado exclusivamente en NVIDIA RTX 5090 sobre Linux x64. Sin verificación en A100, H100 u otras tarjetas.
- Cuantización NVFP4: requiere hardware NVIDIA Blackwell; no cabe o no es funcional en GPUs consumer anteriores por falta de soporte nativo NVFP4.
- Despliegue: exclusivamente con Dolerite compilado desde fuente (`git clone -b dev`, `cmake --workflow --preset release`, `bin/basalt serve Dory-2.0-4B-NVFP4.basalt --loops 2 --max-context 32768`).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles; ninguna versión publicada de Basalt ejecuta este fichero.
- Latencia y throughput: ver tabla de la sección anterior (446/312/233 tokens/s de escritura; 10.129/6.792/4.103 tokens/s de lectura).
- Sistema operativo: Linux x64 únicamente validado; sin resultados en otros sistemas.
- Contexto: hasta 32.768 tokens; por encima, no hay pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motores soportados |
|---|---|---|---|---|---|
| Dory-2.0-4B-NVFP4-Basalt (Dolerite-Models) | 4B | 32.768 | NVFP4 | OpenMDW 1.1 | Solo Dolerite (fork de Basalt) |
| NVIDIA-Nemotron-Labs-Dory 2.0 4B NVFP4 (original) | 4B | no disponible | NVFP4 | OpenMDW 1.1 | Stack de NVIDIA (según su model card) |
| Dory 2.0 4B sin cuantizar | 4B | no disponible | BF16/FP16 (no confirmado) | OpenMDW 1.1 | Sujetos al soporte del stack original |
| Modelos 4B genéricos (p. ej. Qwen, Llama) | ~4B | 32k-128k | GGUF, AWQ, GPTQ, NVFP4 | Licencias por determinar | vLLM, llama.cpp, Ollama, TGI |

La oferta de modelos comparables en cuantización NVFP4 con bucle de capas no figura en la información disponible; la comparación se limita a la variante original de NVIDIA y a la tipología general de modelos 4B.

## Limitaciones y advertencias

- Necesita exclusivamente Dolerite: ninguna versión publicada de Basalt ejecuta el fichero, y ni NVIDIA ni los autores originales de Basalt lo soportan.
- Solo texto y una tarjeta; NVIDIA declara inglés como único idioma soportado. Las pruebas del autor incluyen un prompt en portugués, pero no como idioma oficial.
- La caché K/V crece con los bucles porque Dolerite no implementa el modo K/V de última vuelta de NVIDIA, lo que reduce la ventaja práctica de 4 bucles.
- Rendimiento validado únicamente en RTX 5090 con Linux x64; sin datos sobre otras GPU, otros sistemas o entornos virtualizados.
- El modelo base está escrito y cuantizado por NVIDIA; la ficha pública de esta variante fue redactada, según el propio autor, por un modelo de IA y no está revisada por una persona.
- El autor advierte de que su prueba de calidad es pequeña (448 preguntas) y que no muestra diferencia real entre 2 y 4 bucles; las cifras no deben tomarse como comparables a benchmarks estándar.
- Licencia OpenMDW 1.1: incluye condiciones de uso, atribución y compartición de derivados; conviene revisar el texto enlazado antes de un despliegue comercial (en particular, la generación de la salida por IA en el caso de esta variante).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin comunidad, sin incidencias documentadas y sin retroalimentación externa sobre calidad o estabilidad.
- Como cualquier modelo de texto, está expuesto a alucinaciones; no se ha publicado tasa de fallo ni evaluación de sesgo.
- El modelo base se creó y actualizó en 2027-01-01 según la metadata del repo; no hay historial de revisiones accesible.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Dolerite-Models/Dory-2.0-4B-NVFP4-Basalt
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Repositorio de Dolerite: https://github.com/TigreGotico/dolerite
- Requisitos de Dolerite: https://github.com/TigreGotico/dolerite#requirements
- Guia del modelo en Dolerite: https://github.com/TigreGotico/dolerite/blob/dev/docs/models/dory2.md
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Pull request de soporte de Dory en Basalt: https://github.com/jesdga95/basalt/pull/4612
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Fichero de licencia del repo: https://huggingface.co/Dolerite-Models/Dory-2.0-4B-NVFP4-Basalt/blob/main/LICENSE.OpenMDW-1.1
- Space con el identificador de Dolerite: https://huggingface.co/spaces/Dolerite-Models/README
