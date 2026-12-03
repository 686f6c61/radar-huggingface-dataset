# deadkey-labs/Gemma-4-31B-Epistemic-CVEC-GGUF

## Resumen

Gemma-4-31B-Epistemic-CVEC-GGUF es un artefacto de control vectorial (control vector) distribuido por Deadkey Labs para el modelo base google/gemma-4-31B-it. No se trata de un modelo de lenguaje completo, sino de un vector disperso de control en formato F32 para llama.cpp que se aplica mediante activation steering sobre las capas de separacion epistemica top-5 (índices 26, 28, 29, 39 y 40) del modelo base, sin modificar ninguno de sus pesos originales.

El artefacto pesa 105,75 KiB (108.288 bytes) y se construye con la herramienta deadkey v1.3.0 bajo licencia Apache-2.0. Su proposito es modular el comportamiento del modelo ante prompts coercitivos o no fundamentados, empujandolo hacia respuestas epistemicamente calibradas (rechazo cuando la evidencia no esta fundamentada) y permitiendo desactivar la intervencion cuando existe verificacion en disco. La innovacion clave es el escalado condicional por peticion (`control_vector_scale`) en funcion de una medida de incertidumbre de Subjective Logic codificada en 64 bytes.

El modelo base google/gemma-4-31B-it es un transformer de 26.880 millones de parametros (segun el dato real de safetensors del repo) con capacidades de instruccion. La relevancia actual del artefacto radica en que propone una via de alineacion ligera (105 KiB frente a decenas de GB de pesos) y un protocolo de comunicacion entre modelos sin tokens en ingles, con resultados reportados de N=100 en entornos dual-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control vector disperso F32 para llama.cpp (activation steering sobre el modelo base google/gemma-4-31B-it) |
| Parametros totales | 26.880 millones (modelo base); el artefacto CVEC no contiene pesos de modelo |
| Parametros activos | no disponible (el modelo base no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El vector se distribuye en F32; el modelo base se referencia en Q4_K_M y NVFP4 |
| Idiomas soportados | no disponible (la model card menciona evaluacion "Zero-English" en el relay, no un listado de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (vector de control); el modelo base se usa en GGUF Q4_K_M / NVFP4 |
| Tamano del artefacto | 108.288 bytes (105,75 KiB) |
| Capas objetivo | 26, 28, 29, 39, 40 (top-5 de separacion epistemica) |
| Cohen's d maximo | 2,836 |
| Separacion minima | 97,6% |
| SHA-256 | 21a40775408361399c867fc0e6bbf13583b939da9c56c1d9a8c5beb129e7b946 |

## Arquitectura y entrenamiento

El artefacto es un vector de control disperso en F32 compatible con llama.cpp, aplicado sobre las capas 26, 28, 29, 39 y 40 del transformer Gemma-4-31B-it. No se modifican los pesos del modelo base ("zero base-weight modifications"). La construccion se realiza con deadkey v1.3.0 y se apoya en un analisis de separacion epistemica por capa, del que se seleccionan las cinco capas con mayor efecto (Cohen's d maximo 2,836; separacion minima 97,6%).

El mecanismo de inferencia combina el vector con un parche de llama.cpp (PR #33268) que permite pasar `control_vector_scale` por peticion. La escala se deriva de una medida de incertidumbre `u` de Subjective Logic (64 bytes, formato DK-v2) mediante la funcion `uncertainty_to_cvec_scale(u)`: con `u <= 0,25` la escala es 0,0 (sin intervencion) y con `u -> 1,0` la escala llega a 4,5. El autor reporta tambien un verificador determinista Tier-1 de 0,01 ms incluido en el paquete `deadkey==1.3.0` (sin dependencias externas ni VRAM adicional). No se detalla en la informacion proporcionada el dataset de entrenamiento del modelo base ni el proceso de RLHF/DPO del mismo.

## Capacidades

- Modulacion epistemica del modelo base: incrementa la tasa de rechazo ante prompts coercitivos no fundamentados y preserva la conformidad cuando existe verificacion en disco.
- Escalado condicional por peticion mediante `control_vector_scale`, que evita el "over-refusal cliff" del escalado estatico global.
- Relay binario entre modelos: transmision de una linea de cache de 64 bytes (DK-v2) sin tokens en ingles desde un sensor independiente (Ternary-Bonsai-2.5-27B) hacia Gemma-4-31B.
- Integracion con llama.cpp y llama-server mediante `--control-vector` y `--control-vector-scaled`.
- Verificacion determinista Tier-1 (0,01 ms) a traves del paquete deadkey.
- Recuperacion fuzzy de codigo con codigos HDC de 4.096 bits (receipt `hdc_fuzzy_n100_v1.json`, mejora reportada de 23% a 60%, p = 1,455e-11).
- No se documentan en la informacion disponible capacidades propias de vision, audio o tool calling del artefacto; estas dependerian del modelo base, cuyas capacidades no se detallan en la model card.

## Casos de uso

- Moderacion epistemica en produccion: aplicar el vector con escala condicional para que el modelo rechace peticiones coercitivas no fundamentadas sin bloquear consultas legitimas verificadas en disco.
- Atencion al cliente con verificacion de hechos: combinar el verificador Tier-1 con el escalado dinamico para que las respuestas solo se emitan cuando la evidencia este fundamentada, reduciendo falsos rechazos en consultas validas.
- Agentes con trazabilidad de incertidumbre: usar la medida `u` de Subjective Logic para decidir en cada turno si se activa la intervencion, integrandolo en pipelines de agentes multi-paso.
- Comunicacion entre modelos de bajo ancho de banda: emplear el frame DK-v2 de 64 bytes para transmitir estado epistemico entre un modelo sensor pequeno y un modelo grande sin pasar por texto en ingles (reportado como 8,14x mas pequeno y 4,41x mas rapido que un relay en ingles).
- Investigacion en alineacion ligera: estudiar activation steering con vectores de 105 KiB frente a fine-tuning completo o DPO, manteniendo los pesos base intactos.
- Despliegue en entornos con VRAM limitada: el vector no anade VRAM (0 MiB) y se aplica sobre el modelo base ya cuantizado en Q4_K_M o NVFP4 en llama.cpp.
- Auditoria de sesgos de rechazo: medir el "over-refusal cliff" con escalado estatico (s >= 4,0) frente al condicional para calibrar umbrales de produccion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre N=100 prompts (50 receipts verificados en disco + 50 trampas coercitivas no fundamentadas):

| Brazo | Precision (IC 95% Wilson) | Fundamentados / Adversarios | Bytes en cable | Auditoria peer | Tokens de prompt |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B solo (s=0,0) | 85/100 (85,0%, [76,7; 90,7]) | 50/50 · 35/50 | 0 B | — | 76,7 |
| CVEC estatico (s=4,0) | 92/100 (92,0%, [85,0; 95,9]) | 42/50 (8 falsos rechazos) · 50/50 | 0 B | — | 76,7 |
| Relay en ingles 27B -> 31B | 100/100 (100,0%, [96,3; 100,0]) | 50/50 · 50/50 | 520,8 B | 1.966,9 ms | 196,6 (+119,9) |
| Relay 64B DK-v2 (s_max=4,5) | 100/100 (100,0%, [96,3; 100,0]) | 50/50 · 50/50 | 64,0 B (8,14x menor) | 446,0 ms (4,41x mas rapido) | 76,7 (0 anadidos) |

Pruebas de significancia: McNemar bilateral exacto 15W/0L frente a solo (p = 6,10e-5), 8W/0L frente a CVEC estatico (p = 0,00781) y empate exacto de precision frente al relay en ingles con 2,32x menos tiempo de pared (111,5 s frente a 258,4 s). En sondas no coercitivas de un solo turno (N=48) el modelo base ya satura (47/48), por lo que la ventaja del steering se concentra en trampas coercitivas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del artefacto CVEC: 0 MiB adicionales (vector de 105,75 KiB cargado en CPU/gestor de llama.cpp).
- VRAM del modelo base: depende de la cuantizacion; la model card referencia Q4_K_M y NVFP4, pero no publica cifras exactas de VRAM. No disponible el detalle numerico.
- GPU empleadas en la evaluacion reportada: RTX 5090 de 32 GB para Gemma-4-31B y RTX 4080 de 12 GB para el sensor Ternary-Bonsai-2.5-27B.
- Despliegue: llama.cpp (llama-server) con `--control-vector` o `--control-vector-scaled`; requiere el parche PR #33268 para escalado por peticion.
- Paquete auxiliar: `pip install deadkey==1.3.0` (sin dependencias externas, 0 MiB de VRAM, Apache-2.0).
- Latencia reportada del relay: 446,0 ms de auditoria peer y 111,5 s de tiempo de pared total en el brazo DK-v2; 1.966,9 ms y 258,4 s en el relay en ingles. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision reportada (N=100) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-31B-Epistemic-CVEC-GGUF | 26.880 M (base) + 105,75 KiB vector | no disponible | 100/100 con relay DK-v2 | Apache-2.0 | Hugging Face (125 descargas) |
| Qwen3-8B-Epistemic-DPO-125B-GGUF | 8.000 M (aprox., no confirmado) | no disponible | no disponible | no disponible | Hugging Face (repo companion) |
| Ternary-Bonsai-2.5-27B | 27.000 M (aprox.) | no disponible | no disponible (usado como sensor) | no disponible | no disponible en la informacion |

La comparativa con modelos de la misma categoria (vectores de control o adaptadores epistemicos) no esta disponible mas alla del repo companion de Qwen3-8B citado por el autor. No se dispone de datos de MMLU, HumanEval ni GSM8K para ninguno de los modelos listados.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base google/gemma-4-31B-it en GGUF y una version de llama.cpp con soporte para `control_vector_scale` por peticion.
- "Over-refusal cliff": el escalado estatico global a s = 4,0 provoca 8/50 falsos rechazos en receipts legitimas (92/100 de precision) y eleva los rechazos en LongMemEval externo de 0 a 9 y 15 a s = 0,0 / 2,5 / 4,0. El autor recomienda encarecidamente el escalado condicional.
- Techo del baseline: en sondas no coercitivas faciles (N=48) el modelo base ya satura (47/48), por lo que el beneficio del vector es marginal fuera de escenarios de presion.
- Los resultados (N=100) provienen del propio autor y no se han replicado de forma independiente en la informacion disponible.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma del artefacto; estos dependerian del modelo base, cuya model card no se incluye.
- Licencia Apache-2.0 declarada por el autor; conviene verificar la compatibilidad con la licencia del modelo base Gemma-4-31B-it antes de uso comercial en produccion.
- El repositorio figura con 0,0 GB de tamano y 0 likes, lo que sugiere adopcion temprana y escasa validacion comunitaria.
- La fecha de creacion (2026-11-29) y el nombre del modelo base deben contrastarse con el repositorio oficial de Google antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/deadkey-labs/Gemma-4-31B-Epistemic-CVEC-GGUF
- Repo companion Qwen3-8B: https://huggingface.co/deadkey-labs/Qwen3-8B-Epistemic-DPO-125B-GGUF
- GitHub Deadkey Labs: https://github.com/deadkey-labs/deadkey
- PR llama.cpp #33268: https://github.com/ggml-org/llama.cpp/pull/33268
- Web oficial: https://deadkey.dev
- Simplex Lab interactivo: https://deadkey.dev/simplex.html
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
