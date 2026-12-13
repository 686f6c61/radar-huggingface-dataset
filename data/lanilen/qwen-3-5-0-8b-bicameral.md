# Lanilen/qwen-3.5-0.8B-Bicameral

## Resumen

qwen-3.5-0.8B-Bicameral es un conjunto de dos adaptadores sidecar (Looper y Pantheon+Delphi) diseñados por Lanilen para acoplarse en tiempo de inferencia a un backbone Qwen/Qwen3.5-0.8B completamente congelado. No modifica ni redistribuye los pesos base: el modelo original se carga intacto y los sidecars añaden computación recurrente de profundidad y supervisión metacognitiva externa. En conjunto, los adaptadores activos pesan 20,69 MiB en GGUF v3, menos del 0,7 % del recuento de parámetros del modelo base.

El problema que aborda es concreto: Qwen3.5-0.8B falla al cerrar sus trazas de razonamiento dentro de etiquetas think en el 66 % de los casos en una batería de 32K tokens (y el 90 % en MATH-500), cayendo en bucles de repetición que degradan su precisión de pensamiento a 32K (22,75 %) por debajo de su modo rápido sin pensamiento a 2K (32,00 %). La propuesta Bicameral actúa en dos escalas: un adaptador de profundidad recurrente (Looper) que da pasadas extra de cómputo interno a los tokens difíciles sin añadir parámetros a las capas base, y un supervisor metacognitivo (Pantheon + Delphi) que observa los estados ocultos y los estados Gated DeltaNet (GDN), poda ramas muertas de la caché KV y arrastra la corrección en el estado recurrente.

El resultado reportado en la suite reservada de 400 problemas a 32K es un salto de precisión del 22,75 % al 48,50 % con una reducción del 73 % en uso medio de caché KV (de 25.240 a 6.860 tokens). El modelo base es un híbrido Gated DeltaNet + atención completa con d_model = 1024 y 18 capas GDN de 16 cabezas; el repositorio solo contiene los sidecars en GGUF, no los pesos del backbone.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone híbrido Gated DeltaNet + atención completa (Qwen3.5-0.8B) con sidecars de profundidad recurrente (Looper) y supervisor metacognitivo (Pantheon + Delphi) |
| Parámetros totales | 2.617.541 (sidecars; el backbone se carga por separado) |
| Parámetros activos | Loop sidecar: 2,62M; Pantheon v2.1 + Delphi: 2,79M totales, ~780K activos por paso |
| Longitud de contexto | Hasta 20.480 tokens en la configuración de referencia (-c 20480); la suite de evaluación usa 32K |
| Tipos de cuantización | GGUF v3 en BF16 con caché KV f16 (configuración de referencia); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (sidecars); el backbone Qwen3.5-0.8B se obtiene por separado |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-0.8B, un transformer híbrido que combina capas Gated DeltaNet con capas de atención completa (d_model = 1024, 18 capas GDN de 16 cabezas). Sobre ese backbone congelado se acoplan dos sidecars. El primero, Looper, implementa profundidad recurrente: los tokens considerados difíciles reciben pasadas adicionales de cómputo interno sin añadir parámetros a las capas base, con una compuerta adaptativa de salida temprana basada en GDN compartido (SkipGateHead + HaltingHead). El segundo, Pantheon v2.1 + Delphi, actúa como supervisor externo: monitoriza los estados ocultos y los estados GDN del modelo, detecta ramas sin salida y bucles, poda esas ramas de la caché KV y propaga la lección correctiva en el estado recurrente. La metáfora del autor es la de conductor/navegante: el backbone genera el siguiente token y el supervisor vigila la trayectoria global.

El proyecto parte del trabajo loopedqwen de Jason Titus sobre profundidad recurrente para modelos Qwen congelados, y añade la salida temprana adaptativa y el supervisor metacognitivo. Los datos de entrenamiento declarados en la model card incluyen allenai/Dolci-Think-SFT-Clean-v2, nvidia/Llama-Nemotron-Post-Training-Dataset, HuggingFaceTB/smoltalk2, allenai/tulu-3-sft-mixture, EleutherAI/hendrycks_math, TIGER-Lab/AceCode-87K y likaixin/TACO-verified. Se mencionan técnicas de razonamiento con RLVR y dr-GRPO, aunque la model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. La innovación destacable es que todo el ajuste se realiza en los sidecars: el backbone permanece intacto y no se redistribuye, lo que reduce el coste de almacenamiento y permite reutilizar cualquier checkpoint estándar de Qwen3.5-0.8B.

## Capacidades

- Generación de texto y razonamiento de varios pasos con modo de pensamiento (etiquetas think), con cierre de traza mucho más fiable que el backbone original.
- Razonamiento matemático: 59,29 % en GSM8K y 42,40 % en MATH-500 en modo completamente zero-shot.
- Generación de código: 29,37 % en MBPP.
- Razonamiento sobre objetos y seguimiento de estados: BBH-TSO (tracking_shuffled_objects 5 y 7) al 61 % con una media de 545 tokens y el 100 % de trazas cerradas.
- Salida temprana adaptativa: el modelo decide cuántas pasadas internas dedicar a cada token, lo que reduce el coste en tokens fáciles.
- Poda de ramas muertas en la caché KV con corrección propagada en el estado recurrente, lo que mitiga los bucles de repetición.
- Capacidades multilingües heredadas del backbone Qwen3.5.
- No se documenta soporte explícito de tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Razonamiento matemático en producción con presupuesto de contexto ajustado: el modelo resuelve problemas de GSM8K y MATH-500 en modo zero-shot con una caché KV media de 1.938 tokens en BBH, lo que abarata el despliegue en GPUs modestas.
- Agentes de razonamiento de varios pasos: el supervisor Pantheon detecta ramas sin salida y bucles antes de que contaminen el contexto, lo que resulta adecuado para pipelines agénticos donde un fallo de bucle dispara el coste.
- Evaluación de modelos pequeños en investigación: el kit permite comparar el comportamiento del backbone con y sin sidecars (el GGUF v2 baseline se incluye para reproducibilidad de tablas).
- Despliegue en hardware antiguo o de gama baja: corre en llama.cpp Vulkan BF16 a 145–155 fwd/s en un 14600KF + RTX 4070 Ti y a 58–85 fwd/s en GPUs AMD de 8–9 años (RX Vega, RX 480), lo que habilita inferencia local en equipos no punteros.
- Tareas de seguimiento de estados y razonamiento estructurado (BBH-TSO): útil en validación de pipelines de datos y sistemas de planificación con estados cambiantes.
- Investigación sobre cómputo adaptativo: la salida temprana basada en GDN compartido sirve como banco de pruebas para estudiar el equilibrio entre profundidad de cómputo y latencia.
- Generación de código asistida en entornos con restricciones de memoria: con ~2,4 GiB de VRAM total a contexto 20.480, cabe en GPUs de consumo para tareas de autocompletado y generación de fragmentos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la suite reservada de 400 problemas a 32K y en leaderboards externos oficiales (0-shot pass@1):

| Benchmark | Resultado | Notas |
|---|---|---|
| Suite reservada 32K (400 problemas) | 48,50 % | Frente al 22,75 % del backbone congelado |
| Uso medio de caché KV en la suite | 6.860 tokens | Frente a 25.240 del backbone (-73 %) |
| BBH completo (27 subtareas, 6.511 ítems) | 47,26 % micro / 47,73 % macro | Media de 1.938 tokens de KV |
| BBH-TSO (tracking_shuffled_objects 5 y 7) | 61 % | Media de 545 tokens, 100 % de trazas cerradas |
| MMLU-Pro completo (12.032 ítems) | 32,41 % | — |
| GSM8K | 59,29 % | Zero-shot; supera a Qwen3.5-0.8B y Qwen3.5-2B |
| MATH-500 | 42,40 % | Supera a Qwen3.5-0.8B y Qwen3.5-2B |
| MBPP | 29,37 % | Supera a Qwen3.5-0.8B y Qwen3.5-2B |
| Throughput (14600KF + RTX 4070 Ti) | 145–155 fwd/s | llama.cpp Vulkan BF16 |
| Throughput (1920X + RX Vega / RX 480) | 58–85 fwd/s | GPUs AMD de 8–9 años |

Los datos de comparación directa con Qwen3.5-0.8B en GSM8K, MATH-500 y MBPP se expresan como superación cualitativa; la model card no detalla los valores exactos del backbone en esos tres benchmarks.

## Requisitos de hardware

- VRAM estimada: ~2,4 GiB en total a contexto 20.480 con BF16 y caché KV f16.
- El supervisor Pantheon se ejecuta residente en caché L3 de CPU, con telemetría GPU→CPU de 288 bytes por token.
- GPU recomendadas: RTX 4070 Ti (145–155 fwd/s en Vulkan BF16); funciona también en GPUs AMD antiguas como RX Vega y RX 480 (58–85 fwd/s).
- Cabe holgadamente en GPUs de consumo; el límite práctico es el backbone Qwen3.5-0.8B, no los sidecars.
- Opciones de despliegue: llama.cpp con la rama loop-pantheon-preview del repositorio Lanilen/llama.cpp; los sidecars son GGUF v3.
- Latencia y throughput: los valores anteriores corresponden a llama.cpp Vulkan BF16; no se documentan cifras para vLLM, TGI u Ollama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| qwen-3.5-0.8B-Bicameral | 2,62M sidecars + backbone 0.8B | 20.480 (hasta 32K en evaluación) | 59,29 % | 42,40 % | 29,37 % | MIT | Hugging Face (sidecars GGUF) |
| Qwen3.5-0.8B (stock) | 0.8B | No disponible | Inferior según el autor | Inferior según el autor | Inferior según el autor | No disponible en la información | Hugging Face |
| Qwen3.5-2B (stock) | 2B (2,5× mayor) | No disponible | Inferior según el autor | Inferior según el autor | Inferior según el autor | No disponible en la información | Hugging Face |

La model card indica que el stack supera tanto a Qwen3.5-0.8B como a Qwen3.5-2B en GSM8K, MATH-500 y MBPP, pero no publica los valores numéricos de esos dos modelos, por lo que la comparación cuantitativa exacta no está disponible.

## Limitaciones y advertencias

- El repositorio contiene únicamente los sidecars: es obligatorio descargar y cargar por separado el backbone Qwen/Qwen3.5-0.8B; sin él los adaptadores no funcionan.
- Requiere la rama personalizada loop-pantheon-preview de llama.cpp; no se garantiza compatibilidad con versiones estándar de llama.cpp, vLLM, TGI u Ollama.
- El modelo base es de 0,8B parámetros: su techo de conocimiento y razonamiento es limitado pese a las mejoras de los sidecars; los resultados en MMLU-Pro (32,41 %) reflejan ese techo.
- Riesgo de alucinación inherente a un modelo pequeño; el supervisor mitiga bucles y ramas muertas, pero no garantiza veracidad factual.
- Los benchmarks reportados son del autor y no se han replicado de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.
- La model card no detalla sesgos conocidos, composición exacta del dataset de entrenamiento ni número de tokens.
- El soporte de tool calling, function calling y visión no está documentado; no debe asumirse.
- La licencia MIT se aplica a los sidecars; deben verificarse por separado las condiciones del backbone Qwen3.5-0.8B para uso comercial.
- El rendimiento en idiomas distintos del inglés no está cuantificado, aunque el modelo se declara multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/Lanilen/qwen-3.5-0.8B-Bicameral
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Hermana 9B: https://huggingface.co/Lanilen/qwen-3.5-9B-Bicameral
- Repositorio Looper: https://github.com/Lanilen/looper
- Repositorio Pantheon: https://github.com/Lanilen/pantheon
- Rama llama.cpp loop-pantheon-preview: https://github.com/Lanilen/llama.cpp/tree/loop-pantheon-preview
- Trabajo previo loopedqwen: https://github.com/jasontitus/loopedqwen
- Paper referenciado (arXiv): 2609.20751
