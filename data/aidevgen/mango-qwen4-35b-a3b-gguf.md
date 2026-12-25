# aidevgen/Mango-Qwen4-35B-A3B-GGUF

## Resumen
Mango-Qwen4-35B-A3B-GGUF es una cuantizacion en formato GGUF, publicada por aidevgen, del modelo base Qwen/Qwen4-35B-A3B. Está orientada a inferencia local en CPU y GPU mediante llama.cpp e ik_llama.cpp, con énfasis en despliegue sobre procesadores (perfil "CPU finalist", recomendado por el autor como configuración por defecto para inferencia en CPU). Emplea una mezcla de precisión (mixed-precision) y soporta decodificación especulativa mediante una cabeza drafter MTP publicada aparte.

El paquete incluye un cabezal drafter de 1,61 GB (`mtphead-Qwen4-35B-A3B-Q5_K.gguf`) y está pensado para ejecutarse con el motor aidevgen (v1.2.4 o superior) o con llama-server. Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo con memoria limitada, sacrificando precisión de pesos a cambio de viabilidad en equipos sin GPU de gran VRAM.

El repositorio ocupa 35,8 GB y acumula 5632 descargas. La model card se centra en el procedimiento de ejecución, resume la arquitectura como `qwen4exp`, la misma empleada por las variantes Cherry, Kiwi, Durian y Ternberry del mismo autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) con arquitectura GGUF identificada como `qwen4exp`; transformer con decodificación especulativa MTP opcional |
| Parametros totales | 35B (según nomenclatura del modelo base); recuento no verificado en la ficha |
| Parametros activos | ~3B (según nomenclatura "A3B"); recuento no verificado |
| Longitud de contexto | 8192 tokens en la configuración por defecto del autor (argumento `-c 8192`) |
| Tipos de cuantizacion | GGUF mixto (mixed-precision); el drafter incluido usa Q5_K |
| Idiomas soportados | inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors no incluido en este repositorio) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion GGUF del base Qwen/Qwen4-35B-A3B, un modelo MoE con aproximadamente 35 000 millones de parámetros totales y unos 3 000 millones activos por token (según nomenclatura; recuento sin verificar). El autor etiqueta el archivo GGUF con `general.architecture = qwen4exp`, arquitectura compartida con otras variantes suyas (Cherry, Kiwi, Durian, Ternberry). La cuantizacion es mixta: distintas capas/componentes se almacenan a precisión distinta, de modo que el modelo completo cabe en memoria razonable.

El paquete incorpora decodificación especulativa mediante una cabeza drafter MTP (`mtphead-Qwen4-35B-A3B-Q5_K.gguf`) que ayuda a acelerar la inferencia en CPU, combinada con perfiles `--dld-profile` (por ejemplo `exact_fast`, que el autor describe como equivalente a `exact` en pruebas internas, sin garantía). No hay información pública sobre el número de tokens de entrenamiento del base ni sobre el proceso de cuantización específico (método, calibración). No se documenta información sobre dataset, RLHF, DPO u otros ajustes de entrenamiento en la model card proporcionada.

## Capacidades
- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y tareas generales propias de modelos MoE de gran tamaño.
- Compatible con servidor HTTP de llama.cpp (`llama-server`) con plantillas Jinja (`--jinja`).
- Decodificación especulativa MTP opcional mediante el cabezal drafter publicado aparte.
- Ejecución híbrida CPU/GPU con `-dev none`, `-ngl 0` para CPU pura, o parcial en GPU.
- Integración con el motor aidevgen v1.2.4 y con llama.cpp / ik_llama.cpp.
- Capacidad de "extraer" partes a CPU (`-ot "per_layer_token_embd.weight=CPU"`) para ajustar en memoria.
- No se documenta soporte explícito de tool calling, agentes, visión, audio ni otros módulos multimodales.
- Idiomas: únicamente inglés según la etiqueta del modelo.

## Casos de uso
- Inferencia local en CPU para prototipado y experimentación personal: el modelo se puede ejecutar con `llama-server.exe` en modo CPU puro (`-dev none -ngl 0`) y, aunque no entre completo en memoria, la página indica que la memoria determina la velocidad, no la viabilidad.
- Sustituto ecológico en entornos sin GPU dedicada: para desarrolladores que quieran probar un MoE grande sin comprar una GPU con 24 GB o más de VRAM, la versión GGUF de aidevgen es una alternativa realista.
- Servidores HTTP compatibles con endpoints (`endpoints_compatible`, tag) para integrar el modelo detrás de una API REST en llama-server y consumirlo desde aplicaciones en local.
- Decodificación especulativa acelerada: con el cabezal MTP y los flags `--spec-*`, se acelera la generación en CPU (medición del autor: 24,4 → 28,6 tok/s en Ryzen 9 5900X, 12 hilos, tras v1.2.2).
- Flujos híbridos CPU/GPU en estaciones con GPU de gama media: el modo `--where hybrid` delega parte de las capas a GPU y el resto a CPU para equilibrar memoria y rendimiento.
- Pipelines de CI/lectura de documentos en inglés: el contexto configurable de 8192 tokens y la naturaleza conversacional permiten utilizarlo para resúmenes y análisis de textos en inglés en entornos controlados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

El autor sí publica cifras de rendimiento de generación: 24,4 → 28,6 tok/s (+16,9 %) en Ryzen 9 5900X, 12 hilos, tras activar los valores por defecto de aidevgen v1.2.2 (combo de `--dld-profile balanced`, `--mtp-override` y detección automática de arquitectura `qwen4exp`).

## Requisitos de hardware
- VRAM/ RAM: el repositorio ocupa 35,8 GB; el modelo GGUF mezcla precisiones y puede cargarse parcialmente en memoria. En la ficha no se detalla VRAM mínima exacta, pero se indica que "el modelo no tiene que caber completamente en memoria".
- Tamaño en disco del drafter adicional: 1,61 GB (`mtphead-Qwen4-35B-A3B-Q5_K.gguf`).
- CPU: recomendado un procesador de 8 a 12 hilos o más; el autor mide en Ryzen 9 5900X con 12 hilos.
- GPU: patrón de ejecución `-dev none -ngl 0` para CPU pura; también soporta despliegue híbrido CPU/GPU y GPU completo con `--where gpu`. No se enumeran GPU concretas (A100, H100, RTX 4090) en la información aportada.
- Opciones de despliegue: motor aidevgen v1.2.4+, llama-server de llama.cpp, ik_llama.cpp (tanto en Windows como en Linux).
- Latencia y throughput documentados: 28,6 tok/s en CPU (Ryzen 9 5900X, 12 hilos, configuración v1.2.2). No hay cifras para configuraciones GPU.
- Perfiles de memoria: `--where cpu | gpu | hybrid` y `--profile NAME` gestionan la asignación.

## Comparativa con modelos similares
| Modelo | Relación | Paramas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| aidevgen/Mango-Qwen4-35B-A3B-GGUF | Base de esta ficha | 35B (3B activos, no verificado) | 8192 (config. del autor) | aidevgen-community-license-1.0 | Variante GGUF estándar con safety behavior; drafter MTP |
| aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF | Hermano del mismo autor | 35B (3B activos, no verificado) | no disponible | aidevgen-community-license-1.0 (según patrón) | Versión sin censura, construida igual |
| aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF | Hermano del mismo autor | 35B (3B activos, no verificado) | no disponible | no disponible en la ficha | Orientado a GPU; publica cifras propias |
| Qwen/Qwen4-35B-A3B | Modelo base original | 35B / 3B activos (según nombre) | no disponible en la ficha | no disponible en la ficha | Modelo sin cuantizar, formato original |

## Limitaciones y advertencias
- Solo inglés: no se ha documentado soporte multilingüe; desaconsejado para uso en castellano u otros idiomas.
- Cuantización mixta: pérdida de precisión respecto al base Qwen4-35B-A3B original, aunque el autor la califica como apta para producción en CPU.
- Licencia: aidevgen-community-license-1.0; es una licencia propia del autor, no Apache ni MIT; conviene revisar los términos antes de uso comercial.
- Configuración específica del motor aidevgen: requiere v1.2.4+ para los flags `--dld-profile exact_fast`; versiones anteriores rechazan parámetros o provocan errores.
- Problema conocido resuelto el 21/12/2026: el drafter se llamaba `mtp-Qwen4-...` y colisionaba con la autodescubrimiento de llama.cpp; ahora se llama `mtphead-...`. Quien tenga la caché antigua debe borrarla o actualizar a v1.2.4.
- Riesgo de alucinación habitual en modelos de lenguaje, sin datos específicos en la ficha.
- Sesgos: no documentados.
- La arquitectura `qwen4exp` es específica del entorno aidevgen; fuera de este stack hay que verificar compatibilidad con la versión de llama.cpp utilizada.
- El perfil `exact_fast` dio resultados equivalentes a `exact` en las pruebas del autor, pero sin garantía contractual.
- No se ofrecen datos de benchmark estandarizados, por lo que la evaluación debe hacerse empíricamente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Documentación de uso del motor: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
- Modelo base (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano sin censura (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Hermano GPU (Cherry): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Web del autor: https://aidevgen.org
