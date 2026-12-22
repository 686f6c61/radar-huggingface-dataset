# ggufvault/gemma-4-E4B-GGUF

## Resumen

`ggufvault/gemma-4-E4B-GGUF` es un repositorio de cuantizaciones GGUF estáticas del modelo multimodal `google/gemma-4-E4B`, generadas por el usuario ggufvault con llama.cpp. El modelo base es un modelo condicional de Google (arquitectura `Gemma4ForConditionalGeneration`) orientado a tareas de imagen-texto-a-texto, con 7.518.069.290 parámetros según los metadatos del Hub (la model card indica 8.00B). El repositorio ofrece cuatro niveles de cuantización K-Quant: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

Su relevancia práctica es que permite ejecutar un modelo multimodal de ~8B parámetros en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con soporte de proyección multimodal (`mmproj`) y tool calling nativo mediante `--jinja`. La cuantización Q4_K_M (6.18 GB, ~4.85 bpw) se presenta como la opción de equilibrio entre calidad, velocidad y memoria.

La licencia declarada es Apache 2.0 y el pipeline es `image-text-to-text`, con etiquetas que indican capacidades `any-to-any` y de visión. No se proporcionan datos sobre longitud de contexto, idiomas soportados ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, imagen-texto-a-texto) |
| Parametros totales | 7.518.069.290 (metadatos Hub) / 8.00B (model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo de Ollama usa `num_ctx 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); I-Quants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado `ggufvault/gemma-4-E4B-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` para vision |

Tamanos y requisitos declarados por el autor:

| Cuantizacion | Fichero | Tamano | RAM/VRAM minima |
|---|---|---:|---:|
| Q8_0 | `gemma-4-E4B-Q8_0.gguf` | 8.00 GB | ~9.8 GB |
| Q6_K | `gemma-4-E4B-Q6_K.gguf` | 7.05 GB | ~8.7 GB |
| Q5_K_M | `gemma-4-E4B-Q5_K_M.gguf` | 6.60 GB | ~8.1 GB |
| Q4_K_M | `gemma-4-E4B-Q4_K_M.gguf` | 6.18 GB | ~7.6 GB |

Tamano total del repositorio: 27.8 GB.

## Arquitectura y entrenamiento

La arquitectura del modelo base es `Gemma4ForConditionalGeneration`, una arquitectura de generacion condicional multimodal que acepta entradas de imagen y texto y produce texto. El repositorio no documenta detalles internos de la arquitectura del modelo base (tipo de atencion, número de capas, dimensiones, mecanismos de vision), por lo que esos datos quedan como no disponibles.

Respecto al proceso de cuantizacion, el autor indica que se usó llama.cpp con el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought). La composicion del dataset de calibracion es: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion declarados son `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibracion. No se informa de detalles del entrenamiento original del modelo base (tokens, dataset, RLHF/DPO).

El formato de prompt es el formato de turnos de Gemma 4, con tokens de parada `<turn|>` y `<eos>`, y los valores por defecto de generacion del modelo base son `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Capacidades

- Generacion de texto e inferencia multimodal de imagen-texto-a-texto (pipeline `image-text-to-text`, etiqueta `any-to-any`).
- Soporte de vision mediante el fichero de proyeccion multimodal (`mmproj`), con carga automatica en llama.cpp (`--mmproj-auto`).
- Tool calling / function calling nativo en llama.cpp al activar `--jinja`.
- Capacidades de razonamiento y codigo potenciadas por el corpus de calibracion, que incluye chain-of-thought matematico (gsm8k) e instrucciones de codigo Python.
- Conversacion multi-turno mediante el formato de turnos de Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que permite integrarlo en Open WebUI, LM Studio y clientes compatibles con la API de OpenAI.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local multimodal en escritorio: ejecutar el modelo con Q4_K_M en una GPU de consumo para consultas sobre imagenes (capturas, documentos escaneados, fotos) sin enviar datos a la nube, usando `llama-mtmd-cli` o `llama-server` con `--mmproj-auto`.
- Atencion al cliente con entrada de imagenes: el modelo puede procesar capturas de pantalla o fotos de productos junto con texto en conversaciones multi-turno, con `num_ctx` configurable (la configuracion de ejemplo usa 8192 tokens).
- Automatizacion de agentes con tool calling: al activar `--jinja` en `llama-server`, el modelo puede invocar funciones y encadenar pasos en flujos de agentes, integrándose en Open WebUI o en clientes compatibles con la API de OpenAI.
- Generacion y revision de codigo en local: el corpus de calibracion incluye instrucciones de codigo Python, lo que hace al modelo adecuado para asistencia de programacion en entornos sin conexion o con requisitos de privacidad.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de documentos escaneados o capturas en pipelines internos, desplegando `llama-server` en un servidor con GPU de 10-16 GB de VRAM.
- Prototipado e investigacion con modelos cuantizados: comparar el impacto de distintas cuantizaciones (Q8_0 frente a Q4_K_M) en tareas multimodales y de razonamiento, usando el repositorio de I-Quants para experimentos adicionales de precision.
- Despliegue en entornos con RAM limitada: usar Q4_K_M (~7.6 GB de RAM/VRAM minima) en equipos sin GPU dedicada potente mediante llama.cpp u Ollama, con el Modelfile de ejemplo proporcionado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo describe el corpus de calibracion y los parametros usados para generar las cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según el autor):
  - Q8_0: ~9.8 GB (pesos de 8.00 GB).
  - Q6_K: ~8.7 GB (pesos de 7.05 GB).
  - Q5_K_M: ~8.1 GB (pesos de 6.60 GB).
  - Q4_K_M: ~7.6 GB (pesos de 6.18 GB).
- GPU recomendadas: no disponibles de forma explícita; por los requisitos de memoria, encajan GPUs con 10-16 GB de VRAM o más (por ejemplo, RTX 3080/4070/4080/4090 en el rango de consumo), y A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, con Q4_K_M (~7.6 GB) en GPUs de 8 GB o más; Q8_0 requiere al menos ~10 GB.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (Modelfile incluido), LM Studio, Jan, Open WebUI (conexión OpenAI-compatible a `http://127.0.0.1:8080/v1`) y `llama-swap`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio repositorio ofrece alternativas de cuantización del mismo modelo base:

| Variante | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ggufvault/gemma-4-E4B-GGUF (Q4_K_M) | ~7.5B-8B | no disponible | apache-2.0 | GGUF |
| ggufvault/gemma-4-E4B-GGUF (Q8_0) | ~7.5B-8B | no disponible | apache-2.0 | GGUF |
| ggufvault/gemma-4-E4B-i1-GGUF (I-Quants) | ~7.5B-8B | no disponible | apache-2.0 | GGUF |
| google/gemma-4-E4B (base, BF16) | ~7.5B-8B | no disponible | apache-2.0 | safetensors (transformers) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos del modelo base ni de las cuantizaciones.
- Riesgo de alucinación: no se proporcionan evaluaciones; como modelo generativo de ~8B, cabe esperar alucinaciones en tareas factuales, pero no hay datos que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto del modelo base no está documentada; la configuración de ejemplo de Ollama usa `num_ctx 8192`. Los idiomas soportados no están disponibles.
- Restricciones de licencia: la licencia declarada es Apache 2.0, lo que permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base `google/gemma-4-E4B` antes de producción.
- Las cuantizaciones K-Quant estáticas introducen pérdida de precisión respecto a BF16; el autor recomienda Q6_K o Q5_K_M para retención alta de razonamiento y código, y Q4_K_M como equilibrio diario.
- El repositorio es una cuantización de terceros (ggufvault), no una publicación oficial de Google; la calidad depende del corpus de calibración (`bartowski_v6`) y de los parámetros usados (~20.480 tokens de calibración), que es una muestra relativamente pequeña.
- Los metadatos de parámetros difieren entre el Hub (7.518.069.290) y la model card (8.00B); conviene tratar el tamaño como aproximado.
- Para visión es necesario cargar el fichero `mmproj` correspondiente; sin él, las capacidades de imagen no están disponibles.
- El soporte de tool calling requiere `--jinja` en llama.cpp; sin esa opción, el comportamiento de function calling puede no ser nativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de I-Quants: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/resolve/main/gemma-4-E4B-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/blob/main/gemma-4-E4B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
