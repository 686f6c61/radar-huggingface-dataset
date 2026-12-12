# duckpage/qwen38-flash-next-mls4

## Resumen

Qwen3.8-Flash-Next MLS4 es una conversión de formato y precisión del modelo multimodal Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el desarrollador independiente duckpage para su motor de inferencia Malleus. No se trata de un fine-tune ni de un modelo nuevo: los pesos, la arquitectura y el comportamiento son los del modelo original, pero almacenados en MLS4, un formato de 4 bits con rotación Hadamard aleatorizada y calibración GPTQ dentro de un contenedor GGUF v3 con extensión `.malleus`. El objetivo es hacer viable la inferencia de un modelo de 123.300 millones de parámetros en una APU AMD Strix Halo (gfx1151) con memoria unificada, algo imposible con los pesos en bf16 (336 GB).

La arquitectura es un transformer híbrido denominado `qwen4_exp` en la model card, con 48 capas en patrón `[lin, lin, lin, full] × 12`: tres capas de atención lineal DeltaNet por cada capa de atención completa con indexador QSA. Incorpora una mezcla de expertos de 512 expertos con top-10 más un experto compartido, hyper-connections de 4 streams con rango 320, una tabla PLE de n-gramas de 51.200 millones de parámetros que permanece en disco, y una cabeza MTP de una capa para decodificación especulativa. El modelo es image-text-to-text: incluye una torre visual de 333 tensores conservados en bf16 sin cuantizar.

La relevancia es doble. Por un lado, demuestra que un MoE de 123 B con ~6 B de parámetros activos por token puede servirse a 36-58 tok/s en hardware de consumo de gama alta con memoria unificada, con una ventana de contexto configurable de hasta 262.144 tokens. Por otro, es un ejemplo poco habitual de ingeniería de cuantización agresiva con puertas de calidad reproducibles: el autor publica los blobs de referencia bf16 en un dataset aparte para que cualquiera pueda re-ejecutar la validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen4_exp`: transformer híbrido con 48 capas `[lin, lin, lin, full] × 12` (DeltaNet + atención completa con indexador QSA), MoE, hyper-connections y PLE |
| Parámetros totales | 123,3 B en expertos + 51,2 B en tabla de n-gramas + ~5 B resto (≈179,5 B en total; el repo ocupa 124,6 GB) |
| Parámetros activos | ~6 B por token (MoE top-10 de 512 expertos + 1 compartido) |
| Longitud de contexto | Hasta 262.144 tokens (configurable vía `MALLEUS_CTX`); presupuesto del indexador QSA de 2.048 tokens en 512 bloques de 4 |
| Tipos de cuantización | MLS4 (4 bits, grupo 128, rotación Hadamard + GPTQ) para expertos; MLS8 para tensores no-expertos, proyecciones PLE y `lm_head`; bf16 para la torre visual |
| Idiomas soportados | No disponible en la información proporcionada (heredados del modelo base Qwen3.8-Flash-Next) |
| Licencia | Otra (Qwen Community License 1.0, heredada del modelo base); el motor Malleus es Apache-2.0 |
| Formato de pesos | `.malleus` (contenedor GGUF v3), 124,6 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por el autor de esta conversión: los datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. Lo que sí detalla la model card es la arquitectura, que combina tres mecanismos poco frecuentes. Las capas DeltaNet usan 16 cabezas QK y 48 cabezas V con dimensión 128, convolución de tamaño 4 y puerta de salida sigmoide; las capas completas usan 24 cabezas Q y 2 KV con `head_dim` 256, RoPE parcial de 64 dimensiones y M-RoPE con reparto `[11, 11, 10]` para las tres modalidades. El indexador QSA de las capas completas opera con 4 cabezas Q y 1 K de 128 dimensiones sobre bloques de 4 tokens y un presupuesto de 2.048 tokens.

La innovación técnica más relevante de esta conversión es la gestión de memoria. Los 123,3 B de expertos enrutados y compartidos existen en una única copia MLS4 que sirve tanto a decodificación como a prefill (W4A8 sobre los mismos pesos de 4 bits), porque según el autor "123 B de parámetros no caben dos veces en memoria". La tabla PLE de n-gramas (52,5 GB) nunca se carga en GPU: se leen 16 filas de 164 bytes por token desde el fichero mediante page cache y se desquantizan en el host. Las hyper-connections a 4 bits GPTQ aportan un +7,3 % de velocidad en decodificación serial (36,15 frente a 33,68 tok/s) con calidad ligeramente mejor según la puerta golden. La cabeza MTP de una capa propone borradores para decodificación especulativa, con verificación exacta garantizada: el texto a temperatura 0 es idéntico con y sin borradores, y esa exactitud es una puerta de release (`malleus spec-exact`).

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text: acepta imágenes como URL `data:` en el endpoint de chat compatible con OpenAI y las procesa con la torre visual incluida en el fichero.
- Mezcla de expertos con ~6 B de parámetros activos por token, lo que permite servir un modelo de gran tamaño con coste computacional por token relativamente bajo.
- Contexto largo de hasta 262.144 tokens, con estado KV y DeltaNet dimensionado por `MALLEUS_CTX`.
- Decodificación especulativa mediante cabeza MTP con verificación exacta a temperatura 0.
- Soporte de n-gramas a nivel de capa (PLE) con órdenes 2 y 3 y 8 cabezas por orden, que actúa como memoria léxica externa en disco.
- API compatible con OpenAI: `/v1/chat/completions`, `/v1/models` y `/health` en el puerto 8090.
- Capacidades multilingües: no disponibles en la información proporcionada; se heredan del modelo base Qwen3.8-Flash-Next.
- Tool calling, function calling y razonamiento multi-paso en agentes: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia con documentos e imágenes en local: el modelo acepta imágenes y texto en el mismo endpoint de chat, por lo que puede usarse para responder preguntas sobre capturas, diagramas o documentos escaneados sin salir de la máquina, aprovechando la torre visual en bf16.
- Procesamiento de contexto largo en una APU: con 262.144 tokens de ventana configurable, es adecuado para resumir o consultar repositorios de documentación, actas o bases de código extensas en un único prompt, algo que no cabe en modelos de 7-14 B con contextos de 32 K.
- Inferencia privada en hardware de consumo: al ejecutarse en una Strix Halo con ~71 GB de pesos vivos en el dispositivo, permite desplegar un modelo de 123 B sin GPU de datacenter y sin enviar datos a la nube, relevante para sectores con requisitos de confidencialidad.
- Servicio de chat compatible con OpenAI para herramientas existentes: cualquier cliente que hable con la API de OpenAI (LibreChat, Open WebUI, SDKs oficiales) puede apuntar al puerto 8090 y usar el modelo sin cambios de código.
- Experimentación en investigación sobre cuantización extrema: el formato MLS4 con rotación Hadamard y GPTQ, junto con los blobs golden publicados, permite reproducir y auditar el impacto de la cuantización a 4 bits sobre un MoE grande.
- Prototipado de decodificación especulativa: la cabeza MTP y la puerta `malleus spec-exact` sirven como banco de pruebas para medir aceleraciones de draft-verify con garantía de exactitud a temperatura 0.
- Evaluación de arquitecturas híbridas DeltaNet + atención completa: el patrón `[lin, lin, lin, full]` permite estudiar el equilibrio entre coste de estado lineal y calidad de atención completa en cargas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento medidos que aporta la model card son de velocidad de inferencia en gfx1151:

| Métrica | Valor |
|---|---|
| Ancho de banda medido | ~231 GB/s |
| Techo teórico de decodificación sin MTP | ~56 tok/s |
| Decodificación serial medida | ~36 tok/s |
| Decodificación greedy en servicio (con MTP) | ~58 tok/s |
| Pesos leídos por token en decodificación | ~4,09 GB |
| Mejora de hyper-connections a 4 bits GPTQ | +7,3 % (36,15 frente a 33,68 tok/s) |
| Pesos vivos en dispositivo | ~71 GB (de ellos ~64 GB de expertos en MLS4) |

La validación de calidad se realiza con `malleus golden` (top-1 del último token, argmax por posición y KL) contra una referencia bf16 construida capa a capa con `scripts/ref_layerwise.py` (~48 capas en ~3 minutos en gfx1151), ya que los 336 GB del modelo en bf16 no caben en memoria. Los resultados numéricos de esa comparación no se detallan en la información proporcionada.

## Requisitos de hardware

- GPU: exclusivamente AMD RDNA 3.5 gfx1151 (Strix Halo). El fichero no está construido para gfx1150 y el autor lo indica explícitamente.
- Memoria: ~71 GB de pesos vivos en el dispositivo más el estado KV/DeltaNet, dimensionado por `MALLEUS_CTX`; el motor hace una comprobación previa y rechaza la ejecución si modelo y sesión no caben.
- Almacenamiento: 124,6 GB para el repositorio, incluyendo los 52,5 GB de la tabla de n-gramas que permanece en disco y se lee por page cache.
- GPU de consumo: no aplica a tarjetas discretas convencionales; el requisito es una APU con memoria unificada de capacidad suficiente (Strix Halo).
- Despliegue: motor Malleus, construido como contenedor con Podman (`deploy/Containerfile`, target `runtime`) o binario extraído de la imagen; se arranca con `malleus serve --model ... --ctx 262144`.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el formato `.malleus` es específico del motor Malleus.
- Latencia y throughput: ~36 tok/s en decodificación serial y ~58 tok/s greedy en servicio con MTP; techo teórico de ~56 tok/s sin MTP a 231 GB/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next MLS4 (esta ficha) | ~179,5 B totales (123,3 B expertos + 51,2 B PLE) | ~6 B | 262.144 | Qwen Community License 1.0 | `.malleus`, solo gfx1151 |
| Qwen/Qwen3.8-Flash-Next (base) | Los mismos | ~6 B | No disponible | Qwen Community License 1.0 | Pesos originales bf16 (336 GB), no disponible el detalle en la información proporcionada |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de benchmarks del modelo base ni de alternativas de la misma categoría, por lo que no es posible establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Hardware restringido: el fichero solo funciona en gfx1151 (Strix Halo); no es ejecutable en gfx1150 ni en GPUs NVIDIA o AMD discretas convencionales.
- Ecosistema cerrado: el formato `.malleus` y el motor Malleus son específicos; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en infraestructura existente.
- Precisión reducida: los expertos están a 4 bits con GPTQ; aunque la puerta golden valida la calidad, es esperable una degradación respecto a bf16 en tareas sensibles a la precisión numérica. Los detalles cuantitativos de esa degradación no se publican en la información disponible.
- Licencia heredada: se aplica la Qwen Community License 1.0 del modelo base, con posibles restricciones para uso comercial que deben revisarse antes de desplegar en producción; el autor no otorga licencia adicional sobre los pesos.
- Sesgos y alucinaciones: no hay información específica en la documentación proporcionada; deben asumirse los del modelo base Qwen3.8-Flash-Next, no evaluados en esta conversión.
- Idiomas: no se detalla la cobertura lingüística de esta conversión; se hereda del modelo base y no está verificada.
- Dependencia de disco para los n-gramas: la tabla PLE de 52,5 GB se lee desde fichero en cada token; un almacenamiento lento o una page cache fría pueden degradar el throughput de forma significativa.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la conversión se publicó en noviembre de 2026; no hay evidencia de uso en producción más allá de la que cita el propio autor.
- Verificación de exactitud limitada a temperatura 0: la garantía `spec-exact` se refiere a decodificación greedy; el comportamiento con muestreo no está cubierto por esa puerta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckpage/qwen38-flash-next-mls4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor Malleus: https://github.com/duckpage/malleus
- Documentación de modelos y métricas: https://github.com/duckpage/malleus/blob/main/MODELS.md
- Containerfile de despliegue: https://raw.githubusercontent.com/duckpage/malleus/main/deploy/Containerfile
- Blobs de referencia golden: https://huggingface.co/datasets/duckpage/malleus-golden
