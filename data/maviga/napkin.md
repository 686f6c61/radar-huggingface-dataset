# maviga/napkin

## Resumen

NAPKIN no es un modelo de lenguaje, sino un motor de inferencia open source desarrollado por maviga (github.com/mavizao) diseñado específicamente para un único chip: el AMD Ryzen AI Max+ 395 (Strix Halo, Radeon 8060S) con 128 GB de memoria compartida. Su repositorio de Hugging Face no contiene pesos, sino la ficha descriptiva del proyecto; el código, los instaladores y las releases están en GitHub.

El motor resuelve un problema muy concreto: ejecutar de forma local modelos grandes (Qwen4-35B-A3B, Qwen3.8-Flash-Next y Mistral 5 Nano, entre 42 y 123 GB en disco en formato MXFP4) sobre un APU AMD en Windows 11 o Linux, exponiendo una API compatible con OpenAI y Anthropic, además de chat web y dashboard. La versión v2.8.0 publica cifras de throughput medidas en cliente HTTP sobre un Ryzen AI Max+ 395 limitado a 93 W, con prefill entre 1.524 y 3.507 tokens/s según modelo y longitud de prompt, y decodificación entre 50,9 y 196,8 tokens/s según modelo y tipo de contenido.

Es relevante ahora porque la inferencia local en GPUs de consumo AMD con memoria unificada de 128 GB permite cargar modelos MoE de decenas de miles de millones de parámetros sin depender de CUDA ni de hardware NVIDIA. NAPKIN implementa sus propios kernels HIP para `gfx1151` compilados ahead-of-time, sin envolver llama.cpp, vLLM ni PyTorch, e incorpora decodificación especulativa con MTP y cache de prefijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: motor de inferencia (no es un modelo). Implementa kernels HIP propios para gfx1151 |
| Parametros totales | No aplica (el motor sirve modelos de terceros) |
| Parametros activos | No aplica |
| Longitud de contexto | No especificada en la informacion disponible; los benchmarks cubren prompts de hasta 256k tokens |
| Tipos de cuantizacion | MXFP4 (pesos principales), INT8 para capas densas en modo Normal, 4-bit para capas densas con `--fast`; PLEFP8 en Qwen3.8-Flash-Next |
| Idiomas soportados | Ingles (tag `language: en` en el repositorio) |
| Licencia | Apache 2.0 para el motor; cada modelo descargado tiene su propia licencia |
| Formato de pesos | No aplica al repositorio (sin pesos). NAPKIN descarga pesos MXFP4/INT8 desde los repositorios originales en Hugging Face |

## Arquitectura y entrenamiento

NAPKIN no se entrena ni es un modelo; por tanto no hay datos de entrenamiento, RLHF, DPO ni composición de dataset que reportar. Como motor, su arquitectura se apoya en kernels HIP escritos a medida para la arquitectura `gfx1151` y compilados ahead-of-time, lo que evita la dependencia de PyTorch, vLLM o llama.cpp y permite controlar el pipeline de inferencia desde cero sobre la GPU integrada del Ryzen AI Max+ 395 y su NPU.

Las innovaciones técnicas documentadas son la decodificación especulativa mediante prompt lookup combinado con las capas MTP (multi-token prediction) del propio modelo —verificando cada token redactado—, una cache de prefijo que hace que cada turno de conversación lea solo lo nuevo, y la capacidad de servir hasta cuatro peticiones simultáneas en un mismo motor. El modo `--fast` mueve parte de las capas densas a un formato de 4 bits, mientras que el modo Normal las mantiene en INT8.

## Capacidades

- Servidor HTTP con API compatible con OpenAI y Anthropic.
- Chat web integrado (http://127.0.0.1:8080/chat) y dashboard en vivo.
- Decodificación especulativa con prompt lookup y capas MTP.
- Cache de prefijo por turno de conversación.
- Hasta cuatro peticiones concurrentes en un mismo motor.
- Soporte de los modelos servidos (Qwen4-35B-A3B, Qwen3.8-Flash-Next, Mistral 5 Nano) para lectura de texto, imágenes y PDF escaneados, tool calls y modo thinking.
- Gestión de descarga de modelos desde sus repositorios originales en Hugging Face (`napkin pull`).
- Comprobación del entorno con `napkin doctor`.
- Modos de cuantización seleccionables (`--fast` en 4 bits para capas densas; Normal en INT8).

## Casos de uso

- Asistente local sobre documentos: con modelos que leen imágenes y PDF escaneados y prompts de hasta 256k tokens a más de 1.500 tokens/s de prefill, se puede montar un Q&A sobre corpus extensos en la propia máquina sin enviar datos a la nube.
- Chat multi-turno intensivo: la cache de prefijo evita reprocesar el historial en cada turno, lo que reduce el coste de conversaciones largas con varios miles de tokens acumulados.
- Servidor compatible con OpenAI para desarrollo: permite apuntar clientes existentes (SDKs de OpenAI/Anthropic) a `http://127.0.0.1:8080` para prototipar agentes y pipelines sin tocar código cliente.
- Generación de código asistida en local: en Mistral 5 Nano se decodifica a 105,7 tokens/s en tareas de código y en Qwen4-35B-A3B a 183,4 tokens/s, con tool calling disponible para integración con editores y runners.
- Procesamiento de documentos estructurados: la decodificación en JSON alcanza 196,8 tokens/s con Qwen4-35B-A3B, adecuada para extracción de campos y pipelines de normalización.
- Servicio concurrente ligero para un equipo pequeño: hasta cuatro peticiones simultáneas por motor con 150–231 tokens/s agregados en los modelos evaluados.
- Investigación en inferencia sobre APU AMD: el proyecto sirve como banco de pruebas para kernels HIP, decodificación especulativa y gestión de memoria unificada de 128 GB en `gfx1151`.
- Inferencia privada en portátiles/workstations con Ryzen AI Max+ 395: modelos de 42–123 GB en MXFP4 sin GPU dedicada NVIDIA.

## Benchmarks y rendimiento

Cifras publicadas por el autor para NAPKIN v2.8.0 en tokens por segundo, medidas en cliente HTTP sobre Ryzen AI Max+ 395 a 93 W, Windows 11, solo GPU, `--fast`, temperatura 0, thinking off y sin cache de prefijo en las filas de prefill:

| Metrica | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Mistral 5 Nano |
|---|---:|---:|---:|
| Prefill 4k prompt | 1.682 | 3.417 | 2.462 |
| Prefill 32k prompt | 1.749 | 3.507 | 2.363 |
| Prefill 256k prompt | 1.524 | 2.986 | 1.907 |
| Decode JSON | 113,5 | 196,8 | 133,6 |
| Decode codigo | 75,7 | 183,4 | 105,7 |
| Decode prosa | 50,9 | 108,7 | 87,5 |
| Cuatro peticiones juntas (total salida) | 103,1 | 231,1 | 150,7 |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor lo indica explicitamente: "We have not published accuracy benchmarks of the models on NAPKIN".

## Requisitos de hardware

- Requisito fijo: Ryzen AI Max+ 395 (Strix Halo / Radeon 8060S) con 128 GB de RAM y 64 GB asignados a GPU.
- No cabe en GPUs consumer de escritorio convencionales (RTX 4090, etc.): el motor esta limitado a la arquitectura `gfx1151`.
- Software: Python 3.12, ROCm (instalado via `installer/install.ps1`), Windows 11 o Linux/WSL2.
- Despliegue: el motor es standalone; no usa vLLM, llama.cpp ni TGI. Expone API HTTP compatible con OpenAI y Anthropic.
- Latencia y throughput: ver tabla de benchmarks (prefill 1.524–3.507 tok/s; decode 50,9–196,8 tok/s segun modelo y tipo).
- Memoria para modelos: Qwen4-35B-A3B ocupa ~42 GB en disco, Mistral 5 Nano ~60 GB y Qwen3.8-Flash-Next ~123 GB; todos encajan en los 64 GB asignados a GPU tras la cuantizacion MXFP4 (con PLEFP8 en el caso de Qwen3.8).
- Alternativa fuera del chip: para AMD Instinct MI300X/MI350X existe REDLINE, del mismo autor, que comparte servidor HTTP.

## Comparativa con modelos similares

| Motor | Hardware objetivo | GPU | API compatible | Decodificacion especulativa | Licencia |
|---|---|---|---|---|---|
| NAPKIN (maviga) | Ryzen AI Max+ 395 (Strix Halo, gfx1151) | AMD (ROCm) | OpenAI + Anthropic | Si (prompt lookup + MTP) | Apache 2.0 |
| REDLINE (maviga) | AMD Instinct MI300X / MI350X | AMD (ROCm) | Comparte servidor con NAPKIN | No disponible | No disponible en la informacion |
| llama.cpp | Multiples | CPU, CUDA, Metal, ROCm | Parcial (OpenAI-compatible) | Depende de la implementacion | MIT |
| vLLM | Multiples | NVIDIA CUDA principalmente | OpenAI | Si (speculative decoding) | Apache 2.0 |

Nota: los datos de llama.cpp y vLLM se incluyen como referencia general; no se han publicado comparativas directas frente a NAPKIN en la informacion disponible. REDLINE es el proyecto hermano del autor para AMD Instinct y comparte el mismo servidor HTTP.

## Limitaciones y advertencias

- Solo funciona en una arquitectura concreta: Ryzen AI Max+ 395 con 128 GB y 64 GB asignados a GPU. No hay soporte para NVIDIA CUDA ni para otras APU AMD.
- El repositorio de Hugging Face no contiene pesos; el proyecto se distribuye desde GitHub y descarga modelos de terceros. Los pesos arrastran la licencia de cada modelo origen, no la Apache 2.0 del motor.
- No hay benchmarks de precision publicados por el autor. Las cifras disponibles son unicamente de throughput y prefill.
- `--fast` degrada las capas densas a 4 bits, lo que puede afectar la calidad frente al modo Normal (INT8); el autor advierte explicitamente de este trade-off.
- Idioma: el repositorio esta etiquetado solo en ingles; no se documenta soporte multilingue del motor ni de los modelos servidos.
- Longitud de contexto: aunque los benchmarks cubren prompts de hasta 256k tokens, no se especifica la ventana maxima efectiva de cada modelo cuantizado.
- Riesgo de alucinacion y sesgos propios de los modelos servidos (Qwen4, Qwen3.8, Mistral 5 Nano); no son atribuibles al motor pero afectan al resultado.
- El servidor HTTP se sirve por defecto en `127.0.0.1:8080`; no se documenta autenticacion, por lo que exponerlo fuera de localhost requiere proteccion adicional.
- El repositorio apenas tiene actividad (0 descargas, 0 likes; creado el 2026-12-25), por lo que el soporte comunitario es incipiente y los informes de bugs deben canalizarse por GitHub issues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maviga/napkin
- Codigo fuente en GitHub: https://github.com/mavizao/napkin
- Guia de Linux y WSL2: https://github.com/mavizao/napkin/blob/main/docs/GUIDE.md
- Benchmark detallado: https://github.com/mavizao/napkin/blob/main/BENCHMARKS.md
- Informes de bugs: https://github.com/mavizao/napkin/issues
- Grafico de tokens por segundo: https://raw.githubusercontent.com/mavizao/napkin/main/assets/charts/00_tok_s.png
- Proyecto hermano REDLINE (AMD Instinct): https://huggingface.co/maviga/redline
- Pesos Qwen4-35B-A3B (AMD Quark MXFP4): https://huggingface.co/amd/Qwen4-35B-A3B-Quark-MXFP4
- Pesos Qwen4-35B-A3B (original, capas MTP): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos Qwen3.8-Flash-Next (AMD Quark MXFP4 PLEFP8): https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4-PLEFP8
- Pesos Mistral 5 Nano: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
