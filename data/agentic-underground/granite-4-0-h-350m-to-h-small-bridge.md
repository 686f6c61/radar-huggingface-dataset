# agentic-underground/granite-4.0-h-350m-to-h-small-bridge

## Resumen

Granite 4.0 H 350M → Granite 4.0 H Small bridge es un artefacto de "puente de estado" (state bridge) desarrollado por agentic-underground que permite que un modelo pequeño, Granite 4.0 H 350M (IBM, Apache-2.0), lea el prompt y transfiera la memoria construida a un modelo mucho mayor, Granite 4.0 H Small (32B totales, mezcla de expertos con 72 expertos y 10 activos por token). El puente traduce el estado interno del modelo donante (350M, anchura oculta 768) al espacio de entrada que necesita el modelo receptor (H Small, anchura 4096), de modo que este último responde a partir de esa memoria leyendo únicamente un token del prompt.

El artefacto aplica el método LatentPort de Simon Villani (arXiv:2609.25053) a un modelo cuya memoria es mayoritariamente estado recurrente Mamba-2: H Small tiene 40 capas, 36 de ellas Mamba-2 y solo 4 de atención (capas 5, 15, 25 y 35). Como el estado Mamba-2 no se puede copiar entre modelos entrenados por separado, el puente predice las filas de entrada normalizadas de cada capa Mamba-2 a partir de los flujos residuales del 350M, y H Small reconstruye su propio estado ejecutando su proyección, convolución y scan.

Es relevante porque demuestra una vía para reducir el coste de prefill en modelos grandes: en dos RTX 3090, el H Small puenteado emite el primer token entre 1,61× y 1,75× antes que el H Small leyendo el prompt completo, aunque queda lejos del techo teórico de 6,45×–7,58×. El puente está ajustado específicamente contra H Small cuantizado a Q4K y debe usarse con esa misma cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente de estado sobre modelos híbridos Mamba-2 + atención (destino: 36 capas Mamba-2 y 4 de atención; donante: 32 capas) |
| Parametros totales | No disponible para el puente (478 MB en f16); modelo destino H Small: 32B totales; donante 350M |
| Parametros activos | H Small: 10 de 72 expertos por token (MoE); puente: no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El puente se distribuye en f16; el destino debe cargarse en Q4K (capas lineales) para que el puente sea válido |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`granite-4.0-h-350m-to-h-small.safetensors`, sin `__metadata__`) |

## Arquitectura y entrenamiento

El puente es un conjunto de mapas lineales ajustados, no un modelo generativo. Para cada capa Mamba-2 del destino (36 en total) contiene un tensor `k.<l>` de forma 1537 × 4096 en f16 que predice las filas de entrada normalizadas de esa capa a partir de los flujos residuales del 350M; para cada una de las 4 capas de atención contiene `k.<l>` y `v.<l>` de forma 1537 × 1024 en f16 que traducen claves y valores. Incluye además `layer_of`, que indica qué capa del 350M alimenta cada capa del H Small (cada capa destino lee la capa donante a la misma profundidad relativa), y `meta`.

El ajuste se realizó con el método de puente de LatentPort (Simon Villani) y herramientas propias de agentic-underground no publicadas, sobre los checkpoints `ibm-granite/granite-4.0-h-350m` (commit 3b17b717…) y `ibm-granite/granite-4.0-h-small` (commit b8c0982b…), ambos Apache-2.0. La innovación clave es que el destino no recibe estados Mamba-2 copiados, sino entradas traducidas sobre las que ejecuta su propia proyección, convolución y scan, reconstruyendo el estado en sus propios términos. La corrección aprendida del paper (que eleva el NCR a 0,826) no se publica porque respondía 6 de 7 preguntas retenidas frente a las 7 del H Small solo, y el criterio del autor exige igualar al destino sin puente.

## Capacidades

- Transferencia de estado entre modelos de distinta anchura (768 → 4096) y distinta profundidad (32 → 40 capas).
- Traducción de claves y valores para las 4 capas de atención del destino.
- Predicción de entradas normalizadas para las 36 capas Mamba-2, con reconstrucción del estado recurrente por el propio destino.
- Reducción del tiempo hasta el primer token en el modelo destino (1,61×–1,75× medido).
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo: es un artefacto de inferencia, no un modelo conversacional.
- Capacidades multilingües: no disponibles (dependen del modelo destino, no documentadas aquí).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reducción de latencia de prefill en despliegues de H Small: usar el 350M para procesar prompts largos y el puente para entregar la memoria al 32B, recortando el tiempo hasta el primer token entre un 38 % y un 43 % en prompts de 256 a 1024 tokens.
- Investigación en transferencia de estado entre modelos: reproducir el experimento con el repositorio prattle_not y comparar el NCR del puente con el de otros pares (por ejemplo, el puente Qwen3-0.6B → 32B del mismo autor).
- Evaluación de métodos de fusión de modelos: servir como referencia para medir cuánto del gap entre "leer nada" y "leer todo" cierra un puente sobre arquitecturas híbridas Mamba-2.
- Prototipado de arquitecturas desacopladas donante/receptor: separar el modelo que lee el prompt del que responde permite distribuir carga entre dos GPUs (el caso medido usa dos RTX 3090).
- Estudio de robustez frente a instrucciones de sistema: el propio autor documenta que las reglas del system prompt se incumplen más a menudo en modo puenteado, lo que convierte al artefacto en un banco de pruebas para políticas externas al modelo.
- Docencia y divulgación sobre estados recurrentes: ilustra por qué el estado Mamba-2 no es copiable entre modelos y cómo se reconstruye a partir de entradas traducidas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NCR (mapas solos, este archivo) | 0,767 |
| NCR desde un donante incorrecto | 0,161 |
| NCR con la corrección aprendida del paper (no publicada) | 0,826 |
| Respuestas correctas de 7 (puente publicado) | 7 |
| Respuestas correctas de 7 (H Small solo) | 7 |
| Respuestas correctas de 7 (350M solo) | 5 |
| Respuestas correctas de 7 (puente corregido) | 6 |
| Pérdida por token de H Small leyendo todo | 0,204 |
| Pérdida por token de H Small puenteado | 0,668 |
| Pérdida por token de H Small leyendo nada | 2,195 |
| Pérdida por token desde la memoria de otra pregunta | 1,874 |

Tiempo hasta el primer token (dos RTX 3090, 350M en bf16 y H Small en Q4K, 8 prompts × 3 repeticiones en orden rotado, un token de puente):

| Prompt | Ejecucion | Ganancia puenteada | Techo en la misma ejecucion |
|---|---|---|---|
| ~256 tokens | 1 | 1,69× antes | 6,45× |
| ~256 tokens | 2 | 1,75× antes (1,74–1,75) | 7,30× |
| ~1024 tokens | 1 | 1,61× antes | 7,39× |
| ~1024 tokens | 2 | 1,62× antes (1,61–1,62) | 7,58× |

El NCR es el native-closure ratio del paper (Eq. 8): (ℓ_vacío − ℓ_puenteado) / (ℓ_vacío − ℓ_nativo), con cada ℓ calculado teacher-forced sobre la respuesta nativa del propio H Small. La ganancia se expresa como media geométrica de nativo ÷ puenteado con intervalo del 95 %. El cuello de botella es la reconstrucción del estado Mamba-2: unos 260 ms de los ~357 ms del modelo puenteado a ~256 tokens.

## Requisitos de hardware

- VRAM: el puente ocupa 478 MB en f16; el consumo dominante es el del H Small en Q4K (32B totales, 10 de 72 expertos activos por token) más el 350M en bf16 para el donante.
- Configuración medida: dos RTX 3090, con el 350M y el puente en una GPU y el H Small en Q4K en la otra.
- Cabe en GPU de consumo: sí, el par completo se ejecutó en dos RTX 3090; no hay datos publicados para una sola GPU de consumo.
- Despliegue: el artefacto está pensado para el repositorio prattle_not, no para vLLM, llama.cpp, Ollama ni TGI.
- Comando de reproducción: `PRATTLE_SOURCE_DTYPE=bf16 PRATTLE_TARGET_DTYPE=q4k PRATTLE_DEVICES=cuda:0,cuda:1 just speedup models/granite-4.0-h-350m models/granite-4.0-h-small models/bridges/granite-4.0-h-350m-to-h-small.safetensors 256` (pasar `1024` como último argumento para prompts largos).
- Latencia: ~357 ms hasta el primer token con prompts de ~256 tokens en la configuración medida; no hay datos de throughput de generación.

## Comparativa con modelos similares

| Artefacto | Donante → destino | Tipo de estado traducido | NCR | Ganancia TTFT | Licencia |
|---|---|---|---|---|---|
| Este puente | Granite 4.0 H 350M → H Small | Mamba-2 (36 capas) + atención (4 capas) | 0,767 | 1,61×–1,75× | Apache-2.0 |
| Qwen3-0.6B → 32B (agentic-underground) | Qwen3-0.6B → 32B | Claves/valores | No disponible | Mayor que este puente (sin paso de reconstrucción) | No disponible |
| Puente con corrección aprendida del paper | Granite 4.0 H 350M → H Small | Igual, más corrección | 0,826 | No disponible | No publicada |

## Limitaciones y advertencias

- El puente solo es válido con H Small cargado con sus capas lineales en Q4K; con otra cuantización el ajuste no se aplica.
- Advertencia de seguridad del autor: el modelo que responde no lee el prompt ni el system prompt, y el puente no transporta de forma fiable sus instrucciones. Medido en seis pares, un conjunto de reglas en el system prompt se incumple más a menudo en modo puenteado; no deben usarse instrucciones de sistema como barrera de seguridad.
- El NCR de 0,767 es un ratio de pérdida, no una tasa de coincidencia de tokens: no debe interpretarse como precisión.
- La corrección aprendida del paper no se publica y no está disponible para su uso.
- La ganancia real (1,61×–1,75×) queda muy por debajo del techo (6,45×–7,58×) por el coste de reconstruir el estado Mamba-2.
- El repositorio tiene 0 descargas y 0 likes, y las herramientas de ajuste no están publicadas; la reproducibilidad depende de prattle_not.
- No hay datos publicados sobre idiomas, sesgos, alucinación ni contexto máximo del artefacto.
- Es un artefacto de investigación, no un modelo listo para producción; no soporta pipelines estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentic-underground/granite-4.0-h-350m-to-h-small-bridge
- Paper LatentPort (arXiv:2609.25053): https://huggingface.co/papers/2609.25053
- Método LatentPort: https://latentport.com/
- Repositorio de reproducción prattle_not: https://github.com/agentic-underground/prattle_not
- Modelo base donante: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- Modelo base destino: https://huggingface.co/ibm-granite/granite-4.0-h-small
- Puente comparable Qwen3-0.6B → 32B: https://huggingface.co/agentic-underground/qwen3-0.6b-to-32b-bridge
