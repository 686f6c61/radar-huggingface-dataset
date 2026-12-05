# datayoda/DeepSeek-V4-Flash-0731-DS4-Antirez-Coder-Halo-128K-MixQ-GGUF

## Resumen

DeepSeek-V4-Flash-0731-DS4-Antirez-Coder-Halo-128K-MixQ-GGUF es una cuantización GGUF de precisión mixta del modelo base deepseek-ai/DeepSeek-V4-Flash-0731, publicada por el usuario datayoda. No se trata de un fine-tune ni de un modelo nuevo: es un empaquetado de pesos optimizado específicamente para el runtime DwarfStar (`ds4`) de Salvatore Sanfilippo (antirez), orientado a ejecutarse en hardware AMD Strix Halo con 128 GB de memoria unificada. El modelo base es un transformer de tipo mixture-of-experts con 284.334.567.511 parámetros totales, según los datos de safetensors del modelo original.

La relevancia de esta ficha radica en que demuestra una vía práctica de ejecutar un MoE de gran tamaño en hardware de consumo profesional (APU Strix Halo) mediante cuantización agresiva selectiva y un runtime alternativo a llama.cpp. El autor reporta una puntuación de 26/50 frente a 21/50 del build de referencia sin modificar en una suite de código congelada de 50 tareas públicas, con decodificación determinista a temperatura 0.

El archivo GGUF ocupa 84,15 GiB (90.343.990.176 bytes) y fue validado con prompts de hasta 130.029 tokens sobre una ventana configurada de 131.072 tokens. La licencia es MIT, heredada del modelo base. Es importante subrayar que la compatibilidad con llama.cpp convencional no está garantizada y que el autor no publica cifras de throughput ni latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (modelo base DeepSeek-V4-Flash-0731) |
| Parametros totales | 284.334.567.511 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración probada) |
| Tipos de cuantizacion | GGUF de precisión mixta: IQ2_XXS (gate/up de expertos enrutados), Q2_K (down de expertos enrutados), Q4_K (blk.0 y blk.1 en gate/up/down), Q8_0 (atención, expertos compartidos y cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (84,15 GiB; SHA-256 2d9c653eacbf4f730d0b2ef0d75e56307b0832659b91b54d7a7d07e901799d4b) |

## Arquitectura y entrenamiento

El modelo subyacente es un mixture-of-experts de DeepSeek con 284.334 millones de parámetros totales. Esta publicación no entrena ni afina pesos: aplica una receta de cuantización derivada de una búsqueda de 12 rondas (C-R00 a C-R11) sobre la suite pública de código, en la que se probaron distintas combinaciones de promoción de capas a Q4_K. La receta ganadora promueve únicamente los tensores gate, up y down de los expertos enrutados en `blk.0` y `blk.1` a Q4_K, manteniendo el resto de expertos enrutados en IQ2_XXS (gate/up) y Q2_K (down). La atención, los expertos compartidos y la cabeza de salida se mantienen en Q8_0, lo que preserva la calidad de las partes más sensibles del modelo.

El autor documenta que promociones más amplias no mejoraron de forma fiable: promover `blk.0`, `blk.1` y `blk.2` arrojó 16/50, mientras que `blk.0`, `blk.1` y `blk.5` empató en 26/50. La importance matrix utilizada es la de referencia publicada, no una específica de código. No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio y el pipeline asociado indican uso previsto para diálogo multi-turno.
- Generación y razonamiento sobre código: el sufijo "Coder" y la suite de evaluación de 50 tareas públicas de programación sugieren capacidades de código, aunque el autor advierte que la mejora medida es específica de esa suite.
- Contexto largo: se validó un prompt de 130.029 tokens con generación de 512 tokens sin truncamiento observado sobre una ventana de 131.072 tokens.
- Razonamiento multi-paso: no disponible como capacidad documentada explícitamente en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas del repositorio figuran como no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 284B en una APU Strix Halo: el caso de uso principal es ejecutar un modelo de gran tamaño en un equipo con 128 GB de memoria unificada usando `ds4-server --rocm`, aprovechando los 84,15 GiB del GGUF y el headroom de 14-17 GiB documentado. Es adecuado para desarrolladores que quieren experimentar con modelos grandes sin acceso a clústeres de GPUs.
- Asistencia de programación en local con contexto largo: con 131.072 tokens de ventana, permite cargar repositorios medianos o múltiples archivos en el prompt y solicitar refactorizaciones o explicaciones. El autor reporta 26/50 en una suite pública de código, lo que da una referencia cuantitativa del rendimiento esperado en esta tarea.
- Análisis de documentos extensos: la ventana validada de ~130K tokens permite procesar informes, contratos o transcripciones largas en una sola pasada, útil para resumen y extracción de información en entornos con requisitos de privacidad (ejecución local, sin envío de datos a la nube).
- Experimentación en investigación de cuantización: la receta documentada (promoción selectiva de capas a Q4_K, búsqueda de 12 rondas, uso de imatrix de referencia) sirve como caso de estudio reproducible para investigar el impacto de la precisión mixta en MoEs de gran tamaño.
- Evaluación de runtimes alternativos: permite comparar DwarfStar (`ds4`) frente a llama.cpp en términos de compatibilidad, uso de memoria y calidad, dado que el autor advierte que la compatibilidad con llama.cpp no está garantizada.
- Chat conversacional autoalojado: la etiqueta `conversational` y el endpoint compatible con servidor (`ds4-server`) permiten desplegar un asistente conversacional en infraestructura propia con licencia MIT, sin dependencia de APIs externas.
- Pruebas de regresión de calidad en cuantización: la suite congelada de 50 tareas y la suite privada de confirmación de 15 tareas (que puntuó 0/15 en ambos builds) ofrecen un marco para validar si una nueva receta de cuantización degrada o mejora el comportamiento.

## Benchmarks y rendimiento

| Benchmark | Este build | Referencia sin modificar |
|---|---:|---:|
| Suite pública congelada de código (50 tareas, temperatura 0) | 26/50 | 21/50 |
| Suite privada de confirmación (15 tareas) | 0/15 | 0/15 |
| Prompt largo aceptado (contexto 131.072) | 130.029 tokens, 512 tokens generados, sin truncamiento observado | no disponible |

No se han publicado cifras de prefill ni de decodificación (tokens/s) en la información disponible. El autor indica explícitamente que no incluye mediciones de throughput.

## Requisitos de hardware

- VRAM/memoria: el GGUF ocupa 84,15 GiB; en las ejecuciones documentadas el modelo usó aproximadamente 90 GiB de memoria residente, más el overhead del runtime y del contexto. El sistema de prueba tenía 14-17 GiB de headroom de memoria de host.
- Hardware validado: AMD Strix Halo con 128 GB de memoria unificada, ejecutando `ds4-server --rocm`.
- GPU consumer: no se documenta funcionamiento en GPUs consumer discretas (RTX 4090, etc.); el tamaño del archivo excede la VRAM de cualquier GPU consumer actual, por lo que requeriría offloading o hardware con memoria unificada grande.
- GPUs de datacenter: no se han publicado pruebas en A100, H100 u otras; no disponible.
- Opciones de despliegue: DwarfStar (`antirez/ds4`) es el runtime de referencia. La compatibilidad con llama.cpp, Ollama, vLLM o TGI no está garantizada ni documentada.
- Latencia y throughput: no publicados.
- Recomendación del autor: si no se está seguro de la memoria disponible, empezar con un contexto más corto, ya que el uso real depende de la longitud de contexto, la revisión del runtime, los parámetros de arranque y otras aplicaciones activas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| DeepSeek-V4-Flash-0731 DS4 Antirez Coder Halo 128K MixQ (este) | 284.334.567.511 | 131.072 | GGUF mixto, 84,15 GiB | MIT | Optimizado para DwarfStar en Strix Halo; 26/50 en suite pública de código |
| deepseek-ai/DeepSeek-V4-Flash-0731 (referencia) | 284.334.567.511 | no disponible | safetensors (pesos originales) | MIT (según este derivado) | Build sin modificar; 21/50 en la misma suite |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | GGUF | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~284B en GGUF) en la documentación facilitada.

## Limitaciones y advertencias

- La mejora de 26/50 frente a 21/50 es un resultado en una suite concreta de 50 tareas públicas con decodificación determinista; el propio autor advierte que no prueba una mejora general en código. La suite privada de confirmación (15 tareas) puntuó 0/15 en ambos builds, por lo que no discriminó entre ellos.
- La validación de contexto largo demuestra que el prompt se acepta sin truncamiento, no que la calidad sea uniforme en toda la ventana de 131.072 tokens.
- Compatibilidad con llama.cpp no garantizada; el modelo está construido para DwarfStar (`ds4`) y puede no cargar o comportarse de forma distinta en otros runtimes.
- Requisitos de memoria elevados: ~90 GiB residentes más overhead; sistemas con menos de 128 GB de memoria unificada pueden no tener espacio suficiente.
- La cuantización IQ2_XXS/Q2_K en la mayoría de expertos enrutados implica pérdida de precisión frente a los pesos originales; el impacto varía según la tarea y no está caracterizado más allá de la suite de código.
- Sesgos conocidos: no disponible en la información proporcionada; no se documentan evaluaciones de sesgo, toxicidad ni robustez.
- Riesgo de alucinación: no cuantificado en la documentación; aplican las limitaciones generales de los modelos de lenguaje.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías y la licencia del modelo base debe verificarse de forma independiente.
- No se publican métricas de latencia ni throughput, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 101 descargas y 3 likes en el momento de la consulta, con validación limitada por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/datayoda/DeepSeek-V4-Flash-0731-DS4-Antirez-Coder-Halo-128K-MixQ-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Runtime DwarfStar (`ds4`): https://github.com/antirez/ds4
- Apoyo al autor: https://buymeacoffee.com/Datayoda
