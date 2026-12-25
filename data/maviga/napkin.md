# maviga/napkin

## Resumen

NAPKIN no es un modelo de lenguaje, sino un motor de inferencia open source escrito especificamente para un unico chip: el AMD Ryzen AI Max+ 395 (Strix Halo, GPU Radeon 8060S) con 128 GB de memoria compartida, en Windows 11 o Linux. Lo desarrolla el usuario maviga y se publica bajo licencia Apache 2.0. Su proposito es servir modelos grandes en local mediante una API compatible con OpenAI y Anthropic, una interfaz web de chat y un panel de monitorizacion en tiempo real.

La ficha de Hugging Face `maviga/napkin` no aloja pesos: contiene la documentacion y los enlaces al codigo y a los instaladores en GitHub. NAPKIN descarga los modelos desde sus repositorios originales en Hugging Face, concretamente tres variantes cuantizadas: Qwen4-35B-A3B (Quark MXFP4, 42 GB en disco), Qwen3.8-Flash-Next (Quark MXFP4-PLEFP8, 123 GB) y Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview, 60 GB).

La relevancia actual reside en que es una de las pocas alternativas de inferencia nativa para hardware AMD con memoria unificada, sin envolver llama.cpp, vLLM ni PyTorch, e incorporando decodificacion especulativa, cache de prefijo y hasta cuatro peticiones concurrentes en un mismo motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia (no es un modelo); kernels HIP escritos para `gfx1151` y compilados AOT |
| Parametros totales | No aplica (depende del modelo cargado: 35B-A3B, 95B-A7B u otros) |
| Parametros activos | No aplica (los modelos servidos son MoE: 3B y 7B activos respectivamente) |
| Longitud de contexto | No disponible de forma explicita; la tabla de rendimiento incluye prefill con prompts de 256k tokens |
| Tipos de cuantizacion | MXFP4 (Quark MXFP4, Quark MXFP4-PLEFP8), INT8 en modo Normal, 4-bit parcial en modo `--fast` |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 (cada modelo descargado conserva su propia licencia) |
| Formato de pesos | Pesos descargados de los repositorios originales (Quark MXFP4); no se especifica formato intermedio |

## Arquitectura y entrenamiento

NAPKIN es un motor propietario de ejecucion de modelos, no un modelo entrenado. Implementa sus propios kernels HIP optimizados para la arquitectura `gfx1151` del Ryzen AI Max+ 395 y compilados en tiempo de compilacion (ahead of time), evitando deliberadamente las capas de abstraccion de llama.cpp, vLLM o PyTorch. El motor aprovecha tanto la GPU integrada (Radeon 8060S) como el NPU y los 128 GB de memoria compartida del SoC.

Tecnicas destacables incluidas en el motor: decodificacion especulativa combinando prompt lookup con las capas MTP (multi-token prediction) del propio modelo, de modo que el modelo verifica cada token propuesto; cache de prefijo para que cada turno de conversacion procese unicamente los tokens nuevos; y planificacion para servir hasta cuatro peticiones simultaneas en un mismo proceso. No se publican datos de entrenamiento porque no hay entrenamiento implicado; los modelos servidos provienen de terceros (Qwen, Mistral) y se cargan en cuantizaciones Quark MXFP4 preparadas por AMD.

## Capacidades

- Servir modelos de lenguaje en local mediante API compatible con OpenAI y con Anthropic.
- Interfaz web de chat integrada en `http://127.0.0.1:8080/chat`.
- Panel de monitorizacion en vivo del motor.
- Decodificacion especulativa con prompt lookup y capas MTP.
- Cache de prefijo por conversacion.
- Hasta cuatro peticiones concurrentes en una sola instancia.
- Los modelos servidos (Qwen4-35B-A3B, Qwen3.8-Flash-Next, Mistral 5 Nano) procesan texto, imagenes y PDF escaneados.
- Los modelos admiten tool calling (llamadas a herramientas) y modo de razonamiento (etiquetas think).
- Modos de precision: Normal (capas densas en INT8) y `--fast` (capas densas parcialmente en 4 bits).
- Gestion de modelos mediante CLI (`napkin doctor`, `napkin pull`, `napkin serve`).

## Casos de uso

- Asistente conversacional local: el motor sirve un modelo con cache de prefijo y API compatible con OpenAI, de modo que una aplicacion de chat mantiene contexto largo sin reprocesar el historial completo en cada turno.
- Automatizacion de agentes con tool calling: al ser compatible con la API de OpenAI y Anthropic, se pueden conectar frameworks de agentes existentes sobre `127.0.0.1:8080` sin adaptadores adicionales.
- Procesamiento de documentos escaneados: los tres modelos soportados leen imagenes y PDF escaneados, lo que permite extraer informacion de facturas o formularios en local sin enviar datos a la nube.
- Generacion de codigo en estaciones de trabajo: con la API compatible y decodificacion especulativa activada, se puede conectar un IDE o un asistente de codigo al motor; segun la tabla, Qwen4-35B-A3B alcanza 141,7 tokens/s en codigo.
- Hospedaje de varios usuarios en una sola maquina: el motor admite hasta cuatro peticiones concurrentes, lo que permite atender a un pequeno equipo desde un unico Ryzen AI Max+ 395 sin infraestructura adicional.
- Prototipado e investigacion sin GPU dedicada: el motor ejecuta modelos de decenas de miles de millones de parametros aprovechando los 128 GB de memoria compartida del SoC, util para experimentar con modelos grandes sin acceso a clusters.
- Despliegue con requisitos de privacidad: al ejecutarse integramente en local, ninguna peticion sale de la maquina, lo que encaja en entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad (tokens por segundo, medidas en el cliente del servidor HTTP) de NAPKIN v2.7.0 sobre Ryzen AI Max+ 395 limitado a 85 W, Windows 11, solo GPU, modo `--fast`, temperatura 0 y razonamiento desactivado:

| Metrica | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Mistral 5 Nano |
| :--- | ---: | ---: | ---: |
| Prefill, prompt de 4k | 1.458 | 2.985 | 2.220 |
| Prefill, prompt de 32k | 1.469 | 3.152 | 2.098 |
| Prefill, prompt de 256k | 1.344 | 2.444 | 1.713 |
| Decode, JSON | 108,0 | 148,1 | 131,2 |
| Decode, codigo | 74,9 | 141,7 | 100,9 |
| Decode, prosa | 48,7 | 96,2 | 83,9 |
| Cuatro peticiones simultaneas, salida total | 100,7 | 192,3 | 143,3 |

No se han publicado benchmarks de exactitud (MMLU, HumanEval, GSM8K y similares) de los modelos sobre NAPKIN; el propio autor lo indica explicitamente como limitacion.

## Requisitos de hardware

- SoC obligatorio: AMD Ryzen AI Max+ 395 (Strix Halo, GPU Radeon 8060S, arquitectura `gfx1151`); el motor no funciona en otro chip.
- Memoria: 128 GB de memoria unificada, con 64 GB asignados a la GPU.
- Sistema operativo: Windows 11 (principal) y Linux o WSL2 (guia disponible en el repositorio).
- Software: Python 3.12, paquetes instalados y ROCm mediante `install.ps1`.
- Espacio en disco segun modelo: 42 GB (Qwen4-35B-A3B), 60 GB (Mistral 5 Nano) y 123 GB (Qwen3.8-Flash-Next).
- Despliegue: script `napkin doctor` para comprobar la maquina, `napkin pull` para descargar modelos y `napkin serve` para arrancar con modo y slots configurables.
- Throughput medido: entre 48,7 y 148,1 tokens/s en decodificacion segun modelo y tipo de contenido, y hasta 3.152 tokens/s en prefill; no se han publicado datos de latencia de primera respuesta.
- No esta soportado en GPU de consumo convencionales (RTX 4090, A100, H100): la ejecucion se restringe a Strix Halo.

## Comparativa con modelos similares

| Motor | Hardware objetivo | API compatible | Hack de kernels | Menciones concurrentes | Licencia |
|---|---|---|---|---|---|
| NAPKIN | Ryzen AI Max+ 395 (gfx1151), 128 GB | OpenAI y Anthropic | HIP propio, sin llama.cpp/vLLM/PyTorch | Hasta 4 | Apache 2.0 |
| llama.cpp | Amplio (CUDA, Metal, ROCm, CPU) | OpenAIGT combinar del llama-server | Propio (ggml) | Configurable | MIT |
| vLLM | GPU NVIDIA y AMD de数据中心 | OpenAI | Propio | Elevado (continuous batching) | Apache 2.0 |
| REDLINE (mismo autor) | AMD Instinct MI300X / MI350X | OpenAI y Anthropic (mismo servidor HTTP) | Propio | No disponible | Apache 2.0 |

Los modelos comparables en la misma categoria de pesos (Qwen4-35B-A3B, Qwen3.8-Flash-Next, Mistral 5 Nano) tienen sus propias fichas en Hugging Face; los datos de parametros y contexto deben consultarse alli, ya que NAPKIN no los replica.

## Limitaciones y advertencias

- El motor funciona exclusivamente en un chip: el AMD Ryzen AI Max+ 395. No hay soporte para otras GPU o CPU.
- No se han publicado benchmarks de exactitud de los modelos sobre NAPKIN, por lo que no hay evidencia publica de que la cuantizacion MXFP4 o el modo `--fast` degraden o no la calidad respecto a los pesos originales.
- El modo `--fast` mueve parte de las capas densas a 4 bits; el modo Normal mantiene INT8. Es necesario validar la calidad de salida en tareas sensibles antes de usar el modo rapido en produccion.
- El tag de idioma es `en`; el soporte multilingue de los modelos servidos depende de los propios modelos y no esta documentado en esta ficha.
- La licencia Apache 2.0 cubre el motor, pero cada modelo descargado mantiene su licencia propia (Qwen, Mistral), que debe revisarse para uso comercial.
- El proyecto tiene 0 descargas y 1 like, y fue creado y actualizado el mismo dia (25 de diciembre de 2026), por lo que es extremadamente reciente y tiene poca validacion externa.
- La rama `REDLINE`, para AMD Instinct MI300X y MI350X, es un producto separado y solo comparte el servidor HTTP; no debe confundirse con NAPKIN.
- No se especifica el formato de pesos intermedio ni los requisitos exactos de versiones de ROCm, lo que puede introducir friccion en instalaciones no reproducibles.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/maviga/napkin
- Repositorio GitHub: https://github.com/mavizao/napkin
- Guia de Linux y WSL2: https://github.com/mavizao/napkin/blob/main/docs/GUIDE.md
- Metodologia y datos de benchmarks: https://github.com/mavizao/napkin/blob/main/BENCHMARKS.md
- Grafica de tokens por segundo: https://raw.githubusercontent.com/mavizao/napkin/main/assets/charts/00_tok_s.png
- Issues: https://github.com/mavizao/napkin/issues
- REDLINE (motor para AMD Instinct): https://huggingface.co/maviga/redline
- Peso Qwen4-35B-A3B Quark MXFP4: https://huggingface.co/amd/Qwen4-35B-A3B-Quark-MXFP4
- Peso Qwen3.8-Flash-Next Quark MXFP4-PLEFP8: https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4-PLEFP8
- Peso Mistral 5 Nano: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
