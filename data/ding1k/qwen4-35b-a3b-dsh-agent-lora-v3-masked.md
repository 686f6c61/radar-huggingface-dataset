# Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-V3-masked

## Resumen

Qwen4-35B-A3B-DSH-Agent-LoRA-V3-masked es un adaptador LoRA experimental (no un modelo completo) publicado por el usuario Ding1k sobre el checkpoint base `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, una versión cuantizada en 4 bits de un modelo Qwen de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador se entrenó con QLoRA en 4 bits mediante Unsloth, TRL `SFTTrainer` y PEFT, con rango 16 y alpha 32, sobre un conjunto de datos orientado a agentes, tool calling y razonamiento.

La particularidad de esta versión V3 es que aplica un enmascarado completo de los tokens de razonamiento en la función de pérdida: los tokens entre las etiquetas think se fijan a -100 en las etiquetas, mientras que el token de cierre de la etiqueta think, las llamadas a herramientas, el contenido visible y la respuesta final permanecen entrenables. El objetivo declarado era acortar las cadenas de razonamiento descontroladas observadas en la versión V2.

El resultado, según el propio autor, es negativo o neutro para tareas con alto componente de razonamiento: el modelo redujo el tiempo de pensamiento aproximadamente 5 veces, pero perdió la capacidad de redescubrir una idea estructural clave en la tarea de criptoanálisis FEAL y acabó agotando el tiempo límite. Se publica como punto de datos de ablación, no como mejora sobre V2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base Qwen4-35B-A3B de tipo MoE; la arquitectura interna del modelo base no se detalla en la información disponible |
| Parametros totales | 21.166.080 parámetros entrenables en el adaptador (310 módulos); parámetros totales del modelo base: no disponible |
| Parametros activos | 3.000 millones en el modelo base (según el sufijo A3B del nombre); no confirmado en la model card |
| Longitud de contexto | 8.192 tokens durante el entrenamiento (max_length=8192); contexto máximo del modelo base: no disponible |
| Tipos de cuantizacion | Entrenamiento QLoRA en 4 bits; el checkpoint base es `unsloth-bnb-4bit` |
| Idiomas soportados | No disponible (la model card no declara idiomas; el repositorio incluye README en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; tamaño del repositorio 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, un checkpoint cuantizado en 4 bits de un modelo Qwen de la familia Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos, lo que implica una arquitectura de mezcla de expertos (MoE). La información disponible no detalla la arquitectura interna del modelo base (número de capas, número de expertos, mecanismo de atención).

El entrenamiento es un SFT con QLoRA en 4 bits (Unsloth + TRL `SFTTrainer` + PEFT) en una etapa de warm-start: se cargó el adaptador final de la versión V2 con `adapter_name=v2_init` y `is_trainable=True`, se descartó el adaptador por defecto recién inicializado y se entrenó con un optimizador nuevo, sin reanudar estado de optimizador ni de scheduler. La configuración es LoRA r=16, alpha=32, dropout 0, con 21.166.080 parámetros entrenables en 310 módulos. Se usó longitud de secuencia 8192, batch efectivo 16 (micro batch 2 × grad_accum 8), 0,5 épocas (169 pasos de optimizador, 2.700 muestras vistas), learning rate pico 2e-5 con decaimiento coseno y warmup de 15 pasos, optimizador `paged_adamw_8bit`, precisión bf16, gradient checkpointing activado y atención `sdpa`. El entrenamiento duró 2.631 segundos (43 minutos 49 segundos) en una sola GPU, con un pico de VRAM de 83,4 GiB. La pérdida media de entrenamiento fue 0,26895.

El conjunto de datos V3 se derivó de la mezcla `mix_v2_cd2x` tras aplicar filtros: se eliminaron todos los datos de razonamiento `F_*` (1.700 filas), las filas `B_tmax`, `E_funreason`, `C` y `D` con algún turno de razonamiento de más de 8.000 caracteres (456 filas) y las filas con la etiqueta think sin cerrar tras truncar a 16k u 8k (432 filas). El resultado son 5.400 ejemplos, 41.649 turnos de asistente, 20,52 millones de caracteres de razonamiento y 29.332.470 tokens con `max_length=8192` (media 5.431,9; p50 5.480; p90 8.192). Quedan 7.565 turnos con pensamiento vacío (18,16 %). Las fuentes son `A_dsh_long` (1.700), `B_openswe` (700), `B_openthoughts` (950), `C_subagent_synth` sobremuestreado 3× (642), `D_subagent_synth` sobremuestreado 3× (558), `E_funreason` (300), `B_tmax` (300), `E_toolmind` (140), `B_swesmith` (60) y `G_chat` (50).

El enmascarado fija a -100 los tokens de razonamiento: tanto el token de apertura de la etiqueta think (248068) como el cuerpo de razonamiento entre las etiquetas think. El token de cierre de la etiqueta think (248069) permanece entrenable (un token por turno de asistente), igual que las llamadas a herramientas, el contenido visible y los tokens de la respuesta final. Sobre el conjunto completo de 5.400 filas, los tokens entrenables antes del enmascarado eran 10.485.306 y después 6.141.500 (58,6 % del total previo, 20,9 % de todos los tokens); se enmascararon 4.343.806 tokens de razonamiento. Es una línea base de enmascarado total: no mantiene entrenables los turnos de razonamiento cortos, y un enmascarado híbrido (mantener la pérdida en razonamiento corto y enmascarar solo el largo) queda como siguiente experimento previsto.

## Capacidades

- Generación de texto mediante el modelo base Qwen4-35B-A3B, con el adaptador aplicado.
- Razonamiento con etiquetas think: el adaptador está entrenado para emitir bloques de razonamiento delimitados por etiquetas think, aunque en esta versión V3 el contenido de esos bloques no recibe pérdida directa.
- Tool calling y function calling: las llamadas a herramientas forman parte de los datos de entrenamiento y permanecen entrenables.
- Comportamiento de agente: el conjunto de datos incluye trayectorias de agente (`A_dsh_long`, `B_openswe`, `B_swesmith`, `C_subagent_synth`, `D_subagent_synth`), orientadas a tareas de terminal y de ingeniería de software.
- Razonamiento multi-paso y subagentes: hay datos específicos de subagentes (`C_subagent_synth`, `D_subagent_synth`) y de razonamiento de tipo "fun" (`E_funreason`).
- Capacidades multilingües: no disponible; la model card no declara idiomas soportados.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Ablación de investigación sobre enmascarado de razonamiento: el caso de uso principal declarado por el autor es servir como punto de datos experimental para estudiar el efecto de eliminar la pérdida en los tokens de razonamiento; se compara con V2 sobre la misma tarea para aislar el efecto del enmascarado.
- Tareas de agente en terminal: el adaptador se entrenó con trayectorias de agente de tipo DSH y `terminal-bench`, por lo que puede aplicarse a flujos de resolución de tareas en línea de comandos, aunque con la advertencia de que V3 rinde peor que V2 en razonamiento difícil.
- Tool calling en pipelines de automatización: al mantener entrenables las llamadas a herramientas y la respuesta final, el adaptador puede integrarse en flujos que requieran invocar funciones o herramientas externas con salida estructurada.
- Ingeniería de software asistida: los datos `B_openswe` y `B_swesmith` apuntan a tareas de modificación de código y resolución de incidencias en repositorios, un escenario donde el adaptador puede evaluarse frente a V2.
- Generación de código en tareas de criptoanálisis o análisis algorítmico: en la evaluación FEAL, V3 siguió produciendo código C correcto (el autotest sintético recuperó las semillas conocidas), por lo que el adaptador conserva capacidad de generación de código aunque falle en la parte de razonamiento estructural.
- Experimentos de control de longitud de pensamiento: dado que V3 reduce el pensamiento aproximadamente 5 veces respecto a V2, puede usarse en escenarios donde el coste por token de razonamiento sea crítico y se acepte una pérdida de profundidad, como prototipado rápido o tareas de baja dificultad.
- Conversación general: los datos incluyen `G_chat` (50 filas), por lo que el adaptador conserva algo de capacidad conversacional, aunque el volumen es marginal frente al resto del conjunto.

## Benchmarks y rendimiento

La model card solo reporta una evaluación: la tarea `terminal-bench/feal-linear-cryptanalysis` con el agente DSH, Strata q4_lite y sin inyección de presupuesto de inferencia (1 ensayo, tiempo límite del agente de 1800 s). La referencia V2-480 resolvió la tarea en 16 pasos y unos 21 minutos 22 segundos de tiempo de agente, con recompensa 1,0, usando un ataque meet-in-the-middle de 2×2^20 con coincidencia de hash.

| Modelo | Comportamiento de pensamiento | Ataque encontrado | Resultado |
|---|---|---|---|
| V2-480 | Paso 2: 96.134 tokens de salida / 1155 s | Constante `W_p(K0) ^ L3_p(K3) = K2`, coincidencia de hash 2×2^20 | Aprobado, recompensa 1,000 |
| V3 checkpoint-80 | Paso 2: 18.122 tokens / 274,6 s (≈1/5,3) | Bucle 2^40 (`s3`×`s2`), sin MITM con constante K2 | Eliminado durante la ejecución lenta 2^40; sin solución |
| V3 final (169) | Razonamiento largo aún de ~20k tokens de salida en el paso principal | Bucle 2^40 con filtro de byte 2, sin MITM con constante K2 | Autotest sintético recuperó semillas conocidas en ~14 min (tras ampliar un tiempo límite de 10 min); la ejecución con pares reales se lanzó cerca del límite, `Harbor AgentTimeoutError` a 1800 s, sin `plaintexts.txt`, recompensa 0,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para el adaptador; el entrenamiento consumió un pico de 83,4 GiB en una sola GPU con el modelo base en 4 bits y longitud de secuencia 8192.
- GPU recomendadas para entrenamiento: el entrenamiento se ejecutó en una sola GPU con 83,4 GiB de pico de VRAM, lo que sitúa el requisito en el rango de una A100 80 GB, H100 80 GB o similar; no se especifica el modelo exacto de GPU usado.
- GPU para inferencia: no disponible; al ser un adaptador sobre un modelo base de 35B en 4 bits, la inferencia depende del checkpoint base y de la cuantización elegida, datos que no se detallan en la información proporcionada.
- Cabe en GPU de consumo: no disponible; no se aportan datos sobre ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: el adaptador es PEFT/LoRA y se aplica sobre el checkpoint base; la librería declarada es `peft`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; solo se reportan tiempos de la evaluación FEAL (274,6 s y ~1155 s de tiempo de pensamiento en el paso 2 para V3 checkpoint-80 y V2-480 respectivamente).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en FEAL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DSH-Agent-LoRA-V3-masked | Adaptador de 21.166.080 parámetros sobre base de 35B totales / 3B activos | 8.192 tokens de entrenamiento | Recompensa 0,0; timeout a 1800 s | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen4-35B-A3B-DSH-Agent-LoRA-V2 | Adaptador sobre la misma base | No disponible | Recompensa 1,000; resuelto en 16 pasos / ~21m22s | No disponible en la información | Hugging Face (enlace en la model card) |
| Qwen4-35B-A3B base (`unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`) | 35B totales / 3B activos | No disponible | No evaluado en la información | No disponible en la información | Hugging Face |

La comparativa se limita a las variantes del mismo proyecto porque la información proporcionada no incluye datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: V3 es un resultado negativo o neutro para tareas con alto componente de razonamiento; no debe tratarse como una mejora sobre V2.
- Regresión de razonamiento: el modelo perdió la idea estructural (MITM de 2×2^20) que V2 encontró y volvió a una enumeración de 2^40, lo que provocó el timeout en la tarea FEAL.
- Causas probables señaladas por el autor: (1) los tokens del cuerpo de razonamiento no reciben pérdida directa, por lo que "cómo razonar" no se refuerza; (2) mantener entrenable el token de cierre de la etiqueta think con objetivos de razonamiento más cortos enseña a cerrar antes de alcanzar la idea; (3) la receta de datos también cambió (se eliminó F, se filtraron turnos largos).
- Enmascarado total, no híbrido: no mantiene entrenables los turnos de razonamiento cortos; el enmascarado híbrido queda como trabajo futuro.
- Turnos de pensamiento vacíos: el 18,16 % de los turnos (7.565) no tienen contenido de razonamiento.
- Riesgo de alucinación: no se reporta evaluación específica; el modelo base y el adaptador son de propósito general y no se han medido tasas de alucinación.
- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgos.
- Limitaciones de idioma: no se declaran idiomas soportados; el conjunto de datos y la documentación están en inglés y chino.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el uso comercial depende también de la licencia del modelo base `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, que no se detalla en la información disponible.
- Estado experimental y adopción nula: etiquetado como experimental, con 0 descargas y 0 likes en el momento de la consulta; es un adaptador personal de bajo coste, no un modelo listo para producción.
- Dependencia del checkpoint base: al ser un adaptador LoRA, requiere cargar el modelo base en 4 bits y aplicar el adaptador; no es un modelo autónomo.
- Requisitos de hardware elevados para entrenamiento: 83,4 GiB de pico de VRAM, fuera del alcance de GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-V3-masked
- Versión V2 del adaptador: https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-V2
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- README en chino: README_CN.md (referenciado en la model card, sin URL completa en la información disponible)
- Tarea de evaluación: `terminal-bench/feal-linear-cryptanalysis` (sin URL en la información disponible)
