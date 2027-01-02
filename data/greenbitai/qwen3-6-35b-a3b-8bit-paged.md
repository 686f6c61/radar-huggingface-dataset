# GreenBitAI/Qwen3.6-35B-A3B-8bit-paged

## Resumen

GreenBitAI/Qwen3.6-35B-A3B-8bit-paged es una version cuantizada a 8 bits del modelo de mezcla de expertos Qwen/Qwen3.6-35B-A3B (35 mil millones de parametros totales, 3 mil millones activos), empaquetada por GreenBitAI para ejecutarse con su runtime `gbx_lm` en Apple Silicon (macOS 15.0 o superior, desde 16 GB de memoria) y en NVIDIA DGX Spark (GB10, 128 GB). El paquete emplea paginacion adaptativa: al cargar, el runtime decide cuanto del modelo cabe en memoria y ejecuta el resto paginado, de modo que Macs pequenos obtienen la misma calidad de respuesta a costa de velocidad.

El modelo base es multimodal de tipo image-text-to-text: procesa texto e imagenes, soporta llamadas a herramientas y razonamiento en varios pasos, con una ventana de contexto declarada en la configuracion de ejemplo de Codex de 262144 tokens. El runtime expone una API compatible con OpenAI, ademas de los protocolos `/v1/responses` (Codex) y `/v1/messages` (Claude Code), lo que permite conectarlo a agentes de programacion existentes.

Su relevancia actual radica en que combina un MoE de 35B/3B activos cuantizado a 8 bits con un esquema de paginacion que hace viable la inferencia local en hardware de consumo (Mac desde 16 GB) y en estaciones de trabajo compactas (DGX Spark), con licencia Apache 2.0. El repositorio ocupa 38,6 GB, coherente con los aproximadamente 35 GB que requiere el modelo completo en memoria segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo `qwen3_5_moe`; transformer con vision (image-text-to-text) |
| Parametros totales | 35B (segun la model card; recuento del Hub sin verificar) |
| Parametros activos | 3B |
| Longitud de contexto | 262144 tokens (valor usado en la configuracion de ejemplo de Codex) |
| Tipos de cuantizacion | 8 bits, esquema paged propio de GreenBitAI (gbx-lm) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca `mlx`), empaquetado para `gbx_lm` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token, que en esta version conserva la disposicion ordinaria de pesos: la model card indica que se comparo bit a bit frente al layout estandar del modelo base al construir el repositorio. La variante de GreenBitAI cuantiza los pesos a 8 bits y aplica paginacion gestionada por el runtime `gbx_lm`, que decide en tiempo de carga cuanto modelo se retiene en memoria y cuanto se pagina desde disco.

No se dispone de informacion en el material proporcionado sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre las fases de refuerzo (RLHF/DPO) del modelo base. Si se documenta el uso de un cabezal borrador (draft head) para decodificacion especulativa: la variable de entorno `GBX_QWEN35_MTP=off` permite desactivarlo, y por defecto permanece activo para acelerar la generacion. La model card menciona tambien una ruta de codigo para la pagina del modelo que difiere de la del layout estandar, lo que se atribuye al empaquetado de paginacion.

## Capacidades

- Generacion de texto conversacional, tal y como declara la etiqueta `conversational`.
- Procesamiento de imagenes: lectura de texto e imagenes como entrada multimodal (`image_text_to_text`), con envio de imagenes como partes `image_url` en base64 `data:` URL o mediante la opcion `--images` del CLI.
- Llamadas a herramientas (tool calling / function calling), segun indica la model card.
- Razonamiento en varios pasos y modo de razonamiento: la model card advierte que el razonamiento previo a la respuesta consume tokens del limite `--max-tokens`, lo que implica un modo de pensamiento integrado.
- Compatibilidad con agentes de programacion: expone `/v1/chat/completions` (OpenAI), `/v1/responses` (Codex) y `/v1/messages` (Claude Code) en el mismo puerto (11688 por defecto).
- Decodificacion especulativa mediante cabezal borrador (MTP), desactivable con `GBX_QWEN35_MTP=off`.
- Ejecucion en modo servidor OpenAI-compatible, en modo generacion de un solo prompt y en modo chat interactivo.
- Capacidades multilingues: no disponible (el Hub no declara idiomas).

## Casos de uso

- Asistentes de programacion locales con Codex o Claude Code: configurando `base_url` en `http://127.0.0.1:11688/v1` y `model_context_window = 262144`, el modelo actua como backend local para agentes que editan codigo, ejecutan pruebas y planifican cambios en varios pasos sin depender de API de terceros.
- Analisis de capturas y diagramas tecnicos: el pipeline image-text-to-text permite enviar capturas de errores, diagramas de arquitectura o interfaces para generar explicaciones y parches de codigo; el envio por `data:` URL mantiene las imagenes dentro de la red local.
- Atencion al cliente automatizada en local: la ventana de 262144 tokens permite conversaciones multi-turno con historial extenso y documentos adjuntos, desplegando el servidor en la red interna con `--host 127.0.0.1` para restringir el acceso a la propia maquina o abriendolo a la red cuando se necesite.
- Extraccion estructurada y automatizacion de documentos con vision: combinando instrucciones textuales con imagenes de facturas, formularios o tablas escaneadas se obtienen salidas JSON consistentes con tool calling.
- Prototipado de agentes multimodales en un Mac de 16 GB: el empaquetado paginado permite desarrollar y depurar agentes con calidad de modelo completo sin GPU dedicada; la model card indica que en Macs mas pequenos la respuesta tiene la misma calidad, con menor velocidad.
- Procesamiento por lotes offline en DGX Spark: en el dispositivo de 128 GB el modelo se mantiene entero (unos 35 GB), por lo que puede ejecutarse `gbx_lm generate` con prompts y conjuntos de imagenes en pipelines batch de analisis de documentos o generacion de codigo.
- Evaluacion de la calidad del modelo base sin infraestructura cloud: al conservarse el layout ordinario de pesos y la cuantizacion a 8 bits, sirve para comparar resultados frente al modelo original en tareas de razonamiento y vision antes de decidir un despliegue mayor.
- Copilot de escritorio con privacidad de datos: la ejecucion integra en Apple Silicon evita enviar codigo propietario o imagenes medicas y financieras a servicios externos, cumpliendo requisitos de soberania del dato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria del modelo: aproximadamente 35 GB en memoria cuando se mantiene completo, segun la model card; el repositorio de pesos ocupa 38,6 GB.
- Mac: Apple Silicon (arm64) con macOS 15.0 o posterior y 16 GB de memoria como minimo desde gbx-lm v0.8.14. No existe build para Intel. Con menos memoria del modelo, la paginacion mantiene la calidad de respuesta a costa de velocidad; la model card no publica cifras de latencia para esos casos.
- DGX Spark: NVIDIA GB10, arm64 con glibc 2.39 o superior (DGX OS / Ubuntu 24.04) y driver NVIDIA con soporte CUDA 13; el binario incluye las librerias CUDA. Con 128 GB de memoria el modelo se retiene completo.
- Linux en otras maquinas: no soportado actualmente por gbx-lm.
- Control de la paginacion: la variable de entorno `GBX_PAGING=off` fuerza a mantener el modelo completo en memoria, lo que requiere disponer de memoria suficiente.
- Recomendaciones de GPU: no disponible en la documentacion proporcionada; el motor no usa formatos GGUF ni llama.cpp, sino safetensors con `mlx` y el runtime propietario `gbx_lm`.
- Opciones de despliegue: `gbx_lm` como servidor OpenAI-compatible (puerto 11688), como CLI (`gbx_lm generate`, `gbx_lm chat`) y conectores para Codex y Claude Code. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles numericamente; la model card indica que la ejecucion completa es a maxima velocidad y la paginada es mas lenta, sin cifras.
- Limitacion de concurrencia: la model card senala que el servidor atiende una peticion cada vez; las peticiones simultaneas se gestionan en serie.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|---|
| GreenBitAI/Qwen3.6-35B-A3B-8bit-paged | 35B | 3B | 262144 | Apache 2.0 | Hugging Face, runtime `gbx_lm` | Safetensors (MLX) |
| Qwen/Qwen3.6-35B-A3B | 35B | 3B | No disponible | Apache 2.0 (segun el paquete derivado) | Hugging Face | Safetensors |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otras variantes cuantizadas comparables del mismo modelo base; la ficha se limita a contrastar con el original.

## Limitaciones y advertencias

- Una peticion a la vez: el servidor de `gbx_lm` no procesa peticiones concurrentes en paralelo, lo que limita escenarios de produccion con varios usuarios.
- Paginacion significa menor velocidad: en Macs con menos de aproximadamente 35 GB disponibles, el modelo se ejecuta paginado; la model card no cuantifica la penalizacion de latencia ni el impacto en la memoria de disco.
- Razonamiento consume tokens: el modo de pensamiento previo a la respuesta resta presupuesto de `--max-tokens` (100 por defecto en `generate` y 256 en `chat`), con el riesgo de respuestas truncadas si el limite es bajo.
- Descargas de imagenes remotas: el servidor no descarga imagenes desde URL web, solo admite base64 `data:` URL, lo que obliga a adaptar clientes que esperan URLs.
- Disponibilidad de plataformas: no hay soporte para Intel ni para Linux fuera de DGX Spark; la ejecucion esta atada a macOS 15.0+, Apple Silicon, o GB10 con CUDA 13.
- Pesos sin verificar en el Hub: el recuento de parametros aparece sin verificar, por lo que conviene contrastar con la model card del modelo base.
- Idiomas no declarados: el Hub no lista idiomas cubiertos, de modo que el comportamiento en castellano no esta garantizado por la ficha.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; se aplican las advertencias habituales de un modelo de mezcla de expertos cuantizado, y se recomienda evaluar antes de uso en dominios regulados.
- Licencia Apache 2.0: permite uso comercial, pero conservar la atribucion y las notas de modificacion es obligatorio; las condiciones de redistribucion del runtime `gbx_lm` deben revisarse en su repositorio.
- Dependencia del runtime: no es portatil a motores estandar de la comunidad como vLLM o llama.cpp, lo que limita la integracion en infraestructura ya existente.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Qwen3.6-35B-A3B-8bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del runtime gbx-lm: https://github.com/GreenBitAI/gbx-lm
- Binario macOS (ultima version): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Binario Linux para DGX Spark: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
