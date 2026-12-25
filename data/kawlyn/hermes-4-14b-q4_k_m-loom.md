# Kawlyn/hermes-4-14b-q4_k_m-loom

## Resumen

Hermes 4 14B (Q4_K_M) Loom Package es un paquete de inferencia publicado por Kawlyn para ejecutar el modelo Hermes 4 14B de NousResearch cuantizado en Q4_K_M (GGUF de 9,00 GB) sobre la GPU AMD Radeon RX 9070 XT (gfx1201, RDNA4, 16 GB de VRAM) mediante el runtime AMD Loom (hrx-loom v0.3.0). No es un modelo entrenado por el autor, sino un empaquetado con configuración, presets y binarios listos para servir el GGUF de referencia de bartowski en hardware AMD de consumo.

El paquete resuelve un problema muy concreto: el soporte de inferencia eficiente para RDNA4 en ecosistemas que no son CUDA. Según las mediciones publicadas por el autor con el preset chat-16gb (contexto 27.648 tokens), Loom reduce el tiempo de carga a 2,55 s frente a 64,1 s de llama.cpp con ROCm (25,1x más rápido) y mejora el throughput de decodificación de ~32-54 tok/s a ~50-62 tok/s, además de reducir el TTFT en todos los casos probados.

El modelo base, Hermes 4 14B, es un fine-tune de la familia Qwen3 según las etiquetas del repositorio, orientado a generación de texto y conversación. La ficha se centra en el paquete de despliegue, ya que la información disponible sobre el modelo subyacente es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base derivado de Qwen3 según etiquetas; arquitectura exacta no disponible) |
| Parametros totales | 14B (según denominación del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 27.648 tokens en el preset chat-16gb del paquete Loom; máximo nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repositorio base de bartowski ofrece otras cuantizaciones, no detalladas aquí |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (NousResearch_Hermes-4-14B-Q4_K_M.gguf, 9,00 GB) |

## Arquitectura y entrenamiento

El repositorio es un paquete de despliegue, no el modelo original. Contiene referencias al GGUF cuantizado en Q4_K_M de bartowski/NousResearch_Hermes-4-14B-GGUF, fijado al commit 0693c8f45031215d6734406947e6b43d1b3ee0de con SHA-256 7ad9be1e446e3da0c149fdf55284c90be666d3e13c6e2581587853f4f9538073. La librería utilizada es hrx-loom, con soporte para loom-serve y el servidor Lemonade.

La información sobre el entrenamiento del modelo base no está disponible en los datos proporcionados. Las etiquetas indican que deriva de Qwen3 y del linaje Hermes de NousResearch, pero no se especifican número de tokens de entrenamiento, composición del dataset ni si se emplearon RLHF o DPO.

La innovación técnica destacable del paquete está en el runtime: Loom configura parámetros específicos para RDNA4 (gfx1201), como completion_spin_ns, límites de memoria (15.000.000.000 bytes), slab de estado (4 MiB), slab de pesos (64 MiB), 8 workers y presets como chat-16gb (rows=4, prefill=1024) ajustados a los 16 GB de la RX 9070 XT.

## Capacidades

- Generación de texto conversacional en múltiples turnos según el pipeline text-generation.
- Razonamiento y matemáticas: no verificable con los datos disponibles; el modelo base Hermes 4 está orientado a instrucciones, pero no hay benchmarks ni descripción de capacidades concretas.
- Generación de código: el paquete incluye un caso de benchmark denominado code en el que el runtime alcanza 61,3 tok/s de decodificación, pero no se detalla la calidad del modelo en tareas de programación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Servir un chatbot local en una RX 9070 XT: el paquete incluye preset chat-16gb con 27.648 tokens de contexto y un comando lemonade pull para arrancarlo en un único paso, con ~62 tok/s de decodificación y TTFT de ~35 ms en prompts cortos.
- Prototipado rápido de aplicaciones LLM en escritorio Linux con GPU AMD: los tiempos de carga de 2,55 s permiten reiniciar el servidor entre iteraciones sin penalización práctica.
- Atención al cliente automatizada con conversaciones multi-turno: la ventana de 27.648 tokens permite mantener historiales largos sin reentrenar, aunque la calidad multilingüe no está documentada.
- Generación de código en local con prefill rápido: el caso code de benchmark muestra 1.325 tok/s de prefill y 61,3 tok/s de decodificación, adecuado para autocompletado y asistencia en editores.
- Evaluación de cuantizaciones GGUF: el repositorio fija un commit y hash SHA-256 concretos, lo que facilita la reproducibilidad en experimentos comparativos frente a llama.cpp ROCm.
- RAG de documentos medianos: con 8.000 tokens de prefill a 3.127 tok/s y 8.000 de decodificación a ~50 tok/s, es viable para consultas sobre documentación técnica en local sin salida a la nube.
- Harness de pruebas de rendimiento en RDNA4: el paquete incluye scripts y reportes comparativos en el repositorio GitHub del autor, útil para validar el rendimiento de LLMs en gfx1201 frente a ROCm estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay datos de rendimiento de inferencia del paquete Loom frente a llama.cpp ROCm b12973 en RX 9070 XT, preset chat-16gb (ctx=27.648, rows=4, prefill=1024):

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| short | 35,0 | 66,7 | 61,7 | 31,9 | 971,6 | 509,5 |
| essay | 35,6 | 144,4 | 61,7 | 50,7 | 1.151,3 | 284,0 |
| code | 35,5 | 94,5 | 61,3 | 54,4 | 1.325,3 | 497,4 |
| 1k_pp | 313,8 | 463,8 | 59,9 | 52,9 | 3.294,6 | 2.229,2 |
| 2k_dec | 569,1 | 943,3 | 57,1 | 52,2 | 3.593,7 | 2.168,0 |
| 8k_pp | 2.569,3 | 3.754,7 | 51,0 | 47,1 | 3.126,9 | 2.139,7 |
| 8k_dec | 2.305,1 | 4.179,1 | 49,6 | 47,7 | 3.490,9 | 1.925,5 |

Tiempo de carga: 2,55 s con Loom frente a 64,1 s con llama.cpp (25,1x más rápido).

## Requisitos de hardware

- GPU objetivo: AMD Radeon RX 9070 XT (gfx1201, RDNA4) con 16 GB de VRAM; el paquete está ajustado a este modelo concreto.
- VRAM estimada: ~9,00 GB solo para el archivo GGUF Q4_K_M, más overhead de contexto para 27.648 tokens; el autor configura 15.000.000.000 bytes de memoria, es decir, ~14 GB efectivos.
- GPU recomendadas: RX 9070 XT (referencia principal); otras GPUs con gfx1201/RDNA4 deberían funcionar si tienen VRAM suficiente, pero no están documentadas.
- Cabe en GPU de consumo: sí, en la RX 9070 XT (16 GB); no apto para GPUs con 8 GB si se usa el preset chat-16gb con contexto completo.
- Opciones de despliegue: Lemonade Server (lemonade pull Kawlyn/hermes-4-14b-q4_k_m-loom) y loom-serve standalone con device='amdgpu://?completion_spin_ns=4294967295', memory_bytes=15000000000, state_slab_bytes=4mib, weight_slab_bytes=64mib, listen=127.0.0.1:8080, workers=8. No se documenta compatibilidad con vLLM, TGI ni llama.cpp para este paquete.
- Latencia y throughput: TTFT entre 35,0 ms (prompt corto) y 2,57 s (8k tokens de prefill); decodificación entre 61,7 y 49,6 tok/s; prefill entre 971,6 y 3.593,7 tok/s.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermes 4 14B Q4_K_M Loom (este) | 14B | 27.648 en preset chat-16gb | ~50-62 tok/s dec en RX 9070 XT | apache-2.0 | HF (Kawlyn), GitHub |
| bartowski/NousResearch_Hermes-4-14B-GGUF | 14B | no disponible | GGUF estándar sin tuning RDNA4 | apache-2.0 | HF |
| llama.cpp ROCm b12973 con el mismo GGUF | 14B | ctx=27.648 en la comparativa | ~32-54 tok/s dec; carga 25x más lenta | Apache 2.0 (llama.cpp) | GitHub/ROCm |
| Otras cuantizaciones del mismo modelo (Q5, Q8) | 14B | no disponible | Mayor consumo de VRAM, mayor calidad | apache-2.0 | bartowski en HF |

## Limitaciones y advertencias

- Paquete muy específico: el autor solo valida la RX 9070 XT (gfx1201/RDNA4); el funcionamiento en otras GPU AMD, NVIDIA o CPU no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validación comunitaria independiente de los resultados.
- Los benchmarks publicados pueden ser autorreportados y no han sido reproducidos por terceros.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad del modelo base.
- Idiomas soportados no declarados: alto riesgo de degradación en idiomas distintos del inglés; no asumir buen rendimiento en castellano.
- La licencia apache-2.0 aplica al paquete, pero el modelo derivado de NousResearch y comercializado puede tener condiciones propias; verificar antes de uso comercial.
- Contexto de 27.648 tokens es el valor configurado en el preset, no necesariamente el máximo nativo del modelo; no se recomienda superarlo sin pruebas.
- Dependencia de runtime propietario/de terceros: requiere instalar hrx-loom v0.3.0 y, en la ruta recomendada, Lemonade Server; la madurez del proyecto Loom frente a llama.cpp o vLLM no está acreditada.
- El GGUF se descarga desde otro repositorio (bartowski) con un commit fijado; un cambio de disponibilidad en ese repositorio rompería la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/hermes-4-14b-q4_k_m-loom
- Repositorio base (GGUF): https://huggingface.co/bartowski/NousResearch_Hermes-4-14B-GGUF
- Repositorio del autor con scripts y reportes: https://github.com/kawlyn/rx9070xt-loom-models
