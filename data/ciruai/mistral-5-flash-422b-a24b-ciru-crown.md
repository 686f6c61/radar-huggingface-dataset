# ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN

## Resumen

Mistral 5 Flash 422B A24B · Ciru CROWN es una compilación cuantizada multimodal (texto e imagen) del modelo mixto de mezcla de expertos Mistral 5 Flash 422B A24B, publicada por el usuario ciruai sobre el checkpoint base mistralai/NemoChonk-Flash-422B-A24B-Preview. Ocupa 107,74 GiB de pesos (104,58 GiB del modelo de lenguaje y 3,16 GiB de la torre de visión Pixtral en BF16 sin pérdida) dentro de un repositorio de 115,8 GB, y está diseñada específicamente para ejecutarse en una única GPU integrada AMD Strix Halo (gfx1151) con 128 GB de memoria unificada y sin descarga a SSD.

El interés técnico reside en su esquema de cuantización híbrido: los 512 expertos enrutados por capa MoE se comprimen con el cuantizador de trellis propio CVQ-v3 a P4 1,85 bits por peso, mientras que las capas densas y la lm_head se mantienen en 6 y 7 bits (G6U/G7U) y la caché KV en F16 exacto. El runtime hrx-loom 0.3.0+ciru.7 que acompaña al repositorio implementa decodificación especulativa MTP-3, atención DSA con top-2048 y kernels WMMA para gfx1151.

La relevancia de esta versión radica en que demuestra que un modelo de 422.000 millones de parámetros totales y 24.000 millones activos puede servirse íntegramente en memoria local con contexto verificado hasta 256K tokens (y una ejecución documentada de 478K de prompt), lo que la convierte en una alternativa interesante para desarrolladores que quieran evaluar modelos frontera sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de visión Pixtral; atención DSA top-2048, decodificación especulativa MTP |
| Parametros totales | 422.000 millones |
| Parametros activos | 24.000 millones |
| Longitud de contexto | Hasta 256K tokens verificados; ejecución documentada con 478K tokens de prompt y 543K tokens de KV residente |
| Tipos de cuantizacion | Expertos enrutados CVQ-v3 P4 a 1,85 bpw; capas densas y lm_head en G6U/G7U (6-7 bits); torre de visión en BF16 sin pérdida; caché KV en F16 exacto |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Safetensors gestionados por el runtime hrx-loom (model.json, info.json, model.json.lock); no se incluyen GGUF |
| Tamano del repositorio | 115,8 GB (107,74 GiB de pesos) |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Libreria | hrx-loom |
| Hardware objetivo | AMD Strix Halo (gfx1151), Linux x86-64, 128 GB de RAM unificada |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del checkpoint base NemoChonk-Flash-422B-A24B-Preview: 422.000 millones de parámetros totales con 24.000 millones activos por token y 512 expertos enrutados por capa. Sobre esa base, ciruai aplica una cuantización selectiva con CVQ-v3, un cuantizador de trellis con ponderación hessiana LDLQ y asignación dinámica de tasa por bloque, reservando la mayor precisión (6-7 bits) para el tronco denso y la cabeza de salida. La torre de visión Pixtral se preserva en BF16 y su codificador FlashAttention-2 modificado admite hasta 768 imágenes por conversación.

El runtime hrx-loom incorpora varias innovaciones: kernels WMMA para gfx1151, dispersión paralela de expertos MoE en prefill, aliasado de memoria en cinco pools disjuntos para reducir 2,62 GB de GTT, fusión de la lista corta MTP-3 de 64K con respaldo de cabeza completa fuera de vocabulario, y una actualización del 26 de diciembre de 2026 que elimina el escalón de rendimiento en concurrencias no potencia de dos (C=3, C=5..7, C=9..15) y garantiza paridad exacta entre autoregresión y MTP-3 en decodificación voraz. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y matemáticas en modo de chat, con paridad verificada de 10/10 en pruebas de matemáticas, código y JSON.
- Comprensión de imagen y texto (VLM) mediante la torre Pixtral en BF16; soporta conversaciones con decenas de capturas de pantalla, verificado con 53 capturas en una tarea de 265 turnos.
- Llamadas a herramientas: 5/5 en la batería de tool calls de Mistral v15.
- Agentes de varios pasos con planificación y retroalimentación visual, incluyendo la construcción guiada de escenas Three.js.
- Recuperación en contexto largo: 3/3 en pruebas NIAH sin caché a 23K, 47K y 96K tokens; ejecución documentada con 478K tokens de prompt.
- Decodificación especulativa MTP-3 para acelerar hasta un 30-45 % la decodificación frente a la autoregresión pura.
- Multilingüismo en diez idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Concurrencia multiusuario con caché de prefijo y respaldo de memoria elástico, hasta 16 usuarios agregados.

## Casos de uso

- Agente de programación local: con 256K tokens de contexto verificados y paridad MTP-3, el modelo puede mantener repositorios medianos en memoria y completar tareas multiarchivo con 20,0 t/s a 2K y 16,2 t/s a 122K tokens en una sola Strix Halo.
- Atención al cliente multimodal: el soporte de 768 imágenes por conversación y la caché de prefijo con directorio persistente permiten gestionar sesiones con capturas de pantalla y respuestas largas sin reenviar el historial completo.
- Automatización de pruebas de interfaz: las capacidades de visión con capturas y el tool calling permiten lanzar agentes que inspeccionan la aplicación, ejecutan acciones y comprueban el resultado visualmente.
- Asistente de análisis de documentos extensos: la ventana de 256K y la prueba NIAH a 96K lo hacen adecuado para resumir informes, contratos o código largo en local, sin enviar datos a la nube.
- Evaluación de modelos frontera en investigación: al caber en 128 GB de memoria unificada, permite reproducir experimentos de razonamiento y cuantización sin GPU de centro de datos.
- Generación de código con restricciones de formato: los 10/10 en código y JSON y la verificación HumanEval 164/164 lo hacen apto para pipelines que exijan salidas estructuradas.
- Edición asistida de contenido multilingüe: cubre diez idiomas, lo que permite traducción y revisión de textos técnicos con un único modelo local.
- Prototipos de agentes visuales en tiempo real: los kernels WMMA y el prefill de 517-589 t/s en contextos de 3,7K a 16K permiten iteraciones rápidas con retroalimentación visual.

## Benchmarks y rendimiento

| Metrica | Ciru CROWN | Ciru MASTERCLASS | EXL3 1.75bpw |
|---|---:|---:|---:|
| KL en conjunto retenido | 0,051 | 0,055 | 0,094 |
| Coincidencia Top-1 | 93,3 % | 92,9 % | 91,5 % |
| Coincidencia Top-10 | 99,9 % | 99,9 % | 99,6 % |
| KL en razonamiento | 0,106 | 0,111 | 0,137 |
| Coincidencia Top-1 en razonamiento | 91,6 % | 91,1 % | 90,1 % |
| HumanEval (164 tareas, pass@1) | 164/164 (100,0 %) | 163/164 (99,4 %) | no disponible |

| Rendimiento en Strix Halo (128 GB) | Ciru CROWN | Ciru MASTERCLASS |
|---|---:|---:|
| Decodificación 1 usuario, MTP-3 64K (corto) | 24-27 t/s | 27-35 t/s |
| Decodificación agente de código 2K / 50K / 122K | 20,0 / 17,7 / 16,2 t/s | 25,3 / 21,8 / 20,3 t/s |
| Decodificación agregada 4 / 8 / 16 usuarios | 42,4 / 56,4 / 62,4 t/s | 50,5 / 63,3 / 71,1 t/s |
| Prefill sin caché 3,7K / 7,4K / 16K / 65K | 517 / 531 / 589 / 574 t/s | 491 / 524 / 580 / 567 t/s |
| Batería rápida de calidad | 22/22 PASS | no disponible |
| Replay agente de código MTP off -> MTP-3 | 13,8 -> 20,0 t/s a 2K; 12,9 -> 17,7 a 50K; 11,8 -> 16,2 a 122K | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 107,74 GiB de pesos (104,58 GiB de LLM y 3,16 GiB de visión) más caché KV F16; el autor recomienda 124 GB de memoria en una Strix Halo de 128 GB sin escritorio.
- GPU objetivo: AMD Strix Halo (gfx1151) con 128 GB de memoria unificada, Linux x86-64. No hay soporte documentado para A100, H100 ni RTX 4090 con este runtime.
- No cabe en GPU de consumo convencional: los 107,74 GiB exceden la VRAM de cualquier tarjeta individual actual; solo es viable en hardware con memoria unificada de 128 GB.
- Opciones de despliegue: servidor loom-serve con el wheel hrx-loom 0.3.0+ciru.7 incluido en el repositorio; compatible con el formato de bundle de Lemonade (info.json loom-card/3 y model.json.lock schema_version 2). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24-27 t/s en decodificación de un usuario con MTP-3 a 64K; 16,2-20,0 t/s en agentes de código de 2K a 122K; 42,4-62,4 t/s agregados con 4 a 16 usuarios; prefill de 517 a 589 t/s entre 3,7K y 65K tokens.
- Memoria: probado con prompts de 253K tokens, cuatro agentes a 32K y cuatro prompts de 100K simultáneos sin swap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciru CROWN (este) | 422B totales / 24B activos | 256K verificado, 478K documentado | KL 0,051, Top-1 93,3 %, HumanEval 100 % | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime hrx-loom |
| Ciru MASTERCLASS | 422B totales / 24B activos | Igual | KL 0,055, Top-1 92,9 %, 27-35 t/s en decodificación corta | misma licencia | Hugging Face |
| Quant EXL3 1.75bpw | 422B totales / 24B activos | no disponible | KL 0,094, Top-1 91,5 %, Top-10 99,6 % | no disponible | no disponible |
| Checkpoint base NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | Referencia de fidelidad (MXFP4 expertos + BF16 densas) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en AMD Strix Halo (gfx1151) con Linux x86-64 y 128 GB de memoria unificada; no hay soporte para CUDA ni para GPU discretas.
- Licencia restrictiva: la mistral-5-ecosystem-open-weight-license (etiquetada como "other") impone condiciones que deben revisarse antes de cualquier uso comercial; no se detallan en la información disponible.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en razonamiento largo; la paridad Top-1 del 91,6 % en razonamiento implica que aproximadamente un 8,4 % de las predicciones difieren del modelo de referencia.
- Idiomas: diez idiomas soportados; no se documenta cobertura para otros, por lo que el rendimiento fuera de esa lista es desconocido.
- Contexto: las pruebas NIAH y de resistencia se hicieron en condiciones específicas (sin escritorio, con límites de memoria concretos); superar 256K exige ajustes no recomendados por el autor.
- Concurrencia: con más de 4 usuarios concurrentes, el autor recomienda desactivar MTP-3 y usar decodificación por lotes simple, lo que reduce la aceleración.
- Runtime propietario: el formato de pesos y el motor hrx-loom no son estándar; la portabilidad a otras herramientas de inferencia no está garantizada.
- Madurez: el repositorio se creó el 24 de diciembre de 2026 y tiene 175 descargas y 5 likes, por lo que la comunidad de usuarios y el soporte son muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN
- Versión MASTERCLASS: https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Documentación del motor en el repositorio: engine/README.md
- Licencia: LICENSE.md (en el repositorio)
