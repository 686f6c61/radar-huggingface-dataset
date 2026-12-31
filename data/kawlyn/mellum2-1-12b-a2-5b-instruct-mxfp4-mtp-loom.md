# Kawlyn/mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom

## Resumen
Mellum2.1-12B-A2.5B-Instruct en formato MXFP4 con predicción multi-token (MTP) empaquetado para Loom (`hrx-loom`), una alternativa de inferencia para GPUs AMD Radeon RX 9070 XT (gfx1201, RDNA4, 16 GB de VRAM). Lo publica el usuario Kawlyn, pero el modelo base es de JetBrains: un Mixture-of-Experts de 12B parámetros totales y 2,5B activos orientado a código, con 64 expertos y 8 activos.

El paquete no contiene pesos: solo configuración (`model.json` y presets) que apunta al GGUF `mtp/Mellum2.1-12B-A2.5B-Instruct-MTP-MXFP4_MOE.gguf` (7,27 GB) alojado en `JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF`. La propuesta es servir el modelo en una GPU de consumo AMD con contexto de 65.536 tokens, decodificación especulativa MTP (`d=3`) y kernels nativos MXFP4 para los expertos MoE.

Es relevante porque hasta ahora el ecosistema de inferencia de bajo nivel para RDNA4 estaba dominado por llama.cpp/ROCm; este paquete demuestra ganancias medibles de throughput y latencia en una tarjeta de 16 GB mediante un runtime específico (loom-serve) y un preset ajustado a esa VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (64 expertos, 8 activos) con Sliding-Window Attention 3:1, YaRN y NextN Multi-Token Prediction (MTP, `d=3`) |
| Parametros totales | 12B (denominación del modelo) |
| Parametros activos | 2,5B (denominación del modelo) |
| Longitud de contexto | 65.536 tokens (preset `chat-16gb`); escalado global con YaRN |
| Tipos de cuantizacion | MXFP4 (expertos y pesos cuantizados en MXFP4; GGUF de 7,27 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `Mellum2.1-12B-A2.5B-Instruct-MTP-MXFP4_MOE.gguf`) + configuración propia de Loom (`model.json`, `hrx-loom`) |

## Arquitectura y entrenamiento
El modelo es un Mixture-of-Experts de 64 expertos con 8 activos por token, pensado para generación de código y texto. Incorpora tres elementos técnicos destacados: atención de ventana deslizante en proporción 3:1 respecto a la atención global completa (SWA), escalado global de contexto mediante YaRN y decodificación especulativa con NextN Multi-Token Prediction (MTP) de profundidad 3, que predice varios tokens por paso para acelerar la decodificación.

El paquete distribuido aquí no reentrena el modelo: solo cambia el formato de pesos a MXFP4 y aporta kernels nativos `mxfp4/mxfp4` para el MoE, junto con soporte de MTP y SWA en el runtime Loom (`hrx-loom v0.3.0`). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento; esos datos no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y de código, con un preset y benchmarks específicamente orientados a cargas de código.
- Razonamiento multi-turno dentro de un contexto de hasta 65.536 tokens.
- Soporte de tool calling estilo Hermes, validado de extremo a extremo dentro de Lemonade Server.
- Decodificación especulativa MTP (`d=3`) para aumentar el throughput de decodificación.
- Ejecución local en GPU AMD RDNA4 con cuantización MXFP4 nativa.
- Modo de pensamiento desactivado en el preset documentado (`thinking=never`); no se documenta el comportamiento con etiquetas think activas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Autocompletado y asistencia de código en IDE local: con 65.536 tokens de contexto y un decode de 258 tok/s en pruebas de código sobre RX 9070 XT, el modelo puede mantener el fichero abierto y el historial de la conversación sin salir de la GPU local.
- Generación de código en pipelines de CI/CD: el soporte de tool calling tipo Hermes permite integrarlo como paso que invoca herramientas (linters, ejecución de tests) y revierte con el resultado.
- Revisión automática de pull requests: el contexto extendido permite cargar el diff junto con varios ficheros relacionados y producir comentarios coherentes sobre el conjunto.
- Servidor de chat personal en Lemonade: `lemonade pull` y el preset `chat-16gb` permiten levantar un endpoint local en una sola GPU de 16 GB con cold load de 2,67 s.
- Procesado de documentos largos con prefill alto: entre 9,5K y 11,7K tok/s de prefill para prompts de 1K–8K tokens, adecuado para resumir o preguntar sobre ficheros extensos antes de generar la respuesta.
- Agente de código de varios pasos: combinando tool calling, contexto largo y MTP para bajar la latencia por paso, encaja en tareas de edición multi-fichero sobre un repositorio de tamaño medio.

## Benchmarks y rendimiento
Resultados publicado en la model card sobre AMD Radeon RX 9070 XT (16 GB), preset `chat-16gb` (`ctx=65536, rows=4, prefill=1024, depth=3`), comparando Loom con MTP `d=3` frente a llama.cpp ROCm `b12973` sin MTP:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 48,9 | 218,1 | 90,3 | 81,2 | 408,7 | 91,7 |
| `essay` | 51,1 | 47,2 | 218,2 | 124,8 | 548,3 | 593,2 |
| `code` | 24,6 | 47,6 | 258,0 | 138,8 | 1384,8 | 714,6 |
| `1k_pp` | 106,5 | 211,8 | 192,6 | 130,2 | 9588,7 | 4820,3 |
| `2k_dec` | 203,1 | 369,5 | 180,5 | 134,5 | 10018,2 | 5507,3 |
| `8k_pp` | 783,1 | 1124,5 | 174,6 | 125,1 | 10243,0 | 7132,9 |
| `8k_dec` | 688,7 | 1061,1 | 181,9 | 130,2 | 11665,4 | 7571,7 |

Resumen de las cifras destacadas por el autor:
- Carga en frío de 2,67 s frente a 4,12 s (1,54× más rápido).
- Decode de código: 258,0 tok/s (+85,9 %); decode de essay: 218,2 tok/s (+74,8 %).
- Prefill de 9,6K–11,7K tok/s (1,54×–1,99× frente a llama.cpp).
- 90/90 tests de kernels GPU superados (57/59 kernels lanzados cubiertos; MoE `mxfp4/mxfp4`, MTP y SWA nativos).

No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware
- VRAM: el preset apunta a 16 GB (`--memory_bytes=15000000000`, 15 GB) con `state_slab_bytes=4mib` y `weight_slab_bytes=64mib`; el GGUF MXFP4 ocupa 7,27 GB en disco.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4). No se documenta soporte para otras GPU en esta ficha.
- GPU de consumo: sí, cabe en una RX 9070 XT de 16 GB; no hay datos para GPUs NVIDIA o de menor VRAM.
- Despliegue: Lemonade Server (`lemonade pull`) o `loom-serve` en modo standalone con `--preset=chat-16gb --workers=8`. No hace falta llama.cpp con el runtime Loom, aunque se usa como referencia de comparación (ROCm `b12973`).
- Latencia y throughput: TTFT de 24,6 ms en el caso `code` y 203,1 ms en `2k_dec`; decodificación entre 90,3 y 258,0 tok/s; prefill entre 408,7 y 11.665,4 tok/s según el caso (ver tabla anterior).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom (este) | 12B totales / 2,5B activos (MoE, 64 expertos) | 65.536 | 258 tok/s en código y 90/90 tests de kernel superados en RX 9070 XT (solo pruebas de inferencia, sin benchmarks de calidad) | Apache-2.0 | Hugging Face (solo config y presets; pesos en JetBrains) |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF | 12B / 2,5B activos | no disponible en la información | No se documentan cifras en esta ficha | Apache-2.0 | Hugging Face (revisión `a7b59537ac5f9405d641b1dbef6ba3a6ba8c0ab1`) |
| llama.cpp ROCm `b12973` (no MTP) sirviendo el mismo GGUF | Mismos pesos | no disponible | TTFT 218,1 ms y 81,2 tok/s en `short`; 138,8 tok/s en `code` | según el runtime | Referencia usada en la model card |

No se proporcionan otros modelos comparables de la misma categoría (MoE de código de 12B) en la información disponible.

## Limitaciones y advertencias
- Este repositorio no contiene pesos: es un paquete de configuración; la descarga real exige el GGUF de JetBrains, la revisión fijada y la verificación de la SHA-256 indicada en la model card.
- El preset está calibrado para RX 9070 XT (gfx1201, 16 GB). No se documenta compatibilidad con otras GPU AMD (¿RDNA3, CDNA?) ni con GPUs NVIDIA; usarlo fuera de ese objetivo requiere recalibrar presets.
- `thinking=never` en el preset de referencia; no hay datos sobre calidad de razonamiento con pensamiento activado.
- Riesgo de alucinación inherente a los modelos de código: no se documentan evaluaciones de fidelidad factual ni de seguridad.
- Idiomas soportados y sesgos: no disponibles. No hay evaluación multilingüe.
- La licencia Apache-2.0 la hereda el modelo base; el paquete de configuración publicado aquí declara Apache-2.0, pero conviene revisar los términos del repositorio de JetBrains si el uso es comercial.
- La cuantización MXFP4 degrada la precisión respecto a los pesos completos del modelo base; no se publican comparativas de calidad frente a BF16/FP16.
- El runtime Loom está en versión `0.3.0`; la estabilidad para producción no se documenta explícitamente.
- El repositorio tiene muy baja tracción (36 descargas, 0 likes) y se ha creado el 25 de diciembre de 2026; el soporte y el mantenimiento pueden no estar garantizados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF (revisión `a7b59537ac5f9405d641b1dbef6ba3a6ba8c0ab1`)
- Repositorio de scripts y modelos para RX 9070 XT Loom: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
