# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v15-Adapters

## Resumen
GeoField-Qwen4-35B-A3B-v15-Adapters es un conjunto de adaptadores LoRA publicado por LuminaryAnalytics sobre el modelo base GeoField-Qwen4-35B-A3B-v14-GGUF. La nomenclatura indica una arquitectura Qwen4 de tipo Mixture of Experts con 35B parámetros totales y aproximadamente 3B activos, aunque el autor no detalla la arquitectura en la model card. El objetivo declarado es mejorar el rendimiento en tareas de razonamiento, código y agentes mediante destilación cruzada desde un modelo de origen Kimi de 2,8T ("2.8T-Origin Kimi-v1 Cross-Distillation") y RLVR con DAPO y cuatro flujos de entrenamiento.

La relevancia de esta versión radica en sus resultados declarados: un 16/16 (100 %) en un conjunto propio Held-Out Polyglot-16 (Python, JavaScript y Rust), un 80,81 % en GPQA-Diamond y un 86,25 % en LiveCodeBench-v6 a dos turnos en modo escala 1.0. El autor propone además un modo "convex" con escala 0.5 que combina el adaptador con el modelo v14 para equilibrar rendimiento. Todos los datos de benchmarks proceden de la propia model card y no han sido verificados de forma independiente.

El repositorio ocupa 0,2 GB, lo que es coherente con un paquete de adaptadores LoRA en formato GGUF y no con un modelo completo. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura sugiere transformer MoE Qwen4) |
| Parametros totales | 35B segun el nombre del modelo; no verificado en la model card |
| Parametros activos | Aproximadamente 3B segun el nombre del modelo; no verificado |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso de llama-server emplea `-c 131072` |
| Tipos de cuantizacion | GGUF; el ejemplo usa Q4_K_M para el modelo base y Q4_0 para el draft MTP |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador delta LoRA sobre el modelo base GGUF) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base. Por la nomenclatura (Qwen4-35B-A3B) y por el uso de un draft MTP (`mtp-GeoField-Qwen4-35B-A3B-v14-Q4_0.gguf`), se infiere un transformer de tipo Mixture of Experts con decodificación especulativa mediante multi-token prediction, pero esto no está confirmado en la documentación proporcionada.

El entrenamiento del adaptador v15 se estructura en dos fases según el autor. La fase Stage 0 consolida 16 trayectorias "gold" verificadas por ejecución, extraídas del modelo GeoField-Kimi-v1 de origen 2,8T sobre particiones de entrenamiento estrictamente disjuntas (`sft_verified_kimi_b4.jsonl`), lo que el autor denomina "100% Leak-Free". A continuación se aplican tres rondas (83 actualizaciones, `wt2_kl=0.0391`) de DAPO-RLVR con ventana de 6.144 tokens sin recorte y cuatro flujos de datos: LiveCodeBench v5 (Hard/Med), SuperGPQA Graduate Science, DAPO-Math-17k y Polyglot train. El resultado es un adaptador LoRA delta que se aplica sobre el modelo base v14 con `--lora-scaled`, permitiendo escalas de 0.5 (modo convex) o 1.0 (modo completo).

## Capacidades
- Generación de código en múltiples lenguajes: la model card reporta 8/8 en Python, 4/4 en JavaScript y 4/4 en Rust en su conjunto Held-Out Polyglot-16.
- Razonamiento matemático: entrenado con DAPO-Math-17k y evaluado en AIME 24+25.
- Razonamiento científico: evaluado en GPQA-Diamond y entrenado con SuperGPQA Graduate Science.
- Modo de razonamiento extendido ("16K Thinking" en los benchmarks), con etiquetas think.
- Comportamiento agéntico: la model card menciona "100% parallel reads, 0 waste, 4.00 avg turns", lo que indica capacidad de ejecutar lecturas en paralelo y planificar en pocos turnos.
- Soporte de tool calling y function calling: no se menciona explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Generación de código en producción multi-lenguaje: el adaptador está entrenado y evaluado en Python, JavaScript y Rust, por lo que puede integrarse en pipelines de revisión o generación de código donde se requiera cobertura de varios lenguajes con un solo modelo.
- Agentes de codificación autónomos: el comportamiento reportado de 4 turnos de media con lecturas en paralelo y cero desperdicio lo hace adecuado para tareas de exploración de repositorios y edición de código en bucle agéntico.
- Asistencia en razonamiento científico: con un 80,81 % en GPQA-Diamond, puede emplearse en sistemas de preguntas y respuestas de nivel graduado en ciencias, con verificación humana dado el riesgo de alucinación.
- Resolución de problemas matemáticos competitivos: entrenado con DAPO-Math-17k y evaluado en AIME, es aplicable a tutores o generadores de soluciones paso a paso.
- Evaluación comparativa interna: el modo convex (escala 0.5) permite desplegar una variante más equilibrada para tareas mixtas de razonamiento y código sin cambiar de modelo base.
- Despliegue en infraestructura con llama.cpp: al ser un adaptador GGUF sobre un modelo base GGUF, puede servirse con `llama-server` con soporte de decodificación especulativa MTP y contexto de hasta 131.072 tokens según el ejemplo del autor.
- Experimentación en RLVR y destilación: el repositorio y el código asociado en GitHub sirven como referencia para reproducir el bucle de auto-mejora verificado por ejecución.

## Benchmarks y rendimiento
Los datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente. Se evalúan en Q4_K_M, con 16K de pensamiento, temperatura 0.0 y 3B activos.

| Modelo / modo | AIME 24+25 (60) | GPQA-Diamond (198) | LCB-v6 (80) Pass@1 / 2-Turn | Tier-1 Macro P1 / 2T | Held-Out Polyglot-16 |
|---|---|---|---|---|---|
| GeoField-v14 (base) | 90,00 % (54/60) | 78,79 % (156/198) | 76,25 % / 82,50 % | 81,68 % / 83,76 % | 15/16 (93,75 %) |
| GeoField-v15-Convex (escala 0.5) | 85,00 % (51/60) | 80,81 % (160/198) | 73,75 % / 81,25 % | 79,85 % / 82,35 % | 16/16 (100,0 %) |
| GeoField-v15 (escala 1.0) | 75,00 % (45/60) | 79,29 % (157/198) | 77,50 % / 86,25 % | 77,26 % / 80,18 % | 14/16 (87,50 %) |

En LiveCodeBench-v6 a dos turnos, el modo escala 1.0 reporta Hard 50,0 %, Easy 100 % y Med 80 %. El autor destaca que el modo convex gana 2,02 puntos porcentuales en GPQA-Diamond respecto a v14 y alcanza el 16/16 en Polyglot-16 con 4,00 turnos de media en 49,6 s.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. El repositorio de adaptadores ocupa 0,2 GB, pero el modelo base v14 en GGUF no se detalla en tamaño.
- GPU recomendadas: no disponibles. El ejemplo de uso emplea `-ngl 99`, lo que indica descarga completa de capas a GPU, pero no se especifica el modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; con 35B parámetros totales y cuantización Q4_K_M, el peso completo probablemente supere la VRAM de GPU de consumo de gama alta, pero no hay datos en la fuente para confirmarlo.
- Opciones de despliegue: `llama-server` de llama.cpp, con soporte de adaptadores LoRA (`--lora-scaled`), flash attention (`-fa on`) y draft MTP para decodificación especulativa.
- Latencia y throughput: no disponibles. La model card menciona 49,6 s para completar Polyglot-16 en 4,00 turnos medios, pero sin especificar hardware.

## Comparativa con modelos similares
La información disponible solo permite comparar con las variantes del propio linaje GeoField.

| Modelo | Parametros | Contexto | GPQA-Diamond | LCB-v6 2-Turn | Licencia |
|---|---|---|---|---|---|
| GeoField-v14 (base) | 35B / ~3B activos (segun nombre) | No disponible | 78,79 % | 82,50 % | MIT |
| GeoField-v15-Convex | 35B / ~3B activos (segun nombre) | No disponible | 80,81 % | 81,25 % | MIT |
| GeoField-v15 | 35B / ~3B activos (segun nombre) | No disponible | 79,29 % | 86,25 % | MIT |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias
- Todos los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El conjunto Held-Out Polyglot-16 es propio del autor y solo contiene 16 tareas, por lo que su valor estadístico es limitado.
- El modo escala 1.0 empeora el rendimiento en AIME (75,00 % frente a 90,00 % del base) y en Polyglot-16 (14/16 frente a 15/16), lo que indica un compromiso entre tareas.
- El adaptador requiere el modelo base GeoField-Qwen4-35B-A3B-v14-GGUF; no es un modelo autónomo y su despliegue depende de la disponibilidad de ese base.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación más allá de los habituales en modelos de razonamiento.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de destilación de origen Kimi podrían tener condiciones adicionales no detalladas en la información disponible.
- La model card no especifica la longitud de contexto real del modelo, solo el valor usado en el ejemplo de llama-server.
- El número de descargas y likes es cero, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v15-Adapters
- Modelo base: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v14-GGUF
- Modelo de origen de la destilación: https://huggingface.co/LuminaryAnalytics/GeoField-Kimi-K3.1-Pro-336E-GeoField-v1-LoRA
- Repositorio de código y benchmarks: https://github.com/LA-Rich/GeoField
