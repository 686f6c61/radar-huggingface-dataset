# infosave/Qwen4-35B-A3B-OBLITERATED-cmf

## Resumen

Qwen4-35B-A3B-OBLITERATED-cmf es una distribucion cuantizada del modelo Qwen4-35B-A3B-OBLITERATED de OBLITERATUS, que a su vez es una version del Qwen4-35B-A3B de Qwen con los mecanismos de rechazo eliminados mediante edicion de pesos sin reentrenamiento. El modelo original es un transformer de mezcla de expertos (MoE) con 35 mil millones de parametros totales, unos 3 mil millones activos por token y una tabla de embeddings de n-gramas de 20,5 mil millones de parametros.

Este repositorio no contiene pesos en safetensors ni GGUF, sino dos ficheros CMF independientes pensados para `cortiq`, un motor de inferencia escrito en Rust que no depende de Python ni de frameworks de aprendizaje automatico. La cuantizacion empleada combina q4tp para expertos y tabla de n-gramas, q8_2f para atencion, Gated DeltaNet, embeddings y `lm_head`, y f16 para hiperconexiones, normalizaciones y routers.

La relevancia practica del artefacto esta en su perfil de despliegue: el fichero q4tp ocupa 31,4 GB y cabe en una GPU de 24 GB como la NVIDIA L4, donde decodifica entre 81 y 111 tokens por segundo con la cabeza de borrador activada. Frente al Qwen4-35B-A3B original cuantizado de la misma forma, la perplejidad sube un 2,2 % en prosa inglesa y un 1,5 % en codigo Rust, un coste medido y acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion, Gated DeltaNet, hiperconexiones y tabla de embeddings de n-gramas |
| Parametros totales | 35 mil millones (aproximado, segun model card) |
| Parametros activos | Aproximadamente 3 mil millones por token |
| Longitud de contexto | 32 768 tokens por defecto en `cortiq serve` (`CMF_MAX_SEQ` configurable) |
| Tipos de cuantizacion | q4tp (expertos y n-gramas), q8_2f (atencion, Gated DeltaNet, embeddings, `lm_head`), f16 (hiperconexiones, normas, routers) |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (dos ficheros: modelo principal y cabeza de borrador `.mtp.cmf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35 mil millones de parametros totales y unos 3 mil millones activos por token, complementado con una tabla de embeddings de n-gramas de 20,5 mil millones de parametros. La model card menciona componentes de atencion, Gated DeltaNet, hiperconexiones, routers y una `lm_head` diferenciada, lo que sugiere una arquitectura hibrida con mecanismos de estado recurrente ademas de la atencion clasica. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La variante OBLITERATED procede de OBLITERATUS y, segun la model card, fue obtenida editando los pesos sin fine-tuning para eliminar los rechazos del modelo original. Este repositorio es una cuantizacion de esa variante: no reentrena ni modifica el comportamiento, solo comprime las matrices. La innovacion tecnica destacable en el plano de inferencia es la cabeza de borrador (`.mtp.cmf`), un modelo auxiliar de decodificacion especulativa que se carga automaticamente junto al fichero principal y acelera la generacion en modo greedy; en una prueba de 256 tokens acepto 165 de 196 borradores y elevo la decodificacion de 58,0 a 114,0 tokens por segundo.

## Capacidades

- Generacion de texto en ingles con plantilla de chat oficial de Qwen4.
- Modo de razonamiento configurable mediante `--reasoning-effort xhigh|high|low|off`, con `high` como valor por defecto.
- Modo de respuesta directa sin razonamiento mediante `--no-think` o `enable_thinking: false` en la API.
- Decodificacion especulativa con cabeza de borrador en GPU para acelerar la generacion greedy.
- Servidor con API compatible con OpenAI: `/v1/chat/completions`, `/v1/completions` y `/v1/models`.
- Generacion de codigo, incluyendo lenguajes como Python y Rust segun los ejemplos de la model card.
- Ejecucion sobre CUDA, Vulkan, DX12 o Metal mediante el motor `cortiq`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni soporte multilingue mas alla del ingles.

## Casos de uso

- Inferencia local en GPU de consumo o de gama profesional: el fichero q4tp ocupa 31,4 GB y usa 20,8 GiB de VRAM en una L4 de 24 GB, por lo que encaja en estaciones de trabajo con una sola GPU y permite servir un MoE de 35 mil millones sin infraestructura multi-GPU.
- Servicio de chat compatible con OpenAI: `cortiq serve` expone `/v1/chat/completions` con streaming y plantilla de chat de Qwen4, lo que permite sustituir un backend remoto por este modelo local sin reescribir los clientes que ya usan el formato OpenAI.
- Asistencia de programacion en Rust y Python: la model card demuestra generacion de funciones como `merge_intervals` y mide perplejidad sobre codigo Rust, con una penalizacion de solo el 1,5 % frente al original, adecuado para autocompletado y generacion de utilidades en el editor.
- Procesamiento de prompts largos en una sola pasada: con 32 768 tokens de contexto por defecto y un tiempo de primer token de 9,92 s para 17 232 tokens de entrada, sirve para resumir o analizar ficheros de codigo y documentos extensos en una unica llamada.
- Despliegue en entornos sin Python: al ejecutarse con `cortiq`, un binario Rust sin framework de aprendizaje automatico, encaja en contenedores minimos, sistemas embebidos de gama alta o pipelines donde instalar PyTorch no es viable.
- Experimentacion sobre alineacion y rechazos: la variante OBLITERATED permite estudiar el comportamiento de un modelo con los mecanismos de rechazo eliminados por edicion de pesos, util en investigacion sobre seguridad y robustez, siempre con las advertencias de la seccion de limitaciones.
- Prototipado con razonamiento graduable: los niveles `xhigh`, `high`, `low` y `off` permiten ajustar el coste computacional por consulta segun la tarea, desde respuestas directas hasta cadenas de razonamiento largas.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA L4 de 24 GB con 12 vCPU, 52 GB de RAM, `cortiq` 0.9.36 con CUDA y el fichero q4tp. La tarea consiste en pedir una funcion Python tras N tokens de codigo Rust, en modo greedy, sin razonamiento y con 256 tokens de salida.

| Prompt (tokens) | Primer token (s) | Decodificacion con borrador (tok/s) | Decodificacion sin borrador (tok/s) |
|---:|---:|---:|---:|
| 116 | 0,13 | 108,8 | 57,9 |
| 1 467 | 0,73 | 92,2 | 57,5 |
| 5 289 | 2,67 | 92,5 | 53,1 |
| 17 232 | 9,92 | 81,2 | 47,8 |

Perplejidad con `cortiq ppl --tokens 1024` sobre CUDA, menor es mejor:

| Texto | Este modelo (q4tp) | Qwen4-35B-A3B (q4tp) |
|---|---:|---:|
| Prosa inglesa | 3,751 | 3,670 |
| Codigo Rust | 3,084 | 3,038 |

Memoria pico en tarjeta: 20,8 GiB con cabeza de borrador y 19,8 GiB sin ella. El fichero q8_2f no cabe en la L4 con 52 GB de RAM y se ejecuto en CPU a 1,1 tokens por segundo. Las cabezas de borrador solo funcionan en GPU; en CPU con 8 vCPU no generaron ningun borrador. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para q4tp: 20,8 GiB en pico con cabeza de borrador y 19,8 GiB sin ella; encaja en GPUs de 24 GB como la NVIDIA L4, RTX 4090 o A10G.
- VRAM para q8_2f: el fichero ocupa 56,5 GB y la model card indica que necesita 64 GB de memoria o mas; requiere GPUs de 80 GB como A100 o H100 para ejecucion integra en GPU.
- Cabe en GPU de consumo: si, el q4tp en tarjetas de 24 GB; el q8_2f no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: `cortiq` con backend CUDA, Vulkan, DX12 o Metal; modo servidor con `cortiq serve` y API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato CMF es propio de `cortiq`.
- Latencia y throughput: primer token de 0,13 s con prompt de 116 tokens y de 9,92 s con 17 232 tokens; decodificacion de 81 a 111 tokens por segundo con borrador y de 47 a 58 sin el en una L4.
- CPU: el q8_2f se ejecuto a 1,1 tokens por segundo en CPU con 52 GB de RAM; no se documenta rendimiento del q4tp en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Licencia | Formato y motor | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-cmf (este) | 35B | ~3B | 32 768 por defecto | Apache 2.0 | CMF, `cortiq` | Perplejidad 2,2 % superior en prosa y 1,5 % en Rust frente al original q4tp; 81-111 tok/s en L4 |
| Qwen4-35B-A3B (original) | 35B | ~3B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Referencia de calidad: perplejidad 3,670 en prosa y 3,038 en Rust con q4tp |
| Qwen4-35B-A3B-cmf (infosave) | 35B | ~3B | 32 768 por defecto | Apache 2.0 | CMF, `cortiq` | Version cuantizada del modelo original sin edicion de rechazos; comparte cabezas de borrador con este repositorio |

No se dispone de datos de benchmarks academicos ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo fueron eliminados por edicion de pesos, por lo que puede generar contenido que el modelo original rechazaria; no es adecuado para aplicaciones orientadas al publico sin filtros externos.
- La edicion de pesos sin fine-tuning puede degradar la coherencia en dominios sensibles; la model card solo reporta perplejidad, no evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas de error ni evaluaciones de fidelidad.
- Idioma: solo se declara ingles; no hay soporte multilingue documentado.
- Contexto limitado a 32 768 tokens por defecto, ampliable con `CMF_MAX_SEQ` pero sin garantias de calidad mas alla de ese valor.
- La decodificacion especulativa en CUDA puede divergir de la salida sin borrador tras unas frases en modo greedy, segun la propia model card.
- Las cabezas de borrador solo funcionan en GPU; en CPU no aportan aceleracion.
- Dependencia del motor `cortiq` (version 0.9.29 o superior) y del formato CMF; no hay pesos en safetensors ni GGUF, lo que limita la portabilidad a otros ecosistemas.
- El servidor no verifica clave de API por defecto; debe restringirse a `127.0.0.1` o protegerse con un proxy inverso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-OBLITERATED-cmf
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version cuantizada sin edicion: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Motor de inferencia cortiq: https://github.com/infosave2007/cmf
