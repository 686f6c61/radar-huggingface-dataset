# axel-darmouni/ascension-gemma-e2b-180k

## Resumen

Ascension Gemma E2B 180k es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-4-E2B-it, desarrollado por axel-darmouni (equipo liderado por @axeld5) para la competición White Circle Halo, pista ft-gemma. El adaptador resuelve un problema muy concreto: dado un texto compacto de observación y un menú de acciones legales en Slay the Spire 2 v0.114.0, elegir un número de acción para el personaje Ironclad. Se entrenó por imitación (imitation learning) a partir de un profesor externo (AlphaDefect Ironclad EMA v24782).

El interés técnico reside en que es un ejemplo de ajuste fino de un modelo pequeño (familia Gemma E2B) mediante LoRA de atención (rank 16, alpha 32) para una tarea de decisión secuencial con decodificación restringida al conjunto de acciones legales. El entrenamiento se realizó en una Modal B200 con Halo Blackwell 1.3.1 en BF16, sobre 180.000 decisiones del dataset axel-darmouni/ascension-ironclad-180k, con una única época, batch de 8, dos pasos de acumulación de gradiente y programación coseno con learning rate máximo de 0,0002.

Es relevante ahora porque documenta un flujo completo de imitación a escala de 180k decisiones sobre un modelo base moderno, con resultados de evaluación en partidas autónomas (A0, A5 y A10) y un panel fijo de 256 partidas A10, además de reproducibilidad verificada mediante repeticiones del motor del juego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base google/gemma-4-E2B-it); LoRA de atención, rank 16, alpha 32 |
| Parámetros totales | No disponible (el adaptador LoRA no reporta recuento de parámetros en la información proporcionada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (entrenamiento en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

El adaptador se construye como un LoRA de atención (rank 16, alpha 32) sobre el modelo base google/gemma-4-E2B-it, fijado a la revisión 4adf15748de9e1a0097b6274cee9c15836c41c37 del tokenizador. El entrenamiento se ejecutó con Halo Blackwell 1.3.1 en una Modal B200 en BF16, durante una época sobre 180.000 decisiones del dataset axel-darmouni/ascension-ironclad-180k, con semilla 42, batch size 8, dos pasos de acumulación de gradiente, programación coseno y learning rate máximo de 0,0002. El run se reanudó desde la actualización 1.750 y terminó en la 11.250.

La señal de supervisión proviene de un profesor externo, AlphaDefect Ironclad EMA v24782, mediante imitación. La función de pérdida combinó objetivos suaves (soft targets) en 166.940 decisiones y etiquetas duras (hard labels) en 13.060 decisiones. En inferencia, la decodificación se restringe al conjunto de acciones legales del menú, lo que convierte la tarea en una clasificación sobre opciones válidas más que en generación libre. El experimento separado de recompensa White Circle utilizó otro adaptador distinto.

## Capacidades

- Selección de acciones legales en Slay the Spire 2 v0.114.0 para el personaje Ironclad a partir de una observación textual compacta y un menú de acciones.
- Decodificación restringida al conjunto de acciones legales (greedy legal decoding), lo que evita salidas fuera del menú.
- Tarea formulada como decisión de un solo paso por observación; no se documentan capacidades de planificación multi-paso explícitas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la propia política de juego.
- Capacidades multilingües: no disponibles (los idiomas del adaptador no se especifican).
- Capacidades especiales: ninguna adicional documentada (sin visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Agente de juego autónomo para Ironclad en Slay the Spire 2: el adaptador elige la acción legal en cada observación textual; en el panel fijo de 256 partidas A10 limpió el Acto 1 en 45 partidas, el Acto 2 en 6 y ganó 1, con una media de 15,17 pisos.
- Investigación en imitación de políticas: sirve como referencia reproducible para estudiar cómo un LoRA de atención sobre un modelo pequeño aproxima a un profesor (AlphaDefect Ironclad EMA v24782) en una tarea de decisión secuencial.
- Evaluación de decodificación restringida: útil para medir el efecto de restringir la generación a un menú de acciones legales frente a generación libre, con comparativa directa contra el modelo base sin adaptar (2.280 aciertos frente a 907 sobre 3.480 decisiones del profesor).
- Reproducción de experimentos de RL/imitation learning: el repositorio documenta receta de 180k, dataset asociado y SHA-256 del adaptador (3407ad48f8fdb89b0bd0b4517487ab2f080bc8916b21eabb3e32370766f796ca), lo que permite replicar el run en infraestructura propia.
- Benchmark de robustez por dificultad: el adaptador se evaluó en A0 (4 victorias de 25), A5 (3 de 25) y A10 (0 de 25 en desarrollo, 1 de 256 en el panel fijo), lo que lo hace útil para estudiar la degradación de políticas imitadas al aumentar la dificultad.
- Verificación de fidelidad de inferencia: los resultados incluyen reproducciones del motor del juego (dos repeticiones de las 652 decisiones de la partida ganadora y una segunda ejecución en B200 que reprodujo las 7.182 decisiones de un bloque de 32 partidas), útil como caso de estudio de determinismo en inferencia por lotes frente a inferencia singular.

## Benchmarks y rendimiento

| Evaluación | Resultado | Contexto |
|---|---|---|
| Coincidencia con el profesor (decisiones) | 2.280 de 3.480 | B200, greedy legal decoding, lotes de 16 |
| Modelo base sin adaptar (misma prueba) | 907 de 3.480 | B200, greedy legal decoding, lotes de 16 |
| Victorias en A0 (desarrollo) | 4 de 25 | H100, inferencia singular, juego autónomo |
| Victorias en A5 (desarrollo) | 3 de 25 | H100, inferencia singular, juego autónomo |
| Victorias en A10 (desarrollo) | 0 de 25 | H100, inferencia singular; limpió Acto 1 cinco veces y Acto 2 dos veces |
| Panel fijo de 256 partidas A10 | 45 limpiezas de Acto 1, 6 del Acto 2, 1 victoria | B200, greedy, lotes de hasta 8 partidas independientes |
| Media de pisos en panel A10 | 15,17 | Panel fijo de 256 partidas A10 |
| Reproducibilidad | 7.182 decisiones reproducidas en un bloque de 32 partidas | Segunda ejecución en B200 |

Nota: el autor advierte que una única victoria deja una incertidumbre sustancial sobre la tasa de victoria real, y que la partición final de la competición permanece sellada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA se entrenó en BF16 sobre una Modal B200 y se evaluó en H100 y B200, pero no se documenta el consumo de memoria.
- GPU recomendadas: B200 (entrenamiento y evaluación por lotes) y H100 (juego autónomo con inferencia singular) según la model card.
- ¿Cabe en GPU de consumo? No disponible; no se documenta prueba en RTX 4090 ni similares.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI). La librería declarada es peft, con pesos en safetensors, y el flujo de reproducción remite al repositorio de Halo (rama submission/ft-gemma).
- Latencia y throughput: no disponibles. Se mencionan lotes de 16 en evaluación, lotes de hasta 8 partidas independientes en el panel A10 e inferencia singular en H100, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ascension Gemma E2B 180k | LoRA sobre google/gemma-4-E2B-it | No disponible | No disponible | 2.280/3.480 coincidencias con el profesor; 1 victoria en 256 partidas A10 | apache-2.0 | Hugging Face (53 descargas, 0 likes) |
| google/gemma-4-E2B-it (base sin adaptar) | Modelo base | No disponible | No disponible | 907/3.480 coincidencias con el profesor | No disponible en la información proporcionada | Hugging Face (modelo base referenciado) |
| Adaptador del experimento White Circle | Adaptador separado | No disponible | No disponible | No disponible | No disponible | No disponible (mencionado en la model card) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros adaptadores de imitación para Slay the Spire 2 o políticas de juego sobre modelos Gemma).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el adaptador está especializado en un único personaje (Ironclad) y una única versión del juego (Slay the Spire 2 v0.114.0).
- Riesgo de alucinación: mitigado parcialmente por la decodificación restringida al conjunto de acciones legales, pero no se documenta comportamiento fuera del dominio de observaciones de entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; la tarea asume observaciones textuales compactas.
- Restricciones de licencia: el adaptador declara apache-2.0, pero la model card indica que el modelo base y materiales de terceros conservan sus propios términos (véanse LICENSE y NOTICE). Verificar antes de uso comercial.
- Caveats para producción: el autor señala que la retención de capacidades generales y el comportamiento con otros personajes permanecen sin medir; una única victoria en 256 partidas A10 implica incertidumbre sustancial sobre la tasa de victoria; la partición final de la competición está sellada; el adaptador requiere el tokenizador del modelo base en la revisión 4adf15748de9e1a0097b6274cee9c15836c41c37.
- El repositorio tiene un tamaño de 0.0 GB y 53 descargas, lo que sugiere un artefacto pequeño (adaptador LoRA) sin pesos completos del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/axel-darmouni/ascension-gemma-e2b-180k
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/axel-darmouni/ascension-ironclad-180k
- Space con estudio y figuras: https://huggingface.co/spaces/axel-darmouni/ascension
- Profesor AlphaDefect: https://github.com/hmty-CHEN/AlphaDefect-Public
- Fork de reproducción (rama submission/ft-gemma): https://github.com/axeld5/halo
- Panel fijo de 256 partidas A10 (README de competición): https://github.com/axeld5/halo/blob/32a890332d20a8e2800ce0478ce3f759c2211213/competition/ascension/README.md#fresh-a10-gameplay
