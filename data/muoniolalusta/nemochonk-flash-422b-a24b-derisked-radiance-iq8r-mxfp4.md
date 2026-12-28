# Muoniolalusta/NemoChonk-Flash-422B-A24B-Derisked-Radiance-IQ8R-MXFP4

## Resumen

NemoChonk-Flash-422B-A24B-Derisked es un modelo multimodal de tipo imagen-texto-a-texto con arquitectura MoE (mezcla de expertos) y vision basada en Pixtral, derivado de `mistralai/NemoChonk-Flash-422B-A24B-Preview` y ajustado posteriormente en el checkpoint `Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked`. La entrada analizada es un contenedor de runtime Radiance (`RAD2`) publicado por el usuario Muoniolalusta que combina cuantizacion IQ8R con MXFP4 nativo (formato OCP) y transformaciones Hadamard, con un total de 422B parametros y 24B activos por token.

El paquete no es un modelo autonomo cargable en herramientas convencionales: solo carga en el motor `drwolfen/nemochonk-flash-422b-r9700-radiance` (v2.4.0 recomendada), un fork de `radiance`, y esta explicitamente tuneado para dos AMD Radeon AI PRO R9700 (`gfx1201`, RDNA 4, 2 x 31,86 GiB de VRAM, TP=2) junto a dos Intel Xeon Platinum 8160 (48C/96T, 754,5 GiB DDR4). El repositorio ocupa 243,4 GB y se distribuye en seis partes de pesos.

Su relevancia radica en ser una muestra muy especializada de cuantizacion hibrida IQ8R/MXFP4 con soporte de decodificacion especulativa (MTP con vocabulario draft de 49.152 entradas) y perfilado de expertos Zipfian para despliegue en hardware AMD RDNA 4, un nicho poco cubierto por los stack habituales (llama.cpp, vLLM, SGLang).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision Pixtral y MTP (multi-token prediction) para draft especulativo |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 262.768 tokens en configuracion de produccion (`32K/16K` chunking, KV en fp8); rango 8K-262K segun version del motor |
| Tipos de cuantizacion | IQ8R + MXFP4 nativo (OCP), con transformada Hadamard; KV cache fp8 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en el Hub) |
| Formato de pesos | Contenedor Radiance `RAD2` (`nemochonk-flash-derisked-iq8r-mxfp4.rad`, 226,72 GiB en 6 partes: 5 x 40 GiB + 1 x 26,72 GiB) |

Datos adicionales de la ficha: ID `Muoniolalusta/NemoChonk-Flash-422B-A24B-Derisked-Radiance-IQ8R-MXFP4`, pipeline `image-text-to-text`, libreria `radiance`, tamano de repo 243,4 GB, revision del checkpoint derisked `8ab2dd9468352d043f3291d3dead4c53643c9bbc`, revision base `5941d164b2d55751022d52304750b9878eafac29`.

## Arquitectura y entrenamiento

La arquitectura subyacente (heredada de `mistralai/NemoChonk-Flash-422B-A24B-Preview`) es un transformer de mezcla de expertos con 422B parametros totales y 24B activos, mas una torre de vision de tipo Pixtral que habilita el pipeline imagen-texto-a-texto. El contenedor anade una cabeza MTP y un vocabulario draft de 49.152 filas empleado para decodificacion especulativa con `draft-suffix: on` y `K=3`.

La cuantizacion aplica IQ8R combinado con MXFP4 nativo (bloques OCP) y transformadas Hadamard para reducir el error de cuantizacion, con un perfil de expertos Zipfian pre-capturado (`nemochonk-expert-profile.json`) que guia la colocacion de expertos permanentes en VRAM (6,91 GiB por tarjeta en v2.4.0, tope de decodificacion de 22,64 GiB) frente a los expertos "calientes" en CPU. El motor incluye kernels HIP para Wave32 con router sigmoide fusionado (-34,6% de coste), `DigitVocabTable` en vivo (92-103 tok/s) y un balanceador dinamico `CPU-TAIL` de 4K-8K filas. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO; el ajuste "derisked" del checkpoint intermedio sugiere una fase de mitigacion de riesgos orientada a ciberseguridad, pero el detalle no esta disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso con ventana efectiva de hasta 262.768 tokens.
- Procesamiento de imagenes (image-text-to-text) mediante torre Pixtral: descripcion, VQA y extraccion de informacion de documentos visuales.
- Generacion de codigo y asistencia tecnica, con soporte de tool calling segun la etiqueta `mtp` y el diseno de motor orientado a flujos agente (referencias a "agentic wall 78,76 s" en los benchmarks del motor).
- Razonamiento con esfuerzo configurable (`reasoning_effort: low` en la configuracion recomendada); el modelo base puede usar etiquetas think.
- Multilingue en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Orientacion especifica a ciberseguridad y tareas sensibles ("derisked", tag `cybersecurity`).
- Decodificacion especulativa via MTP con draft de 49.152 entradas para acelerar generacion.

## Casos de uso

- Asistencia de codigo en entornos con hardware AMD RDNA 4: el contenedor esta optimizado para 2 x R9700 con kernels HIP gfx1201 y puede servir autocompletado, revisiones y generacion de parches en un stack local de desarrollo sin depender de GPUs NVIDIA.
- Analisis de documentos con imagenes: capturas de pantalla, diagramas o PDFs rasterizados pueden procesarse gracias a la torre Pixtral combinada con 262K de contexto para informes extensos.
- Atencion al cliente multilingue: con soporte de 10 idiomas y 262K de contexto, puede mantener conversaciones multi-turno con historial largo y conocimiento de producto embebido en el prompt.
- Investigacion en seguridad ofensiva/defensiva: el ajuste "derisked" y la etiqueta `cybersecurity` lo hacen adecuado para analisis de vulnerabilidades y triaje de alertas, aunque el uso comercial requiere revisar la licencia.
- Agentes autonomos de larga duracion: la MTP con draft y el rendimiento reportado (78,76 s de pared en tarea agente con `lag=0`) permiten flujos multi-paso con tool calling en estaciones de trabajo de 64 GiB de VRAM.
- Investigacion en cuantizacion hibrida: el repositorio incluye receta exacta de conversion, `radiance.yaml` y checksums, lo que lo convierte en una referencia reproducible para estudiar IQ8R + MXFP4 + Hadamard en MoE de gran tamano.
- Despliegue en entornos con CPU de alto ancho de banda y doble NUMA: el balanceador `CPU-TAIL` y el perfilado Zipfian permiten operar modelos 422B con solo 63,7 GiB de VRAM agregada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas del motor Radiance, no del modelo base:

| Version motor | Throughput c=1 (tok/s) | Throughput c=2 (tok/s) | Throughput 114,5K ctx (tok/s) | Tiempo de pared agente |
|---|---|---|---|---|
| v2.4.0 | 66,10 / 68,65 | 79,97 | 56,27 | 78,76 s |
| v2.3.0 | 58,03 / 62,20 | 66,51 | 45,68 | 81,30 s |
| v2.2.0 | 54,81 / 56,40 | 68,05 | 44,34 | 97,06 s |
| v2.1.0 | 48,56 med / 55,91 pk | 61,19 | 1.881,3 (prefill 130K) | no disponible |

Mejoras de motor reportadas en v2.4.0: `profile-ops` con -35,6% de espera, 88,22 ms/step, router sigmoide Wave32 fusionado con -34,6%, y 8K de `CPU-TAIL` dinamico con factores de 3,09x (4K), 2,46x (6K) y 9,3x (3,2K).

## Requisitos de hardware

- VRAM estimada para inferencia: 226,72 GiB de pesos en el contenedor `RAD2`; el autor lo ejecuta en 2 x R9700 (31,86 GiB cada una, 63,7 GiB agregadas) combinando expertos permanentes en VRAM y el resto en 754,5 GiB de DDR4 de dos Xeon Platinum 8160.
- GPU soportadas por el motor: exclusivamente AMD Radeon AI PRO R9700 (`gfx1201`, RDNA 4) en TP=2 segun la configuracion de referencia; el autor indica que no carga en llama.cpp, vLLM ni SGLang.
- Cabeza en consumer GPU: no, 226,72 GiB de pesos excede cualquier GPU de consumo; solo es viable en configuraciones multi-GPU con offload intensivo a CPU.
- Opciones de despliegue: motor `drwolfen/nemochonk-flash-422b-r9700-radiance` v2.4.0 (fork de `StillDeadcode/radiance`), imagen GHCR `ghcr.io/drwolfen/nemochonk-flash-422b-r9700-radiance:v2.4.0` (digest `sha256:2d33bfd0...`).
- Latencia y throughput estimados: 66,10-68,65 tok/s con concurrencia 1, 79,97 tok/s con concurrencia 2, 56,27 tok/s a 114,5K de contexto; 90,4 ms/token aproximados en c=1.
- Requisitos de CPU: AVX-512BW/F obligatorio (sin VNNI ni BF16 en la plataforma de referencia), paginas transparentes de 2 MiB y configuracion dual-NUMA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Derisked `IQ8R MXFP4` (este) | 422B / 24B activos | 262K | 66,10 tok/s c=1 en 2 x R9700 (reportado por el autor) | mistral-5-ecosystem-open-weight-license | Hugging Face, solo motor Radiance |
| `Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked` | 422B / 24B activos | no disponible | no disponible | no disponible | Hugging Face, checkpoint upstream en precision completa |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` | 422B / 24B activos | no disponible | no disponible | licencia Mistral | Hugging Face, pesos base |
| MoE open weight de ~400B comparables (p. ej. Llama-4 Scout 109B/17B activos) | 109B / 17B | 10M | no disponible en esta informacion | Llama 4 Community License | Amplia, soportada en vLLM y llama.cpp |

La comparativa frente a alternativas de la misma categoria no puede completarse con datos verificables: no hay benchmarks publicados del modelo base ni de variantes cuantizadas, y el contenedor Radiance solo es compatible con su motor especifico, lo que limita la portabilidad frente a stacks como vLLM o llama.cpp.

## Limitaciones y advertencias

- El contenedor solo carga en `drwolfen/nemochonk-flash-422b-r9700-radiance` v2.4.0 o superior; cualquier intento de uso en llama.cpp, vLLM o SGLang fallara.
- Hardware de referencia muy especifico (2 x R9700 + 2 x Xeon Platinum 8160 con AVX-512BW); funcionamiento en otras configuraciones no esta documentado ni garantizado.
- Riesgo de alucinacion inherente a modelos generativos de 422B sin datos de evaluacion publicados que lo cuantifiquen.
- Licencia `mistral-5-ecosystem-open-weight-license` con clausulas no verificadas en esta informacion: revisar `LICENSE.md` antes de cualquier uso comercial o redistribucion.
- El etiquetado "derisked" sugiere una fase de mitigacion de riesgos en ciberseguridad, pero el modelo no debe usarse como sustituto de controles de seguridad reales.
- Las metricas de rendimiento proceden del autor del contenedor y no estan verificadas de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-25: soporte y comunidad no demostrados.
- El conjunto de datos de entrenamiento, la presencia de RLHF/DPO y los sesgos conocidos no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Muoniolalusta/NemoChonk-Flash-422B-A24B-Derisked-Radiance-IQ8R-MXFP4
- Checkpoint base derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor Radiance (repositorio del autor): https://github.com/drwolfen/nemochonk-flash-422b-r9700-radiance
- Release v2.4.0: https://github.com/drwolfen/nemochonk-flash-422b-r9700-radiance/releases/tag/v2.4.0
- Fork upstream de Radiance: https://codeberg.org/StillDeadcode/radiance
