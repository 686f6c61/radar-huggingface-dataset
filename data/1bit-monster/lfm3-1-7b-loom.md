# 1bit-MONSTER/lfm3-1.7b-loom

## Resumen

LFM3-1.7B-loom es un paquete de despliegue en formato Loom del checkpoint GGUF de LiquidAI/LFM3-1.7B, generado por el usuario 1bit-MONSTER sobre un AMD Ryzen AI Max+ 395 (gfx1151, "Strix Halo"). No es un modelo entrenado desde cero: es un empaquetado con artefactos `.loom` y un `model.json` que permite servir el GGUF original a través de `hrx-loom` (`loom-serve`), una pila de inferencia orientada a GPU AMD mediante ROCm.

El empaquetado selecciona la cuantización Q8_0 (1,85 GB) porque es la más pequeña que supera el umbral interno de fidelidad del autor (95 % de mismo top-1 frente a la referencia BF16, con 97,13 ± 0,26 %). La justificación se apoya en una medición de divergencia KL de exponente medio 0,0028 frente a BF16 sobre wikitext-2-raw, instrumentada con `llama-perplexity --kl-divergence` en un fork propio de llama.cpp en CPU.

Su relevancia es práctica: ofrece una receta reproducible para ejecutar un modelo de 1,7 B en hardware AMD Strix Halo, con cifras de rendimiento comparadas contra llama.cpp ROCm (mejoras declaradas del 26–31 % en decode y del 52–68 % en prefill, aunque estas cifras corresponden al paquete Q4_K_M anterior y no se han vuelto a medir en Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LFM3-1.7B; la model card no la detalla) |
| Parametros totales | 1,7 B (segundo el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se citan mediciones hasta 32k tokens en la tabla comparativa de llama.cpp/Loom) |
| Tipos de cuantizacion | Q8_0 (paquete actual), Q6_K, Q5_K_M, Q4_K_M, Q3_K_M; referencia BF16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en metadatos) |
| Formato de pesos | GGUF (empaquetado como instalación Loom con `.loom` y `model.json`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento de LFM3-1.7B; toda esa información corresponde al modelo base LiquidAI/LFM3-1.7B y no aparece reproducida en este repositorio. Lo que sí se documenta es el proceso de empaquetado: generación de una instalación Loom con el flujo `loom-skills`, ejecutada en un AMD Ryzen AI Max+ 395 (gfx1151) con `hrx-loom 0.3.0`.

La parte técnica destacable es la metodología de selección de cuantización. Frente a la referencia BF16 (`sha256 39158a79…`, PPL 23,9835 ± 1,19802), se mide KLD y porcentaje de mismo top-1 con 16 ventanas de 512 tokens de wikitext-2-raw y 4 hilos en CPU: Q8_0 obtiene KLD 0,0028 y 97,13 ± 0,26 % de mismo top-1; Q6_K, 0,0173 y 93,23 ± 0,39 %; Q5_K_M, 0,0369 y 90,10 ± 0,47 %; Q4_K_M, 0,1173 y 82,62 ± 0,59 %; Q3_K_M, 0,3294 y 72,30 ± 0,70 %. La regla de selección descarta todo lo que no alcance el 95 %.

## Capacidades

- Generación de texto conversacional mediante API compatible OpenAI (`/v1/chat/completions` en `127.0.0.1:8080`).
- Modo de pensamiento opcional, desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Servido sobre GPU AMD vía `loom-serve` con dispositivo `amdgpu://` y memoria de pool fija (`--pool_backing=fixed`).
- Prefill y decode de contexto largo: la tabla comparativa incluye mediciones con prompts de 1k a 32k tokens.
- Soporte de múltiples flujos concurrentes: existe una fila de 4 streams en el benchmark, aunque el valor de throughput agregado figura como no registrado.
- Codificación, matemáticas, tool calling o visión: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Asistente conversacional local en un mini-PC con Ryzen AI Max+ 395: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"`, se descarga con `loom-fetch` y se sirve con `loom-serve`, sin necesidad de GPU NVIDIA ni de nube.
- Servidor de chat compatible con OpenAI para prototipos: el endpoint `/v1/chat/completions` acepta el esquema estándar de mensajes, por lo que cualquier cliente OpenAI puede apuntar a `127.0.0.1:8080` y cambiar el `model` por `LiquidAI/LFM3-1.7B-Base`.
- Procesado de documentos largos en local: con prefill medido en 7.146 tok/s a ~1,1k tokens y 7.159 tok/s a ~2,2k tokens en Q8_0, es viable resumir o extraer información de textos de varios miles de tokens en un único dispositivo.
- Despliegue con memoria determinista: `--pool_backing=fixed` reserva el pool al arranque, lo que permite dimensionar la RAM y VRAM reservada por instancia en entornos con varios usuarios o contenedores.
- Inferencia de baja latencia interactiva: 109,14 tok/s de decode en prompt corto (107,97 tok/s tras prompt de ~2k) permite conversaciones en tiempo real con una sola GPU integrada.
- Evaluación reproducible de cuantizaciones: el repositorio documenta hashes, comandos y resultados de KLD/top-1, por lo que sirve como banco de pruebas para decidir entre Q8_0 y cuantizaciones más agresivas en función de la fidelidad exigida.
- Integración en pipelines de CI para verificación de fidelidad: servir el paquete con `loom-serve` y comparar salidas frente a la referencia BF16 usando el mismo instrumento (`llama-perplexity --kl-divergence`).

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-18 sobre el paquete Q8_0 con `loom-benchmark perf.py`, AMD Ryzen AI Max+ 395 (gfx1151):

| Metrica | Valor |
|---|---|
| Decode tok/s (300 tokens, greedy) | 109,14 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 107,97 |
| Prefill tok/s (~1,1k tokens) | 7146,4 |
| Prefill tok/s (~2,2k tokens) | 7159,1 |

Comparativa Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1409`), medida sobre el paquete Q4_K_M anterior y no repetida en Q8_0:

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 130,5 | 163,9 | +26 % |
| Decode tok/s, contexto 2k | 118,3 | 154,4 | +31 % |
| Decode tok/s, contexto 32k | 104,5 | 125,2 | +20 % |
| Prefill tok/s, documento 1k | 4499,0 | 6831,1 | +52 % |
| Prefill tok/s, documento 2k | 4327,9 | 6997,3 | +62 % |
| Prefill tok/s, documento 8k | 4155,3 | 6843,3 | +65 % |
| Prefill tok/s, documento 16k | 3852,2 | 6460,8 | +68 % |
| Prefill tok/s, documento 32k | 3378,8 | 5464,5 | +62 % |
| 4 streams, decode agregado | no disponible | no disponible | no disponible |
| Decodificacion especulativa | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de calidad son los de divergencia KL y mismo top-1 descritos en la selectiva de cuantización.

## Requisitos de hardware

- Tamaño del paquete Q8_0: 1,85 GB de pesos; la referencia BF16 ocupa 3,47 GB.
- Hardware medido: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, "Strix Halo"), AMD Radeon 8060S Graphics, Puppy 26.04.
- VRAM estimada: no disponible de forma explícita; con 1,85 GB de pesos Q8_0 más contexto y pool fijo, el margen es amplio para la memoria unificada de un dispositivo Strix Halo.
- GPU recomendadas: AMD gfx1151 (Strix Halo) es el objetivo declarado; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Si cabe en GPU de consumo: no hay datos publicados; el paquete está pensado para GPU AMD vía ROCm, no para CUDA.
- Opciones de despliegue: `loom-serve` con `hrx-loom 0.3.0` (decodificación activa con `completion_spin_ns=4294967295` y `--pool_backing=fixed`); llama.cpp ROCm se cita solo como referencia comparativa.
- Latencia y throughput: 109,14 tok/s de decode y 7.146–7.159 tok/s de prefill en Q8_0; en Q4_K_M, Loom alcanza 163,9 tok/s en prompt corto y 125,2 tok/s a 32k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Q8_0 (paquete Loom) | 1,7 B | no disponible (medido hasta 32k) | 97,13 % mismo top-1 vs BF16; KLD 0,0028 | lfm1.0 | Hugging Face, 161 descargas |
| LFM3-1.7B-Q4_K_M (paquete Loom anterior) | 1,7 B | no disponible | 82,62 % mismo top-1; KLD 0,1173 | lfm1.0 | Sustituido por Q8_0 |
| LFM3-1.7B-BF16 (referencia) | 1,7 B | no disponible | PPL 23,9835 ± 1,19802 en wikitext-2-raw | lfm1.0 | LiquidAI/LFM3-1.7B-GGUF |
| liquidAI/LFM3-1.7B-GGUF | 1,7 B | no disponible | Referencia de los paquetes | lfm1.0 | Hugging Face |

No se dispone de comparación con modelos de otra familia en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base; deben consultarse las limitaciones de LiquidAI/LFM3-1.7B.
- Riesgo de alucinación: inherente a un modelo de 1,7 B; no se han publicado evaluaciones de fiabilidad factual.
- Las cifras de mejora frente a llama.cpp (26–68 %) provienen del paquete Q4_K_M y no se han vuelto a medir en Q8_0; además, se basan en una única sesión y sin barrido de ajuste en ninguno de los dos motores.
- El margen de ±3 % se declara como ruido del mismo medidor, por lo que diferencias menores no son significativas.
- La licencia `lfm1.0` (etiquetada como `other`) impone condiciones que deben revisarse antes de uso comercial; la model card no las reproduce.
- No hay decodificación especulativa disponible: el GGUF no incluye cabeza MTP ni existe drafter publicado para este modelo exacto.
- La compatibilidad está limitada, por lo documentado, a GPU AMD gfx1151 con `hrx-loom`; no se acredita funcionamiento en CUDA ni en otras GPU.
- Idiomas soportados y longitud de contexto máxima oficial: no disponibles.
- El paquete requiere descargar y compilar/utilizar un fork propio de herramientas (`hrx-loom 0.3.0`, kit `loom-skills`), lo que añade una dependencia de terceros no auditada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/lfm3-1.7b-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
