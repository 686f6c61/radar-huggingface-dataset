# LatentOne/inkling2-mini-arc-C-step800

## Resumen

Inkling-2-Mini ARC adapter, versión C (step 800) es un adaptador LoRA de PEFT desarrollado por LatentOne para el modelo base `thinkingmachines/Inkling-2-Mini`. Su propósito es mejorar el rendimiento del modelo base en los puzles de rejilla de ARC-AGI-2, un benchmark de razonamiento abstracto que exige inferir transformaciones a partir de pocos ejemplos. El adaptador se entrenó con la herramienta Halo y se presenta como submission a la competición White Circle Halo, en la pista `ft-inkling`.

El adaptador es de tipo LoRA plano, solo sobre atención, con rango 32 y alpha 64, aplicado a 24 capas de texto del modelo base. No incorpora adaptadores de expertos. El repositorio ocupa 0,0 GB y contiene 288 tensores con 19.562.496 parámetros entrenables (39.171.144 bytes). La licencia es Apache-2.0, heredada del modelo base.

La relevancia de esta ficha es doble: por un lado documenta un adaptador muy específico para ARC-AGI-2; por otro, sirve como ejemplo de flujo de trabajo de ajuste fino en tres etapas con warm start, reproducible a nivel de datos (no de pesos) y evaluado con un protocolo de lockbox. El modelo base es multimodal image-text-to-text, aunque el adaptador se centra en el razonamiento sobre rejillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal del modelo base Inkling-2-Mini; adaptadores solo en atención |
| Parametros totales | 19.562.496 parámetros entrenables en el adaptador (288 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización aplicable es la del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 39.171.144 bytes) |

## Arquitectura y entrenamiento

El adaptador es un LoRA plano de PEFT 0.22.0 con rango 32, alpha 64 (escala 2,0), dropout 0 y rsLoRA desactivado. Los módulos objetivo son `q_proj.linear`, `k_proj.linear`, `v_proj.linear`, `relative_position_bias.linear`, `o_proj.linear` y `o_proj.gate_proj`, en 24 capas de texto. Los nombres con sufijo `.linear` provienen de transformers 5.24 y posteriores; versiones anteriores no cargan el adaptador. El entrenamiento se hizo en tres etapas con warm start: mix-800 (2.470 filas, rango 16), armg (2.749 filas, rango 16) y versión C (esta, rango 32, 2.247 filas). En la etapa C, el adaptador de rango 16 se rellenó con ceros hasta rango 32 de forma exacta (diferencia 0,0 en los 120 módulos) y los nuevos adaptadores `o_proj.gate_proj` arrancan a cero, de modo que el paso 0 equivale a armg.

La etapa C usó Halo SFT con 1 GPU H200 en Modal, 800 pasos (1,04 épocas), lr 1e-4 con coseno, warmup 20, Adam con eps 1e-12, grad clip 1,0, weight decay 0, semilla 42, filas empaquetadas de 8.192 tokens y pérdida solo sobre la respuesta. Los datos de la etapa C son 1.631 vistas nuevas (rotaciones y volteos, permutaciones de color, demostraciones barajadas, un ejemplo retenido distinto) de 781 puzles reales de entrenamiento de ARC-AGI-2, más 619 filas ARC-GEN no vistas por armg, menos 3 filas eliminadas por solapamiento. Los constructores de datos de las tres etapas se reconstruyen byte a byte (mismo sha256) desde el fork; el entrenamiento en GPU no es bit-reproducible.

## Capacidades

- Razonamiento abstracto sobre puzles de rejilla ARC-AGI-2: inferir transformaciones a partir de demostraciones y aplicarlas a entradas de test.
- Procesamiento image-text-to-text heredado del modelo base (pipeline declarado).
- Generación de una única respuesta greedy por entrada de test con `reasoning_effort` 0 y `max_new_tokens` 2048.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: adaptador específico para ARC-AGI-2; no se documentan modos thinking, visión general ni audio más allá del pipeline del modelo base.

## Casos de uso

- Evaluación de razonamiento abstracto en investigación: usar el adaptador para medir la capacidad de un modelo multimodal de resolver puzles ARC-AGI-2 con una sola conjetura greedy por entrada, comparando contra el modelo base y contra los adaptadores mix-800 y armg.
- Reproducción de experimentos de ajuste fino: replicar la cadena de tres etapas (mix-800, armg, versión C) con los constructores de datos del fork, que reconstruyen byte a byte, para estudiar el efecto del warm start y del aumento de rango.
- Estudio de data augmentation en ARC: analizar cómo las vistas nuevas (rotaciones, volteos, permutaciones de color, demostraciones barajadas) afectan a la generalización en dev y lockbox.
- Benchmarking de adaptadores LoRA: comparar variantes de rango 16 y 32 sobre el mismo modelo base con el protocolo de lockbox descrito, para calibrar la señal de selección en dev.
- Docencia y divulgación: ilustrar un flujo completo de PEFT con PEFT 0.22.0, Halo y transformers 5.24, incluyendo la verificación de hashes de datos y adaptadores.
- Integración en pipelines de evaluación ARC: cargar el adaptador sobre `thinkingmachines/Inkling-2-Mini` en la revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9` y ejecutar el script de evaluación del repositorio para obtener puntuaciones por split.

## Benchmarks y rendimiento

Resultados con una conjetura greedy por entrada de test (`reasoning_effort` 0, `max_new_tokens` 2048); una tarea cuenta solo si todas sus entradas de test son exactas. Split de 100 tareas y 107 entradas por tarea. Números de ejecuciones únicas.

| Split ARC-AGI-2 | base | mix-800 | armg | versión C |
|---|---|---|---|---|
| dev (usado para elegir adaptador) | 6 tareas (7 entradas) | 15 (17) | 17 (19) | 19 tareas (20 entradas) |
| lockbox (nunca entrenado, puntuado una vez por adaptador) | 5 tareas (7 entradas) | 13 (16) | 11 (15) | 13 tareas (14 entradas) |
| dev + lockbox | 11 / 200 | 28 / 200 | 28 / 200 | 32 / 200 tareas |

Ejecución temporizada de 3 semillas del comando final (una H200, base y C en el mismo proceso, semillas 1, 2 y 3): base 7 tareas (8 entradas), C 19 tareas (20 entradas), igual en las tres semillas; el comando completo tardó 281,05 minutos. Emparejado en esa ejecución: C resuelve 13 tareas que el base falla y el base resuelve 1 que C falla (p exacta = 0,0018). Las salidas de C son idénticas al run dev nocturno en 107 de 107 entradas. En lockbox, C supera al base en 8 tareas y no pierde ninguna (p exacta = 0,0078). Agregando dev y lockbox, C resuelve 21 tareas que el base falla y el base ninguna que C falle (21-0, p exacta ≈ 1e-6); solo en dev es 13-0 (p = 0,00024). C está por delante de armg en 2 tareas en dev y 2 en lockbox (lockbox: 4 ganadas, 2 perdidas, p exacta = 0,69) y empata con mix-800 en lockbox, dentro del ruido entre ejecuciones. El umbral preregistrado para puntuar lockbox con un adaptador nuevo era dev ≥ 20 y al menos +3 sobre armg; C alcanzó 19 y +2, y se ejecutó igualmente.

## Requisitos de hardware

- El adaptador LoRA es pequeño (39.171.144 bytes), pero la inferencia requiere cargar el modelo base completo; la VRAM depende del tamaño y la cuantización del modelo base, no disponible en la información.
- GPU recomendadas: el entrenamiento y la evaluación documentados usan una NVIDIA H200; no se especifican otras GPU.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de su cuantización.
- Opciones de despliegue: PEFT 0.22.0 con transformers 5.24 o superior; el adaptador no carga en transformers 5.23 o anteriores por el cambio de nombres de módulos. Halo 1.3.0 para el flujo de entrenamiento. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: el comando completo de evaluación (base y C, 3 semillas, una H200) tardó 281,05 minutos; no se aportan cifras de latencia por token ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento ARC-AGI-2 (dev + lockbox) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini ARC versión C | LoRA r32 sobre Inkling-2-Mini | 19.562.496 entrenables | no disponible | 32 / 200 tareas | Apache-2.0 | Hugging Face |
| Inkling-2-Mini ARC armg | LoRA r16 sobre Inkling-2-Mini | no disponible | no disponible | 28 / 200 tareas | Apache-2.0 | Hugging Face (sha256 en model card) |
| Inkling-2-Mini ARC mix-800 | LoRA r16 sobre Inkling-2-Mini | no disponible | no disponible | 28 / 200 tareas | Apache-2.0 | Hugging Face (sha256 en model card) |
| Inkling-2-Mini base | Modelo multimodal base | no disponible | no disponible | 11 / 200 tareas | Apache-2.0 | Hugging Face |

No se dispone de comparación con adaptadores de otros equipos ni con modelos de razonamiento abstracto alternativos en la información proporcionada.

## Limitaciones y advertencias

- Específico de ARC-AGI-2: el adaptador está entrenado para puzles de rejilla; no se documenta su efecto en otras tareas.
- Dependencia de versión: requiere transformers 5.24 o superior por los nombres `.linear`; no carga en 5.23 o anteriores.
- Sesgos conocidos: no documentados en la información.
- Riesgo de alucinación: no documentado; en ARC se mide exactitud exacta, no fidelidad factual.
- Contexto e idioma: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la licencia del modelo base.
- Números de benchmark frágiles: la decodificación greedy en bf16 varía alrededor de una tarea al cambiar el batching; la puntuación dev es optimista porque se usó para seleccionar el adaptador, y lockbox está expuesto por haberse puntuado también con otros adaptadores.
- Reproducibilidad: los datos se reconstruyen byte a byte, pero el entrenamiento en GPU no es bit-reproducible; una repetición da un adaptador cercano, no los mismos pesos.
- El umbral preregistrado para lockbox no se alcanzó (dev 19 frente a ≥ 20, y +2 frente a +3 sobre armg); las diferencias con armg están dentro del ruido entre ejecuciones.
- Repositorio de 0,0 GB y 0 descargas en el momento de la consulta; sin validación externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LatentOne/inkling2-mini-arc-C-step800
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/LatentOne/arc-agi-2-halo-inkling
- Writeup: https://huggingface.co/spaces/LatentOne/inkling2-mini-arc
- Código y recetas (fork, rama ft-inkling, carpeta `neural-search-compilation/`): https://github.com/LatentOne-technologies/halo
- Halo: https://github.com/whitecircle/halo
