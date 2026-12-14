# anusoft/Hy-MT3-1.8B-4bit-mlx

## Resumen

Hy-MT3-1.8B-4bit-mlx es una conversión a formato MLX con cuantización de 4 bits del modelo de traducción multilingüe tencent/Hy-MT3-1.8B, publicada por el usuario anusoft. El modelo original lo desarrolla Tencent y está orientado a traducción automática entre inglés, chino y tailandés, además de otros idiomas. Esta versión no modifica los pesos más allá del cambio de formato y precisión: el objetivo es permitir la inferencia eficiente en hardware Apple Silicon mediante la librería mlx-lm.

La relevancia de esta ficha radica en que ofrece una alternativa ligera (aproximadamente 1 GB de pesos) para tareas de traducción en local, con un consumo de memoria medido de unos 1,4 GB y velocidades de entre 49 y 73 tokens por segundo en un Apple M1 Max. El modelo base emplea la arquitectura hunyuan_v1_dense, según la etiqueta del repositorio, y está publicado bajo licencia Apache-2.0.

No se dispone de información detallada sobre el entrenamiento del modelo original en la documentación proporcionada; la model card de esta conversión remite a la del modelo base para la lista completa de idiomas y los formatos de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (según etiqueta del repositorio) |
| Parametros totales | 1.8B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | multilingüe; en, zh, th confirmados en etiquetas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base emplea la arquitectura denominada hunyuan_v1_dense, un transformer denso de aproximadamente 1.800 millones de parámetros. Esta conversión concreta no aporta detalles sobre el proceso de entrenamiento del modelo original: no se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La única innovación técnica documentada en este repositorio es la conversión a MLX con cuantización de 4 bits, realizada mediante el comando `mlx_lm convert` con `--q-bits 4`. No se describen técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática multilingüe, con pares confirmados en→th, en→zh, th→en, zh→en, th→zh y zh→th.
- Generación de texto condicionada por plantilla de chat (chat template) para tareas de traducción.
- Salida controlada mediante instrucciones de prompt: la model card muestra un ejemplo en el que se pide únicamente el resultado traducido, sin explicaciones adicionales.
- Soporte de decodificación greedy y muestreo con temperatura configurable a través de mlx-lm.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de visión ni de audio.
- No se documenta un modo de razonamiento explícito (thinking mode).

## Casos de uso

- Traducción local en equipos Apple Silicon: el modelo se carga con mlx-lm y permite traducir texto entre inglés, chino y tailandés sin conexión a servicios externos, con un consumo medido de aproximadamente 1,4 GB de memoria.
- Traducción de documentación técnica en→zh: adecuado para equipos que necesitan versiones en chino de manuales o guías, con la ventaja de que el modelo acepta instrucciones para limitar la salida al texto traducido.
- Localización de contenido en tailandés: para productos o sitios web dirigidos al mercado tailandés, el modelo ofrece una calidad medida superior a la alternativa comparada en la model card (chrF 47,8 frente a 42,3 en en→th).
- Preprocesamiento de datos multilingües: traducción por lotes de corpus en inglés, chino o tailandés para construir datasets paralelos o normalizar textos antes de otras tareas de procesamiento.
- Asistentes de traducción en aplicaciones de escritorio para macOS: al ejecutarse sobre MLX, puede integrarse en herramientas nativas de Apple sin depender de GPU dedicadas.
- Traducción bidireccional en atención al cliente: para conversaciones entre usuarios tailandeses o chinos y agentes que operan en inglés, con la posibilidad de fijar temperatura 0 para respuestas deterministas.
- Evaluación y prototipado de sistemas de traducción: al ser una conversión ligera del modelo base, sirve para comparar calidades y latencias antes de desplegar versiones de mayor tamaño.

## Benchmarks y rendimiento

Los datos de la model card corresponden a chrF (sacrebleu, mayor es mejor) sobre 100 frases de google/wmt24pp, decodificación greedy, en un Apple M1 Max con mlx-lm 0.32.2 / mlx 0.32.5. La propia autora advierte que la muestra es pequeña y la métrica única, por lo que deben tratarse como indicativos.

| Direccion | translategemma-4b-it 4-bit (MLX) | Hy-MT3-1.8B-4bit-mlx |
|---|---|---|
| en→th | 42,3 | 47,8 |
| en→zh | 29,7 | 35,5 |
| th→en | 44,5 | 48,0 |
| zh→en | 44,8 | 48,6 |
| th→zh | 20,8 | 25,1 |
| zh→th | 37,7 | 41,4 |
| Memoria pico | ~2,6 GB | ~1,4 GB |
| Velocidad (equipo inactivo, 10 frases) | 25–32 tok/s | 49–73 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,4 GB en pico según la medición de la model card en Apple M1 Max.
- GPU recomendadas: hardware Apple Silicon (M1 Max medido); no se documentan pruebas en GPU NVIDIA.
- Cabe en GPUs de consumo: sí, en equipos Apple Silicon con memoria unificada; no se documenta compatibilidad con GPUs de consumo NVIDIA en esta conversión MLX.
- Opciones de despliegue: mlx-lm (librería indicada en la model card). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: 49–73 tok/s en Apple M1 Max con el equipo inactivo, según la medición de 10 frases.
- No se ha medido en iPhone ni iPad, según la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF en→th (medido) | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-4bit-mlx | 1.8B | no disponible | 47,8 | Apache-2.0 | MLX 4-bit |
| translategemma-4b-it 4-bit (MLX) | 4B | no disponible | 42,3 | no disponible | MLX 4-bit |
| tencent/Hy-MT3-1.8B (original) | 1.8B | no disponible | no disponible | Apache-2.0 | safetensors |

La comparación se limita a los datos aportados en la model card; no se dispone de información sobre otros modelos de traducción comparables.

## Limitaciones y advertencias

- La evaluación se basa en 100 frases y una única métrica automática (chrF), por lo que los resultados son indicativos y no concluyentes.
- No se documentan sesgos conocidos del modelo base ni del proceso de conversión.
- Riesgo de alucinación inherente a los modelos generativos; la model card recomienda instruir al modelo para que solo emita la traducción, lo que sugiere que puede añadir explicaciones si no se controla el prompt.
- La lista completa de idiomas soportados no se detalla en esta conversión; solo se confirman en, zh y th en las etiquetas.
- La longitud de contexto no está documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda consultar la model card del modelo base para condiciones adicionales.
- Esta conversión solo cambia el formato de pesos; cualquier limitación del modelo original se hereda.
- No se ha validado en dispositivos móviles Apple (iPhone, iPad).
- El recuento de parámetros figura como no verificado en la información del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anusoft/Hy-MT3-1.8B-4bit-mlx
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Dataset de evaluación: https://huggingface.co/datasets/google/wmt24pp
