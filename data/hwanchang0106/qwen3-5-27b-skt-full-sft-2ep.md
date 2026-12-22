# HwanChang0106/Qwen3.5-27B-SKT-full-SFT-2ep

## Resumen

Qwen3.5-27B-SKT-full-SFT-2ep es un ajuste fino supervisado (SFT) de parametros completos del modelo base Qwen/Qwen3.5-27B, publicado por el usuario HwanChang0106 en Hugging Face. El modelo esta especializado en trayectorias de agente que utilizan "skills" (archivos de instrucciones y scripts auxiliares que el agente lee y ejecuta), y se entrena sobre el conjunto de datos SKT (version completa) durante 2 epocas.

Se trata de un checkpoint de investigacion dentro de una comparativa controlada de datos SFT para uso de skills: todos los modelos de la comparativa comparten la misma receta de entrenamiento y solo cambian los datos. El modelo conserva la arquitectura, configuracion, tokenizador y plantilla de chat del modelo base, con 27.781.427.952 parametros y soporte multimodal de entrada (image-text-to-text). No ha sido evaluado todavia.

Su relevancia radica en que documenta de forma reproducible una receta de SFT completo sobre trayectorias de agente con razonamiento multi-turno y tool calling, con contexto de 262.144 tokens, lo que lo hace util para investigar el efecto de los datos de skills en el comportamiento agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5-27B), con codificador de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento y recomendado en servicio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B y solo se entrenaron los pesos del modelo de lenguaje; el codificador de vision y la cabeza MTP se copiaron sin cambios del modelo base. El ajuste es SFT de parametros completos con 2 epocas y 311 pasos de optimizador, usando lotes de 16 trayectorias empaquetadas sin padding, learning rate de 1e-5 con decaimiento coseno hasta 0, warmup lineal de 10 pasos (3%), AdamW (beta = 0.9, 0.999, epsilon = 1e-8, weight decay 0), recorte de gradiente de 1.0 y precision bf16 mixta con pesos maestros, reduccion de gradiente y estado de Adam en fp32. La perdida se calcula solo sobre tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y token de fin de turno), promediada sobre todos esos tokens en el lote global, entrenando cada turno del asistente exactamente una vez. La longitud maxima fue de 262.144 tokens por trayectoria sin truncado, y la semilla fue 1234 con remezcla de datos en cada epoca.

Los datos de entrenamiento son SKT, un conjunto no publico de 2.487 trayectorias de agente exitosas recogidas con el arnes opencode (profesor: DeepSeek-V4-Pro), cada tarea con 1, 2 o 3 skills (k1/k2/k3 = 1.215/776/496). Antes del entrenamiento se reconstruyo el system prompt y el esquema de herramientas de opencode, se renderizo cada trayectoria como una sola muestra con la plantilla de chat del modelo conservando el razonamiento de turnos previos, se aplico un filtro de longitud de 262.144 tokens sin truncado (muestra mas larga ~53k tokens) y se verifico que no hubiera solapamiento con SkillsBench y Skill-Use-Bench (coincidencia de id, solapamiento de 13-gramas, similitud TF-IDF). Estadisticas del conjunto: 37,5M tokens por epoca, 4,50M tokens de asistente entrenados por epoca, longitud p50 14,0k, p90 20,9k y max 53,5k tokens. El entrenamiento se realizo con Megatron-Bridge 0.7.1 / Megatron-Core 0.20.1 sobre 16 x GH200 (TP4, CP4, DP1, recomputo completo de activaciones) y duro 1 h 16 min. La perdida media por epoca fue 0,2408 (epoca 1, paso 156) y 0,1377 (epoca 2, paso 311), con perdida final de 0,1163 y perdida inicial de 0,3107 en el paso 1.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text): acepta imagenes y texto como entrada.
- Uso de skills: el modelo esta entrenado para leer archivos de instrucciones y ejecutar scripts auxiliares dentro de un arnes de agente.
- Tool calling / function calling: soportado mediante el parser de herramientas de Qwen (qwen3_coder) en vLLM.
- Razonamiento multi-paso y agentes: entrenado sobre trayectorias completas con razonamiento conservado en cada turno.
- Modo de razonamiento: etiquetas think, con parser de razonamiento qwen3 en vLLM.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la ficha).
- No se ha entrenado el codificador de vision ni la cabeza MTP; sus capacidades son las heredadas del modelo base.

## Casos de uso

- Agentes de codigo con skills: el modelo puede ejecutarse dentro de un arnes tipo opencode para resolver tareas de desarrollo que requieren leer archivos de instrucciones y ejecutar scripts auxiliares, ya que fue entrenado exactamente con ese formato de system prompt y esquema de herramientas.
- Automatizacion de tareas con tool calling: integracion en pipelines donde el modelo debe seleccionar y llamar herramientas de forma encadenada, aprovechando el entrenamiento sobre trayectorias con 1 a 3 skills por tarea.
- Investigacion comparativa de datos SFT: al compartir receta con otros modelos de la comparativa, sirve como punto de referencia para medir el efecto de datos de skills frente a otros conjuntos.
- Procesamiento de documentos con imagenes: al conservar el codificador de vision del modelo base, puede analizar capturas, diagramas o paginas escaneadas junto con texto en flujos de agente.
- Asistentes tecnicos con contexto largo: su ventana de 262.144 tokens permite mantener conversaciones o trayectos de agente con historial extenso (p90 de 20,9k tokens en entrenamiento) sin truncar.
- Evaluacion de recetas de entrenamiento: util para reproducir y auditar hiperparametros (lr 1e-5, 2 epocas, perdida solo en tokens del asistente) en entornos de investigacion con hardware tipo GH200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado todavia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 27,78 mil millones de parametros en bf16 requiere aproximadamente 55,6 GB solo para pesos (el tamano del repositorio es de 55,6 GB), a lo que hay que sumar cache KV para contexto de hasta 262.144 tokens.
- GPU recomendadas: no disponible. El entrenamiento se realizo con 16 x GH200 (TP4, CP4, DP1), lo que da una idea del orden de magnitud para ajuste fino.
- Cabe en GPU consumer: no disponible; con 27,78B parametros en bf16 no cabe en una GPU consumer, y no se documentan cuantizaciones.
- Opciones de despliegue: transformers, vLLM y SGLang, segun la model card. Ejemplo de servicio con vLLM: `vllm serve <this-repo> --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-SKT-full-SFT-2ep | 27,78B | 262.144 | sin evaluar | Apache 2.0 | Hugging Face (12 descargas) |
| Qwen/Qwen3.5-27B (base) | 27,78B | 262.144 (segun receta de entrenamiento) | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de la comparativa SKT | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el modelo base Qwen/Qwen3.5-27B, del que hereda arquitectura, tokenizador, plantilla de chat y licencia; la diferencia es el SFT completo sobre 2.487 trayectorias de skills. La model card menciona otros modelos de la comparativa controlada, pero no aporta sus identificadores ni resultados.

## Limitaciones y advertencias

- Modelo de investigacion sin evaluar: la model card indica que no ha sido evaluado, por lo que no hay evidencia publicada de su rendimiento frente al modelo base.
- Datos de entrenamiento no publicos: SKT no se distribuye, lo que limita la reproducibilidad completa del ajuste.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un SFT sobre trayectorias de agente, el comportamiento fuera de la distribucion de opencode no esta caracterizado.
- Limitaciones de contexto o idioma: los idiomas soportados no estan declarados; el entrenamiento se realizo con contexto de 262.144 tokens y la model card recomienda servir con la misma configuracion para coincidir con la distribucion de entrenamiento.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, sin restricciones adicionales documentadas.
- Caveats para produccion: solo se entrenaron los pesos del modelo de lenguaje; el codificador de vision y la cabeza MTP son los del modelo base. La perdida final de 0,1163 no garantiza generalizacion fuera de las tareas de skills de opencode. El checkpoint corresponde a la epoca 2 (paso 311); no se guardaron epocas intermedias.

## Enlaces

- Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.5-27B-SKT-full-SFT-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
