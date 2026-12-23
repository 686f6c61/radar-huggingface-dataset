# 1bit-MONSTER/minicpm-v-4-loom

## Resumen

MiniCPM-V-4 Loom es un paquete de despliegue (formato `.loom`, con programas y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `ggml-model-Q4_K_M.gguf` de OpenBMB/MiniCPM-V-4-gguf, un modelo multimodal de vision-lenguaje de la familia MiniCPM-V desarrollada por OpenBMB. El paquete lo publica el usuario 1bit-MONSTER y esta pensado para ejecutarse con el runtime Loom sobre GPUs AMD, en concreto sobre un Ryzen AI Max+ 395 "Strix Halo", generado con el flujo de trabajo loom-skills.

El modelo base combina una torre de texto (transformer) con un codificador de vision, y el paquete expone un servidor compatible con la API `/v1/chat/completions` mediante `loom-serve`. Su relevancia radica en que ofrece una via de despliegue optimizada para hardware AMD integrado, con mejoras medidas frente a llama.cpp ROCm en prefill (hasta +122 % en documentos de 2k tokens) y decode (hasta +7 %).

El propio autor advierte de que el cuantizado empaquetado (Q4_K_M) queda por debajo de su umbral de calidad interno: 89,85 % de coincidencia top-1 frente a la referencia BF16 (KLD medio 0,0481) sobre 16 ventanas de 512 tokens de wikitext-2, cuando su umbral es del 95 %. El archivo Q6_K del mismo repositorio si lo supera (95,37 %) y hay una reconstruccion del paquete pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto + codificador de vision); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se miden documentos de hasta 16k tokens en benchmarks) |
| Tipos de cuantizacion | Q8_0 (3,83 GB), Q6_K (2,96 GB), Q5_K_M (2,56 GB), Q4_K_M (2,19 GB, empaquetado), Q3_K_M (1,79 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en `.loom` con `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion) ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card del paquete Loom solo documenta el empaquetado y la evaluacion de cuantizacion.

La innovacion tecnica destacable esta en el runtime, no en el modelo: Loom ejecuta el GGUF sin modificar sobre AMD (`amdgpu://`) con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La evaluacion de calidad se realizo con `llama-perplexity --kl-divergence` de un fork de llama.cpp (commit 345dbad3c), en CPU (`-ngl 0 -t 4`), comparando contra un GGUF BF16 convertido con `convert_hf_to_gguf.py` desde el checkpoint de texto de openbmb/MiniCPM-V-4 (commit c0d840f2); el codificador de vision no forma parte de esa puntuacion.

## Capacidades

- Generacion de texto y comprension de imagenes (modelo multimodal MiniCPM-V-4).
- Servidor HTTP compatible con `/v1/chat/completions`, con peticiones en formato OpenAI.
- Ejecucion sobre GPU AMD via el runtime Loom (`loom-fetch`, `loom-serve`).
- Soporte de multiples flujos concurrentes (se miden 4 streams con 330,9 tok/s agregados).
- Capacidades de tool calling, agentes, modo thinking o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en un mini-PC con Ryzen AI Max+ 395: el paquete se sirve con `loom-serve` y atiende peticiones de chat con imagenes sin depender de la nube, aprovechando el prefill acelerado en AMD.
- Procesamiento de documentos largos en local: con 1.961,9 tok/s de prefill en documentos de 8k tokens y 1.583,6 tok/s en 16k, es adecuado para resumir o extraer informacion de informes y PDFs convertidos a texto.
- Servicio de chat multi-cliente en un solo equipo: los 4 streams concurrentes a 330,9 tok/s agregados permiten atender varias sesiones simultaneas en hardware de consumo.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar con clientes y frameworks existentes cambiando solo la URL base.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia reproducible (wikitext-2, KLD, top-1) util para validar cuantizaciones en hardware AMD.
- Inferencia en entornos sin GPU NVIDIA: alternativa para equipos AMD donde CUDA no esta disponible, con rendimiento medido frente a llama.cpp ROCm.

## Benchmarks y rendimiento

Calidad de cuantizacion (16 ventanas x 512 tokens de wikitext-2, CPU, frente a referencia BF16):

| Archivo | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 referencia (convertido, no publicado) | — | 0,0000 | 100,00 % |
| Q8_0 | 3,83 GB | 0,0013 | 98,09 ± 0,21 % |
| Q6_K | 2,96 GB | 0,0101 | 95,37 ± 0,33 % |
| Q5_K_M | 2,56 GB | 0,0175 | 93,26 ± 0,39 % |
| Q4_K_M (empaquetado) | 2,19 GB | 0,0481 | 89,85 ± 0,47 % |
| Q3_K_M | 1,79 GB | 0,1187 | 84,39 ± 0,57 % |

Rendimiento Loom vs llama.cpp ROCm (misma maquina, mismo GGUF):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 87,4 | 93,5 | +7 % |
| Decode tok/s, contexto 2k | 75,4 | 79,7 | +6 % |
| Prefill tok/s, documento 1k | 1765,5 | 3071,5 | +74 % |
| Prefill tok/s, documento 2k | 1229,5 | 2725,1 | +122 % |
| Prefill tok/s, documento 8k | 1123,8 | 1961,9 | +75 % |
| Prefill tok/s, documento 16k | 801,8 | 1583,6 | +98 % |
| 4 streams, decode agregado tok/s | 259,0 | 330,9 | +28 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB para Q4_K_M, 3,0 GB para Q6_K, 3,8 GB para Q8_0 (tamano de archivo; sin contar overhead de contexto y vision).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con backend `amdgpu://` de Loom; otras GPU AMD no estan documentadas.
- Cabe en GPU de consumo: si, dado el tamano de los cuantizados; no hay datos de compatibilidad con NVIDIA.
- Opciones de despliegue: Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`); el GGUF subyacente es compatible con llama.cpp; Ollama, vLLM y TGI no estan documentados para este paquete.
- Latencia y throughput: 93,5 tok/s de decode en prompt corto y 3.071,5 tok/s de prefill en 1k tokens con Loom; 87,4 y 1.765,5 respectivamente con llama.cpp ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4 Loom (este) | no disponible | no disponible | Apache 2.0 | `.loom` + GGUF | Empaquetado Q4_K_M; 89,85 % top-1 vs BF16 |
| OpenBMB/MiniCPM-V-4-gguf | no disponible | no disponible | Apache 2.0 | GGUF | Checkpoint upstream sin modificar |
| openbmb/MiniCPM-V-4 | no disponible | no disponible | Apache 2.0 | safetensors (checkpoint) | Checkpoint original; referencia BF16 |

No se dispone de datos de parametros ni contexto de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y calidad de cuantizacion.

## Limitaciones y advertencias

- El cuantizado empaquetado (Q4_K_M) no alcanza el umbral de calidad del propio autor: 89,85 % de coincidencia top-1 frente al 95 % exigido; para calidad se recomienda Q6_K (95,37 %) o el checkpoint en precision completa.
- La evaluacion de calidad cubre solo la torre de texto; el codificador de vision no esta incluido en la puntuacion.
- La reconstruccion del paquete sobre Q6_K esta pendiente (issue #3723) y la tarjeta cambiara cuando se publique.
- No hay datos de sesgos, riesgo de alucinacion ni idiomas soportados en la informacion disponible.
- El rendimiento solo esta medido en un Ryzen AI Max+ 395 con Loom y llama.cpp ROCm; no hay datos para otras GPU ni para contexto de 32k (marcado como n/a).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base upstream.
- El paquete depende de una version concreta del runtime (`hrx-loom[hf]==0.3.0`) y de un fork de llama.cpp para las mediciones.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/1bit-MONSTER/minicpm-v-4-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-V-4-gguf
- Checkpoint original: https://huggingface.co/openbmb/MiniCPM-V-4
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
