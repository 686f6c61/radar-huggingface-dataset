# abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw

## Resumen

Gemma-4-12B-it-Heretic-FITQ2-4.5bpw es una cuantización experimental de tipo FITQ2 (formato de peso pensado para ExLlamaV3) realizada por abliter8-ai sobre el checkpoint BF16 `saidutta69/gemma-4-12B-it-heretic`, a su vez derivado de `google/gemma-4-12B-it`. El modelo pertenece a la familia Gemma 4 de 12B parámetros y mantiene la arquitectura original `gemma4_unified`, con los pesos originales recomprimidos a una media de 5,3342 bits por parámetro efectivo (con un objetivo de receta de 4,5 bpw para las capas del transformer).

El problema que aborda es el de reducir el coste de memoria de un modelo de 12B en BF16 (unos 24 GB de pesos) hasta un tamaño de repositorio de 8,0 GB, empleando una tabla de embeddings de 8 bits, una proyección de salida separada en 6 bits y matrices empaquetadas FITQ2 decodificadas en tiempo de ejecución.

La relevancia del release es limitada y experimental: el propio autor advierte de que es un checkpoint FITQ2 experimental en layout de shards de ExLlamaV3 que requiere un parche concreto y versiones fijadas por commit de ExLlamaV3 y GPTQModel, y de que el tamaño de fichero no predice la memoria de ejecución porque la ruta de referencia expande los pesos durante la inferencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (familia Gemma 4, transformer con proyección de salida separada) |
| Parametros totales | 3.984.587.824 (pesos completos según metadatos del Hub); ~12B según la denominación del modelo |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (la calibración usó filas de 2.048 tokens, que no equivale a la ventana máxima) |
| Tipos de cuantizacion | FITQ2 en ExLlamaV3 (E X L3); objetivo 4,5 bpw en capas transformer; 5,3342 bits/parámetro en el conjunto de shards (7,427 GiB); embeddings en tabla de 8 bits por fila; proyección de salida separada a 6 bits |
| Idiomas soportados | No disponibles (la evaluación de deriva textual usó inglés, chino y francés) |
| Licencia | No disponible |
| Formato de pesos | safetensors, layout de shards de ExLlamaV3 (`exl3`), tag `fitq2` |

## Arquitectura y entrenamiento

El checkpoint no define una arquitectura nueva: es una recompresión del checkpoint BF16 `saidutta69/gemma-4-12B-it-heretic`, que a su vez parte de `google/gemma-4-12B-it`. El autor indica que restauró seis valores por defecto de configuración ausentes tomados de `google/gemma-4-12B-it` tras verificar las formas de los 677 tensores, y que la proyección de salida se almacena por separado (6 bits) respecto a la tabla de embeddings (8 bits por fila). No se detalla si el modelo base Gemma 4 es un transformer denso estándar, híbrido o con mecanismos de atención lineal; la información disponible solo identifica el tag `gemma4_unified`.

Respecto al proceso de cuantización: se aplicó una medición local de sensibilidad que agrupa proyecciones relacionadas y evalúa dos niveles de ruido modelado con el Hessiano; la conversión usó 256 filas de calibración de 2.048 tokens procedentes de una mezcla de corpus incluida en el repo. La inferencia requiere el decodificador de tensores FITQ para las matrices empaquetadas y, según la model card, la ruta de referencia expande los pesos en tiempo de ejecución. No hay información sobre entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF, DPO o post-entrenamiento adicional; el sufijo "heretic" del checkpoint origen sugiere un proceso de abliteración, pero no se documenta en la información disponible.

## Capacidades

- Generación de texto autoregresiva en el formato instruct de la familia Gemma 4 (comportamiento exacto no verificado en este release).
- Capacidad multilingüe inferida de forma colateral por la evaluación del autor (inglés, chino, francés), sin listado oficial de idiomas.
- Posible soporte de visión heredado de la familia Gemma 4: la model card menciona explícitamente que no se midió "vision accuracy", lo que implica que el modelo base tiene componente visual, pero no se confirma que la cuantización lo preserve.
- Tool calling, function calling, modo de razonamiento, agentes y multi-step reasoning: no disponibles en la información proporcionada.
- Capacidades multimodales de audio: no disponibles.
- Las etiquetas think de la familia Gemma no se mencionan en la model card; no consta soporte de modo de razonamiento explícito.

## Casos de uso

- Evaluación de técnicas de cuantización extrema en investigación: el checkpoint sirve para reproducir las cifras de deriva textual del autor (PPL 22,52644 en BF16 frente a 23,07140 en empaquetado, KL mediana 0,024370) y medir el impacto de FITQ2 a 4,5 bpw en tareas posteriores como refusal behaviour o precisión en visión, que el autor declara sin medir.
- Prototipado local en una única GPU con ExLlamaV3: con 7,427 GiB en shards, el modelo cabe en GPUs de consumo (24 GB) para pruebas de generación greedy con `side_smoke.py`, siempre que se instalen los commits fijados de ExLlamaV3 y GPTQModel y se aplique el parche incluido.
- Estudio de red-teaming y análisis de rechazos: al provenir de un checkpoint "heretic" (abliterado), permite medir hasta qué punto la cuantización agresiva altera las tasas de negativa en comparación con el modelo BF16 de referencia.
- Integración en pipelines de investigación con el formato `exl3`: el layout de shards y el tag `fitq2` permiten ejercitar el decodificador FITQ de ExLlamaV3 en escenarios donde interese comparar latencia y memoria frente a formatos como GPTQ o GGUF.
- Comparación de deriva multilingüe: la evaluación de 9.008 tokens teacher-forced en inglés, chino y francés sobre 27 filas sirve como base para replicar el experimento en otros idiomas o dominios.
- Pruebas de regresión de conversores de modelos: el patch de conversión y el proceso de restauración de seis valores por defecto verificados contra 677 formas de tensor son útiles como caso de prueba para herramientas de conversión BF16 a ExLlamaV3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo publica mediciones de deriva de texto con 9.008 tokens de respuesta teacher-forced en inglés, chino y francés sobre 27 filas:

| Referencia | Reference PPL | Packed PPL | Median KL | Mean KL |
|---|---:|---:|---:|---:|
| source | 22,52644 | 23,07140 | 0,024370 | 0,073769 |

El autor advierte explícitamente de que estas cifras describen deriva textual y no miden recuperación de benchmarks, comportamiento de rechazo, precisión en visión ni velocidad especulativa.

## Requisitos de hardware

- Tamaño de shards en disco: 7,427 GiB (8,0 GB de repositorio). El autor advierte de que el tamaño de fichero no predice la memoria en ejecución, porque la ruta de referencia expande los pesos durante la inferencia.
- VRAM estimada para inferencia: no disponible con precisión. Al expandir pesos a BF16 en la ruta de referencia, el modelo podría requerir del orden de 24 GB de VRAM para los 12B parámetros, más overhead de contexto y caché KV; el autor solo indica "una GPU con espacio para los pesos expandidos".
- GPU recomendadas: no disponibles; el script de comprobación requiere entorno CUDA. Una RTX 4090 (24 GB) o A100 40/80 GB serían las candidatas razonables según el tamaño expandido, pero no está confirmado.
- Compatibilidad con GPU de consumo: sujeta a que la expansión en runtime quepa en 24 GB; no confirmado por el autor.
- Opciones de despliegue: ExLlamaV3 con el parche `patch_exllamav3_fitq2.py` y el commit `4a6d9e2255f475bad2dee41a3e07c7e6783f3733`; tpurtell/GPTQModel commit `6370734015e59803378b6cbbda566aac8a7694af`; variable de entorno `FITQ2_STREAM_LAYER=1` para streaming por capas en la comprobación. No compatible con llama.cpp, Ollama, vLLM ni TGI según la información disponible.
- Latencia y throughput: no disponibles; el autor señala que no se midió velocidad especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 3.984.587.824 (pesos completos en Hub); ~12B nominales | No disponible | FITQ2/ExLlamaV3, 4,5 bpw objetivo, 5,3342 bits/parámetro efectivo | No disponible | Hub, 0 descargas, 0 likes |
| saidutta69/gemma-4-12B-it-heretic | ~12B | No disponible | BF16 | No disponible | Hub, checkpoint origen |
| google/gemma-4-12B-it | ~12B | No disponible | BF16 | No disponible | Hub, modelo oficial |

No se dispone de datos de benchmarks comparativos entre estos tres modelos, por lo que no se puede establecer una comparativa de rendimiento cuantitativa. El único punto de comparación disponible es la PPL del checkpoint origen (22,52644) frente a la versión FITQ2 (23,07140) sobre el corpus de evaluación del propio autor.

## Limitaciones y advertencias

- Estado experimental: el autor califica el checkpoint como "experimental FITQ2" y fija versiones exactas por commit de ExLlamaV3 y GPTQModel; cualquier otra versión puede producir resultados incorrectos.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido. Debe consultarse la licencia del checkpoint origen `saidutta69/gemma-4-12B-it-heretic` y la de `google/gemma-4-12B-it` antes de cualquier despliegue productivo.
- Riesgo de alucinación y degradación de calidad: la PPL empaquetada es un 2,4 % superior a la de la referencia BF16 (23,07140 frente a 22,52644) y la KL media es 0,073769, lo que indica deriva textual medible; el efecto en tareas sensibles como fidelidad factual o rechazos no se ha evaluado.
- Comportamiento de rechazo no medido: al tratarse de un modelo derivado de un checkpoint "heretic" (abliterado), se espera una tasa reducida de negativas, pero el autor declara explícitamente que no se ha medido el refusal behaviour.
- Precisión en visión no medida: aunque el modelo base tiene componente visual, no hay verificación de que la cuantización preserve esa capacidad.
- Memoria en runtime impredecible: la ruta de referencia expande los pesos; el tamaño de los shards (7,427 GiB) no debe usarse para dimensionar la GPU.
- Contexto no documentado: no se indica la ventana máxima; la calibración con 2.048 tokens no es un indicador de la longitud de contexto soportada.
- Idiomas no documentados oficialmente: solo inglés, chino y francés aparecen en la evaluación de deriva.
- Cobertura de calibración reducida: 256 filas de 2.048 tokens de una mezcla de corpus propia; puede no representar dominios especializados.
- Sin datos de despliegue estándar: no hay soporte conocido para llama.cpp, Ollama, vLLM ni TGI; la integración queda restringida a ExLlamaV3 con parche.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas declarados en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Checkpoint base: https://huggingface.co/saidutta69/gemma-4-12B-it-heretic
- Árbol de ficheros del checkpoint base citado: https://huggingface.co/saidutta69/gemma-4-12B-it-heretic/tree/fbc5bbe411c852eb117d1d949010076d86f08294
- Modelo original de referencia: https://huggingface.co/google/gemma-4-12B-it
- Dependencia GPTQModel de tpurtell: https://github.com/tpurtell/GPTQModel (commit `6370734015e59803378b6cbbda566aac8a7694af`)
- ExLlamaV3 (commit `4a6d9e2255f475bad2dee41a3e07c7e6783f3733`): no se proporciona URL directa en la información disponible; debe localizarse como el repositorio de ExLlamaV3 referenciado por el autor.
