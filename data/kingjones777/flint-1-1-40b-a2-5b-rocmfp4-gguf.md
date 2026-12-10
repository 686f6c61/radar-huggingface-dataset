# kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 1.1 40B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por RecursiveSI, orientado específicamente a tareas de programación y uso como agente con soporte de tool calling. La versión aquí descrita es una cuantización de 4 bits en formato ROCmFP4 publicada por el usuario kingjones777, pensada para ejecutarse en hardware AMD Ryzen AI Max+ 395 "Strix Halo" (arquitectura gfx1151) bajo ROCm. El modelo cuenta con 39.785.299.488 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que permite un rendimiento de generación notable en un equipo de sobremesa con memoria unificada.

La relevancia de esta ficha radica en que el archivo emplea tipos de tensor ROCmFP4 (identificadores iguales o superiores a 100) y una arquitectura propia denominada `flint`, que no son reconocidos por llama.cpp estándar. Para su ejecución es necesario el motor de inferencia Super ROC, de código abierto, en su versión 0.22.7 o posterior. El modelo base es RecursiveSI/flint-v1.1, revisión `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469`, y se distribuye bajo licencia Apache 2.0.

El modelo incorpora decodificación especulativa mediante un drafter publicado (Flint DFlash2) y está optimizado para despliegues locales en un único equipo con 128 GiB de memoria unificada, con velocidades de generación que oscilan entre 51 y 83 tokens por segundo según la longitud del prompt y el uso del drafter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo `flint`: 49 capas (14 de atención completa sin codificación posicional, 35 de ventana deslizante de 513 tokens con RoPE), attention sinks aprendidos en todas las capas, 256 expertos con enrutamiento sigmoide y un experto compartido sin compuerta |
| Parámetros totales | 39.785.299.488 |
| Parámetros activos | ~2.500 millones (aproximado, según model card) |
| Longitud de contexto | 65.536 tokens (configurado en el comando de ejemplo con `--context 65536`) |
| Tipos de cuantización | ROCmFP4 (4,5 bits de doble escala) para expertos; Q8_0 para embeddings, salida, atención, capas 0-1 y expertos compartidos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Flint-1.1-40B-A2.5B-Q4_0-ROCmFP4-COHERENT-PAS.gguf`, 23,43 GB) |

## Arquitectura y entrenamiento

La arquitectura `flint` combina 49 capas de atención con un diseño híbrido: 14 capas de atención completa sin codificación posicional y 35 capas de ventana deslizante de 513 tokens con RoPE. Cada capa incorpora attention sinks aprendidos, un mecanismo que permite al modelo "prestar atención" a posiciones sin contenido relevante y que suele mejorar la estabilidad en contextos largos. La capa MoE consta de 256 expertos con enrutamiento sigmoide y un experto compartido sin compuerta, lo que reduce el coste computacional por token al activar solo una fracción de los parámetros totales.

El modelo base es RecursiveSI/flint-v1.1, descrito como una nueva post-formación sobre la misma arquitectura y base preentrenada que Flint 1.0. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La receta de cuantización denominada COHERENT-PAS se aplicó a los expertos en ROCmFP4 (4,5 bits de doble escala), mientras que el resto de tensores se mantuvieron en Q8_0, una decisión que busca preservar la calidad en las partes más sensibles del modelo. El GGUF resultante comparte cabecera, tensores, formas, tokenizador y plantilla de chat con la versión Flint 1.0.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y resolución de problemas, orientado a tareas de programación.
- Generación de código y asistencia en desarrollo de software.
- Soporte de tool calling y function calling, según las etiquetas del modelo.
- Capacidades de agente y razonamiento multi-paso, según las etiquetas del modelo.
- Decodificación especulativa mediante el drafter Flint DFlash2, con verificación token a token que garantiza respuestas greedy idénticas a las de la inferencia sin drafter (12 de 12 solicitudes verificadas).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de programación en local: el modelo puede integrarse en un entorno de desarrollo sobre un equipo Strix Halo para autocompletar código, explicar fragmentos y generar pruebas, aprovechando sus aproximadamente 2.500 millones de parámetros activos para mantener una latencia baja (51-83 tok/s) sin depender de la nube.
- Agente autónomo con tool calling: gracias a su soporte de function calling y a su ventana de contexto de 65.536 tokens, puede gestionar cadenas de llamadas a herramientas y razonamiento multi-paso en tareas como consulta de APIs, ejecución de comandos o navegación de repositorios.
- Atención al cliente técnica: con contexto largo y plantilla de chat conversacional, puede mantener conversaciones multi-turno con historial extenso, adecuado para soporte de producto o diagnóstico de incidencias.
- Procesamiento de documentación y repositorios: la ventana de 65.536 tokens permite analizar archivos de código o documentación extensos en una sola pasada, útil para resúmenes, revisiones o extracción de información.
- Despliegue en hardware de sobremesa con memoria unificada: el archivo de 23,43 GB cabe en los 128 GiB de memoria unificada de un Ryzen AI Max+ 395, lo que permite ejecutar un modelo de casi 40.000 millones de parámetros en un equipo personal sin GPU dedicada de gran VRAM.
- Evaluación e investigación de cuantizaciones ROCmFP4: el modelo sirve como caso de estudio para medir el impacto de la cuantización de 4,5 bits en expertos MoE sobre la calidad y la velocidad, con tablas de rendimiento publicadas por el autor.
- Generación de código en pipelines de CI/CD: puede integrarse en flujos automatizados de revisión de código o generación de parches, siempre que se valide la salida antes de aplicarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente proporciona mediciones de velocidad de inferencia en un Ryzen AI Max+ 395 con ROCm 7.2.4, liberación 0.22.7 (2026-12-07), con 256 tokens generados por solicitud y dos ejecuciones por tamaño:

| Tokens de prompt | Prompt sin drafter (tok/s) | Prompt con DFlash2 (tok/s) | Generación sin drafter (tok/s) | Generación con DFlash2 (tok/s) |
|---:|---:|---:|---:|---:|
| 832 a 857 | 2.549 | 2.480 | 70,5 | 83,3 |
| 1.859 a 1.884 | 2.825 | 2.723 | 69,9 | 81,3 |
| 8.213 a 8.238 | 2.661 | 2.444 | 64,4 | 63,5 |
| 32.601 a 32.626 | 1.570 | 1.470 | 51,5 | 60,0 |

En la liberación 0.22.5 (2026-12-06), con la misma configuración, las tasas fueron muy similares (por ejemplo, 70,6 tok/s sin drafter y 83,1 tok/s con drafter para prompts de ~850 tokens). El uso del drafter mejora la generación entre un 7,6 % más lento y un 36,2 % más rápido según el caso, y las respuestas greedy fueron idénticas con y sin drafter en 12 de 12 solicitudes.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 23,43 GB; se recomienda al menos 24 GB de memoria disponible para el modelo, más margen para el contexto y el drafter (el drafter Flint DFlash2 Q8_0 ocupa 433.467.072 bytes, aproximadamente 0,43 GB).
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con 128 GiB de memoria unificada, que es el hardware en el que se midieron las velocidades. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el archivo está diseñado para memoria unificada de AMD; no se indica compatibilidad con GPU de consumo NVIDIA. El motor Super ROC está orientado a gfx1151.
- Opciones de despliegue: Super ROC 0.22.7 o posterior (obligatorio, ya que llama.cpp estándar no reconoce la arquitectura `flint` ni los tipos ROCmFP4). El comando de ejemplo usa `superroc serve llm` con `--context 65536 --recipe tuned --speculative dflash2 --dflash-model Flint-DFlash2-Q8_0.gguf --draft-policy fixed -d 3 --prompt-lookup`.
- Latencia y throughput: según las tablas anteriores, entre 51,5 y 83,3 tok/s en generación y entre 1.470 y 2.825 tok/s en procesamiento de prompt, en el hardware indicado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks de calidad ni comparaciones con otros modelos de la misma categoría, por lo que no es posible establecer una comparativa rigurosa con alternativas en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Requiere el motor Super ROC 0.22.7 o posterior; versiones anteriores a 0.22.6 podían calcular parte de un prompt de forma incorrecta con `--recipe tuned` si otro programa usaba la GPU simultáneamente.
- En una capa, los productos de los expertos enrutados de Flint 1.1 alcanzan 1,2 millones, superando el rango F16 de la ruta de prompt ajustada; versiones anteriores a 0.22.0 devuelven logits no finitos en algunos prompts largos con `--recipe tuned`.
- Un turno que continúa desde un prefijo en caché no es bit a bit igual a un servicio en frío de la conversación completa, debido a diferencias de redondeo en el punto de corte del prompt; ambas respuestas son válidas y la repetición del mismo prompt es idéntica.
- El uso del drafter con `--recipe tuned` es necesario; sin él, el drafter es más lento que el servicio sin drafter tras un prompt de 32K tokens.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, limitaciones idiomáticas ni restricciones adicionales de licencia más allá de Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor de inferencia deben verificarse por separado en cuanto a sus propias condiciones.
- El modelo está orientado a hardware AMD gfx1151; no se ha validado en otras plataformas.

## Enlaces

- [Hugging Face: kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF](https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF)
- [Modelo base: RecursiveSI/flint-v1.1](https://huggingface.co/RecursiveSI/flint-v1.1)
- [Versión Flint 1.0: kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF](https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF)
- [Drafter: incoai/Flint-DFlash2-GGUF](https://huggingface.co/incoai/Flint-DFlash2-GGUF)
- [Motor de inferencia Super ROC](https://github.com/kingjones30/superroc)
- [Página de releases de Super ROC](https://github.com/kingjones30/superroc/releases)
