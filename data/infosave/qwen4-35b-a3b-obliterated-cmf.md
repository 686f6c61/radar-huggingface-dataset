# infosave/Qwen4-35B-A3B-OBLITERATED-cmf

## Resumen

Qwen4-35B-A3B-OBLITERATED-cmf es una version cuantizada en formato CMF del modelo Qwen4-35B-A3B-OBLITERATED, una variante del Qwen4-35B-A3B de Qwen a la que se han eliminado los mecanismos de rechazo (abliterated) sin fine-tuning posterior. El modelo original es un mixture-of-experts con 35.000 millones de parametros totales, unos 3.000 millones activos por token y una tabla de embeddings n-gram de 20.500 millones de parametros. Esta ficha corresponde a la conversion realizada por infosave para `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de ML.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 35B en GPU de consumo o en portatiles Apple Silicon gracias a la cuantizacion q4tp (los expertos y la tabla n-gram en 4 bits, atencion y embeddings en q8_2f, routers y normas en f16), con un archivo principal de 31,4 GB que cabe en una NVIDIA L4 de 24 GB. Incluye ademas una cabeza de borrador (draft head) para decodificacion especulativa que eleva el throughput de 47-58 tok/s a 81-111 tok/s en esa GPU.

El modelo esta pensado para generacion de texto en ingles, con soporte de modo de razonamiento configurable, plantilla de chat oficial de Qwen4 y API compatible con OpenAI a traves del servidor de `cortiq`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con Gated DeltaNet y hyper-connections |
| Parametros totales | 35B (mas tabla de embeddings n-gram de 20,5B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32.768 tokens por defecto (configurable con `CMF_MAX_SEQ`) |
| Tipos de cuantizacion | q4tp (expertos y tabla n-gram en 4 bits; atencion, Gated DeltaNet, embeddings y lm_head en q8_2f; hyper-connections, normas y routers en f16) y q8_2f (todas las matrices en q8_2f; resto en f16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (dos archivos por cuantizacion: modelo principal y cabeza de borrador `.mtp.cmf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, a los que se suma una tabla de embeddings n-gram de 20.500 millones de parametros. La model card menciona componentes especificos como Gated DeltaNet, hyper-connections, routers y normas, lo que indica una arquitectura hibrida que combina capas de atencion con mecanismos de estado recurrente o lineal. La variante OBLITERATED fue producida por OBLITERATUS mediante edicion directa de pesos para eliminar el comportamiento de rechazo, sin fine-tuning posterior.

Esta publicacion no entrena el modelo: convierte los pesos originales a formato CMF para el motor `cortiq`. La cuantizacion q4tp mantiene en q8_2f las partes sensibles (atencion, Gated DeltaNet, embeddings y `lm_head`) y en f16 las hyper-connections, normas y routers, mientras que los expertos enrutados, los compartidos y la tabla n-gram pasan a 4 bits. Segun las mediciones del autor, la perplejidad resultante es un 2,2 % superior a la del modelo base en prosa en ingles y un 1,5 % superior en codigo Rust, evaluado sobre 1.024 tokens. Se incluye una cabeza de borrador de 520 MB (q4tp) o 911 MB (q8_2f) para decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con plantilla de chat oficial de Qwen4.
- Modo de razonamiento configurable mediante `--reasoning-effort` con niveles `xhigh`, `high` (por defecto), `low` y `off`, ademas de `--no-think` para respuestas directas.
- Generacion de codigo: la model card incluye ejemplos en Python y mediciones sobre codigo Rust.
- Tool calling y function calling con el formato `tool_calls` de OpenAI.
- Soporte de agentes mediante la Responses API en `/v1/responses`, con funciones, streaming y `previous_response_id`.
- Decodificacion especulativa con cabeza de borrador `.mtp.cmf` para decodificacion greedy en CUDA y a cualquier temperatura en Mac.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) con interfaz web integrada.
- Capacidades multilingues limitadas al ingles segun la metadata del repositorio.

## Casos de uso

- Asistente de programacion local: el modelo genera funciones y fragmentos de codigo (Python, Rust) con modo de razonamiento desactivable para respuestas rapidas; en una L4 con la cabeza de borrador alcanza 81-111 tok/s, adecuado para autocompletado interactivo en IDE.
- Agente autonomo con tool calling: la Responses API con `previous_response_id` y `tool_calls` en formato OpenAI permite encadenar llamadas a herramientas en flujos multi-paso sin adaptadores adicionales.
- Servidor de chat privado en hardware de consumo: en un MacBook Pro M5 de 32 GB el modelo q4tp decodifica a 45-52 tok/s y procesa prompts de 6.000 tokens a 540-610 tok/s, lo que permite desplegar un asistente local sin enviar datos a la nube.
- Procesamiento de documentos largos: la ventana configurable de hasta 32.768 tokens por defecto permite resumir o analizar conversaciones y ficheros extensos en una sola pasada.
- Evaluacion de modelos sin censura en investigacion: al tratarse de una variante abliterated, es util para estudiar el comportamiento de modelos con rechazo eliminado y comparar perplejidad frente al original (2,2 % en prosa, 1,5 % en codigo).
- Integracion en pipelines CI/CD: el servidor OpenAI-compatible se puede invocar desde scripts para revision de codigo, generacion de tests o explicacion de diffs, con `temperature: 0` para salidas deterministas.
- Despliegue en entornos sin Python: al ejecutarse con `cortiq` (binario Rust), encaja en contenedores minimos o sistemas donde no se quiere instalar PyTorch ni CUDA toolkit completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas proporcionadas son de velocidad y perplejidad relativa:

| Metrica | Valor |
|---|---|
| Perplejidad vs. Qwen4-35B-A3B original (prosa en ingles) | +2,2 % |
| Perplejidad vs. Qwen4-35B-A3B original (codigo Rust) | +1,5 % |
| Decodificacion en NVIDIA L4 (24 GB), q4tp con draft head | 81-111 tok/s |
| Decodificacion en NVIDIA L4, q4tp sin draft head | 47-58 tok/s |
| Lectura de prompt de 5.289 tokens en L4 | 2,7 s |
| Memoria pico en L4 (q4tp) | 20,8 GiB |
| Decodificacion en MacBook Pro M5 (32 GB), Metal | 52 tok/s (codigo), 45 tok/s (prosa, temp. 0,7) |
| Lectura de prompt de 6.000 tokens en M5 | 540-610 tok/s |
| Decodificacion en Mac M4 (24 GB, sin caber en memoria) | 10 tok/s |

## Requisitos de hardware

- VRAM para q4tp: el archivo principal ocupa 31,4 GB en disco; en una L4 de 24 GB el pico medido es de 20,8 GiB, por lo que cabe en GPUs de 24 GB.
- VRAM para q8_2f: el archivo principal ocupa 56,5 GB; la model card indica que necesita 64 GB de memoria o mas.
- GPUs recomendadas: NVIDIA L4 (medida oficial), cualquier GPU con 24 GB o mas para q4tp; para q8_2f se requiere una GPU que aloje el archivo completo (A100 80 GB, H100, etc.).
- Apple Silicon: MacBook Pro M5 de 32 GB ejecuta q4tp con Metal a 45-52 tok/s; un Mac M4 de 24 GB, aunque el archivo excede su memoria, sigue decodificando a 10 tok/s.
- Opciones de despliegue: `cortiq` (CLI y servidor HTTP compatible con OpenAI) con backends CUDA, Metal, Vulkan y DX12. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: lectura de prompts a 540-610 tok/s en M5 y 2,7 s para 5.289 tokens en L4; decodificacion segun la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-cmf (este) | 35B totales, ~3B activos | 32.768 por defecto (configurable) | Apache 2.0 | Hugging Face, formato CMF | Cuantizado q4tp/q8_2f, con draft head |
| Qwen4-35B-A3B-OBLITERATED | 35B totales, ~3B activos | no disponible | no disponible | Hugging Face | Modelo base sin cuantizar de este repo |
| Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | no disponible | Hugging Face | Modelo original de Qwen, con rechazo activo |
| infosave/Qwen4-35B-A3B-cmf | 35B totales, ~3B activos | no disponible | no disponible | Hugging Face | Version CMF del original; comparte cabezas de borrador con este modelo |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration (eliminacion de rechazo mediante edicion de pesos), por lo que puede producir contenido que el modelo original rechazaria; no es adecuado para aplicaciones donde se requieran filtros de seguridad del propio modelo.
- La edicion de pesos sin fine-tuning puede degradar la coherencia en dominios sensibles; la perplejidad aumenta un 2,2 % en prosa y un 1,5 % en codigo respecto al original.
- Solo soporta ingles segun la metadata del repositorio; el rendimiento en otros idiomas no esta documentado.
- El contexto por defecto es de 32.768 tokens; conversaciones mas largas requieren ajustar `CMF_MAX_SEQ` y mas memoria.
- Requiere el motor `cortiq` (Rust) version 0.9.29 o superior (0.9.59 en Mac); no es compatible con ecosistemas Python como transformers, vLLM o llama.cpp.
- El servidor no verifica API key por defecto; con `--host 127.0.0.1` queda restringido a local, pero exponerlo en red sin proteccion es responsabilidad del operador.
- La cuantizacion q4tp introduce perdida de precision en expertos y tabla n-gram; para maxima fidelidad hay que usar q8_2f, que exige 64 GB de memoria.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la informacion disponible.
- El repositorio ocupa 89,4 GB en total por incluir ambas cuantizaciones y sus cabezas de borrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-OBLITERATED-cmf
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor CMF: https://github.com/infosave2007/cmf
- Documentacion del servidor: https://github.com/infosave2007/cmf/blob/master/docs/SERVER.md
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Version CMF del modelo original: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Perfil del autor: https://huggingface.co/infosave
