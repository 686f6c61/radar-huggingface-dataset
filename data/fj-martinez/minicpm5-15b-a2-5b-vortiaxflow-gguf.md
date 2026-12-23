# FJ-Martinez/MiniCPM5-15B-A2.5B-VortiaxFlow-GGUF

## Resumen

MiniCPM5-15B-A2.5B-VortiaxFlow-GGUF es una redistribución del checkpoint oficial Q4_K_M de MiniCPM5-15B-A2.5B de OpenBMB, empaquetada por FJ-Martínez para su motor Vortiax Flow, un fork de llama.cpp orientado a streaming de expertos MoE desde SSD. El objetivo es ejecutar un modelo MoE de ~15B parámetros totales y ~2.5B activos en un iPhone de forma totalmente offline, manteniendo en memoria residente solo una parte de los expertos y leyendo el resto bajo demanda.

Los pesos son idénticos a los del GGUF oficial de OpenBMB (sin recuantizar), pero se reordenan los tensores y se añaden seis predictores aprendidos que anticipan qué expertos se necesitarán en capas y tokens futuros, permitiendo precargarlos desde el SSD antes de que la GPU los solicite. El resultado reportado en un iPhone 18 Pro Max es de ~861 tok/s de prefill y ~39.5 tok/s de generación en greedy, con un archivo de 9.17 GB y ~850 MiB de pesos residentes más una caché de ~4.7 GB de expertos.

Es relevante porque demuestra una vía práctica para llevar modelos MoE de 15B a dispositivos con 12 GB de RAM sin cuantizaciones agresivas de 2 bits, usando el almacenamiento flash como extensión de la jerarquía de memoria. La licencia es Apache 2.0, aunque el formato requiere obligatoriamente el motor Vortiax Flow v0.5 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GQA con puerta (gated GQA): 28 capas, 32 cabezas de consulta, 2 cabezas KV; capa 0 densa, capas 1-27 MoE con 160 expertos, 16 activos más un experto compartido |
| Parametros totales | ~15B (15.073.999.452 según metadatos del Hub) |
| Parametros activos | ~2.5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (la del GGUF oficial de OpenBMB, sin recuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tensores `vx.pred.*` adicionales y tensor `ffn_gate_up_exps` fusionado) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer MoE de 28 capas: la capa 0 es densa y las capas 1 a 27 son MoE con 160 expertos enrutados, 16 activos por token más un experto compartido. La atención es GQA con puerta, con 32 cabezas de consulta y 2 cabezas KV. Según la model card, OpenBMB entrenó MiniCPM5 con enrutamiento con prefetch nativo, lo que hace que los expertos de capas consecutivas sean más fáciles de predecir.

Sobre ese checkpoint, esta redistribución introduce dos cambios. Primero, un reordenamiento de tensores: los residentes van primero y los expertos enrutados al final, con los mismos bytes; las matrices gate y up de cada experto se concatenan en `ffn_gate_up_exps` para que cada experto sea una sola lectura, y los pesos del router se almacenan en bf16 (representación exacta del F32 original). Segundo, seis predictores aprendidos almacenados como tensores `I8` que estiman los expertos de las capas siguientes y del token siguiente (`vx.pred.n1`, `n2`, `n3`, `l0`, `token`, `reuse`), con tasas de acierto top-16 entre el 63.6 % y el 88.2 % y correlaciones de 0.79-0.87 para la política de expulsión de caché. Se entrenaron sobre 60 conversaciones (19,917 tokens) trazadas con este mismo modelo. La salida es byte-idéntica entre el GGUF original en memoria, este archivo con streaming y este archivo con los predictores activos, medido en Mac.

## Capacidades

- Generación de texto conversacional en modo chat, con muestreo configurable (la model card usa temperature 0.7, top-k 40, top-p 0.95 en conversación).
- Modo de razonamiento híbrido ("thinking"): el modelo soporta activarlo o desactivarlo; las mediciones de velocidad se hicieron con thinking desactivado.
- Ejecución offline en dispositivo (iPhone con 12 GB de RAM), con parte de los expertos en SSD y parte en caché en memoria compartida con la GPU.
- Streaming de expertos MoE con precarga anticipada mediante predictores aprendidos.
- Prefill por capas: cada capa MoE lee sus expertos del SSD una sola vez para todo el prompt (un prompt de 2,907 tokens esperó solo 93 ms en disco).
- Solo texto: la model card indica explícitamente que el modelo es text only.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo mantiene conversaciones multi-turno con ~39 tok/s en generación y ~861 tok/s de prefill, suficiente para chat local sin conexión y sin enviar datos a la nube.
- Aplicaciones de privacidad estricta en móvil: al ejecutarse íntegramente en el dispositivo con pesos en SSD y caché local, es adecuado para escenarios donde el texto del usuario no puede salir del teléfono (notas, salud, documentación personal).
- Prototipado de MoE con expert streaming: sirve como banco de pruebas para investigar políticas de caché y precarga de expertos (los predictores `vx.pred.reuse` permiten evaluar políticas de expulsión con correlación 0.79-0.87).
- Evaluación de decodificación especulativa en dispositivo: la model card documenta que el draft model DSpark fue más lento que la decodificación plana (20.0 frente a 40.0 tok/s), lo que lo convierte en un caso de estudio reproducible para descartar o rediseñar propuestas especulativas en móvil.
- Generación de texto en lote con prompts largos: el prefill por capas (93 ms de espera en disco para 2,907 tokens) lo hace apto para resumir o analizar documentos largos en el dispositivo antes de generar respuestas cortas.
- Integración en pipelines de desarrollo con Vortiax Flow: al ser un fork de llama.cpp, permite experimentar con el formato GGUF extendido y comparar la salida byte a byte frente al GGUF oficial de OpenBMB en escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad en iPhone 18 Pro Max (12 GB, A20 Pro), realizadas el 2026-12-22 en frío, con 120 s de reposo entre ejecuciones y thinking desactivado:

| Prueba | Resultado |
|---|---|
| Prefill, prompt de 2,907 tokens | 861 tok/s (3.38 s) |
| Generación greedy, tokens 10-149 | 39.5 tok/s (25.3 ms por token) |
| Conversación, turno 1 (237 tokens) | 39.1 tok/s |
| Conversación, turno 2 (252 tokens) | 37.9 tok/s |

## Requisitos de hardware

- Tamaño del archivo: 9.17 GB (9,170,911,232 bytes), SHA-256 `7c4a2fee6d680f03b65580357a23cba3a7b1eacd350c18c00f558ba70ad70273`.
- Memoria residente en iPhone 18 Pro Max: ~850 MiB de pesos residentes más una caché de ~4.7 GB de expertos (aproximadamente 96 de los 160 expertos por capa, ~60 %); el resto permanece en SSD y se lee bajo demanda.
- GPU recomendadas: no disponible. El único dispositivo medido es un iPhone 18 Pro Max con 12 GB de RAM y chip A20 Pro.
- Cabe en consumer GPU: no disponible; el formato está pensado para Vortiax Flow en iOS y no es compatible con llama.cpp estándar.
- Opciones de despliegue: Vortiax Flow v0.5 o superior (obligatorio). Para escritorio o servidor, la model card recomienda usar el GGUF original de OpenBMB (`openbmb/MiniCPM5-15B-A2.5B-GGUF`).
- Latencia y throughput: 25.3 ms por token en generación greedy en el iPhone medido; prefill de 2,907 tokens en 3.38 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-VortiaxFlow-GGUF (este) | ~15B totales / ~2.5B activos | no disponible | ~39.5 tok/s en iPhone 18 Pro Max (greedy) | Apache 2.0 | GGUF para Vortiax Flow v0.5+ |
| openbmb/MiniCPM5-15B-A2.5B-GGUF (original) | ~15B totales / ~2.5B activos | no disponible | no disponible | Apache 2.0 | GGUF para llama.cpp estándar, escritorio/servidor |
| openbmb/MiniCPM5-15B-A2.5B (pesos base) | ~15B totales / ~2.5B activos | no disponible | no disponible | Apache 2.0 | safetensors (según el Hub) |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La velocidad varía según la longitud del prompt, los ajustes de muestreo y la temperatura del teléfono; conversaciones largas seguidas son más lentas que un arranque en frío.
- Las mediciones se hicieron con thinking desactivado; con thinking activado las respuestas son más largas y la velocidad por token no está medida.
- El modelo es solo texto; no soporta visión ni audio.
- No es compatible con llama.cpp estándar: los tensores `vx.pred.*` y los expertos fusionados no forman parte de la arquitectura `minicpm5_moe` de llama.cpp. Requiere Vortiax Flow v0.5 o superior.
- Los predictores de expertos se entrenaron sobre solo 60 conversaciones (19,917 tokens); su generalización a otros dominios o idiomas no está documentada.
- La decodificación especulativa con el draft model DSpark fue más lenta que la decodificación plana en el dispositivo medido (20.0 frente a 40.0 tok/s) y no se usa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de OpenBMB y del motor Vortiax Flow.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; aplican las limitaciones habituales de un modelo de ~15B.
- Idiomas soportados: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/MiniCPM5-15B-A2.5B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
- Sitio del proyecto: https://vortiax.es
- LinkedIn del autor: https://www.linkedin.com/in/fj-martinez
- X del autor: https://x.com/vortiax
