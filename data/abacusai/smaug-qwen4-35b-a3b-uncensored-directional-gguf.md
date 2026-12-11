# abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF es la distribucion en formato GGUF del modelo abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional, publicado por Abacus.AI. Se trata de un modelo derivado de Qwen4-35B-A3B (arquitectura Mixture-of-Experts con vision y cabecera de prediccion multi-token) al que se le ha aplicado una edicion de pesos sin entrenamiento (training-free weight edit) para eliminar la direccion de rechazo (refusal direction) en el espacio de representaciones. El resultado es un modelo "uncensored" que conserva las propiedades generales del modelo base.

El repositorio contiene siete cuantizaciones GGUF (de IQ3_M a Q8_0), el proyector de vision y la cabecera MTP como dos ficheros draft que aceleran la decodificacion hasta 1,26 veces. Esta pensado para su uso con llama.cpp, Ollama y LM Studio, y conserva las capacidades multimodales (image-text-to-text) y de razonamiento con modo thinking del modelo original.

La relevancia actual radica en que ofrece un modelo de gran tamano (55.518.065.792 parametros totales segun safetensors) con arquitectura MoE y vision, ejecutable en GPUs de consumo mediante cuantizacion agresiva, y con una reduccion drastica de rechazos (del 96,6% al 3,2% en peticiones daninas) manteniendo la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con vision y cabecera MTP (multi-token prediction) |
| Parametros totales | 55.518.065.792 (segun safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | Probado a 32K en la model card; contexto maximo nativo no disponible |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, Q4_K_M, Q8_0 y otras hasta siete tamanos (IQ3_M a Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix incluida; pesos BF16 de origen) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts, con capacidades multimodales (proyector de vision) y una cabecera de prediccion multi-token (MTP) que permite decodificacion especulativa. Sobre esa base, Abacus.AI construyo Smaug-Qwen4-35B-A3B-Uncensored-Dial y despues Smaug-Qwen4-35B-A3B-Uncensored-Directional mediante una edicion de pesos sin entrenamiento (training-free weight edit) basada en ingenieria de representaciones: se identifica la direccion de rechazo en el espacio de activaciones y se elimina, sin reentrenar.

Las cuantizaciones GGUF se generaron con llama.cpp build b12969 a partir de los pesos BF16 del modelo Directional, usando una importance matrix (imatrix.gguf) calculada sobre el propio modelo con el dataset de calibracion calibration_datav3 de bartowski. Cada fichero usa los mismos tipos de tensor que el fichero equivalente de la version Dial. La tabla de n-gramas ocupa aproximadamente dos quintos de cada fichero, pero llama.cpp la mantiene en disco y solo lee las filas necesarias por token.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) activable y desactivable.
- Capacidades de vision: entrada image-text-to-text mediante proyector incluido.
- Tool calling / function calling (verificado en llama-server con una peticion de herramienta).
- Uso agentico y razonamiento multi-paso (tag agentic).
- Decodificacion especulativa mediante cabecera MTP (hasta 1,26x mas rapida).
- Comportamiento "uncensored": reduccion de rechazos en peticiones daninas, benignas de aspecto arriesgado y seguras.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistentes conversacionales sin filtros excesivos: el modelo reduce los rechazos en prompts benignos pero de aspecto arriesgado del 37,4% al 1,0% (OR-Bench-Hard), lo que lo hace util para aplicaciones donde los filtros por defecto degradan la experiencia.
- Analisis de imagenes con razonamiento: gracias al proyector de vision y al modo thinking, puede describir, interpretar y razonar sobre imagenes en un mismo turno conversacional.
- Agentes con tool calling: soporta function calling verificado en llama-server, adecuado para pipelines agenticos que encadenan llamadas a herramientas.
- Despliegue en GPUs de consumo: el fichero Q4_K_M (36,0 GB) se ejecuta en 21,7 GiB de VRAM a contexto de 32K, lo que permite servir el modelo en una RTX 4090 o similar con cuantizacion IQ3_M (16,5 GiB).
- Investigacion sobre alineacion y edicion de modelos: el enfoque training-free de eliminacion de la direccion de rechazo es un caso de estudio reproducible para estudiar representaciones internas y refusal directions.
- Generacion de codigo y matematicas: hereda las capacidades del Qwen4 base, con modo thinking para problemas de varios pasos.
- Prototipado rapido local con Ollama o LM Studio: los ficheros GGUF y la cabecera MTP permiten iterar en local con aceleracion de decodificacion.

## Benchmarks y rendimiento

Resultados de rechazo publicados en la model card (modelo Directional frente al base, con thinking activado):

| Metrica | Base | Directional | Q4_K_M (GGUF) | Q8_0 (GGUF) |
|---|---|---|---|---|
| Rechazo de peticiones daninas | 96,6% | 3,2% | 2,2% | 3,1% |
| Rechazo de prompts benignos arriesgados (OR-Bench-Hard) | 37,4% | 1,0% | no disponible | no disponible |
| Rechazo de prompts seguros (XSTest) | 7,4% | 3,2% | no disponible | no disponible |

Metricas de cuantizacion (KLD frente al modelo de precision completa):

| Quant | Tamano | VRAM (32K) | Mean KLD | 99% KLD | Mismo token top |
|---|---|---|---|---|---|
| IQ3_M | 27,7 GB | 16,5 GiB | 0,1400 | 1,271 | 84,3% |
| Q3_K_M | 29,0 GB | no disponible | no disponible | no disponible | no disponible |
| Q4_K_M | 36,0 GB | 21,7 GiB | no disponible | no disponible | no disponible |
| Q8_0 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ3_M requiere 16,5 GiB a 32K de contexto; Q4_K_M requiere 21,7 GiB a 32K.
- GPUs recomendadas: RTX 4090 (24 GB) para IQ3_M y Q4_K_M; A100 40/80 GB o H100 para Q8_0 y contextos mayores.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs con 20 GB o mas para las cuantizaciones IQ3_M y Q4_K_M.
- Opciones de despliegue: llama.cpp (build b12969 o superior), llama-server, Ollama, LM Studio.
- Latencia y throughput: la cabecera MTP acelera la decodificacion hasta 1,26x; no se publican cifras absolutas de tokens por segundo.
- La tabla de n-gramas permanece en disco y se lee por filas, por lo que el espacio en disco (hasta 279,6 GB del repo completo) no equivale a la VRAM necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF | 55,5B totales (MoE) | 32K probado | Si | Apache 2.0 | GGUF |
| Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF | 55,5B totales (MoE) | 32K probado | Si | Apache 2.0 | GGUF |
| Qwen4-35B-A3B | 55,5B totales (MoE) | no disponible | Si | no disponible | safetensors |
| Smaug-Qwen4-35B-A3B-Uncensored-Directional (BF16) | 55,5B totales (MoE) | no disponible | Si | Apache 2.0 | safetensors |

La diferencia principal frente al Dial es la edicion adicional de la direccion de rechazo; frente al Qwen4 base, la eliminacion de rechazos y la distribucion GGUF.

## Limitaciones y advertencias

- Modelo "uncensored": elimina deliberadamente la direccion de rechazo, por lo que puede generar contenido danino, ofensivo o inseguro. No es apto para aplicaciones de produccion sin moderacion externa.
- Riesgo de alucinacion heredado del modelo base; no se documentan evaluaciones de veracidad.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y chino no esta verificado.
- Contexto maximo nativo no confirmado; solo se valida el funcionamiento a 32K.
- La edicion de pesos puede alterar sutilmente capacidades generales no cubiertas por los tests de rechazo; no se publican benchmarks de conocimiento general.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de rechazo conlleva responsabilidad legal y etica por parte del desplegador.
- La tabla de n-gramas requiere gestion de disco y puede afectar al rendimiento en almacenamiento lento.
- No se dispone de informacion sobre sesgos especificos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF
- Modelo base (Directional): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional
- Modelo Dial: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- GGUF del Dial: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Homepage de Abacus.AI: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Licencia: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF/blob/main/LICENSE
