# 1bit-MONSTER/playable1-loom

## Resumen
`1bit-MONSTER/playable1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que envuelve el checkpoint GGUF cuantizado `Playable1-q4_k_m.gguf` del modelo `playable/Playable1`, publicado por el usuario `1bit-MONSTER`. No es un modelo entrenado desde cero, sino una distribución optimizada para ejecutarse en hardware AMD Ryzen AI Max+ 395 "Strix Halo" mediante el runtime Loom de ROCm, generada con el flujo de trabajo `loom-skills`.

El objetivo del paquete es ofrecer una vía de inferencia de alto rendimiento sobre GPU integrada AMD, con mejoras medidas frente a llama.cpp ROCm de entre el 3 % y el 114 % en decodificación y prefill, según la propia model card. El modelo subyacente es un transformer de tipo decoder-only del que la información disponible no detalla parámetros totales ni longitud de contexto explícita, aunque las mediciones del paquete se extienden hasta 32 000 tokens de contexto.

Su relevancia actual reside en ser un ejemplo de empaquetado específico para aceleradores AMD con presupuesto de memoria unificada, y en la transparencia de sus métricas de calidad de cuantización: el propio autor advierte que el GGUF incluido (93,1 % de coincidencia top-1 frente a BF16) queda por debajo de su umbral de calidad del 95 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (deducido del formato GGUF y del pipeline de llama.cpp; no detallada en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; las mediciones del paquete cubren hasta 32 000 tokens |
| Tipos de cuantización | Q4_K_M (incluida, 4,68 GB); Q3_K_M generada localmente por el autor (3,80 GB, solo como referencia inferior) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base `playable/Playable1` ni su proceso de entrenamiento: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Por el formato GGUF y el uso de `llama.cpp` como referencia de comparación, se trata de un transformer decoder-only estándar compatible con el ecosistema llama.cpp.

La innovación técnica destacable no está en el modelo, sino en el paquete de despliegue: Loom es un runtime de ROCm que compila y sirve el GGUF con kernels específicos para Strix Halo. La model card documenta el uso de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`), ajustes que forman parte de las mediciones de rendimiento presentadas. También se menciona que no hay cabeza MTP ni drafter disponible para este modelo, por lo que la decodificación especulativa no se aplica.

## Capacidades
- Generación de texto conversacional mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Servicio HTTP local con el runtime `loom-serve`.
- Procesamiento de contextos largos: las mediciones del paquete alcanzan 32 000 tokens en decodificación y prefill.
- Soporte de múltiples flujos concurrentes: se miden 4 streams en paralelo con un rendimiento agregado de 178,9 tok/s.
- Capacidades de código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.

## Casos de uso
- Asistente conversacional local en equipos con Ryzen AI Max+ 395: el paquete se sirve con `loom-serve` y expone una API compatible con OpenAI, lo que permite integrarlo en clientes de chat existentes sin adaptar el código.
- Procesamiento de documentos largos en local: con contexto medido hasta 32 000 tokens y un prefill de 1 140,8 tok/s a 32k, es adecuado para resumir o consultar documentos extensos en un equipo personal con memoria unificada.
- Evaluación de cuantizaciones GGUF: la model card incluye una escalera de mediciones (KLD, coincidencia top-1, perplejidad) que sirve como referencia metodológica para comparar cuantizaciones Q4_K_M y Q3_K_M en wikitext-2.
- Servicio multiusuario ligero: los 4 streams concurrentes a 178,9 tok/s agregados permiten atender varias sesiones simultáneas en un único nodo Strix Halo.
- Prototipado de aplicaciones de IA en entornos AMD: el paquete evita la configuración manual de ROCm y llama.cpp, facilitando pruebas de concepto sobre GPU integrada AMD.
- Benchmarking de runtimes de inferencia: la comparativa Loom frente a llama.cpp ROCm incluida en la tarjeta sirve para evaluar el impacto de kernels específicos en decodificación y prefill.

## Benchmarks y rendimiento
La model card no publica benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Sí incluye métricas de calidad de cuantización y de rendimiento de inferencia.

Calidad de cuantización (16 ventanas de 512 tokens de wikitext-2, CPU, `llama-perplexity --kl-divergence`):

| Fichero | Tamaño | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 de referencia (convertido, no publicado) | — | 0,0000 | 100,00 % |
| `Playable1-q4_k_m.gguf` (incluido) | 4,68 GB | 0,0222 | 93,06 ± 0,40 % |
| `Playable1-local-Q3_K_M.gguf` (generado localmente) | 3,80 GB | 0,0689 | 88,23 ± 0,50 % |

Rendimiento Loom frente a llama.cpp ROCm (misma máquina y sesión, mismo GGUF):

| Métrica | llama.cpp | Loom | Margen | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,1 | 47,7 | +3 % | 52,2 | 91 % |
| Decode tok/s, contexto 2k | 36,4 | 44,9 | +23 % | 50,8 | 88 % |
| Decode tok/s, contexto 32k | 20,9 | 33,6 | +61 % | 36,7 | 92 % |
| Prefill tok/s, documento 1k | 1161,7 | 1921,7 | +65 % | 3305,3 | 58 % |
| Prefill tok/s, documento 2k | 1126,6 | 1994,1 | +77 % | 3256,0 | 61 % |
| Prefill tok/s, documento 8k | 1018,6 | 1818,9 | +79 % | 2988,5 | 61 % |
| Prefill tok/s, documento 16k | 747,7 | 1598,1 | +114 % | 2693,4 | 59 % |
| Prefill tok/s, documento 32k | 561,4 | 1140,8 | +103 % | 2249,3 | 51 % |
| 4 streams, decode agregado tok/s | 142,4 | 178,9 | +26 % | 206,2 | 87 % |
| Decodificación especulativa | n/a | n/a | n/a | n/a | n/a |

Las cifras son la mediana de una sola sesión, sin barrido de ajustes en ninguno de los dos motores.

## Requisitos de hardware
- VRAM/memoria: el GGUF Q4_K_M ocupa 4,68 GB; la variante Q3_K_M ocupa 3,80 GB. El paquete está pensado para memoria unificada de Strix Halo (Ryzen AI Max+ 395), no para VRAM discreta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con ROCm y el runtime Loom (`hrx-loom[hf]==0.3.0`).
- GPU consumer: el paquete está optimizado para GPU integrada AMD; no se documenta compatibilidad con NVIDIA ni con GPU AMD discretas.
- Despliegue: `loom-fetch` para descargar el paquete y `loom-serve` para servirlo. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` con `systemd-run` y `SystemCallFilter=~io_uring_setup`, o elevar `ulimit -l`.
- Latencia y throughput: decodificación de 47,7 tok/s con prompt corto y 33,6 tok/s a 32k de contexto; prefill de 1 921,7 tok/s con documentos de 1k y 1 140,8 tok/s con 32k; 178,9 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Aspecto | playable1-loom (Loom) | playable/Playable1-GGUF (llama.cpp) | playable/Playable1 (BF16) |
|---|---|---|---|
| Formato | Paquete Loom con GGUF Q4_K_M | GGUF Q4_K_M | Checkpoint de precisión completa |
| Licencia | Apache 2.0 | No indicada en la información | No indicada en la información |
| Calidad vs BF16 | 93,1 % top-1, KLD 0,0222 | Misma cuantización subyacente | Referencia (100 %) |
| Rendimiento | Hasta +114 % en prefill frente a llama.cpp ROCm | Base de comparación | No medido en la tarjeta |
| Hardware objetivo | AMD Strix Halo con Loom | CPU/GPU vía llama.cpp | Requiere mayor memoria |
| Disponibilidad | Hugging Face, 79 descargas | Hugging Face | Hugging Face |

## Limitaciones y advertencias
- Calidad de cuantización por debajo del umbral del autor: el GGUF incluido mide 93,1 % de coincidencia top-1 frente a BF16, por debajo del 95 % que el autor considera aceptable. Para máxima calidad recomienda ejecutar el checkpoint de precisión completa `playable/Playable1`.
- No existe una cuantización mayor publicada por el upstream en la revisión fijada, por lo que no hay alternativa dentro del ecosistema GGUF que supere el umbral.
- La decodificación especulativa no está disponible: el GGUF no tiene cabeza MTP y no hay drafter para este modelo exacto.
- Las métricas de rendimiento proceden de una única sesión y de una sola máquina (Ryzen AI Max+ 395), sin barrido de ajustes; la reproducibilidad en otro hardware no está garantizada.
- Dependencia de un runtime específico (Loom/ROCm) y de una versión concreta (`hrx-loom[hf]==0.3.0`); no se documenta compatibilidad con vLLM, TGI, Ollama u otros motores.
- En hosts con memlock de 8 MiB es necesario un lanzamiento especial de `loom-serve` o elevar `ulimit -l`.
- La model card no documenta idiomas soportados, sesgos, riesgo de alucinación ni comportamiento en tareas de código o razonamiento; estos aspectos deben evaluarse empíricamente antes de usar el modelo en producción.
- Licencia Apache 2.0 en el paquete Loom; la licencia del modelo base `playable/Playable1` no se detalla en la información disponible.

## Enlaces
- Paquete Loom: https://huggingface.co/1bit-MONSTER/playable1-loom
- Modelo base GGUF: https://huggingface.co/playable/Playable1-GGUF
- Checkpoint de precisión completa: https://huggingface.co/playable/Playable1
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
