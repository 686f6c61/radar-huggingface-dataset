# alexLam03/Spark-X2.6-1.7B-8bit-mlx

## Resumen

Spark-X2.6-1.7B-8bit-mlx es una conversión cuantizada a 8 bits en formato MLX del modelo Spark-X2.6-1.7B, desarrollado originalmente por XHToken. La conversión la firma alexLam03 y está pensada para ejecutar el modelo en Apple silicon (macOS con chips M1/M2/M3/M4) mediante la librería mlx-lm. El modelo base es un modelo de chat y razonamiento de 1.700 millones de parámetros con capacidad de "pensar antes de responder", invocar herramientas (tool calling) y procesar entradas largas.

La relevancia de esta versión radica en el equilibrio entre huella de memoria y fidelidad respecto a los pesos originales en BF16: ocupa 1,81 GB frente a los 3,42 GB del original y reduce el pico de memoria de 4,08 GB a 2,60 GB, con una pérdida de calidad mínima en matemáticas (72,8 % frente a 74,4 % en GSM8K) y sin diferencia medible en seguimiento de instrucciones (73,2 % frente a 72,3 % en IFEval). Está publicada bajo licencia Apache-2.0 y soporta inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia spark2_5; detalles internos no disponibles) |
| Parámetros totales | 1,7 B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits afín, group size 64 (MLX); existe también una build de 6 bits del mismo autor |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 1,8 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su etiqueta de familia (spark2_5) y de que se trata de un transformer de 1,7 B de parámetros. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Lo que sí se documenta es que el modelo incorpora un modo de razonamiento ("thinking") con etiquetas think y distintos niveles de esfuerzo (`reasoning_effort` con valores "low" y "high", siendo "high" el predeterminado), además de soporte de tool calling.

La conversión a MLX cuantiza las 169 matrices de pesos a 8 bits en formato afín con group size 64, usando MLX 0.32.5 directamente desde los pesos BF16 originales, incluyendo el embedding de tokens y las puertas de atención. Las capas de normalización mantienen su precisión original, y el tokenizador y la plantilla de chat son los del editor original. El autor reporta que, frente a la build de 6 bits, esta versión de 8 bits reproduce más fielmente las respuestas del original: 125 de 1.319 resultados matemáticos cambiaron, frente a 172 en la de 6 bits.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento explícito mediante modo "thinking" con etiquetas think y control de esfuerzo (`reasoning_effort`: "low" o "high"); también se puede desactivar con `enable_thinking=False`.
- Tool calling / function calling, según las etiquetas y la model card.
- Procesamiento de entradas largas (la model card menciona "read long inputs", aunque no se publica la longitud exacta de contexto).
- Razonamiento matemático (evaluado en GSM8K) y seguimiento de instrucciones (evaluado en IFEval).
- Plantilla de chat integrada compatible con `apply_chat_template` de mlx-lm.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional local en Mac: integrado vía mlx-lm en una aplicación de escritorio para Apple silicon, aprovechando el bajo pico de memoria (2,60 GB) para mantener el modelo residente junto a otras aplicaciones en equipos de 16-24 GB de RAM unificada.
- Agentes con tool calling en local: el soporte de function calling permite construir agentes que consulten APIs o ejecuten herramientas desde un portátil con chip M, sin depender de la nube.
- Razonamiento matemático asistido: con GSM8K al 72,8 %, es adecuado para resolver problemas aritméticos de varios pasos en un entorno privado, activando el modo thinking para tareas complejas y desactivándolo para consultas rápidas.
- Prototipado de pipelines de razonamiento: los niveles `reasoning_effort` ("low"/"high") permiten ajustar el coste de cómputo por consulta, útil para comparar estrategias de prompting antes de escalar a modelos mayores.
- Generación de texto en inglés y chino: atención al cliente o generación de borradores bilingües en aplicaciones que operen con ambos idiomas.
- Evaluación e investigación de cuantización: esta build sirve como referencia práctica para medir el impacto de la cuantización 8-bit frente a BF16 y 6-bit en un modelo pequeño, con datos reproducibles de GSM8K e IFEval.
- Despliegue offline en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con mlx-lm, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión, medidos en Apple M4 Pro con 24 GB de RAM unificada, mlx-lm 0.32.2, prompt de 1024 tokens y 256 tokens nuevos (mediana de 3 ejecuciones). Calidad evaluada sobre los conjuntos completos (1.319 tareas GSM8K y 541 de IFEval), decodificación greedy, thinking desactivado, con límites de 512 y 1024 tokens nuevos; las respuestas truncadas cuentan como incorrectas.

| Build | Tamaño | Velocidad de escritura | Memoria pico | GSM8K | IFEval |
|---|---:|---:|---:|---:|---:|
| BF16 original | 3,42 GB | 66 tok/s | 4,08 GB | 74,4 % | 72,3 % |
| 8-bit (esta build) | 1,81 GB | 115 tok/s | 2,60 GB | 72,8 % | 73,2 % |
| 6-bit | 1,39 GB | 137 tok/s | 2,18 GB | 72,6 % | 73,0 % |

La lectura del prompt se sitúa en torno a 1.600-1.700 tok/s en todas las builds. Las diferencias de ~2 puntos en matemáticas están en el límite de significación estadística según el autor (p = 0,07 y 0,08), y en IFEval no hay diferencia medible (p = 0,60 y 0,75). El autor advierte que estos números sirven para comparar builds entre sí, no con puntuaciones publicadas de otros modelos.

## Requisitos de hardware

- VRAM/RAM unificada estimada: pico de 2,60 GB medido para esta build de 8 bits (frente a 4,08 GB del BF16 original). No se dispone de estimaciones para GPU discretas.
- Hardware objetivo: Apple silicon. Las mediciones se realizaron en un Apple M4 Pro con 24 GB; no hay datos publicados para M1, M2, M3 ni para GPU NVIDIA/AMD.
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada según el pico medido, aunque no se han publicado pruebas en configuraciones inferiores a 24 GB.
- Despliegue: exclusivamente mlx-lm (comprobado con la versión 0.32.2); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX.
- Latencia y throughput: 115 tok/s de generación y ~1.600-1.700 tok/s de lectura de prompt en M4 Pro; no hay datos para otros chips.
- Ajustes recomendados por el editor: temperatura 1,0 y top-p 0,95.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-1.7B-8bit-mlx (esta build) | 1,7 B | No disponible | GSM8K 72,8 %, IFEval 73,2 % | Apache-2.0 | Hugging Face (MLX) |
| Spark-X2.6-1.7B BF16 original | 1,7 B | No disponible | GSM8K 74,4 %, IFEval 72,3 % | Apache-2.0 | Hugging Face |
| Spark-X2.6-1.7B-6bit-mlx | 1,7 B | No disponible | GSM8K 72,6 %, IFEval 73,0 % | Apache-2.0 | Hugging Face (MLX) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple silicon con mlx-lm; no es directamente utilizable en GPU NVIDIA ni con runtimes estándar como vLLM o llama.cpp.
- El contexto máximo no está documentado; la model card solo menciona de forma genérica que puede "leer entradas largas".
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- La cuantización a 8 bits introduce una pérdida de ~2 puntos en GSM8K respecto al original, en el límite de significación estadística según el autor.
- Los benchmarks publicados usan límites de tokens nuevos (512 y 1024) y respuestas truncadas contadas como incorrectas; no son comparables con puntuaciones publicadas de otros modelos.
- Riesgo de alucinación inherente a modelos de 1,7 B; no se han publicado evaluaciones de sesgos ni de seguridad.
- Con el modo thinking activado, el texto previo a la etiqueta de cierre think es razonamiento interno, no la respuesta final; los consumidores deben filtrarlo.
- El recuento de parámetros (1,7 B) procede del nombre del modelo y no está verificado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base fue creado por XHToken y conviene conservar los avisos de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexLam03/Spark-X2.6-1.7B-8bit-mlx
- Modelo base original: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Build de 6 bits del mismo autor: https://huggingface.co/alexLam03/Spark-X2.6-1.7B-6bit-mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
