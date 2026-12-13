# labos-halo/gemma-4-26b-a4b-lab-os-lora

## Resumen

El modelo `labos-halo/gemma-4-26b-a4b-lab-os-lora` es un adaptador LoRA de tipo supervisado (SFT) construido sobre el modelo base `google/gemma-4-26B-A4B-it`. Lo desarrolla el equipo `labos-halo` en el contexto de la competición White Circle Halo (pista Lab OS, track `ft-gemma`). Su propósito es especializar el modelo base en tareas de control de instrumentación científica simulada y uso de herramientas (tool use) dentro de un entorno de laboratorio automatizado.

El adaptador se entrena sobre la revisión fija `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` del modelo base y se publica junto a un checkpoint fusionado en BF16 en el repositorio `labos-halo/gemma-4-26b-a4b-lab-os-merged`. La arquitectura subyacente es la del modelo Gemma 4, un transformer de tipo Mixture of Experts (MoE) con 26B parámetros totales y 4B activos por token (según la nomenclatura A4B del identificador), aunque la model card no detalla la arquitectura interna.

La relevancia de este adaptador es acotada: se trata de un artefacto de competición, con resultados simulados y no verificados por un juez oficial, orientado a tareas muy específicas de control de instrumentos (HPLC, PPMS, potenciostato, CSTR, entre otros). No es un modelo de propósito general y su utilidad fuera del entorno de simulación Lab OS es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Gemma 4, 26B totales / 4B activos) |
| Parametros totales | 26B (modelo base); adaptador LoRA de 974.643.200 bytes |
| Parametros activos | 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el fusionado en BF16) |
| Idiomas soportados | inglés (según metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA y checkpoint fusionado BF16) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA supervisado con enmascaramiento de completado (completion-only LoRA SFT) sobre el modelo base `google/gemma-4-26B-A4B-it`. La configuración concreta es la célula `unioni-lr4e6`, correspondiente a una tasa de aprendizaje de `4e-6`, con la particularidad de que el guardado `u10` se toma tras 10 de las 50 actualizaciones programadas. La inicialización parte del adaptador del nominado anterior `a3ba75011e82-u50` (SHA-256 del archivo `f237161cedf6c58b4aa3703479ce7306c0af0f343d3c054914f04c2aa97fc572`), por lo que se trata de un ajuste incremental sobre un adaptador ya entrenado.

La mezcla de entrenamiento consta de 602 filas distintas distribuidas en 700 ranuras: 345 filas nuevas (207 de Potenciostato y 138 de PPMS) generadas a partir de fragmentos de solver determinista, más 257 filas de replay procedentes del bundle anterior `full507`. Todos los datos, instrumentos y replays son simulados; no se utilizó hardware real. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto orientada a tareas de laboratorio simulado y control de instrumentos.
- Uso de herramientas (tool use) dentro del entorno Lab OS, con rutas de juez específicas para cada suite.
- Control simulado de instrumentos: HPLC, PPMS, potenciostato, CSTR, Manual2Driver y ScreenCheck.
- Razonamiento multi-paso para la ejecución de comandos de laboratorio.
- Capacidades multilingües: solo inglés declarado en los metadatos.
- No se declaran capacidades de visión, audio ni modo de pensamiento (thinking mode) en la información disponible.

## Casos de uso

- Automatización de rutas de HPLC simuladas: el adaptador ejecuta comandos de cromatografía líquida de alta resolución dentro del simulador Lab OS, con una puntuación media de 0.892113 en la suite HPLC, lo que lo hace adecuado para prototipar flujos analíticos antes de trasladarlos a hardware real.
- Control de PPMS en simulación: permite generar secuencias de comandos para medidas de propiedades físicas (PPMS) con una puntuación media de 0.472384, útil para explorar configuraciones de medida en entornos de investigación que no disponen del equipo físico.
- Operación de potenciostato simulado: con una puntuación de 0.668376, el modelo puede generar comandos de electroquímica para experimentos de voltametría o cronoamperometría en el simulador.
- Gestión de reactores CSTR: la puntuación de 0.848092 en la suite CSTR lo hace apropiado para simular el control de reactores de tanque agitado continuo en procesos químicos.
- Validación de pantallas de instrumentación (ScreenCheck): con 0.916667, el adaptador es fiable para tareas de verificación de estado y comprobación de pantallas de instrumentos simulados.
- Traducción de instrucciones manuales a comandos de driver (Manual2Driver): aunque con la puntuación más baja (0.313611), permite experimentar con la conversión de procedimientos manuales de laboratorio en secuencias ejecutables por el driver simulado.
- Investigación en agentes de laboratorio: sirve como punto de partida para estudiar cómo un modelo MoE de 26B se adapta mediante LoRA a dominios científicos acotados con pocos datos (602 filas).

## Benchmarks y rendimiento

Los resultados publicados son de ejecuciones del equipo en entorno simulado, no puntuaciones oficiales de juez. La media de la ruta de juez es 0.685207 sobre dos ejecuciones (0.680897 y 0.689517), con tres semillas cada una. El modelo base sin ajustar obtiene una media emparejada de 0.016430, lo que supone una ganancia media de +0.668777.

| Suite | Base (media de 2) | Nominado run 1 | Nominado run 2 | Nominado (media) |
|---|---:|---:|---:|---:|
| HPLC | 0.098581 | 0.897179 | 0.887048 | 0.892113 |
| PPMS | 0 | 0.483861 | 0.460906 | 0.472384 |
| Potentiostat | 0 | 0.668120 | 0.668632 | 0.668376 |
| CSTR | 0 | 0.847319 | 0.848865 | 0.848092 |
| Manual2Driver | 0 | 0.272236 | 0.354987 | 0.313611 |
| ScreenCheck | 0 | 0.916667 | 0.916667 | 0.916667 |
| Media ponderada igual | 0.016430 | 0.680897 | 0.689517 | 0.685207 |

| Ejecución | Base | Nominado | Diferencia |
|---|---:|---:|---:|
| 1 | 0.019755 | 0.680897 | 0.661142 |
| 2 (relanzamiento) | 0.013105 | 0.689517 | 0.676412 |
| Media | 0.016430 | 0.685207 | 0.668777 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 974.643.200 bytes (aproximadamente 0,97 GB) y requiere el modelo base Gemma 4 26B-A4B para su uso.
- El checkpoint fusionado en BF16 requiere memoria equivalente a un modelo de 26B parámetros en BF16, del orden de 52 GB de VRAM solo para pesos, más overhead de activaciones y contexto.
- GPU recomendadas para el modelo fusionado en BF16: A100 80GB, H100 80GB o configuraciones multi-GPU. No cabe en GPU de consumo en BF16.
- El adaptador LoRA por sí solo (sin fusionar) puede cargarse sobre el base cuantizado, pero no se dispone de datos de cuantización publicados para este adaptador.
- Opciones de despliegue: la librería declarada es `peft`, por lo que la carga del adaptador se realiza mediante PEFT sobre el modelo base. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `labos-halo/gemma-4-26b-a4b-lab-os-lora` | 26B (4B activos) | no disponible | Apache 2.0 | Hugging Face (19 descargas) | Adaptador LoRA de competición, simulado |
| `labos-halo/gemma-4-26b-a4b-lab-os-merged` | 26B (4B activos) | no disponible | Apache 2.0 | Hugging Face | Checkpoint fusionado BF16 del mismo entrenamiento |
| `google/gemma-4-26B-A4B-it` | 26B (4B activos) | no disponible | no disponible en la información | Hugging Face | Modelo base sin ajustar; media de juez 0.016430 en las mismas suites |

No se dispone de información sobre otros adaptadores comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Todos los resultados son ejecuciones del equipo en entorno simulado; no constituyen una puntuación oficial de juez.
- El adaptador se entrenó con solo 602 filas distintas (700 ranuras), lo que limita su generalización fuera de las suites Lab OS.
- La puntuación en Manual2Driver (0.313611) es notablemente baja en comparación con el resto de suites, lo que indica debilidad en la conversión de instrucciones manuales a comandos de driver.
- El proceso de selección del nominado es optimista: se eligió entre múltiples guardados puntuados sobre las mismas semillas, y las semillas 0 a 2 coinciden con las semillas del juez, por lo que parte de la selección se solapa con las semillas puntuadas. No se calculó error estándar.
- La diferencia con el nominado anterior (0.682062 frente a 0.685207) es de aproximadamente 0.0031 y los rangos por ejecución se solapan, por lo que las ejecuciones del equipo no distinguen ambos nominados.
- El adaptador debe usarse únicamente con la revisión fija del modelo base indicada; no se garantiza su funcionamiento con otras revisiones.
- El modelo solo declara inglés como idioma soportado.
- Riesgo de alucinación en la generación de comandos de instrumentos no visto durante el entrenamiento; no se documentan evaluaciones de seguridad ni de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener sus propias condiciones que deben verificarse por separado.

## Enlaces

- Hugging Face del adaptador LoRA: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-lora
- Hugging Face del modelo fusionado BF16: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-merged/tree/c49843852322be6d949a8776e828b69ac75f7274
- Sitio Lab OS: https://labos-halo-lab-os.static.hf.space/
- Resultados en vivo: https://labos-halo-lab-os.static.hf.space/live.html
- Writeup: https://labos-halo-lab-os.static.hf.space/writeup.html
- Dataset de entrenamiento: https://huggingface.co/datasets/labos-halo/lab-os-train
- Dataset en vivo: https://huggingface.co/datasets/labos-halo/lab-os-live
- Repositorio de envío: https://github.com/aktanazat/halo/tree/lab-os-ft-gemma
- Resumen de la tercera repetición pública: https://github.com/aktanazat/halo/blob/lab-os-ft-gemma/competition/results/PUBLIC-TREE-RERUN-3.json
