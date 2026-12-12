# hongyanaipro/BlueMeow-Edge-Inference

## Resumen

BlueMeow-Edge-Inference es un proyecto de runtime de inferencia multimodal de bajas necesidades de memoria, desarrollado por el usuario hongyanaipro y publicado en Hugging Face como tarjeta de referencia técnica más que como repositorio de pesos. El objetivo declarado es ejecutar inferencia cuantizada multimodal en dispositivos móviles con 4 GB u 8 GB de RAM y en GPUs de escritorio mediante Vulkan, usando un runtime propio escrito en C++23/C++26. No se trata de un modelo de pesos abiertos: la distribución de los pesos cifrados de producción no se aloja en el repositorio público.

La relevancia del proyecto reside en su enfoque de ingeniería de sistemas: políticas de caché KV por niveles (`Mobile32K` / `Desktop256K`), expulsión de tramos multimodales con compactación de RoPE, rutas críticas sin asignaciones dinámicas de memoria y una capa de sincronización Vulkan que unifica los backends de renderizado IMR de escritorio y TBDR móvil. La tarjeta incluye mediciones reproducibles de rendimiento del runtime, pero no especifica parámetros del modelo, datos de entrenamiento ni resultados de benchmarks de calidad.

La información pública disponible es insuficiente para evaluar el modelo subyacente como tal: no se detallan la arquitectura del backbone, el número de parámetros, el volumen de datos de entrenamiento ni las capacidades lingüísticas más allá de los idiomas declarados (inglés y chino). Lo que sí se documenta con precisión son las métricas del runtime y las metas de huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se menciona un backbone transformer con `n_embd=2048` y adaptadores LoRA modulares para visión y audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K en perfil `Mobile32K`; 256K en perfil `Desktop256K` (política de caché KV por niveles) |
| Tipos de cuantizacion | cuantización genérica (sin detallar esquemas concretos, como GPTQ, AWQ o GGUF Q4_K_M) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other (licencia personalizada, sin texto público de términos) |
| Formato de pesos | no disponible; los pesos de producción están cifrados y no se alojan en el repositorio. El runtime lee exclusivamente a través de la interfaz `IWeightStreamReader` |

## Arquitectura y entrenamiento

La documentación describe un runtime de inferencia más que un modelo: un motor en C++23/C++26 con rutas críticas sin asignaciones dinámicas de memoria (arena lineal por frame, colas SPSC lock-free con padding de línea de caché, extracción de visemas por DFT precalculada con cero asignaciones por chunk). La gestión de memoria se articula en dos perfiles de caché KV (`Mobile32K` y `Desktop256K`) con expulsión de tramos multimodales tras su lectura y compactación de RoPE, lo que permite mantener la huella dentro de 4 GB u 8 GB de RAM. La capa de renderizado unifica los backends Vulkan IMR (escritorio) y TBDR (móvil) bajo un grafo de render y semáforos de timeline.

El backbone de referencia se cita con `n_embd=2048` y una huella en BF16 de 3,22 GB antes de cuantización, además de adaptadores LoRA modulares (r64) de 34,66 MB para visión y audio. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detalla la innovación arquitectónica del modelo subyacente (tipo de atención, uso de MoE, etc.); las innovaciones documentadas son de índole de runtime y de gestión de memoria.

## Capacidades

- Inferencia multimodal: la tarjeta menciona adaptadores modulares de visión y audio, y un pipeline de audio que genera 0,64 s de PCM a 24 kHz a partir de 8 frames y 12 codebooks.
- Extracción de estados ocultos (`skip_lm_head=true`) en un pipeline cuantizado con `n_embd=2048`.
- Sincronización labial (lip-sync) a 60 FPS mediante extracción de visemas por DFT precalculada.
- Streaming de pesos a través de una interfaz abstracta (`IWeightStreamReader`) sin escribir ficheros temporales en claro en disco.
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- No se documentan explícitamente tool calling, function calling, razonamiento multi-paso ni modo de pensamiento ("thinking mode").
- No se documentan capacidades de generación de código, matemáticas o agentes.

## Casos de uso

- Inferencia multimodal en móviles de gama media: el perfil `Mobile32K` y la política de expulsión de tramos multimodales permiten ejecutar el modelo en dispositivos con 4 GB de RAM, un escenario habitual en mercados donde el hardware de gama alta no es mayoritario.
- Aplicaciones de avatar o asistente con sincronización labial: el pipeline de visemas a 60 FPS (21,68 ms para 120k operaciones concurrentes) está pensado para animar un avatar en tiempo real a partir de audio generado por el propio modelo.
- Procesamiento de audio en el dispositivo: la generación de 0,64 s de PCM a 24 kHz en 47,66 ms hace viable la síntesis de voz local sin depender de la nube.
- Despliegue en GPUs de escritorio con Vulkan: el backend IMR y el perfil `Desktop256K` permiten aprovechar GPUs convencionales con contexto largo para tareas multimodales.
- Integración en pipelines con requisitos de confidencialidad: el streaming de pesos cifrados y la ausencia de ficheros temporales en claro facilitan el despliegue en entornos donde los pesos no deben quedar expuestos en disco.
- Prototipado de motores de inferencia propios: el repositorio de showcase (`BlueMeow-Engine-Showcase`) sirve como base para desarrolladores que quieran construir su propio runtime C++ con gestión de memoria determinista.

## Benchmarks y rendimiento

Los datos publicados son métricas de runtime, no de calidad del modelo:

| Carga de trabajo / métrica | Baseline | Optimizado / medido | Notas |
|---|---|---|---|
| Extracción de visemas a 60 FPS (120k operaciones concurrentes) | 251,57 ms | 21,68 ms (11,6x) | Tablas Hann + DFT precalculadas, 0 asignaciones por chunk |
| Extracción de estados ocultos (`skip_lm_head=true`) | — | 58,64 ms | Pipeline cuantizado con `n_embd=2048` |
| Pipeline de audio (8 frames / 12 codebooks / 24 kHz) | — | 47,66 ms | Produce 0,64 s de PCM |
| Huella del adaptador LoRA de referencia (r64) | — | 34,66 MB | Adaptadores modulares de visión y audio |
| Huella del backbone de referencia (BF16) | — | 3,22 GB | Referencia antes de cuantización |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- RAM objetivo: 4 GB u 8 GB en dispositivos móviles, con perfil de caché KV `Mobile32K`.
- Escritorio: GPU con soporte Vulkan y backend IMR; perfil `Desktop256K` para contexto largo.
- Móvil: GPUs con arquitectura TBDR (típicas de SoC móviles) mediante el backend correspondiente.
- Huella del backbone de referencia en BF16: 3,22 GB antes de cuantización; la cuantización reduce esta cifra, pero no se detalla el factor exacto.
- Adaptadores LoRA: 34,66 MB por adaptador (r64).
- Opciones de despliegue: runtime propio en C++23/C++26; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos solo para las cargas de trabajo de la tabla anterior (visemas, estados ocultos, audio); no se publican métricas de generación de texto.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de calidad que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Los pesos de producción están cifrados y no se distribuyen en el repositorio público; no es posible ejecutar el modelo a partir de esta tarjeta.
- No se especifican parámetros totales, arquitectura del backbone ni datos de entrenamiento, lo que impide evaluar su calidad o su idoneidad para tareas concretas.
- La licencia es "other" sin texto público de términos; el uso comercial queda sujeto a condiciones no documentadas.
- Los idiomas soportados se limitan a inglés y chino; no hay evidencia de cobertura del castellano.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto más allá de los perfiles de caché KV.
- Las métricas publicadas son de runtime y no de calidad; no deben interpretarse como indicadores de rendimiento del modelo en tareas de lenguaje.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-12), lo que sugiere un estado muy incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/hongyanaipro/BlueMeow-Edge-Inference
- Repositorio de showcase del motor: https://github.com/hongyanaipro-ux/BlueMeow-Engine-Showcase
