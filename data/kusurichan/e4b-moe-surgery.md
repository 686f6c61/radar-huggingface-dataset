# kusurichan/e4b-moe-surgery

## Resumen

E4B-MoE surgery es un checkpoint experimental publicado por el usuario kusurichan en Hugging Face. Se trata de un injerto arquitectónico sobre gemma-4-E4B-it (un modelo denso de 4,56B parámetros) al que se le han trasplantado ocho expertos FFN especializados por tarea, procedentes de ocho fine-tunes distintos del mismo modelo base. El resultado es una arquitectura MoE con enrutamiento top-1 y un total de 27,7B parámetros, de los cuales solo 4,56B permanecen activos por token.

El punto crítico es que se trata de un checkpoint "surgery-only": nunca ha sido entrenado tras la intervención. El propio autor documenta que la generación produce "caos multilingüe" y que la perplejidad medida con llama-perplexity se sitúa en una banda de aproximadamente 2,8e10, lo que confirma daño severo en el lado de la cirugía ya en este estado no entrenado. No es, por tanto, un modelo utilizable en producción, sino un artefacto de investigación sobre manipulación de arquitecturas.

El interés técnico reside en la viabilidad del trasplante de expertos entre fine-tunes y en los problemas prácticos encontrados: la cuantización Q8_0 fue rechazada por llama-quantize porque el ancho de experto (1200) no es divisible por el bloque de 32 columnas de esa cuantización. El repositorio ocupa 95,8 GB y el f16 canónico pesa 64,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de gemma-4-E4B-it denso), enrutamiento top-1 |
| Parametros totales | 32.297.991.338 (32,3B segun safetensors); el autor declara 27,7B en la model card |
| Parametros activos | 4,56B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (64,6 GB) disponible; q4k generable con llama-quantize; Q8_0 rechazado por llama-quantize |
| Idiomas soportados | no disponible (la generacion descrita es "caos multilingue") |
| Licencia | no disponible |
| Formato de pesos | GGUF (para llama.cpp); safetensors referenciados en los metadatos del repo |

## Arquitectura y entrenamiento

El modelo parte de gemma-4-E4B-it, un transformer denso de 4,56B parámetros. Sobre esa base se injertan ocho expertos FFN de ancho completo (10240x2560) especializados por tarea, cada uno procedente de un fine-tune distinto del mismo E4B. El enrutamiento es top-1, de modo que cada token activa un único experto, lo que mantiene el coste computacional por token cercano al del modelo denso original mientras multiplica el número total de parámetros hasta los 27,7B declarados (32,3B según los safetensors del repositorio).

No hay entrenamiento posterior al trasplante: el checkpoint es exclusivamente el resultado de la cirugía. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, porque no las hay tras la intervención. La innovación técnica es precisamente el procedimiento de trasplante de expertos entre fine-tunes y el diagnóstico de sus límites: el autor confirma que el daño es intrínseco a la operación y ya visible en el checkpoint no entrenado, con una perplejidad en la banda de 2,8e10 y generación incoherente. También documenta una restricción práctica de cuantización: el ancho de experto de 1200 no es divisible por el bloque de 32 columnas de Q8_0, por lo que llama-quantize rechaza esa cuantización.

## Capacidades

- No se documentan capacidades funcionales verificadas; el autor describe la salida de generación como "caos multilingüe".
- El modelo base gemma-4-E4B-it es conversacional (tag `conversational` en el repo), pero las capacidades del modelo base no se preservan tras la cirugía según la propia model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no verificables; la salida descrita es incoherente en varios idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- El artefacto es relevante como material de estudio para experimentos de trasplante de expertos y de enrutamiento top-1, no como modelo de inferencia.

## Casos de uso

- Investigación sobre trasplante de expertos: sirve como caso documentado de injerto de ocho FFN especializados en un modelo denso y de los fallos que produce la operación sin reentrenamiento posterior.
- Estudio de enrutamiento top-1: permite analizar cómo se distribuyen los tokens entre expertos cuando estos proceden de fine-tunes distintos y no han sido coadaptados.
- Reproducción de experimentos de cirugía de arquitectura: el checkpoint f16 canónico y la receta de cuantización descrita permiten repetir el procedimiento y medir el daño con llama-perplexity.
- Diagnóstico de herramientas de cuantización: el caso del rechazo de Q8_0 por el ancho de experto de 1200 es un ejemplo concreto de restricción de llama-quantize útil para quien diseñe arquitecturas MoE compatibles con GGUF.
- Docencia sobre límites del fine-tuning y de la composición de modelos: ilustra por qué combinar pesos especializados sin entrenamiento conjunto degrada la coherencia.
- Pruebas de infraestructura de serving con llama.cpp y offload de expertos a CPU: el autor recomienda un build de llama.cpp con soporte gemma4-MoE y offload de expertos, lo que permite validar pipelines de despliegue con modelos MoE grandes en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es la perplejidad medida con llama-perplexity sobre una porción estática en inglés con contexto de 1024 tokens, que se sitúa en una banda de aproximadamente 2,8e10, valor que confirma el daño de la cirugía.

## Requisitos de hardware

- VRAM estimada para inferencia en f16: el fichero canónico pesa 64,6 GB, por lo que requiere al menos 64,6 GB de memoria sumando VRAM y RAM si se hace offload; en GPU pura, una A100 de 80 GB o una H100 de 80 GB son el mínimo práctico.
- La cuantización q4k generable reduciría el peso de forma sustancial, aunque el autor no publica el tamaño resultante; con 32,3B parámetros totales, una q4k se situaría aproximadamente en el rango de 16-19 GB, asumiendo que la estructura MoE se comporte de forma estándar.
- GPU consumer: no cabe en f16 en ninguna consumer actual. En q4k podría caber en una RTX 4090 de 24 GB o en una RTX 3090 de 24 GB, pero no hay confirmación del autor.
- El autor recomienda offload de expertos a CPU, lo que permite ejecutar el modelo con menos VRAM a costa de latencia.
- Opciones de despliegue: llama.cpp con un build que soporte gemma4-MoE; llama-quantize para generar la q4k desde el f16. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| E4B-MoE surgery | 32,3B (27,7B declarados) | 4,56B | no disponible | no disponible | Checkpoint no entrenado, no utilizable en producción |
| gemma-4-E4B-it (base) | 4,56B | 4,56B (denso) | no disponible | no disponible | Modelo denso conversacional de referencia |
| Fine-tunes individuales de E4B | 4,56B cada uno | 4,56B (denso) | no disponible | no disponible | Especializados por tarea, funcionales por separado |

La comparación relevante es con el modelo base y con los ocho fine-tunes de origen: el injerto multiplica los parámetros totales pero no aporta capacidad funcional, porque carece de entrenamiento posterior. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas MoE consolidadas.

## Limitaciones y advertencias

- El modelo no ha sido entrenado tras la cirugía; la generación es incoherente ("caos multilingüe" según el autor) y la perplejidad es del orden de 2,8e10, lo que lo inutiliza para cualquier tarea de producción.
- No se debe usar como modelo conversacional ni como base para fine-tuning sin un proceso de entrenamiento previo que repare el daño del trasplante.
- Licencia no disponible: no hay garantías de uso comercial ni de redistribución; conviene contactar con el autor antes de cualquier uso.
- Idiomas soportados no documentados; la salida multilingüe descrita es un síntoma de fallo, no una capacidad.
- Restricción de cuantización conocida: llama-quantize rechaza Q8_0 por el ancho de experto de 1200, no divisible por el bloque de 32 columnas.
- Requiere un build específico de llama.cpp con soporte gemma4-MoE; las versiones estándar pueden no cargar el modelo.
- Riesgo elevado de alucinación y de salidas sin sentido, inherente al estado no entrenado del checkpoint.
- El tamaño del repositorio (95,8 GB) y del f16 (64,6 GB) implican requisitos de almacenamiento y de memoria considerables para un artefacto de investigación.
- No hay información sobre sesgos, evaluación de seguridad ni datos de entrenamiento que permitan auditar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusurichan/e4b-moe-surgery
- Modelo base gemma-4-E4B-it: no disponible en la información proporcionada
- Paper o blog del autor sobre el procedimiento de cirugía: no disponible
- Repositorio de llama.cpp (build con soporte gemma4-MoE): no disponible en la información proporcionada
- Demos o espacios asociados: no disponible
