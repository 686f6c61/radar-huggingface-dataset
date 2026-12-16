# mechanical-dance/Majorana-1-MLX

## Resumen

Majorana-1-MLX es un empaquetado para Apple Silicon del modelo Majorana-1 de SyzygyResearch, una cuantizacion trellis del Inkling 2 Mini de thinkingmachines (arquitectura MoE de 48 capas, 128 expertos con top-8 y ventana de atencion deslizante de 1024 tokens). El repositorio no recuantiza los pesos: traslada los tensores trellis de GGUF a safetensors byte a byte y anade un cargador MLX, kernels Metal de decodificacion trellis y un lanzador para oMLX 0.8.6rc2.

Su relevancia radica en el tamano: 6,88 GB de pesos, por debajo de los 20,40 GB del checkpoint NVFP4 de referencia y de los cuantizados nativos de oMLX (oQ2h de 11,12 GB y oQ3h de 13,99 GB). En un M5 Max de 64 GB alcanza 69,4 tok/s de decodificacion con el drafter DSpark incluido, dentro del 3 % de los 71,3 tok/s del checkpoint NVFP4, con un footprint adicional de proceso de ~3 GB (p50) y ~4 GB (p90). Esta pensado para ejecutar un modelo MoE de gran capacidad en memoria unificada de Apple Silicon con sobrecarga reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Inkling 2 Mini): 48 capas, 128 expertos top-8, SWA de 1024 tokens |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana deslizante de 1024 tokens en la arquitectura base) |
| Tipos de cuantizacion | Trellis quantization (pesos almacenados); recuantizacion opcional de pesos densos a 8-bit affine en carga (`MAJORANA_DENSE_AFFINE8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards) + `mtp.safetensors` para el drafter DSpark/MTP |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de thinkingmachines, un transformer MoE con 48 capas, 128 expertos y enrutamiento top-8, con atencion de ventana deslizante de 1024 tokens. Majorana-1 aplica cuantizacion trellis sobre ese checkpoint. Este repositorio MLX conserva los tensores trellis codificados y los tensores BF16 como vista `uint16` bit-identica, sin modificar ningun byte respecto al GGUF original (`Majorana-1.gguf`, revision `7da69d7`).

La innovacion tecnica del empaquetado es la capa de ejecucion: kernels Metal de decodificacion trellis (`trellis_mlx/`), cargador MLX (`model/majorana_model/`) y lanzador oMLX (`code/serve/launch.py`). Incluye decodificacion especulativa mediante el drafter DSpark/MTP de Inkling 2 Mini (`mtp.safetensors`), activado por defecto por oMLX 0.8.6rc2. Los valores por defecto incluyen embedding trellis en GPU, activaciones y prefill en BF16, kernel de verificacion rows-attention y proyecciones q/k/v divididas en los pases de verificacion del bucle. La unica perdida opcional ocurre en carga: recuantizacion de pesos densos (no expertos) a 8-bit affine para acelerar. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en tareas de agente multi-turno (probado con sondas de 40 turnos).
- Edicion e investigacion de codigo en tareas de agente: 9/10 en un conjunto de 10 tareas de edicion/investigacion.
- Resolucion de incidencias de software: 20/25 en SWE-bench Verified (80 %; 3 de 25 agotaron el limite de 1200 s por instancia).
- Soporte de tool calling: la sonda de agente menciona hasta 100 llamadas a herramientas por tarea.
- Decodificacion especulativa con drafter DSpark/MTP integrado (multi-token prediction).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion local en Mac: el modelo resuelve tareas de edicion e investigacion de codigo (9/10 en el conjunto de prueba) con un footprint de 6,88 GB de pesos, adecuado para portatiles y estaciones Apple Silicon sin GPU dedicada.
- Resolucion automatizada de incidencias (SWE-bench): con 20/25 resueltas en SWE-bench Verified, puede integrarse en pipelines que reciben un issue y generan un parche, siempre con limite de tiempo por instancia (3 de 25 agotaron los 1200 s).
- Asistente de codigo en IDE con API compatible OpenAI: el lanzador expone el modelo como `majorana-1` via API OpenAI-compatible en oMLX, lo que permite conectarlo a clientes existentes sin adaptadores.
- Ejecucion concurrente con otro modelo en la misma maquina: bajo carga concurrente con un segundo modelo de ~19 GB la decodificacion cae aproximadamente a la mitad, pero el overhead de memoria se mantiene plano y no se observo swapping en 3 repeticiones; util para servir dos agentes en un mismo Mac de 64 GB.
- Prototipado de agentes multi-turno con tool calling: la sonda de 40 turnos con hasta 100 llamadas a herramientas valida el bucle de agente; sirve para desarrollar y depurar flujos de agente antes de desplegarlos en infraestructura mayor.
- Inferencia local con presupuesto de memoria ajustado: al ser el unico de los cuatro checkpoints comparados por debajo de 10 GB, es la opcion para Macs con menos memoria unificada donde oQ2h (11,12 GB) o NVFP4 (20,40 GB) no caben.

## Benchmarks y rendimiento

Rendimiento medido en M5 Max de 64 GB con oMLX 0.8.6rc2, sonda de agente de 40 turnos, T=0.6, media de 3 repeticiones, con drafter activado en todos los casos:

| Modelo | Pesos | Decode tok/s | Prefill s/turno | Overhead p50 | Overhead p90 |
|---|---|---|---|---|---|
| Majorana-1 | 6,88 GB | 69,4 (68,5 / 69,5 / 70,1) | 2,21 | ~3,0 GB | ~4,1 GB |
| oQ2h | 11,12 GB | 86,1 (85,4 / 87,4 / 85,6) | 1,70 | ~2,6 GB | ~4,6 GB |
| oQ3h | 13,99 GB | 79,6 (80,1 / 79,4 / 79,2) | 1,70 | ~2,3 GB | ~4,0 GB |
| Inkling 2 Mini (NVFP4) | 20,40 GB | 71,3 (71,6 / 69,8 / 72,6) | 1,57 | ~1,6 GB | ~2,6 GB |

Resultados de tareas:

| Evaluacion | Resultado |
|---|---|
| SWE-bench Verified | 20/25 resueltas (80 %); 20/22 entre instancias puntuadas (90,9 %) |
| Conjunto de agente (10 tareas de edicion/investigacion) | 9/10 (el fallo agoto las 100 llamadas a herramientas sin anadir los tests requeridos) |

## Requisitos de hardware

- VRAM/memoria unificada: 6,88 GB de pesos mas ~3 GB (p50) y ~4 GB (p90) de overhead de proceso; en torno a 10 GB en total en uso tipico.
- Hardware objetivo: Apple Silicon con Metal (probado en M5 Max de 64 GB). No hay soporte para GPU NVIDIA/AMD en este empaquetado.
- Cabida en GPU de consumo: si, en Macs con memoria unificada suficiente (el modelo completo cabe por debajo de 10 GB).
- Despliegue: exclusivamente oMLX 0.8.6rc2 (tag de GitHub, no release de Homebrew; instalacion en venv de Python 3.11). MLX u oMLX estandar no pueden cargar estos pesos sin el cargador y los kernels de `code/`.
- Latencia y throughput: 69,4 tok/s de decode y 2,21 s/turno de prefill en M5 Max de 64 GB con drafter activado.
- API: endpoint OpenAI-compatible en el puerto configurado (ejemplo: 8732 en localhost).

## Comparativa con modelos similares

| Modelo | Pesos | Decode tok/s (M5 Max) | Prefill s/turno | Overhead p50 | Notas |
|---|---|---|---|---|---|
| Majorana-1 (este) | 6,88 GB | 69,4 | 2,21 | ~3,0 GB | Trellis quant, drafter DSpark, licencia Apache 2.0 |
| oQ2h (oMLX nativo) | 11,12 GB | 86,1 | 1,70 | ~2,6 GB | Cuantizacion mixta trellis nativa de oMLX; 10/10 en el conjunto de agente |
| oQ3h (oMLX nativo) | 13,99 GB | 79,6 | 1,70 | ~2,3 GB | Cuantizacion mixta trellis nativa de oMLX |
| Inkling 2 Mini NVFP4 (modelopt) | 20,40 GB | 71,3 | 1,57 | ~1,6 GB | Checkpoint NVFP4 de referencia (`Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality`) |

Majorana-1 es el mas pequeno de los cuatro y el unico por debajo de 10 GB; su velocidad de decode y su overhead se acercan al checkpoint NVFP4, mientras que las variantes oQh intercambian mas memoria por una decodificacion mas rapida. Licencias de los modelos comparados: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 exactamente: el lanzador rechaza otras versiones, y es un tag de GitHub, no una release de Homebrew.
- Dependencia de codigo incluido: MLX u oMLX estandar no cargan los pesos sin el cargador y los kernels Metal de `code/`; los kernels se compilan en el primer uso.
- Recuantizacion por defecto con perdida: `MAJORANA_DENSE_AFFINE8=1` recuantiza los pesos densos a 8-bit affine en carga; puede desactivarse con `MAJORANA_DENSE_AFFINE8=0`.
- Rendimiento inferior a oQ2h y oQ3h en decode (69,4 frente a 86,1 y 79,6 tok/s) y en prefill (2,21 frente a 1,70 s/turno), a cambio de menor huella.
- Bajo carga concurrente con un segundo modelo de ~19 GB, la decodificacion cae aproximadamente a la mitad.
- En SWE-bench Verified, 3 de 25 instancias agotaron el limite de 1200 s y se contaron como no resueltas; el limite de tiempo es un factor practico en produccion.
- En el conjunto de agente fallo 1 de 10 tareas por agotar las 100 llamadas a herramientas; los presupuestos de tool calling deben dimensionarse.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de la licencia.
- Solo Apple Silicon: no hay ruta de despliegue para GPU NVIDIA/AMD documentada en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mechanical-dance/Majorana-1-MLX
- Modelo base: https://huggingface.co/SyzygyResearch/Majorana-1
- Modelo de origen (Inkling 2 Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint MLX de referencia: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality
- oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
