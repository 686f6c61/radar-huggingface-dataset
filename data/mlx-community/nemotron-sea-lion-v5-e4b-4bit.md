# mlx-community/Nemotron-SEA-LION-v5-E4B-4bit

## Resumen

Nemotron-SEA-LION-v5-E4B-4bit es una cuantizacion de 4 bits en formato MLX del modelo aisingapore/Nemotron-SEA-LION-v5-E4B, desarrollado por AI Singapore y adaptado para inferencia local en Apple Silicon por la comunidad mlx-community. El modelo base emplea arquitectura Gemma4 con 8B parametros totales y 4B efectivos, y esta orientado a generacion de texto conversacional en lenguas del sudeste asiatico.

Su relevancia radica en que reduce el peso en disco a unos 3,91 GB (4,2 GB de repositorio) manteniendo una ventana de contexto de 64K tokens, lo que permite ejecutar un modelo multilingue de 8B en equipos con memoria unificada de Apple (M1-M4) sin GPU dedicada. La cuantizacion usa cuantizacion afina de 4 bits con group_size=64, generada con mlx-lm, e incluye checksums.sha256 y un registro de smoke test para verificacion.

La licencia MIT del modelo original se mantiene en esta conversion, lo que facilita su uso comercial y su integracion en aplicaciones locales de procesamiento de lenguaje para mercados de Indonesia, Malasia, Filipinas, Tailandia, Vietnam, Myanmar y Tamil, ademas de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4 (transformer; detalles de atencion no disponibles) |
| Parametros totales | 8B |
| Parametros activos | 4B efectivos (el modelo base se describe como 8B total / 4B efectivos) |
| Longitud de contexto | 64K tokens |
| Tipos de cuantizacion | 4-bit affine MLX, group_size=64 |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), ~3,91 GB en disco |

## Arquitectura y entrenamiento

El modelo base aisingapore/Nemotron-SEA-LION-v5-E4B emplea la arquitectura Gemma4 con 8B parametros totales y 4B efectivos, segun la model card de esta conversion. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion a MLX aplica cuantizacion afina de 4 bits con group_size=64 mediante mlx-lm, pensada para ejecucion en Apple Silicon. El repositorio incluye verificacion con checksums.sha256 y un registro de smoke test (mlx_smoke_test.txt) que documenta una generacion de 96 tokens a 11,560 tokens por segundo con un pico de memoria de 4,238 GB. La model card menciona etiquetas think en la salida del smoke test, lo que indica soporte de modo de razonamiento interno en el modelo base.

## Capacidades

- Generacion de texto conversacional multilingue en nueve idiomas: ingles, chino, birmano, indonesio, filipino, malayo, tamil, tailandes y vietnamita.
- Razonamiento con modo de pensamiento interno (etiquetas think observadas en el smoke test).
- Generacion de respuestas concisas y orientadas a tareas practicas, como se muestra en el ejemplo de consejos de gestion de flujo de caja para pymes indonesias.
- Capacidad de seguir instrucciones con restricciones de formato e idioma (el smoke test impone "concise Indonesian language").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en indonesio y malayo: el modelo puede gestionar conversaciones multi-turno en lenguas del sudeste asiatico con una ventana de 64K tokens, adecuada para historiales largos de soporte en comercio electronico y banca.
- Asistentes locales para pymes (UMKM): el ejemplo del smoke test muestra la generacion de consejos practicos de gestion financiera en indonesio; el tamano de 3,91 GB permite ejecutarlo en portatiles Apple sin conexion.
- Traduccion y adaptacion entre ingles, chino y lenguas del sudeste asiatico: el soporte de nueve idiomas permite tareas de traduccion y localizacion de contenidos para mercados regionales.
- Generacion de contenido en filipino, tamil, tailandes y vietnamita: util para redaccion de articulos, descripciones de producto y comunicaciones corporativas en mercados con menor cobertura de modelos grandes.
- Procesamiento de documentos largos en local: la ventana de 64K tokens permite resumir y extraer informacion de contratos o informes extensos sin enviar datos a la nube, relevante por privacidad.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que necesitan probar flujos conversacionales multilingues en M1-M4 pueden usar mlx-lm con una sola linea de comando, como muestra el quickstart de la model card.
- Educacion y tutoria en idiomas regionales: respuestas concisas y estructuradas en lenguas como birmano o tamil, con modo de razonamiento para explicar pasos intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento disponible es el del smoke test incluido en el repositorio: generacion de 96 tokens a 11,560 tokens por segundo con un pico de memoria de 4,238 GB, medido en el host de conversion Linux tras la cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 4,238 GB documentado en el smoke test; el peso en disco es de ~3,91 GB.
- GPU recomendadas: Apple Silicon M1-M4 (el repositorio esta etiquetado como apple-silicon y usa la libreria MLX, por lo que no esta pensado para GPU NVIDIA).
- Cabe en equipos consumer Apple con al menos 8 GB de memoria unificada, segun el pico de 4,238 GB observado.
- Opciones de despliegue: mlx-lm (libreria oficial del repositorio); vLLM, llama.cpp, Ollama y TGI no estan indicados en la informacion disponible para este formato MLX.
- Latencia y throughput: 11,560 tokens por segundo en generacion y 0,497 tokens por segundo en prefill (39 tokens de prompt), segun el smoke test.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La siguiente tabla recoge unicamente los datos estructurales disponibles del modelo y de su version base sin cuantizar:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| mlx-community/Nemotron-SEA-LION-v5-E4B-4bit | 8B totales / 4B efectivos | 64K | 4-bit MLX (group_size=64) | MIT | safetensors MLX |
| aisingapore/Nemotron-SEA-LION-v5-E4B | 8B totales / 4B efectivos | 64K | no cuantizado | MIT | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad de generacion respecto al modelo base sin cuantizar; no se han publicado evaluaciones comparativas en la informacion disponible.
- El modelo esta limitado a ejecucion en Apple Silicon mediante MLX; no es directamente desplegable en GPU NVIDIA con las herramientas habituales (vLLM, TGI) sin conversion adicional.
- El smoke test muestra un throughput de prefill bajo (0,497 tokens por segundo para 39 tokens de prompt), lo que puede afectar a la latencia en prompts largos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura idiomatica: aunque declara nueve idiomas, no se especifica el nivel de competencia por idioma ni el volumen de datos de entrenamiento para cada uno.
- La licencia MIT permite uso comercial, pero la conversion es una contribucion comunitaria no oficial de AI Singapore; conviene verificar la integridad de los pesos con checksums.sha256 antes de usarla en produccion.
- El recuento de parametros del repositorio figura como no verificado; el tamano de 8B/4B efectivos proviene de la model card y no de una inspeccion independiente de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Nemotron-SEA-LION-v5-E4B-4bit
- Modelo base: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B
- Perfil del contribuidor: https://huggingface.co/ridloabelian
- Coleccion de cuantizaciones locales y edge: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization
