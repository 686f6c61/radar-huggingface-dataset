# Mananhumai/inframind-1.5b-noteacher

## Resumen

InfraMind-1.5B-noteacher es un checkpoint de investigación derivado de Qwen2.5-1.5B-Instruct mediante un ajuste fino con QLoRA de 4 bits, orientado a diagnóstico de infraestructura de GPU y servicio de LLM. Lo desarrolla el usuario independiente Mananhumai como parte del estudio InfraMind-1.5B, sin afiliación con GMI Cloud, NVIDIA, Alibaba/Qwen ni DeepSeek. El modelo recibe una consulta sobre infraestructura de GPU o despliegue de LLM y responde con un único objeto JSON de 11 claves (categoría del problema, diagnóstico, evidencias, causas posibles, acciones recomendadas, memoria estimada, viabilidad, información faltante, métricas de verificación, incertidumbre y abstención).

El ajuste se realizó sobre 3.000 respuestas generadas por plantilla y verificadas con calculadora, en una ejecución de control sin modelo profesor, con 1 época y 94 pasos de optimizador (semilla 42) en una GPU de portátil de 2 GB (NVIDIA MX330). El autor lo declara explícitamente como un checkpoint de investigación y no como software de producción: no alcanzó ninguno de los objetivos preregistrados de precisión y no supera a un sistema de reglas determinista en precisión dentro de distribución.

Su relevancia es metodológica más que operativa: documenta de forma inusualmente transparente los modos de fallo de un ajuste fino pequeño en un dominio técnico (cifras inventadas, flags de CLI inexistentes, JSON truncado) y publica intervalos de confianza por bootstrap emparejado frente a la base y frente a una línea base de reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino del modelo base Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5B (según el nombre del modelo y el modelo base; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | FP16 (safetensors en este repositorio); GGUF Q8_0, Q5_K_M y Q4_K_M en el repositorio GGUF; adaptador LoRA de 74 MB en el repositorio LoRA |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16, LoRA fusionado en CPU sobre la base); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros, y se ajusta mediante QLoRA de 4 bits. El entrenamiento utilizó 3.000 respuestas generadas por plantilla y verificadas con calculadora, en una ejecución de control sin profesor ("noteacher"), durante 1 época y 94 pasos de optimizador con semilla 42, sobre una NVIDIA MX330 de 2 GB de VRAM. Los pesos LoRA se fusionaron en la base en CPU y se publican en FP16 en este repositorio. Existen repositorios hermanos con la conversión a GGUF (Q8_0, Q5_K_M, Q4_K_M) para llama.cpp y con el adaptador LoRA aislado (74 MB).

Las métricas publicadas por el autor se midieron sobre las conversiones GGUF Q8_0 y Q4_K_M con llama.cpp y decodificación greedy, no sobre los pesos FP16 de este repositorio. Los experimentos preregistrados de LoRA r64 en la nube y de ajuste fino completo no se ejecutaron por falta de acceso al GMI Cluster Engine, y no se informan resultados ni estimaciones para ellos. Toda la telemetría de entrenamiento y de benchmark es sintética (simulada).

## Capacidades

- Generación de texto en inglés con salida estructurada: produce un objeto JSON con las claves `problem_category` (taxonomía de 31 categorías), `diagnosis`, `evidence`, `possible_causes`, `recommended_actions`, `estimated_memory_gib`, `feasible`, `missing_information`, `verification_metrics`, `uncertainty` y `abstain`.
- Diagnóstico de problemas de infraestructura de GPU y de servicio de LLM (categorización de fallos, hipótesis de causa raíz, acciones recomendadas).
- Estimación de memoria de GPU en GiB, con la salvedad de que las cifras no son fiables sin recálculo (0 de 25 estimaciones dentro de tolerancia en el conjunto Challenge-V1).
- Mecanismo de abstención declarado (`abstain`), con F1 de 50,0 % en Q8_0 y 51,4 % en Q4_K_M sobre el conjunto de test.
- Retención de instrucciones generales: 70,0 % (Q8_0) y 65,0 % (Q4_K_M) en un conjunto de 40 ítems.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito. El modelo base Qwen2.5-1.5B-Instruct sí admite tool calling, pero no hay evidencia en la información proporcionada de que esta capacidad se conserve tras el ajuste.

## Casos de uso

- Investigación sobre modelos pequeños especializados en dominio: el checkpoint sirve como referencia reproducible de un ajuste QLoRA de bajo coste (94 pasos, GPU de 2 GB) con protocolo de evaluación preregistrado y análisis de intervalos de confianza, útil para estudiar la relación entre tamaño de modelo y fiabilidad en tareas técnicas.
- Sugerencias de triaje revisadas por humanos: dado un informe de incidencia de servicio de LLM, el modelo propone una categoría, causas posibles y acciones recomendadas que un ingeniero valida antes de actuar; es adecuado porque su salida es JSON con campos separados para hechos (`evidence`) e hipótesis (`possible_causes`).
- Generación de borradores de comprobaciones de diagnóstico: el campo `verification_metrics` y `missing_information` permiten obtener una lista inicial de datos que faltan en el informe, siempre que un humano revise el resultado.
- Extracción de categoría de problema en pipelines de clasificación: la taxonomía de 31 categorías y la tasa de JSON estricto del 90,0 % (Q8_0) permiten usar el modelo como clasificador de primera pasada en un conjunto interno, con validación de esquema obligatoria.
- Estudio de modos de fallo y alucinación numérica: el modelo es un caso documentado de cifras no trazables (57,0 % de las respuestas de test contienen un número no derivable de la entrada o de la calculadora), útil para diseñar detectores de números no soportados en sistemas de diagnóstico.
- Línea base para comparar sistemas de reglas frente a modelos ajustados: los resultados publicados (34,0 % de precisión del modelo Q8_0 frente a 45,3 % de un sistema de reglas determinista en test) sirven para justificar arquitecturas híbridas con calculadora determinista.
- Evaluación de cuantización en dominios sensibles a la precisión: la caída de 34,0 % a 30,0 % en precisión de test y de 18,0 % a 2,0 % en OOD al pasar de Q8_0 a Q4_K_M es un dato concreto para decidir niveles de cuantización en despliegues de análisis técnico.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un subconjunto preregistrado de 280 ítems de InfraMind-Bench-V1 (escenarios simulados), medidos sobre las conversiones GGUF con llama.cpp y decodificación greedy. Sistemas comparados: A = Qwen2.5-1.5B-Instruct base (Q8_0) con prompt de tarea simple; B = base con prompt optimizado; C = sistema de reglas determinista con calculadora de memoria.

| Metrica | Este modelo Q8_0 | Este modelo Q4_K_M | Base (A) | Base + prompt (B) | Reglas (C) |
|---|---:|---:|---:|---:|---:|
| Precisión de diagnóstico en test (n=150) | 34,0 % | 30,0 % | 0,0 % | 8,0 % | 45,3 % |
| Precisión de diagnóstico OOD (n=50) | 18,0 % | 2,0 % | 0,0 % | 2,0 % | 40,0 % |
| JSON estricto en test | 90,0 % | 92,7 % | 0,0 % | 39,3 % | 100,0 % |
| Esquema válido en test | 66,0 % | 58,0 % | 0,0 % | 92,0 % | 100,0 % |
| Corrección numérica en test (n=63) | 4,8 % | 1,6 % | 0,0 % | 0,0 % | 69,8 % |
| F1 de abstención en test | 50,0 % | 51,4 % | 21,3 % | 12,9 % | 36,4 % |
| Tasa de recomendaciones no soportadas en test | 0,0 % | 0,0 % | 0,0 % | 1,4 % | 0,0 % |
| Consistencia contrafactual (20 pares) | 15,0 % | 0,0 % | 5,0 % | 0,0 % | 85,0 % |
| Retención de instrucciones generales (40) | 70,0 % | 65,0 % | 62,5 % | 62,5 % | 0,0 % |

Bootstrap emparejado con 5.000 remuestreos (Q8_0 frente a las líneas base):

| Comparacion | Diferencia (pp) | IC 95 % emparejado |
|---|---:|---|
| E_q8 - A precisión (test) | +34,0 | [+26,7, +41,3] |
| E_q8 - A precisión (OOD) | +18,0 | [+8,0, +28,0] |
| E_q8 - B precisión (test) | +26,0 | [+17,3, +34,7] |
| E_q8 - B precisión (OOD) | +16,0 | [+4,0, +28,0] |
| E_q8 - C precisión (test) | -11,3 | [-23,3, +0,7] |
| E_q8 - C precisión (OOD) | -22,0 | [-40,0, -2,0] |
| F_q8 - E_q8 precisión (test) | -6,7 | [-12,7, -0,7] |
| F_q8 - E_q8 precisión (OOD) | +30,0 | [+16,0, +44,0] |

El autor indica que no se alcanzó ninguno de los objetivos preregistrados (>= 85 % de precisión, >= 90 % de corrección numérica, >= 85 % de F1 de abstención, >= 85 % de consistencia contrafactual, >= 75 % en OOD) y que el modelo no supera a un sistema de reglas simple en precisión dentro de distribución. En el conjunto suplementario Challenge-V1 (100 escenarios nuevos escritos por IA y no revisados), la corrección semántica fue del 19,0 % y 0 de 25 estimaciones de memoria quedaron dentro de tolerancia. El modelo profesor (F) no se ha publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el autor no publica cifras de VRAM por cuantización. Como referencia del propio proyecto, el ajuste QLoRA de 4 bits se ejecutó en una GPU de 2 GB (NVIDIA MX330).
- GPU recomendadas: no disponibles en la información proporcionada. El modelo base tiene 1,5B parámetros y el repositorio pesa 3,1 GB en FP16.
- Cabe en GPU de consumo: no confirmado en la información disponible; el autor distribuye cuantizaciones GGUF Q8_0, Q5_K_M y Q4_K_M descritas como "CPU-friendly" para llama.cpp.
- Opciones de despliegue: transformers (>= 4.56) con torch y accelerate para los safetensors FP16; llama.cpp para las conversiones GGUF; el repositorio está etiquetado como compatible con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Las evaluaciones se realizaron con decodificación greedy en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de diagnóstico (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfraMind-1.5B-noteacher (Q8_0) | 1,5B | No disponible | 34,0 % (Q8_0) / 30,0 % (Q4_K_M) | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en la información | 0,0 % con prompt simple; 8,0 % con prompt optimizado | Apache 2.0 | Hugging Face |
| Sistema de reglas determinista con calculadora (línea base C) | No aplica | No aplica | 45,3 % (test) / 40,0 % (OOD) | No disponible | Definido en el estudio, no publicado como modelo |
| InfraMind-1.5B con profesor (F) | 1,5B (presumible) | No disponible | 27,3 % (test, derivado de la diferencia de -6,7 pp) / 48,0 % (OOD) | No disponible | No publicado |

La comparativa con otros modelos de diagnóstico de infraestructura de GPU no está disponible: el autor no cita alternativas de la misma categoría. Frente a su modelo base, el ajuste mejora la precisión de diagnóstico en +34,0 pp (test) y +18,0 pp (OOD) con Q8_0, pero empeora la validez de esquema (66,0 % frente a 92,0 % del base con prompt optimizado) y la corrección numérica sigue siendo muy baja (4,8 % frente a 69,8 % del sistema de reglas).

## Limitaciones y advertencias

- Cifras confiadamente erróneas: el 57,0 % de las respuestas de test contienen un número no trazable a la entrada o a la calculadora; en una auditoría del autor sobre 40 de esas afirmaciones, 30 eran incorrectas (por ejemplo, recuentos de parámetros o tamaños de memoria de GPU erróneos). Cualquier cifra debe recalcularse con una calculadora determinista.
- Flags de CLI inventados en el 18,0 % de las respuestas de test.
- Categorías fuera de la taxonomía, abstenciones espurias y JSON truncado, según el informe técnico del autor.
- Conjunto suplementario Challenge-V1: 19,0 % de corrección semántica y 0 de 25 estimaciones de memoria dentro de tolerancia.
- Consistencia contrafactual muy baja (15,0 % en Q8_0 y 0,0 % en Q4_K_M), lo que indica sensibilidad alta a cambios menores en la formulación.
- La cuantización Q4_K_M degrada notablemente el rendimiento OOD (2,0 % frente a 18,0 % en Q8_0).
- Solo inglés; no hay datos de soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe explícitamente el alcance previsto a investigación y triaje con revisión humana, y excluye operaciones no supervisadas y planificación de capacidad sin cálculo independiente.
- Checkpoint de investigación, no software de producción: las métricas se midieron sobre las conversiones GGUF, no sobre los pesos FP16 de este repositorio; toda la telemetría es sintética (simulada); no se ejecutaron los experimentos preregistrados de LoRA r64 en nube ni de ajuste fino completo.
- Las salidas son generadas por IA y pueden ser erróneas; si se muestran a usuarios finales debe indicarse y toda decisión operativa debe pasar por revisión humana.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.

## Enlaces

- Modelo en Hugging Face (safetensors FP16): https://huggingface.co/Mananhumai/inframind-1.5b-noteacher
- Conversiones GGUF (Q8_0, Q5_K_M, Q4_K_M): https://huggingface.co/Mananhumai/inframind-1.5b-noteacher-GGUF
- Adaptador LoRA (74 MB): https://huggingface.co/Mananhumai/inframind-1.5b-noteacher-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Informe técnico, paper, blog o demo: no disponibles en la información proporcionada (la model card menciona un informe técnico sin enlace).
