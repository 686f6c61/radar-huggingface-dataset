# Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash

## Resumen

Qwen4-35B-A3B-NVFP4-capy-flash es un artefacto cuantizado listo para servir del modelo Qwen4-35B-A3B de Qwen (Alibaba), preparado por el usuario Feyd89 para el motor de inferencia capy-flash v0.17.0 o superior. Se trata de un modelo MoE multimodal (image-text-to-text) de 35.000 millones de parametros totales, de los que solo una fraccion esta activa por token (A3B), disenado para ejecutarse en dos GPU de 16 GB en paralelo de tensor con todos los expertos enrutados residentes en VRAM.

La relevancia del artefacto reside en su empaquetado: cuantiza los pesos desde la release BF16 con la receta `qwen3_8_flash_next_nvfp4_a16`, empleando NVFP4 (W4A16) para los expertos enrutados y Q8 para atencion, Gated DeltaNet, proyecciones y torre de vision, con cabecera de salida en Q6 y tabla de embeddings n-gram en FP8. Incluye decodificacion especulativa MTP y soporta hasta 1.048.576 tokens de contexto con la cache KV en RAM.

El artefacto ocupa 85,6 GB en el repositorio (los ficheros `.ninfer` suman 42.810.509.056 bytes) y se distribuye bajo licencia Apache 2.0. La model card documenta mediciones de divergencia KL frente a la referencia BF16 y FP32, ademas de resultados en subconjuntos de GSM8K y MMLU-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, hyper-connections e indexer; multimodal (torre de vision) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre "A3B") |
| Longitud de contexto | Hasta 1.048.576 tokens (con cache KV en RAM) |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos enrutados), Q8 (atencion, DeltaNet, proyecciones, vision), Q6 (cabecera de salida), FP8 E4M3 (tabla n-gram), BF16 (routers, gates, norms, convoluciones), FP32 (parametros de decay de DeltaNet) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propio de capy-flash) |
| Tamano del repositorio | 85,6 GB (artefacto `.ninfer` de 42,81 GB) |
| Biblioteca de inferencia | ninfer / capy-flash v0.17.0+ |
| Modalidad | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 40 capas de texto y 256 expertos enrutados por capa. Incorpora componentes arquitectonicos especificos: atencion con Gated DeltaNet, hyper-connections, un indexer y proyecciones de clave/valor n-gram. La torre de vision tiene profundidad 27 y anchura 1152, con un merger que proyecta a 2048. El artefacto incluye ademas una capa MTP (multi-token prediction) para decodificacion especulativa.

El proceso de cuantizacion parte de la release BF16 oficial de Qwen y aplica la receta `qwen3_8_flash_next_nvfp4_a16`. Los expertos enrutados de las 40 capas de texto se cuantizan a NVFP4 con activaciones BF16 (W4A16) sin datos de calibracion; los expertos del MTP usan NVFP4 con activaciones de 4 bits y escalas derivadas solo de los pesos. La tabla de embeddings n-gram (160.003.584 filas x 128) se almacena en FP8 E4M3 con una escala BF16 por fila (20,8 GB). La conversion de texto y MTP tarda unos 26 minutos en un Ryzen 9 9900X; la torre de vision se anade despues y se verifican los 1.863 objetos por SHA-256. El 7 de diciembre de 2026 Qwen reentreno la capa MTP (commit `e45bb952`), lo que elevo la decodificacion de 362 a 421 tok/s.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (la model card menciona que las respuestas pueden "pensar" durante mucho tiempo y cerrar el bloque de razonamiento antes de responder).
- Procesamiento de imagenes (image-text-to-text): la torre de vision esta incluida en el artefacto en Q8.
- Generacion de codigo y matematicas (se reportan evaluaciones en GSM8K y MMLU-Pro con razonamiento activado).
- Conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens con cache KV en RAM).
- Decodificacion especulativa mediante cabecera MTP para acelerar la generacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card menciona respuestas en italiano e ingles, y advierte de que el modelo a veces intercala palabras en chino; existe la opcion `--mask-scripts cjk` para filtrar caracteres CJK.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 1.048.576 tokens de contexto, adecuado para analisis de documentos extensos o historiales largos, con la cache KV en RAM para no agotar la VRAM.
- Procesamiento de documentos con imagenes: al ser image-text-to-text con torre de vision integrada, sirve para extraer y razonar sobre informacion de capturas, formularios o graficos dentro de un pipeline documental.
- Generacion y revision de codigo: los resultados reportados en GSM8K (0,932) y MMLU-Pro (0,697) en los subconjuntos de comparacion sugieren utilidad en tareas de razonamiento matematico y de codigo, integrable en flujos de revision asistida.
- Despliegue en hardware de gama media-alta: al caber en dos GPU de 16 GB en tensor parallel, permite servir un MoE de 35B en estaciones de trabajo con dos RTX 4080/4090 en lugar de requerir A100/H100.
- Prototipado e investigacion en local: el artefacto listo para servir con capy-flash reduce la friccion para experimentar con un MoE multimodal cuantizado en NVFP4 sin montar infraestructura de conversion.
- Evaluacion de tecnicas de cuantizacion: las mediciones de divergencia KL frente a BF16 y FP32 lo convierten en una referencia practica para estudiar el impacto de NVFP4 en calidad.
- Servicio de inferencia de baja latencia: la decodificacion especulativa MTP con lista corta de borradores alcanza 447 tok/s, adecuado para aplicaciones interactivas que requieran respuestas rapidas.

## Benchmarks y rendimiento

| Metrica | Referencia | Resultado |
|---|---|---|
| Divergencia KL (media) en turnos de asistente, 36 conversaciones, 12.153 posiciones | BF16 | 0,0245 ± 0,0021 |
| Mismo token top-1 | BF16 | 95,3 % |
| Perplejidad relativa | BF16 | x0,999 |
| Divergencia KL en 16 textos de 1.024 tokens (ingles, italiano, codigo, matematicas, chats Qwen4) | FP32 | 0,095 (mediana 0,010) |
| Mismo token top-1 | FP32 | 91,6 % |
| Perplejidad relativa | FP32 | x1,011 |
| GSM8K (subconjunto de 161 preguntas, razonamiento activado) | - | 0,932 |
| MMLU-Pro (subconjunto de 228 preguntas, razonamiento activado) | - | 0,697 |
| Decodificacion con MTP y lista corta de borradores | - | 447 tok/s (antes 420 tok/s) |
| Decodificacion con MTP reentrenado | - | 421 tok/s (antes 362 tok/s) |

Nota: los subconjuntos de GSM8K y MMLU-Pro estan seleccionados donde las builds de Qwen3.8-Flash-Next difieren, por lo que no representan las puntuaciones completas de los benchmarks. Basalt reporta 0,0230 ± 0,0028 de KL para su build NVFP4 sobre 28 conversaciones propias.

## Requisitos de hardware

- VRAM: el artefacto esta disenado para dos GPU de 16 GB (32 GB en total) en tensor parallel, con todos los expertos enrutados residentes en VRAM y la cache KV en RAM.
- GPU recomendadas: dos tarjetas de 16 GB (por ejemplo, RTX 4080, RTX 4090, A4000 o similares) para el perfil objetivo; no se documentan requisitos para A100/H100 en la informacion proporcionada.
- Cabe en GPU de consumo: si, en el perfil de dos GPU de 16 GB.
- Opciones de despliegue: capy-flash v0.17.0 o superior (biblioteca ninfer). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: decodificacion de 447 tok/s con lista corta de borradores y 421 tok/s con la capa MTP reentrenada; sin lista corta, aproximadamente un 6 % mas lento.
- Almacenamiento: el artefacto `.ninfer` ocupa 42,81 GB en dos ficheros; el repositorio completo, 85,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-capy-flash (este) | 35B totales / 3B activos | Hasta 1.048.576 | Apache 2.0 | `.ninfer`, capy-flash | Cuantizado NVFP4/Q8/Q6, incluye vision y MTP |
| Qwen4-35B-A3B (BF16, oficial) | 35B totales / 3B activos | No disponible | Apache 2.0 | safetensors, transformers | Referencia de calidad; requiere mucho mas VRAM |
| Build NVFP4 de Basalt del mismo modelo | 35B totales / 3B activos | No disponible | Apache 2.0 (heredada) | No disponible | KL 0,0230 ± 0,0028 sobre 28 conversaciones |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Deriva linguistica: el modelo a veces intercala palabras en chino en respuestas en italiano o ingles; se puede mitigar con `--mask-scripts cjk`, aunque esta opcion no debe usarse si se escriben idiomas CJK.
- Es un artefacto cuantizado, no el modelo BF16: la cuantizacion introduce divergencia medible (KL 0,0245 frente a BF16 en texto generado) y ligera perdida de fidelidad (95,3 % de mismo token top-1).
- Riesgo de alucinacion: no se documenta explicitamente, pero es inherente a los modelos generativos; no hay datos especificos en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no se detalla la lista oficial; la model card solo menciona italiano, ingles y chino de forma indirecta.
- Dependencia de herramienta: requiere capy-flash v0.17.0 o superior y el formato `.ninfer`; no es portable directamente a otros motores sin conversion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, que no se detallan en la informacion disponible.
- Los resultados de GSM8K y MMLU-Pro corresponden a subconjuntos seleccionados y no representan el rendimiento completo en los benchmarks.
- La capa MTP fue reentrenada el 7 de diciembre de 2026; las copias descargadas antes deben actualizarse con el script indicado en la model card.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del reentrenamiento MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Notas de la version v0.17.3: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.17.3
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
- Script de actualizacion MTP: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/tools/capy_flash/update_mtp.py
