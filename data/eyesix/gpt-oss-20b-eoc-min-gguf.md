# Eyesix/gpt-oss-20b-eoc-min-GGUF

## Resumen

`gpt-oss-20b-eoc-min-GGUF` es una cuantización GGUF de baja precisión del modelo `openai/gpt-oss-20b`, publicada por el usuario Eyesix dentro de su serie EoC (Effective on Consumer). El objetivo declarado es reducir el peso en memoria del modelo hasta unos 7,19 GB (2,752 bits por peso efectivos, un 82,8 % menos que en 16 bits) para que quepa en equipos de consumo con 16 GB de memoria unificada, sin renunciar a la capacidad funcional cotidiana.

El modelo base cuenta con 20.914.757.184 parámetros totales según los metadatos del Hub, y esta versión se distribuye en un único fichero GGUF publicado el 31 de diciembre de 2026, pensado para su uso con llama.cpp y Ollama. La cuantización se ha generado a partir de los pesos oficiales MXFP4 mediante llama.cpp con asignación de precisión mixta personalizada y cuantización calibrada.

Su relevancia radica en que permite ejecutar un modelo de 20B en hardware asequible de 16 GB, algo útil para desarrolladores que evaluan modelos en local sin acceso a GPU de centro de datos. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial y su redifusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | 20.914.757.184 (20,9 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con precision mixta; 2,752 bits por peso efectivos (82,8 % de reduccion frente a 16 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 7,19 GB / 7.193,9 MB) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos del modelo base en la informacion proporcionada; el repositorio solo identifica como origen `openai/gpt-oss-20b` y describe el proceso de cuantizacion. Esta compilacion se ha obtenido a partir de los pesos oficiales MXFP4 del modelo base, usando los GGUF de `ggml-org/gpt-oss-20b-GGUF` como fuente y la implementacion upstream de llama.cpp para generar el fichero final.

La innovacion tecnica destacable es la propia cuantizacion: asignacion de precision mixta personalizada combinada con calibracion, que reduce cada peso a una media de 2,752 bits sin descartar capas críticas. No consta informacion sobre datos de entrenamiento, numero de tokens, proceso de alineamiento o metodos de razonamiento asociados al modelo base en esta ficha.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, categoria `conversational` en los metadatos).
- Ejecucion local mediante llama.cpp (`llama-cli` con `-ngl 99` y flash attention activada) y Ollama (`ollama run hf.co/Eyesix/gpt-oss-20b-eoc-min-GGUF`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en los metadatos del Hub).
- Capacidades de razonamiento, codigo o matematicas del modelo base: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos de 16 GB de memoria unificada: el fichero de 7,19 GB permite cargar el modelo completo en portatiles con memoria compartida CPU/GPU y ejecutar conversaciones sin cuantizacion adicional.
- Prototipado de asistentes conversacionales sin servidor GPU: con Ollama basta un comando para levantarlo, lo que sirve para iterar rapidamente sobre prompts y plantillas de chat antes de mover la aplicacion a produccion.
- Evaluacion de calidad de cuantizaciones: desarrolladores que comparan la variante `eoc-min` (2,752 bpw) frente a la version `gpt-oss-20b-eoc-GGUF` del mismo autor pueden medir la degradacion real en tareas de su dominio y decidir el compromiso entre tamaño y fidelidad.
- Despliegue en entornos con conectividad limitada o requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, lo que encaja en escenarios de analisis de textos internos.
- Integracion en aplicaciones de escritorio o CLI: llama.cpp expone bindings para Python, C++ y lenguajes habituales, de modo que el modelo puede embeberse en herramientas locales.
- Pruebas de rendimiento y throughput en hardware consumer: su reducido tamaño permite medir tokens por segundo con llama.cpp en GPUs de gama media y comprobar si es viable para uso interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 7,2 GB solo para los pesos (fichero de 7.193,9 MB), mas la memoria del contexto y las estructuras de llama.cpp; el autor indica como objetivo sistemas con 16 GB de memoria unificada.
- Cabe holgadamente en GPU consumer con 8 GB o mas y en sistemas Apple Silicon con memoria unificada de 16 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor menciona como referencia un sistema de 16 GB de memoria unificada, sin listar GPU concretas.
- Opciones de despliegue: llama.cpp (`llama-cli -m gpt-oss-20b-eoc-min.gguf -ngl 99 -fa on -p "Hello!"`) y Ollama (`ollama run hf.co/Eyesix/gpt-oss-20b-eoc-min-GGUF`). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamaño en disco | Licencia | Origen |
|---|---|---|---|---|---|
| `Eyesix/gpt-oss-20b-eoc-min-GGUF` | 20,9 mil millones | No disponible | 7,19 GB (2,752 bpw) | Apache 2.0 | Cuantizacion comunitaria de `openai/gpt-oss-20b` |
| `Eyesix/gpt-oss-20b-eoc-GGUF` | 20,9 mil millones | No disponible | No disponible | Apache 2.0 | Version companion de la serie EoC |
| `ggml-org/gpt-oss-20b-GGUF` | 20,9 mil millones | No disponible | No disponible | Apache 2.0 | GGUF oficial de referencia usado como fuente |
| `openai/gpt-oss-20b` | 20,9 mil millones | No disponible | No disponible | Apache 2.0 | Modelo base oficial de OpenAI |

## Limitaciones y advertencias

- Al tratarse de una cuantizacion con 2,752 bits por peso efectivos, cabe esperar cierta pérdida de calidad frente a los pesos originales; no hay benchmarks publicados que la cuantifiquen.
- Sin datos sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles.
- La model card no documenta plantilla de chat, longitud de contexto soportada ni requisitos concretos de version de llama.cpp, por lo que conviene verificarlos antes de desplegar.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo de OpenAI conviene revisar los terminos originales de `openai/gpt-oss-20b`.
- Publicacion reciente (31 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta; no existe historial de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gpt-oss-20b-eoc-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- GGUF de referencia: https://huggingface.co/ggml-org/gpt-oss-20b-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
