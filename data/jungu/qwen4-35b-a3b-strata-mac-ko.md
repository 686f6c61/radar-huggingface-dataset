# JUNGU/Qwen4-35B-A3B-Strata-Mac-ko

## Resumen

Qwen4-35B-A3B-Strata-Mac-ko es un paquete de despliegue autocontenido para macOS sobre Apple Silicon, publicado por el usuario JUNGU, que empaqueta una variante del modelo Qwen4-35B-A3B (arquitectura MoE de Alibaba Cloud) adaptada al motor Strata y con un ajuste fino orientado a corregir la fuga de caracteres Han y kana en respuestas en coreano. No se trata de un modelo entrenado desde cero, sino de una fusión de artefactos: el modelo base Qwen4-35B-A3B, el pack Compact de strata-engine, una LoRA multilingüe de LPFchan fusionada en `lm_head` y una tabla PLE-Q4 propia de Strata.

El objetivo del bundle es reducir la fricción de instalación en Mac: incluye únicamente los 7 ficheros que necesita el motor (pack Compact con el fix coreano, tabla PLE-Q4, pack de borrador MTP y cuatro ficheros de tokenizador), evitando descargar el pack Compact oficial y el pack Vision. Según la model card, esto rebaja la descarga de ~33,3 GiB a 21,79 GiB y el uso en disco de 43,80 GiB a 27,10 GiB, con una instalación limpia de 2 min 44 s en un M2 Max de 32 GB.

Es relevante para desarrolladores que quieran ejecutar un MoE de gran tamaño en local sobre Metal con decodificación especulativa (MTP) y una interfaz compatible con Claude Code, aunque su alcance está deliberadamente limitado a macOS arm64, coreano e inglés, y a un motor propietario de terceros (Strata).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B), empaquetado para el motor Strata |
| Parametros totales | 20.480.395.008 (~20,5 mil millones, segun safetensors del repo) |
| Parametros activos | no disponible (el nombre comercial indica A3B, ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 64k configurable via `--context`; mediciones a 32K |
| Tipos de cuantizacion | Q4 (pack Compact, tabla PLE-Q4, `strata-q4-lite`) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (sujeta a los terminos del modelo base Qwen) |
| Formato de pesos | GGUF convertido a Metal en local; pack `.strata` |
| Tamano del repo | 23,4 GB (descarga 21,79 GiB; disco tras conversion 27,10 GiB) |
| Requisitos de plataforma | macOS 15+, Apple Silicon arm64, 32 GB de RAM recomendados |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de Alibaba Cloud; el bundle no reentrena el modelo, sino que parte del pack Compact de strata-engine y le fusiona una LoRA multilingüe (v2.0, sobre `lm_head`) de LPFchan para corregir la emisión de caracteres Han y kana en respuestas coreanas. Adicionalmente incluye una tabla PLE-Q4 propia de Strata construida a partir del BF16 de Qwen y un sidecar MTP (multi-token prediction) que actúa como borrador para decodificación especulativa.

La innovación práctica del paquete es el pipeline de despliegue: los GGUF de `metal/` (5,16 GiB) no se distribuyen, sino que se convierten en local en 68 s durante la instalación, y el motor Strata aplica verificación SHA-256 de los ficheros. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Razonamiento y respuesta con modo thinking desactivable (`thinking off` en las mediciones).
- Decodificación especulativa mediante MTP (borrador multi-token), con 41,4–50,3 tok/s de aceptación de borradores reportados.
- Servidor HTTP local compatible con la API de Anthropic, integrable con Claude Code (`ANTHROPIC_BASE_URL`, `ANTHROPIC_MODEL`).
- Corrección específica de fuga de caracteres Han/kana en coreano: de 82,0 % a 5,0 % de respuestas afectadas en un holdout de 100 prompts.
- Tool calling y capacidades de agente: no confirmadas explícitamente en la información disponible.
- Visión: no incluida (el bundle omite deliberadamente el pack Vision).

## Casos de uso

- Asistente de código en local sobre Mac: conectado a Claude Code mediante la API local en `http://127.0.0.1:8080`, permite flujos de edición y generación de código sin salir del equipo, aprovechando el soporte de la interfaz Anthropic.
- Atención al cliente en coreano: el fix de Han/kana reduce respuestas con caracteres chinos o japoneses espurios, lo que mejora la calidad percibida en conversaciones multi-turno con contexto de 32K–64K.
- Procesamiento de documentos largos en coreano e inglés: la ventana de 64K permite resumir contratos, informes o hilos de correo sin trocear en exceso.
- Desarrollo y pruebas de agentes locales: el servidor HTTP con ID de modelo estable permite iterar sobre prompts y herramientas sin coste de API externa.
- Prototipado de aplicaciones multilingües ko/en en entornos de investigación: útil para evaluar el comportamiento de un MoE de ~20,5B en hardware de consumo Apple.
- Despliegue en estaciones de trabajo Mac para equipos pequeños: instalación en ~3 minutos y 27,10 GiB de disco, con reejecución idempotente que descarga 0 B.
- Evaluación comparativa de motores de inferencia: sirve como referencia para medir MTP y conversión Metal frente a otras alternativas en Apple Silicon.

## Benchmarks y rendimiento

| Metrica (M2 Max 32 GB, Metal, 100 prompts coreanos, contexto 32K) | Compact original | Este bundle |
|---|---:|---:|
| Respuestas con Han/kana | 82,0 % (82/100) | 5,0 % (5/100) |
| Caracteres Han/kana por 1.000 caracteres | 24,96 | 0,15 (kana 0) |
| Velocidad de decodificacion (media de 3 ejecuciones) | 42,25 tok/s | 42,36 tok/s |
| Time to first token (media de 3 ejecuciones) | 0,671 s | 0,670 s |
| Holdout coreano de 5 prompts (respuestas con Han/kana) | 0–1/5 | 0/5 |
| MTP (borradores aceptados) | activo | activo (41,4–50,3 tok/s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: 32 GB recomendados en Apple Silicon; el instalador avisa por debajo de 32 GB y no se ha probado en configuraciones inferiores.
- Plataforma: macOS 15 o superior, arm64; Intel Mac no soportado.
- Disco: ~27,1 GiB tras la conversión Metal (descarga de 21,79 GiB / 23,40 GB).
- GPU: Apple Silicon (Metal); probado en Apple M2 Max de 32 GB. No aplica a A100, H100 ni RTX 4090 porque el bundle es exclusivo de macOS.
- Despliegue: motor Strata (`0.2.28` / `strata-q4-lite 0.1.75.1-macos-arm64-metal`), instalación vía `install.sh`, perfil `qwen4-ko`, servidor en `127.0.0.1:8080`.
- Rendimiento medido: ~42,4 tok/s de decodificación y ~0,67 s de TTFT en M2 Max 32 GB; instalación limpia de 2 min 44 s (164 s) con servidor HTTP local y conversión Metal de 68 s.
- Para Linux/Windows existe una variante separada: `JUNGU/Qwen4-35B-A3B-Strata-Compact-ko`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~20,5B (MoE) | no disponible | multilingue | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Strata (pack Compact) | ~20,5B (MoE) | no disponible | multilingue | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Strata-Compact-ko (Linux/Windows) | ~20,5B (MoE) | 64K configurable | ko, en | Apache-2.0 | Hugging Face |
| Este bundle (Mac-ko) | ~20,5B (MoE) | 64K configurable | ko, en | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusivo de macOS 15+ sobre Apple Silicon arm64; no funciona en Intel Mac ni en Linux/Windows (para esos casos hay otro repositorio).
- Requiere 32 GB de RAM recomendados; por debajo no está probado y el instalador solo avisa.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado.
- El fix coreano reduce pero no elimina la fuga de Han/kana (5,0 % de respuestas afectadas en el holdout de 100 prompts).
- Depende del motor Strata, instalado por separado desde un repositorio de GitHub de terceros (MIT); no es un runtime estándar como llama.cpp o vLLM.
- El fichero convertido `.strata` almacena una ruta absoluta: moverlo o borrarlo tras la instalación rompe el perfil.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks estándar publicados.
- La licencia Apache-2.0 del bundle está sujeta a los términos del modelo base Qwen; conviene revisar la model card de Qwen/Qwen4-35B-A3B antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es nula.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Mac-ko
- Variante Linux/Windows: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Strata Compact: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Motor Strata (GitHub): https://github.com/Niko1221/Strata
- GGUF alternativo de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Informe de resultados M2 Max: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko (fichero `edge0-port/RESULT_m2max.md`)
