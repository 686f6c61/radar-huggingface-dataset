# livebylord/Shrunky-18B-GGUF

## Resumen

Shrunky-18B-GGUF es una compresión estructural del modelo `thinkingmachines/Inkling-2-Mini` (26,07B parámetros totales, 128 expertos por capa) que lo reduce a 17,91B parámetros mediante poda de expertos y de anchura de las capas FFN (de 128 a 96 expertos, con anchura 1024 en lugar de 1152). El resultado se distribuye en tres cuantizaciones GGUF de entre 5,42 y 5,90 GiB, diseñadas para ejecutarse íntegramente en `llama.cpp` estándar (versión b12780 o superior) sobre equipos con 4 GB de VRAM y 16 GB de RAM, sin necesidad de forks personalizados ni paginación a SSD.

El modelo mantiene las capacidades del original: modo de razonamiento (thinking), tool calling, soporte multilingüe (inglés, ruso, polaco) y precisión en tareas de matemáticas y operaciones bit a bit. La motivación del autor es explícita: las cuantizaciones oficiales de 128 expertos del modelo base ocupan entre 7,23 y 9,14 GiB, lo que provoca paginación en máquinas de 4 GB de VRAM. Shrunky-18B combina poda de expertos de segundo orden (HOPE v2), poda estructurada de anchura con Delta-OLS, curación KL con QAH v2 sobre datos Apache-2.0/MIT y cuantización mixta R1-safe para quedar por debajo de 6 GiB.

La licencia es Apache-2.0 y el modelo se publicó el 28 de noviembre de 2026, con 1.143 descargas acumuladas. Es relevante para desarrolladores que necesitan un modelo MoE con capacidades agénticas en hardware de gama baja, un nicho donde las alternativas de 128 expertos no caben sin comprometer el rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), podado de 128 a 96 expertos por capa, anchura FFN 1024 |
| Parámetros totales | 17.914.887.936 (17,91B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF mixta R1-safe: IQ2_XS, IQ3_XXS, IQ2_XXS según tensor (`core_gu / core_dn / edge_gu / edge_dn`) |
| Idiomas soportados | inglés (en), ruso (ru), polaco (pl), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un transformer con mezcla de expertos de 26,07B parámetros totales y 128 expertos por capa. Shrunky-18B aplica una compresión estructural en cuatro fases: primero, poda de expertos de segundo orden mediante HOPE v2, que reduce el número de expertos de 128 a 96; segundo, poda estructurada de anchura de las capas FFN de 1152 a 1024 con una solución de forma cerrada basada en Delta-OLS; tercero, curación KL con QAH v2 sobre datos 100% abiertos (Apache-2.0/MIT) para preservar la distribución de salida del modelo original; y cuarto, cuantización mixta de precisión variable (R1-safe) que asigna distintos tipos de cuantización a los tensores de expertos según su posición (core frente a edge, up frente a down).

El autor reporta que el proceso de curación preserva el modo thinking, el tool calling, el multilingüismo (EN/RU/PL) y la precisión en matemáticas y operaciones bit a bit. La perplejidad de referencia del GGUF BF16 curado es 5,5383 ± 0,1067, y la del modelo sin cuantizar de 96 expertos en Q8_0 es 5,2648. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset de curación más allá de indicar que es 100% Apache-2.0/MIT.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo thinking.
- Tool calling y function calling, orientado a flujos agénticos.
- Razonamiento matemático multi-paso en inglés, ruso y polaco (verificado en tareas de aritmética, hex/XOR/ASCII y x86 crackme).
- Operaciones bit a bit: conversión hexadecimal, XOR, ASCII y análisis de binarios tipo crackme.
- Trazado y análisis de algoritmos en Python.
- Soporte multilingüe real en inglés, ruso y polaco, además de comportamiento multilingüe general.
- Sin fugas de tokens de control en las respuestas finales (0 fugas de formato reportadas en los tres niveles).
- Compatible con endpoints y con `llama.cpp` estándar sin forks.

## Casos de uso

- Asistente de código en portátiles de gama baja: con 5,42-5,66 GiB en disco y aproximadamente el 60% del modelo en GPU con 4 GB de VRAM, permite autocompletado, explicación y refactorización de código en equipos sin GPU dedicada de gama alta.
- Agentes de tool calling en producción ligera: el modelo mantiene el soporte de function calling del original y cabe en servidores con una única GPU de 8 GB, lo que permite desplegar agentes multi-paso sin infraestructura de datacenter.
- Análisis de binarios y tareas de reversing: las pruebas `eval_math_hex_24` incluyen tareas de hex/XOR/ASCII y crackme x86, con 20/24 aciertos en el nivel Balanced, lo que lo hace útil para scripts de análisis estático asistido.
- Atención al cliente multilingüe en ruso y polaco: el soporte nativo de estos idiomas permite desplegar chatbots en mercados de Europa del Este sobre hardware económico.
- Razonamiento matemático verificable: con 50/50 en GSM8K-50 en el nivel Balanced, es adecuado para pipelines de resolución de problemas aritméticos con verificación programática.
- Inferencia en el borde (edge computing): al ejecutarse en `llama.cpp` sin forks y con requisitos de 4 GB de VRAM + 16 GB de RAM, encaja en dispositivos industriales, mini-PC y estaciones de trabajo de bajo consumo.
- Prototipado rápido de aplicaciones agénticas: la disponibilidad de tres niveles de cuantización permite ajustar el equilibrio entre precisión y huella de memoria según el hardware disponible.

## Benchmarks y rendimiento

Resultados del arnés unificado del autor sobre NVIDIA L4 24 GB, `llama.cpp b12780`, temperatura 0,7, top_p 0,95, presence_penalty 0,35, reasoning_effort 0,7, seed 42:

| Modelo | Tamaño | VRAM pico | Prefill (tok/s) | Decode (tok/s) | PPL held-out | eval_math_hex_24 | GSM8K-50 | Fugas de formato |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Shrunky-Balanced-18B | 5,66 GiB | 6.835 MiB | 663,2 | 43,6 | 5,994 ± 0,117 | 20/24 (83,3%) | 50/50 (100,0%) | 0 |
| Shrunky-Compact-18B | 5,42 GiB | 6.593 MiB | 651,0 | 44,1 | 6,051 ± 0,119 | 18/24 (75,0%) | 49/50 (98,0%) | 0 |
| Shrunky-Quality-18B | 5,90 GiB | 7.079 MiB | 642,5 | 42,3 | 5,909 ± 0,115 | 19/24 (79,2%) | 48/50 (96,0%) | 0 |
| Inkling-2-Mini 128E UD-IQ1_S | 7,23 GiB | 8.550 MiB | 618,4 | 43,3 | 5,515 ± 0,106 | 21/24 (87,5%) | 49/50 (98,0%) | 0 |
| Inkling-2-Mini 128E UD-IQ2_XXS | 7,90 GiB | 9.236 MiB | 604,9 | 42,6 | 5,395 ± 0,103 | 21/24 (87,5%) | 49/50 (98,0%) | 0 |

Referencias de perplejidad: GGUF BF16 curado = 5,5383 ± 0,1067; modelo sin cuantizar de 96 expertos en Q8_0 = 5,2648. El autor también reporta una rejilla de `presence_penalty` para evitar bucles de cadena de pensamiento, con 4 bucles a penalty 0,00 y 2 bucles a penalty 0,25 en el nivel Balanced.

## Requisitos de hardware

- VRAM estimada: entre 6.593 y 7.079 MiB de VRAM pico en GPU completa según el nivel; con 4 GB de VRAM el modelo se reparte aproximadamente al 57-63% en GPU y el resto en RAM.
- RAM del sistema: 16 GB recomendados para los tres niveles; 12 GB para el nivel Compact en tareas cortas de chat.
- GPU recomendadas: NVIDIA L4 24 GB (referencia del autor), cualquier GPU con 8 GB o más para carga completa; RTX 3060/4060 de 8 GB, RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más para carga completa; en tarjetas de 4 GB funciona con reparto parcial a RAM del sistema.
- Opciones de despliegue: `llama.cpp` versión b12780 o superior (requisito estricto, sin forks), compatible con endpoints; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill de 642-663 tok/s y decode de 42-44 tok/s en NVIDIA L4 con GPU completa; el nivel Compact es ligeramente más rápido en decode (44,1 tok/s) que Balanced (43,6 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | PPL held-out | GSM8K-50 | VRAM pico | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Shrunky-Balanced-18B | 17,91B (96 expertos) | 5,66 GiB | 5,994 | 50/50 | 6.835 MiB | Apache-2.0 |
| Inkling-2-Mini 128E UD-IQ1_S | 26,07B (128 expertos) | 7,23 GiB | 5,515 | 49/50 | 8.550 MiB | Apache-2.0 (base) |
| Inkling-2-Mini 128E UD-IQ2_XXS | 26,07B (128 expertos) | 7,90 GiB | 5,395 | 49/50 | 9.236 MiB | Apache-2.0 (base) |

Shrunky-18B sacrifica perplejidad (5,994 frente a 5,395-5,515) a cambio de una reducción de entre 1,57 y 2,24 GiB en disco y de entre 1,7 y 2,4 GiB de VRAM pico, además de un prefill más rápido (663 tok/s frente a 605-618 tok/s). En GSM8K-50 el nivel Balanced supera ligeramente a las cuantizaciones oficiales (50/50 frente a 49/50), mientras que en `eval_math_hex_24` queda por debajo (20/24 frente a 21/24). La ventaja principal es la capacidad de ejecutarse en sistemas de 4 GB de VRAM sin paginación a SSD.

## Limitaciones y advertencias

- La perplejidad es superior a la de las cuantizaciones oficiales de 128 expertos (5,994 frente a 5,395-5,515), lo que indica una pérdida de calidad medible por la poda.
- El rendimiento en `eval_math_hex_24` es inferior al del modelo base sin podar (20/24 frente a 21/24 en el nivel Balanced).
- El modelo requiere `llama.cpp` versión b12780 o superior; versiones anteriores no están soportadas.
- Riesgo de bucles en la cadena de pensamiento: el autor documenta 4 bucles con `presence_penalty=0,00` y 2 con `0,25`, por lo que se recomienda ajustar este parámetro en producción.
- El soporte de idiomas se limita a inglés, ruso, polaco y comportamiento multilingüe general; no se documenta cobertura de español.
- No se dispone de datos sobre parámetros activos, longitud de contexto ni composición detallada del dataset de curación.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datos de curación deben verificarse de forma independiente si se redistribuye.
- El modelo tiene solo 1 like y 1.143 descargas, con una comunidad pequeña; no hay validación externa de los benchmarks reportados por el autor.
- No se han publicado resultados de benchmarks independientes fuera del arnés del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/livebylord/Shrunky-18B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Descarga Balanced: https://huggingface.co/livebylord/Shrunky-18B-GGUF/resolve/main/Shrunky-Balanced-18B.gguf
- Descarga Quality: https://huggingface.co/livebylord/Shrunky-18B-GGUF/resolve/main/Shrunky-Quality-18B.gguf
- Descarga Compact: https://huggingface.co/livebylord/Shrunky-18B-GGUF/resolve/main/Shrunky-Compact-18B.gguf
