# jalenluorion/Qwen3.8-Flash-Next-moved-store

## Resumen

Qwen3.8-Flash-Next-moved-store es un empaquetado del modelo Qwen/Qwen3.8-Flash-Next de 180.000 millones de parametros, publicado por el usuario jalenluorion para el motor de inferencia C++/Metal denominado prefetchable-store, orientado a Macs con Apple Silicon de 16 GB o mas de RAM. El modelo original es un transformer MoE (mixture-of-experts) con 48 capas y 24.576 expertos enrutados (512 por capa, top_k = 10), mas una memoria n-gram de 51.200 millones de parametros con 16 filas por token.

La particularidad de este repositorio es que los pesos no residen en memoria: los 24.576 expertos enrutados y las filas de memoria n-gram se almacenan en SSD y se transmiten de forma asincrona a una cache de memoria bloqueada de tamano acotado, mediante routers de prefetch con lag 4 (mlp_k4) que predicen los expertos de las cuatro capas siguientes. Solo las proyecciones de atencion, las normas, los embeddings y los routers permanecen residentes en memoria (~4,9B parametros en q8).

Es relevante porque demuestra una via para ejecutar modelos MoE de escala 180B en hardware de consumo (Mac base M4 de 16 GB) con 127 GB de SSD libre, a cambio de un throughput muy bajo (4-6 tok/s) y una calidad aproximada en modo fast. El modelo upstream incluye atencion hibrida Gated DeltaNet + QSA y conexiones hiper-residuales (4x hyper-connections), pero este empaquetado excluye la torre de vision y la capa MTP, por lo que es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 48 capas con patron LLLQ (36 Gated DeltaNet + 12 sparse QSA), 4x hyper-connections, hidden 2560 |
| Parametros totales | 180B (120,8B expertos enrutados + 51,2B memoria n-gram + ~4,9B residentes + ~576M routers) |
| Parametros activos | 10 expertos por token de 512 por capa (top_k = 10) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos 4-bit affine (aff4_g64, grupo 64); residentes 8-bit affine (resident_q8, grupo 64); memoria n-gram int8 con escala f16 por fila (int8_row_ngram); routers q8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (embeddings y residentes), binarios propios (.bin) para expertos y n-gram, npz para routers, manifiesto moved-store.json |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-Flash-Next emplea una arquitectura MoE con atencion hibrida: 48 capas que alternan 36 capas Gated DeltaNet (atencion lineal con estado recurrente) y 12 capas sparse QSA, con 4x hyper-connections y dimension oculta de 2560. Cada capa enruta tokens a 10 de sus 512 expertos, lo que da 24.576 expertos en total. Ademas incorpora una memoria n-gram de 51,2B parametros con 16 filas por token, que actua como memoria asociativa recuperada por IDs de token.

Este repositorio no contiene el checkpoint completo, sino una reempaquetacion para el motor prefetchable-store: los expertos y la memoria n-gram viven en SSD y se cargan bajo demanda; los routers de prefetch mlp_k4 (unos 576M parametros) predicen con 4 capas de antelacion que expertos se necesitaran, y las filas n-gram se prefetchean inmediatamente a partir de los IDs de token. El motor ofrece dos modos: exact (ejecucion sin perdidas respecto a los pesos almacenados, con 62/64 de acuerdo top-1 frente a la referencia bf16) y fast (politica de enrutamiento consciente de cache con reutilizacion sticky beta=0,15, numero dinamico de expertos dynk=0,80 y descarte de expertos ausentes, con 0,22547 KL y 85,03% top-1).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo solo texto (la torre de vision y la capa MTP del modelo upstream no estan incluidas).
- Razonamiento multi-paso y sesiones de agente: el autor reporta sesiones de OpenCode con contexto de 8k-10k tokens completando un benchmark de correccion de bugs en 2m36s y 3m01s.
- Ejecucion con dos modos de calidad: exact (sin perdidas) y fast (aproximado, con enrutamiento dinamico).
- Servidor local con API compatible con OpenAI y Anthropic (dmserve.py), integrable con OpenCode.
- Decodificacion especulativa experimental mediante un drafter de difusion por bloques DFlash v5 (5 capas, block=8, 563,7 MB) con tau final de 1,418/8.
- Compensador residual experimental DMC1 (rank=128, 188,7 MB) que mejora el KL en bucle cerrado de 0,263358 a 0,247207.
- Puertas de cache sticky DMG2-SW experimentales que reducen la tasa de fallos LRU simulada un 58,66%.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un MoE de 180B en un Mac de 16 GB: el modelo permite ejecutar el modelo completo en Apple Silicon base M4 con 3 GB de cache y 127 GB de SSD libre, a 4,3-4,4 tok/s en modo exact y 5,9-6,0 tok/s en modo fast, sin necesidad de GPU dedicada ni servidores.
- Sesiones de agente de codigo en local: mediante el servidor dmserve.py con API compatible con OpenAI y Anthropic, el modelo se integra en OpenCode y completa tareas multi-paso de correccion de bugs con contexto de 8k-10k tokens, con TTFT de 81,6 s en prompt frio de 7.598 tokens y 3,3 s en system prompt caliente.
- Prototipado de investigacion sobre enrutamiento MoE con almacenamiento en SSD: los modos exact y fast, junto con los routers de prefetch lag-4, permiten estudiar politicas de cache, descarte de expertos y reutilizacion sticky con metricas de KL y acuerdo top-1 frente a referencia bf16.
- Evaluacion de decodificacion especulativa: el drafter DFlash v5 y el compensador residual DMC1 permiten medir ganancias de throughput (proyecciones simuladas de 14,69-17,88 tok/s en M4 32 GB y 31,38-38,82 tok/s en M4 Max 64 GB) y de calidad en bucle cerrado.
- Despliegue de un asistente de texto sin conexion en estaciones de trabajo Mac: el perfil mac descarga 126,46 GB en 75 ficheros y arranca con un comando de chat, util para entornos con requisitos de privacidad y sin acceso a la nube.
- Benchmarking de motores de inferencia C++/Metal: el repositorio incluye manifiesto con checksums SHA-256, presets de modo y metadatos de tensores, lo que facilita comparar implementaciones y verificar paridad (0/42 diferencias C++/Metal en el drafter).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo top-1 modo exact vs. referencia bf16 | 62/64 |
| KL modo fast (plain) | 0,22547 |
| Top-1 modo fast (plain) | 85,03% |
| KL modo fast vs. W3_g64 | 0,24824 vs. 0,28951 |
| Top-1 modo fast vs. W3_g64 | 83,77% |
| KL DMG2-SW (cache-sticky gates) | 0,08806 (frente a 0,28951 de W3_g64) |
| Delta NLL DMG2-SW | +0,03297 |
| Top-1 DMG2-SW | 91,54% |
| Reduccion de fallos LRU simulada (DMG2-SW) | -58,66% (0,270505 a 0,111824) |
| Drafter DFlash v5: tau final | 1,418/8 (acc0=0,2852, acc1=0,1523, acc2=0,1211) |
| Drafter DFlash v5: latencia | 6,54 ms Metal / 13,86 ms CPU por pasada |
| Compensador DMC1: KL en bucle cerrado fast | 0,263358 a 0,247207 |
| Compensador DMC1: top-1 | 0,8142 a 0,8259 |
| Throughput M4 16 GB modo exact | 4,3-4,4 tok/s (692 MB/tok) |
| Throughput M4 16 GB modo fast | 5,9-6,0 tok/s (481-485 MB/tok) |
| Throughput M4 32 GB modo fast (simulado) | 5,9-6,0 tok/s; con proyeccion especulativa 14,69-17,88 tok/s |
| Throughput M4 Max 64 GB (simulado) | 31,38-38,82 tok/s con proyeccion especulativa |
| OpenCode agente (fast, cache 3,0 GB, 8k-10k contexto) | 4,1-4,9 tok/s; 2m36s y 3m01s en el benchmark de bug-fix |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: minimo 16 GB de RAM en Apple Silicon; el perfil mac usa resident_q8 (~4,9B parametros residentes) y una cache de memoria bloqueada de 3,0 GB en la medicion base M4.
- Almacenamiento: 127 GB o mas de SSD libre; la descarga del perfil mac son 75 ficheros y 126,46 GB (expertos 68,05 GB + n-gram 51,84 GB + derivados 5,29 GB).
- GPU recomendadas: Apple Silicon (M4 base 16 GB medido; M4 32 GB y M4 Max 64 GB simulados con calibracion de hardware). No se soportan GPUs NVIDIA en este empaquetado.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 16 GB o mas; no hay soporte para RTX 4090, A100 ni H100 en la informacion proporcionada.
- Opciones de despliegue: motor C++/Metal prefetchable-store (dmeng) y servidor local dmserve.py con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,3-4,4 tok/s en exact y 5,9-6,0 tok/s en fast sobre M4 16 GB; TTFT de 81,6 s en prompt frio de 7.598 tokens y 3,3 s en system prompt caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-moved-store | 180B (MoE, 10 activos de 512) | no disponible | qwen-community-1.0 | Hugging Face, 79 descargas, 196,3 GB | Empaquetado SSD-backed para Apple Silicon, solo texto |
| Qwen/Qwen3.8-Flash-Next | 180B (MoE) | no disponible | qwen-community-1.0 | Hugging Face (modelo base) | Checkpoint completo con torre de vision y capa MTP |
| W3_g64 (referencia interna del autor) | no disponible | no disponible | no disponible | no disponible | Referencia de calidad: 0,28951 KL y 83,77% top-1 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo upstream incluye torre de vision y capa MTP, pero este empaquetado las excluye: es estrictamente solo texto.
- El modo fast es aproximado: descarta expertos ausentes y usa enrutamiento dinamico, con 0,22547 KL y 85,03% top-1 frente a la referencia bf16; no es apto para tareas que exijan salidas identicas al modelo completo.
- El modo exact garantiza 62/64 de acuerdo top-1, no coincidencia total con la referencia bf16.
- Requiere 127 GB de SSD libre y 16 GB de RAM; el throughput en M4 base es de 4-6 tok/s, lo que limita su uso interactivo.
- Las cifras de M4 32 GB y M4 Max 64 GB son simulaciones calibradas, no mediciones reales.
- Los mecanismos DMG2-SW, DFlash v5 y DMC1 son experimentales y se activan explicitamente por CLI o variables de entorno.
- La licencia qwen-community-1.0 impone restricciones de uso comercial que deben verificarse en el fichero LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles.
- El repositorio tiene 79 descargas y 0 likes, lo que indica un empaquetado de nicho sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/jalenluorion/Qwen3.8-Flash-Next-moved-store
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor prefetchable-store: https://github.com/jalenluorion/prefetchable-store
- Documentacion de modelos del motor: https://github.com/jalenluorion/prefetchable-store/blob/main/docs/MODELS.md
