# fraQtl/mistral-7b-instruct-v0.3-kv-sidecars

## Resumen

fraQtl KV-Cache Compression Sidecars para Mistral-7B-Instruct-v0.3 es un conjunto de artefactos de calibración (sidecars) que permiten comprimir la caché KV del modelo base dentro de vLLM sobre NVIDIA A100, sin modificar los pesos originales. No es un modelo nuevo: es un adaptador de infraestructura que se acopla al runtime propietario `fraqtl` (backend de atención out-of-tree para vLLM) para almacenar las claves y valores en un formato de página comprimida. El resultado es una capacidad de caché KV de 997.200 tokens a 8K frente a 412.544 en fp16 y 825.104 en fp8-KV, es decir, 2,4 veces la de fp16 y 1,2 veces la de fp8.

El modelo base es Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7.000 millones de parámetros con ventana nativa de 32K tokens y licencia Apache 2.0. Los sidecars se calibran por capa y por cabeza KV sobre wikitext-2-raw-v1 y se consumen directamente por el kernel de atención, que opera sobre las páginas comprimidas a velocidad de tensor core sin paso de descompresión previo. Esto permite aumentar el número de usuarios concurrentes o la longitud de contexto dentro de un presupuesto de memoria fijo.

La relevancia es operativa: equipos que sirven LLMs con vLLM y están limitados por el coste de la caché KV por token pueden duplicar la concurrencia o el contexto sin cambiar de GPU. Las contrapartidas son claras: el runtime es propietario (aunque gratuito para evaluación), solo funciona en Ampere SM80 (A100), requiere vLLM 0.20.2 exacto y la decodificación batch-1 es ligeramente inferior a fp16 y fp8 en todos los puntos medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral-7B-Instruct-v0.3); los sidecars son bases propias calibradas por capa y cabeza KV |
| Parametros totales | 7.000 millones (modelo base); sidecars: rank 16/128 para K y rank 32/128 para V por capa y cabeza KV |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K nativos (receipted a 8K y 32K); no validado a 128K por colapso del modelo base bajo extensión YaRN |
| Tipos de cuantizacion | Caché KV: subespacio protegido en alta precisión + cola INT4 en dimensiones restantes (receta `sm80_k16prot_k112i4_v32prot_v96i4_rv128`); pesos del modelo base sin modificar |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 (sidecars y receipts); runtime `fraqtl` propietario, gratuito para verificación y evaluación; pesos base bajo licencia de Mistral |
| Formato de pesos | Artefactos de calibración (sidecars K + V); los pesos del modelo base se descargan por separado desde `mistralai/Mistral-7B-Instruct-v0.3` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 7B parámetros con atención de múltiples cabezas y ventana nativa de 32K tokens. Los sidecars no alteran los pesos: son artefactos de calibración que definen, para cada capa y cada cabeza KV, una base propia que separa un subespacio protegido de alta precisión (rank 16 de 128 para K, rank 32 de 128 para V) y una cola cuantizada a INT4 sobre las 112 y 96 dimensiones restantes respectivamente. El rank lógico se mantiene en 128: no hay truncamiento, solo compresión de precisión selectiva.

La calibración se realiza sobre wikitext-2-raw-v1: 16 secuencias de 1.024 tokens para el sidecar K (split de test) y 128 secuencias con 65.536 tokens totales para el sidecar V, sin datos de tareas, benchmarks ni contenido de tests de recuperación. El método exacto de calibración del subespacio protegido no está publicado; los sidecars son el artefacto suficiente para ejecutar y verificar las métricas. La innovación técnica clave es que el kernel de atención consume las páginas comprimidas directamente a velocidad de tensor core, sin descompresión intermedia, de modo que la ganancia de capacidad no penaliza el ancho de banda de decodificación. El runtime se integra mediante el mecanismo estándar de plugins out-of-tree de vLLM (`vllm.general_plugins`).

## Capacidades

- Generación de texto en inglés heredada del modelo base Mistral-7B-Instruct-v0.3.
- Compresión de caché KV en tiempo de escritura con formato de página comprimida (subespacio protegido + cola INT4).
- Lectura de páginas comprimidas directamente por el kernel de atención, sin paso de descompresión.
- Aumento de la capacidad de caché KV por GPU: 997.200 tokens a 8K y 937.568 a 32K en A100-80GB.
- Recuperación exacta verificada mediante needle-in-a-haystack: 21/21 por brazo a 8K y 32K (126/126 total).
- Integración con vLLM 0.20.2 mediante plugin out-of-tree; registro automático en cada proceso worker del motor.
- No incluye tool calling, agentes, visión ni audio propios; esas capacidades dependen exclusivamente del modelo base.

## Casos de uso

- Servicio de chat multi-turno con alta concurrencia: con 997.200 tokens de pool KV a 8K en una sola A100-80GB, se pueden mantener aproximadamente 2,4 veces más sesiones simultáneas que con fp16, reduciendo el coste por usuario en despliegues de atención al cliente.
- Procesamiento de documentos largos dentro de un presupuesto fijo: a 32K de contexto el pool retiene 937.568 tokens, lo que permite analizar contratos, informes o expedientes completos sin fragmentar en trozos ni añadir GPUs.
- Evaluación de recuperación en contextos largos: los grids NIAH con 7 profundidades y 3 claves por contexto permiten validar que la compresión no degrada la recuperación antes de pasar a producción.
- Serving de asistentes internos con vLLM: el plugin se instala con `pip install` del wheel y se registra automáticamente en todos los workers, sin cambios en el código de la aplicación ni en los pesos del modelo.
- Reducción de coste de infraestructura en clústeres A100 existentes: al duplicar la capacidad de caché por GPU, se puede consolidar la carga de varias instancias en menos nodos manteniendo el mismo SLA de latencia.
- Reproducción y auditoría de resultados: el script `fraqtl_repro_receipts.py` permite regenerar las tablas de tres brazos con resultados NIAH por brazo en aproximadamente 12 dólares de tiempo de A100 alquilada, útil para validación interna antes de adoptar el runtime.

## Benchmarks y rendimiento

Datos medidos en A100-80GB, vLLM 0.20.2, CUDA graphs activadas, prefix caching desactivado, batch 1. Tres brazos: fraQtl D2, fp16 (vLLM estándar) y fp8-KV (`kv_cache_dtype=fp8`).

| ctx | Brazo | Decode tok/s | NIAH | Pool KV (tokens) |
|---|---|---:|---|---:|
| 8K | fraQtl D2 | 85,7 | PASS | 997.200 |
| 8K | fp16 | 90,39 | PASS | 412.544 |
| 8K | fp8 | 90,05 | PASS | 825.104 |
| 32K | fraQtl D2 | 76,84 | PASS | 937.568 |
| 32K | fp16 | 77,98 | PASS | 407.760 |
| 32K | fp8 | 82,81 | PASS | 799.952 |

En decodificación batch-1, limitada por pesos en estos contextos, D2 queda por debajo de fp16 y fp8 en todas las celdas: 85,7 frente a 90,39 y 90,05 a 8K; 76,84 frente a 77,98 y 82,81 a 32K. La recuperación NIAH es 21/21 por brazo en cada contexto publicado (126/126 total). La reproducción independiente del 3 de julio de 2026 repitió las seis celdas por la ruta pública del repositorio: todas con NIAH PASS, pools KV de fp16 y fp8 idénticos byte a byte a los receipts y decode D2 de 85,51 tok/s a 8K.

## Requisitos de hardware

- GPU: NVIDIA Ampere SM80 exclusivamente (A100). Hopper y Blackwell no están soportados todavía.
- VRAM: las mediciones se realizaron en A100-80GB; el pool KV de 997.200 tokens a 8K corresponde a esa configuración. No se publican cifras para otras capacidades de VRAM.
- GPU de consumo: no soportado; el runtime requiere SM80 y no hay builds para RTX 3090, RTX 4090 ni arquitecturas posteriores.
- Motor de inferencia: vLLM 0.20.2 con torch 2.11.0 (stack validado por los receipts); integración vía plugin `vllm.general_plugins`.
- Sistema operativo: Linux.
- Despliegue: instalación del wheel propietario `fraqtl-sm80-runtime` más los sidecars de este repositorio; no compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación batch-1 de 85,7 tok/s a 8K y 76,84 tok/s a 32K; no se publican cifras de throughput con batch mayor.

## Comparativa con modelos similares

| Solución | Parámetros | Contexto | Pool KV a 8K (A100-80GB) | Decode 8K (tok/s) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| fraQtl D2 sobre Mistral-7B-Instruct-v0.3 | 7B | 32K | 997.200 | 85,7 | Apache 2.0 (sidecars); runtime propietario | Hugging Face, solo A100 |
| Mistral-7B-Instruct-v0.3 con fp16 KV (vLLM) | 7B | 32K | 412.544 | 90,39 | Apache 2.0 | Hugging Face, amplia |
| Mistral-7B-Instruct-v0.3 con fp8-KV (vLLM) | 7B | 32K | 825.104 | 90,05 | Apache 2.0 | Hugging Face, amplia |
| fraQtl sobre Qwen3-4B-Instruct-2507 | 4B | 128K (receipted) | No disponible en esta ficha | No disponible | Apache 2.0 (sidecars); runtime propietario | Hugging Face, solo A100 |

## Limitaciones y advertencias

- El runtime `fraqtl` es propietario: gratuito para verificación y evaluación, pero su licencia debe revisarse antes de un uso comercial en producción.
- Solo funciona en NVIDIA Ampere SM80 (A100); no hay soporte para Hopper, Blackwell ni GPUs de consumo.
- Requiere vLLM 0.20.2 y torch 2.11.0 exactos; otras versiones no están validadas por los receipts.
- Decodificación batch-1 inferior a fp16 y fp8 en todos los puntos medidos (hasta un 5,2 % menos a 8K y un 7,2 % menos a 32K frente a fp8).
- Contexto máximo validado de 32K: el modelo base colapsa bajo extensión YaRN más allá de 32K y fp16 también falla la puerta de recuperación en ese régimen.
- Solo inglés; no se han validado capacidades multilingües con esta configuración.
- El método de calibración del subespacio protegido no está publicado, lo que limita la auditabilidad interna del artefacto.
- Riesgo de alucinación y sesgos heredados del modelo base Mistral-7B-Instruct-v0.3, no evaluados en esta ficha.
- No se publican cifras de throughput con batch mayor ni de latencia bajo carga concurrente; las métricas disponibles son batch-1.
- El repositorio tiene 0,0 GB y 37 descargas: ecosistema muy pequeño, sin validación comunitaria independiente más allá de la reproducción del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/mistral-7b-instruct-v0.3-kv-sidecars
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Runtime `fraqtl` y procedencia del build: https://huggingface.co/fraQtl/fraqtl-sm80-runtime
- Licencia del runtime: https://huggingface.co/fraQtl/fraqtl-sm80-runtime/blob/main/LICENSE
- Kit complementario Qwen3-4B-Instruct-2507: https://huggingface.co/fraQtl/qwen3-4b-instruct-2507-kv-sidecars
- Receipts originales: `receipts/` en el repositorio
- Reproducción independiente: `receipts/repro_2026_07_03/` en el repositorio
- Script de reproducción: `fraqtl_repro_receipts.py` en el repositorio
