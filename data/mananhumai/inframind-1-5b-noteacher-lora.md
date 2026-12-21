# Mananhumai/inframind-1.5b-noteacher-lora

## Resumen

inframind-1.5b-noteacher-lora es un adaptador LoRA (PEFT) sobre Qwen2.5-1.5B-Instruct, publicado por el usuario Mananhumai como parte del estudio independiente InfraMind-1.5B. No es un modelo de propósito general: está especializado en diagnóstico de infraestructura de GPU y servicio de LLM, y responde con un único objeto JSON de esquema fijo (categoría de problema, diagnóstico, evidencia, causas posibles, acciones recomendadas, memoria estimada, viabilidad, información faltante, métricas de verificación, incertidumbre y abstención).

El adaptador se entrenó con QLoRA de 4 bits sobre una GPU de portátil de 2 GB (NVIDIA MX330), durante 1 época y 94 pasos de optimización, con 3.000 respuestas generadas por plantilla y verificadas con calculadora, sin modelo profesor (control "no teacher"). El autor lo etiqueta explícitamente como checkpoint de investigación, no como software de producción, y advierte que toda la telemetría de entrenamiento y benchmarks es sintética (simulada).

Su relevancia es metodológica más que de rendimiento: documenta con rigor un caso de ajuste fino de bajo coste en un dominio estrecho, con benchmarks preregistrados, intervalos de confianza por bootstrap y una lista honesta de modos de fallo. Los resultados muestran que no alcanza ninguno de sus objetivos preregistrados y que no supera a un sistema de reglas determinista en precisión dentro de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 1.500 millones en el modelo base; adaptador LoRA de 74 MB (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; las conversiones GGUF Q8_0, Q5_K_M y Q4_K_M existen en el repositorio hermano inframind-1.5b-noteacher-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio hermano |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct (revision 989aa7980e4cf806f80c7fef2b1adb7bc71aa306) |
| Tamano del repo | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las proyecciones de atención y MLP de Qwen2.5-1.5B-Instruct. El entrenamiento se realizó con QLoRA de 4 bits en una NVIDIA MX330 de 2 GB de VRAM, con 1 época y 94 pasos de optimización, semilla 42, sobre 3.000 respuestas generadas por plantilla y verificadas con calculadora. Es la ejecución de control "no teacher", es decir, sin modelo profesor que aporte etiquetas o destilación.

No se realizaron los experimentos preregistrados de LoRA r=64 en la nube ni de ajuste fino completo, pendientes de acceso a GMI Cluster Engine (la clave disponible solo cubría Inference-Engine). No hay datos de RLHF, DPO ni de composición detallada del dataset más allá de la generación por plantilla. La innovación técnica destacable no está en la arquitectura sino en el protocolo de evaluación: benchmarks preregistrados sobre un subconjunto de 280 ítems de InfraMind-Bench-V1, con escenarios simulados, decodificación greedy y comparaciones mediante bootstrap emparejado de 5.000 remuestreos.

## Capacidades

- Generación de texto en inglés con salida estructurada: un único objeto JSON con las claves problem_category (taxonomía de 31 categorías), diagnosis, evidence, possible_causes, recommended_actions, estimated_memory_gib, feasible, missing_information, verification_metrics, uncertainty y abstain.
- Diagnóstico de problemas de infraestructura de GPU y de servicio de LLM (categorización de fallos, causas probables, acciones recomendadas).
- Estimación de memoria de GPU y evaluación de viabilidad (con precisión numérica muy limitada, ver limitaciones).
- Mecanismo de abstención explícita mediante el campo abstain.
- Retención de instrucciones generales del modelo base: 70,0 % en Q8_0 y 65,0 % en Q4_K_M sobre 40 ítems.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Triage asistido de incidencias de GPU en un equipo de plataforma: el modelo recibe la descripción de un fallo (OOM, caída de un worker de inferencia, latencia anómala) y devuelve una categoría y causas posibles como sugerencia inicial que un ingeniero revisa antes de actuar. Es adecuado porque el esquema JSON fuerza una estructura uniforme que se puede volcar a un sistema de tickets.
- Enrutado previo de tickets a categorías: usar problem_category (31 categorías) para clasificar automáticamente consultas entrantes de infraestructura y dirigirlas al equipo correcto, aceptando que la precisión diagnóstica medida es del 34,0 % en Q8_0 y requiere validación humana.
- Extracción de información faltante: el campo missing_information permite generar una lista de datos que el usuario debe aportar antes de continuar un diagnóstico, útil como paso de clarificación en un formulario interactivo.
- Investigación sobre ajuste fino de bajo coste: el repositorio sirve como referencia reproducible de un pipeline QLoRA completo (adaptador de 74 MB, 94 pasos, GPU de 2 GB) para estudiar qué se obtiene y qué no al especializar un modelo de 1.500 millones de parámetros en un dominio estrecho.
- Evaluación de metodologías de benchmark: los resultados preregistrados con intervalos de confianza por bootstrap y la comparación contra un sistema de reglas determinista son un material útil para diseñar evaluaciones honestas de modelos de dominio.
- Prototipado de asistentes de documentación de servicio de LLM: generar borradores de diagnóstico y métricas de verificación que luego se contrastan con calculadoras deterministas, nunca como salida directa al usuario final.
- Banco de pruebas de cuantización: comparar el comportamiento del mismo adaptador en Q8_0 frente a Q4_K_M (por ejemplo, la consistencia contrafactual cae de 15,0 % a 0,0 %) para estudiar el impacto de la cuantización en tareas de razonamiento numérico.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto preregistrado de 280 ítems de InfraMind-Bench-V1 (escenarios simulados), medida sobre las conversiones GGUF del repositorio hermano con llama.cpp y decodificación greedy. Los pesos de este repositorio no se puntuaron por separado. Sistemas comparados: A = base Qwen2.5-1.5B-Instruct (Q8_0) con prompt de tarea simple; B = base con prompt optimizado; C = sistema de reglas determinista más calculadora de memoria; F = modelo hermano asistido por profesor (no publicado).

| Metrica | Este modelo Q8_0 | Este modelo Q4_K_M | Base (A) | Base + prompt (B) | Sistema de reglas (C) |
|---|---:|---:|---:|---:|---:|
| Precision diagnostica test (n=150) | 34,0 % | 30,0 % | 0,0 % | 8,0 % | 45,3 % |
| Precision diagnostica OOD (n=50) | 18,0 % | 2,0 % | 0,0 % | 2,0 % | 40,0 % |
| JSON estricto en test | 90,0 % | 92,7 % | 0,0 % | 39,3 % | 100,0 % |
| Esquema valido en test | 66,0 % | 58,0 % | 0,0 % | 92,0 % | 100,0 % |
| Correccion numerica en test (n=63) | 4,8 % | 1,6 % | 0,0 % | 0,0 % | 69,8 % |
| F1 de abstencion en test | 50,0 % | 51,4 % | 21,3 % | 12,9 % | 36,4 % |
| Tasa de recomendaciones no respaldadas | 0,0 % | 0,0 % | 0,0 % | 1,4 % | 0,0 % |
| Consistencia contrafactual (20 pares) | 15,0 % | 0,0 % | 5,0 % | 0,0 % | 85,0 % |
| Retencion de instrucciones generales (40) | 70,0 % | 65,0 % | 62,5 % | 62,5 % | 0,0 % |

Bootstrap emparejado (5.000 remuestreos), Q8_0 en test salvo indicacion:

| Comparacion | Diferencia (pp) | IC 95 % emparejado |
|---|---:|---|
| E_q8 - A precision (test) | +34,0 | [+26,7, +41,3] |
| E_q8 - A precision (OOD) | +18,0 | [+8,0, +28,0] |
| E_q8 - B precision (test) | +26,0 | [+17,3, +34,7] |
| E_q8 - B precision (OOD) | +16,0 | [+4,0, +28,0] |
| E_q8 - C precision (test) | -11,3 | [-23,3, +0,7] |
| E_q8 - C precision (OOD) | -22,0 | [-40,0, -2,0] |
| F_q8 - E_q8 precision (test) | -6,7 | [-12,7, -0,7] |
| F_q8 - E_q8 precision (OOD) | +30,0 | [+16,0, +44,0] |

Ninguno de los objetivos preregistrados se cumplio: >= 85 % de precision, >= 90 % de correccion numerica, >= 85 % de F1 de abstencion, >= 85 % de consistencia contrafactual y >= 75 % en OOD. El modelo no supera a un sistema de reglas simple en precision dentro de distribucion. En el conjunto suplementario Challenge-V1 (100 escenarios nuevos, generados por IA y sin revision), la correccion semantica fue del 19,0 % y 0 de 25 estimaciones de memoria quedaron dentro de tolerancia.

## Requisitos de hardware

- El adaptador pesa 74 MB y se aplica sobre el modelo base Qwen2.5-1.5B-Instruct, por lo que el requisito real es el del base más el adaptador.
- Inferencia en fp16/bf16 del base de 1.500 millones de parametros: aproximadamente 3 GB de VRAM solo para pesos, más overhead de activaciones y caché KV (estimacion orientativa, no publicada por el autor).
- El entrenamiento documentado se realizó con QLoRA de 4 bits en una NVIDIA MX330 de 2 GB, lo que confirma que el ajuste fino cabe en hardware de consumo muy limitado.
- Para inferencia en GPU de consumo: el base en fp16 cabe en tarjetas de 8 GB o más (RTX 3060, 4060, 4070); en cuantizaciones GGUF Q4_K_M o Q5_K_M puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: transformers + peft (adaptador sobre el base), llama.cpp con los GGUF del repositorio hermano, y cualquier runtime compatible con GGUF (por ejemplo Ollama). No se documenta soporte verificado en vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision diagnostica test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inframind-1.5b-noteacher-lora (Q8_0) | 1,5B + LoRA r=16 | no disponible | 34,0 % | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base, Q8_0) | 1,5B | no disponible | 0,0 % | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct + prompt optimizado | 1,5B | no disponible | 8,0 % | Apache 2.0 | Hugging Face |
| Sistema de reglas determinista + calculadora | no aplica | no aplica | 45,3 % | no disponible | no disponible |
| inframind-1.5b-noteacher (fusionado fp16) | 1,5B | no disponible | no disponible (no puntuado por separado) | Apache 2.0 | Hugging Face |

La comparativa relevante no es frente a otros modelos de lenguaje, sino frente al base sin ajustar y a un sistema de reglas: el adaptador mejora claramente al base (de 0,0 % a 34,0 % en test, con IC 95 % de +26,7 a +41,3 pp), pero queda por debajo del sistema de reglas en test (-11,3 pp) y en OOD (-22,0 pp, con IC 95 % de -40,0 a -2,0 pp). No se dispone de comparaciones con otros modelos de la misma categoría (diagnostico de infraestructura de GPU).

## Limitaciones y advertencias

- Numeros incorrectos con alta confianza: el 57,0 % de las respuestas de test contienen una cifra no trazable a la entrada ni a la calculadora; en una auditoria del autor sobre 40 de esas afirmaciones, 30 eran erroneas (por ejemplo, recuentos de parametros o tamanos de memoria de GPU incorrectos). Toda cifra debe recalcularse con una calculadora determinista.
- Banderas de CLI inventadas en el 18,0 % de las respuestas de test.
- Categorias fuera de la taxonomia de 31 clases, abstenciones espurias y JSON truncado, documentados en el informe tecnico.
- Consistencia contrafactual muy baja (15,0 % en Q8_0, 0,0 % en Q4_K_M): el modelo cambia de respuesta ante variaciones irrelevantes del enunciado.
- Correccion numerica practicamente nula (4,8 % en Q8_0, 1,6 % en Q4_K_M): no es fiable para estimaciones de memoria ni planificacion de capacidad sin calculo independiente.
- Generalizacion OOD limitada (18,0 % en Q8_0, 2,0 % en Q4_K_M).
- Solo ingles; no hay soporte multilingue.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor declara explicitamente que el modelo esta fuera de alcance para operaciones no supervisadas, planificacion de capacidad sin calculo independiente y cualquier tema ajeno a infraestructura de GPU.
- Toda la telemetria de entrenamiento y benchmarks es sintetica (simulada); los escenarios de evaluacion no son datos reales de produccion.
- El modelo no esta afiliado ni respaldado por GMI Cloud, NVIDIA, Alibaba/Qwen ni DeepSeek.
- Las salidas son generadas por IA y pueden ser erroneas; si se muestran a usuarios finales debe indicarse y toda decision operativa debe pasar revision humana.
- Los experimentos preregistrados de LoRA r=64 en la nube y de ajuste fino completo no se ejecutaron, por lo que no hay resultados ni estimaciones para ellos.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/Mananhumai/inframind-1.5b-noteacher-lora
- Repositorio del modelo fusionado fp16: https://huggingface.co/Mananhumai/inframind-1.5b-noteacher
- Repositorio de conversiones GGUF: https://huggingface.co/Mananhumai/inframind-1.5b-noteacher-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Informe tecnico: no disponible como enlace en la informacion proporcionada (la model card lo menciona sin URL)
- InfraMind-Bench-V1: no disponible como enlace en la informacion proporcionada
