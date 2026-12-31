# Eyesix/gpt-oss-120b-eoc-GGUF

## Resumen

Eyesix/gpt-oss-120b-eoc-GGUF es una cuantizacion GGUF de tercera generacion de la serie EoC (Eyesix) sobre el modelo open-weight `openai/gpt-oss-120b`. El objetivo de la serie EoC es reducir de forma agresiva la huella de memoria de modelos grandes para que resulten practicos en estaciones de trabajo o servidores con multiples GPU o mucha memoria unificada, manteniendo la capacidad funcional del modelo original.

El resultado es un unico archivo GGUF de 45,70 GB con una tasa efectiva de 3,130 bits por peso (bpw), lo que supone aproximadamente un 80,4 % de reduccion frente a los pesos en 16 bits del modelo base. La cuantizacion se ha generado a partir de los pesos oficiales de OpenAI en formato MXFP4 (obtenidos via `ggml-org/gpt-oss-120b-GGUF`), empleando `llama.cpp` con asignacion mixta de precision y calibracion.

El modelo base cuenta con 116.829.156.672 parametros segun los metadatos del Hub. Es relevante porque permite ejecutar localmente un modelo de escala ~120B con `llama.cpp` u Ollama en hardware que de otra forma quedaria muy lejos del alcance del modelo original, y se distribuye bajo licencia Apache-2.0. No obstante, se trata de un repositorio con cero descargas y cero likes en el momento de la ficha, sin documentacion sobre benchmarks ni sobre validacion de calidad de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo gpt-oss (base: `openai/gpt-oss-120b`); no disponible detalle de capas y atencion en la informacion proporcionada |
| Parametros totales | 116.829.156.672 (metadatos del Hub) |
| Parametros activos | No disponible (el modelo base se describe como MoE en la serie gpt-oss, pero la informacion proporcionada no detalla el numero de parametros activos ni expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF unico con precision mixta calibrada; 3,130 bpw efectivos; generado desde pesos MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`gpt-oss-120b-eoc.gguf`, 45,70 GB) |

## Arquitectura y entrenamiento

El archivo es una cuantizacion derivada de `openai/gpt-oss-120b`, de OpenAI. No se incluye en la model card informacion sobre la arquitectura interna del modelo base (numero de capas, dimensiones, configuracion de atencion, numero de expertos, ni longitud de contexto nativa). Lo unico que consta es que los pesos originales se publican en formato MXFP4 y que el proceso de cuantizacion se ha hecho a partir de esos pesos officiales mediante `ggml-org/gpt-oss-120b-GGUF`.

La parte tecnica destacable de esta publicacion no es el modelo base sino el procedimiento de compresion: se usa el codigo upstream de `llama.cpp` aplicando asignacion mixta de precision (distintos formatos de cuantizacion por capa o tipo de tensor) junto con calibracion, logrando una media de 3,130 bpw y un archivo unico de 45,70 GB. No se documenta el esquema concreto de precision mixta, los datos de calibracion empleados, ni metricas de evaluacion del deterioro respecto al modelo base. Tampoco hay informacion sobre el entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO o fases de post-entrenamiento) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Compatible con `llama.cpp` y Ollama, y etiquetado como `endpoints_compatible` en el Hub.
- Capacidad de razonamiento y calidad general: heredada del modelo base, pero no verificada ni documentada para esta cuantizacion concreta.
- Soporte de tool calling / function calling: no documentado en la model card; no verificable.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: no disponibles; el Hub no lista los idiomas del modelo.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo ~120B en estacion de trabajo multi-GPU: el archivo de 45,70 GB encaja en configuraciones con 48-64 GB de VRAM agregada (por ejemplo, dos GPU de 24 GB con offload adecuado), algo inviable con los pesos MXFP4 completos. Se usaria con `llama-cli -m gpt-oss-120b-eoc.gguf -ngl 99 -fa on`.
- Entornos sin conectividad o con requisitos de confidencialidad: la cuantizacion permite instalar el modelo con Ollama (`ollama run hf.co/Eyesix/gpt-oss-120b-eoc-GGUF`) en infraestructura propia, evitando enviar datos a APIs externas.
- Servidores con memoria unificada (workstations tipo Apple Silicon con 64 GB o 128 GB): el tamano de 45,70 GB deja espacio para el contexto y el KV cache dentro de la memoria compartida del sistema.
- Prototipado de pipelines conversacionales multi-turno: el tag `conversational` y el soporte en `llama.cpp` permiten integrar el modelo en un endpoint compatible con OpenAI (`endpoints_compatible`) para pruebas de dialogos y evaluacion de prompts.
- Despliegue en clusters de GPU fragmentado: al ser un GGUF unico, se puede repartir en `llama.cpp` con offload parcial por capas, lo que permite aprovechar GPU modestas combinadas con CPU.
- Evaluacion comparativa de cuantizaciones agresivas: util como referencia en experimentos de compresion frente a los pesos MXFP4 oficiales de `openai/gpt-oss-120b`, siempre que se validen las metricas de calidad por cuenta del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MMLU, HumanEval, GSM8K ni equivalentes) ni comparaciones con los pesos MXFP4 oficiales de `openai/gpt-oss-120b`.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 45,70 GB, por lo que la inferencia necesita al menos ese espacio para los pesos mas el KV cache del contexto. Con contexto largo, prever 55-64 GB de memoria total.
- GPU recomendadas: configuraciones multi-GPU con 48-80 GB agregados (por ejemplo, dos GPU de 24 GB, una GPU de 48 GB tipo A6000/L40S, o una GPU de 80 GB como A100/H100 para mayor margen de contexto).
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en VRAM; requeriria offload parcial a CPU o a un segundo GPU. Con `-ngl` ajustado puede funcionar con degradacion de latencia.
- Opciones de despliegue: `llama.cpp` (`llama-cli` / llama-server, con `-fa on`), Ollama. El autor indica que se ha generado con `llama.cpp` y que es compatible con endpoints.
- Latencia y throughput: no disponibles. No hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyesix/gpt-oss-120b-eoc-GGUF | 116.829.156.672 | No disponible | GGUF unico, 3,130 bpw, 45,70 GB | Apache-2.0 | Hub (0 descargas, 0 likes) |
| openai/gpt-oss-120b (base) | ~117B (metadatos) | No disponible | Pesos MXFP4 oficiales | Apache-2.0 | Hub |
| ggml-org/gpt-oss-120b-GGUF | ~117B | No disponible | GGUF oficiales de `ggml-org` | Apache-2.0 (derivado) | Hub |
| Eyesix/gpt-oss-120b-eoc-min-GGUF | ~117B | No disponible | GGUF de la misma serie (tier compacto) | Apache-2.0 | Hub |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,130 bpw efectivos implica perdida de precision frente a los pesos MXFP4 originales; no se documenta ninguna evaluacion del deterioro de calidad, por lo que debe validarse antes de usarla en produccion.
- No se especifica el esquema de precision mixta ni el conjunto de calibracion, lo que dificulta reproducir o auditar el proceso.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-31, por lo que no existe evidencia de uso comunitario ni de validacion independiente.
- La model card no documenta idiomas, longitud de contexto, tool calling ni modo de razonamiento; no deben asumirse capacidades no verificadas.
- Riesgo de alucinacion: inherente al modelo base y no evaluado para esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero las obligaciones de atribucion y avisos deben mantenerse al redistribuir, y se recomienda revisar la licencia del modelo base de OpenAI.
- Requiere hardware de al menos ~46 GB de memoria para los pesos; en GPU de consumo exigira offload y penalizacion de velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gpt-oss-120b-eoc-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- GGUF oficial de referencia: https://huggingface.co/ggml-org/gpt-oss-120b-GGUF
- Tier compacto de la misma serie: https://huggingface.co/Eyesix/gpt-oss-120b-eoc-min-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
