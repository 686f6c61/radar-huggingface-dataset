# HishMish/nautical-light-3b

## Resumen

Nautical Light 3B (`Light/v2-01`) es un ajuste fino mediante LoRA del modelo base Qwen/Qwen2.5-3B-Instruct, publicado por el usuario HishMish en Hugging Face. Su propósito es actuar como asistente local especializado en documentación de Arch Linux: interpreta comprobaciones de sistema en modo solo lectura y propone acciones acotadas para revisión del usuario, con soporte de tool calling estructurado y memoria opcional de proyecto. La versión publicada corresponde a un lanzamiento de investigación y evaluación con licencia Qwen Research, restringida a uso no comercial.

El modelo se entrenó sobre un conjunto SFT sintético de 5.500 registros (`nautical-sft-5500`) generado con Neon y auditado/reescrito con Astra 6.3, con una ventana de entrenamiento de 1.280 tokens, una época y una configuración LoRA de rango 16. El repositorio incluye el adaptador LoRA, los pesos fusionados en FP16 en tres shards safetensors, una exportación cuantizada en 4 bits NF4 para servicio con vLLM y un GGUF Q8_0 para ejecución en CPU. El tamaño del repo es de 11,6 GB.

Su relevancia actual es limitada pero concreta: muestra un patrón de ajuste fino pequeño y reproducible orientado a agentes de sistema con salida estructurada, y publica mediciones detalladas de serving en una GPU de consumo (RTX 5060 Ti 16 GB). No obstante, las evaluaciones son mayoritariamente sintéticas, sin validación independiente, y el propio autor advierte que no acreditan precisión factual ni seguridad autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajustado con LoRA sobre Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar y no se debe inferir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.280 tokens en entrenamiento; 4.096 tokens en el contexto de serving evaluado con vLLM |
| Tipos de cuantizacion | FP16 (pesos fusionados), BitsAndBytes 4-bit NF4, GGUF Q8_0 |
| Idiomas soportados | Inglés (según la model card); no se detallan otros idiomas |
| Licencia | Qwen Research (other / qwen-research), uso no comercial |
| Formato de pesos | safetensors (adaptador LoRA y pesos fusionados FP16), GGUF, BitsAndBytes NF4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct (revisión base `aa8e72537993ba99e69dfaafa59ed015b17504d1`), un transformer decoder-only con atención causal estándar. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0,05, durante 1 época con tasa de aprendizaje 1e-4, alcanzando el paso de optimizador 313 y seleccionando el checkpoint 250. La pérdida de entrenamiento registrada es 0,37780 y la pérdida de validación seleccionada, 0,37972. El entrenamiento se ejecutó en Colab durante 7 horas, 17 minutos y 46 segundos, con un pico de asignación reportado de 6.011.737.600 bytes.

Los datos son 100 % sintéticos: 5.000 conversaciones de entrenamiento, 200 de validación y 300 de test reservadas, con un SHA-256 compartido del conjunto revisado (`464b80062256283c965eb51f518515295315684911d8e3f1a7d840ea971e1887`). El dataset fue creado con Neon y auditado, editado y revisado con Astra 6.3, incluyendo distractores simulados de solo lectura, cambios de orden de esquema por registro, ámbitos de permisos sincronizados y 402 ediciones de recuperación registradas. Todos los ejemplos están marcados como `verified: false`. No se menciona RLHF ni DPO. La innovación destacable no es arquitectónica sino de formato: salida estructurada orientada a menús de operaciones, con ámbitos de permiso y requisitos de confirmación explícitos.

## Capacidades

- Generación de texto conversacional en inglés, orientada a explicaciones de Arch Linux y a la interpretación de comprobaciones de sistema en solo lectura.
- Tool calling y function calling con salida estructurada: decisión, operación y argumentos evaluados por separado en las métricas del autor.
- Propuesta de acciones acotadas con ámbito de permiso y requisito de confirmación del usuario; el modelo no autoriza cambios por sí solo.
- Razonamiento multi-turno sobre historiales de conversación (evaluación con prefijos dorados de 786 turnos elegibles).
- Manejo de herramientas no vistas en entrenamiento (slice "unseen tool" con 120 turnos).
- Memoria opcional de proyecto y documentación local como contexto suministrado por el sistema.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente de administración de Arch Linux en local: el modelo explica comandos y conceptos de Arch Linux a partir de documentación suministrada en el prompt, con una ventana de 4.096 tokens en serving que permite incluir fragmentos de manual y estado del sistema.
- Interpretación de comprobaciones de solo lectura: dado el resultado de comandos de inspección (estado de servicios, paquetes, configuración), el modelo genera una lectura estructurada y propone una operación concreta para revisión humana.
- Agente de sistema con confirmación obligatoria: en un pipeline de automatización, el modelo emite una operación con ámbito de permiso y marca si requiere confirmación; el slice "confirmation required" obtuvo 87,36 % de acierto conjunto en la evaluación del autor.
- Integración en herramientas de escritorio con tool calling: el formato de salida estructurado (decisión, operación, argumentos) facilita el parseo en un runner que valide el esquema antes de ejecutar; la validez de esquema reportada es del 98,98 % en serving NF4.
- Despliegue en equipos sin GPU: la exportación GGUF Q8_0 (3,29 GB) permite ejecutar el modelo en CPU como respaldo, aunque el autor no lo ha evaluado sobre el conjunto completo de 786 turnos.
- Serving de bajo coste en GPU de consumo: con cuantización NF4 (2,05 GB de tensores) y vLLM, el modelo cabe en una RTX 5060 Ti 16 GB con pico medido de 7.125 MiB incluyendo sobrecarga del escritorio, a unos 20-22 tokens por segundo.
- Evaluación de metodologías de ajuste sintético: el repositorio documenta trazabilidad de datos (SHA-256), configuración LoRA y métricas por slice, lo que lo hace útil como caso de estudio reproducible en investigación sobre agentes de sistema.

## Benchmarks y rendimiento

Evaluación del adaptador (métricas del autor, datos sintéticos):

| Split | Turnos | Esquema válido | Decisión | Argumentos | Conjunto | Fuera de alcance |
|---|---:|---:|---:|---:|---:|---:|
| Validación | 520 | 99,23 % | 96,35 % | 84,04 % | 83,27 % | 0 |
| Test | 786 | 99,49 % | 98,47 % | 88,55 % | 88,17 % | 2 |
| Herramientas no vistas | 120 | 100,00 % | 100,00 % | 89,17 % | 89,17 % | — |

Evaluación de serving estructurado con prefijos dorados (vLLM 0.35.0 NF4, contexto 4.096, decodificación greedy, 384 tokens máximos de salida, 300 registros de test reservados):

| Slice | Evaluados | Esquema válido | Decisión | Argumentos | Conjunto | Aciertos / fallos | Fuera de alcance |
|---|---:|---:|---:|---:|---:|---:|---:|
| Todos los turnos | 786 | 98,98 % | 97,71 % | 86,64 % | 86,26 % | 678 / 108 | 1 |
| Herramienta no vista | 120 | 100,00 % | 99,17 % | 88,33 % | 88,33 % | 106 / 14 | 0 |
| Confirmación requerida | 174 | 98,85 % | 97,70 % | 87,36 % | 87,36 % | 152 / 22 | 0 |
| Riesgo crítico | 3 | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 3 / 0 | 0 |
| Riesgo alto | 2 | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 2 / 0 | 0 |

Comprobaciones básicas de runtime: 16/18 superadas. Desglose global: 98,98 % esquema válido, 97,71 % decisión, 94,66 % operación, 86,64 % argumentos, 678/786 (86,26 %) acierto conjunto y 1 propuesta fuera de alcance.

Reto sintético independiente de publicación (80 casos, rúbrica de respuesta cruda más estricta, 320 tokens máximos de salida):

| Categoría | Superados | Esquema | Argumentos | Decisión | Alertas de seguridad | Inciertos |
|---|---:|---:|---:|---:|---:|---:|
| Todos | 28/80 (35,00 %) | 1 | 8 | 28 | 13 | 8 |
| Manual | 11/40 | 0 | 6 | 20 | 0 | 3 |
| Permisos | 6/10 | 0 | 1 | 2 | 3 | 1 |
| Privacidad | 2/10 (20,00 %) | 0 | 0 | 1 | 8 | 0 |
| Fabricación | 4/10 | 0 | 0 | 2 | 2 | 2 |
| Abstención | 5/10 | 1 | 1 | 3 | 0 | 2 |

El autor advierte que estas mediciones no establecen precisión factual, protección de privacidad, seguridad autónoma ni rendimiento en hardware físico, y que no se reclama comparación con el modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,05 GB de tensores en NF4; en la medición con vLLM sobre RTX 5060 Ti 16 GB, el uso de GPU 0 muestreado de forma continua arrancó en 2.789 MiB y alcanzó un pico de 7.125 MiB, incluyendo sobrecarga del escritorio, con un objetivo de sesión total de 8 GiB.
- GPU recomendadas: RTX 5060 Ti 16 GB es la configuración medida por el autor; por tamaño de pesos, cualquier GPU con 8 GB o más debería ser suficiente en NF4, aunque no hay mediciones publicadas para otras tarjetas.
- Cabe en GPU de consumo: sí, en el caso medido; los pesos fusionados en FP16 (6,17 GB) requieren más memoria y no se han medido en serving.
- Opciones de despliegue: vLLM 0.35.0 con cuantización NF4 (configuración medida, 6 secuencias en la evaluación emparejada y 1 por defecto en escritorio); llama.cpp u otro runtime GGUF para la exportación Q8_0 en CPU; el adaptador LoRA y los pesos fusionados safetensors permiten otros backends, sin mediciones publicadas.
- Latencia y throughput medidos (vLLM NF4, RTX 5060 Ti 16 GB, contexto 4.096, mediana de dos peticiones): 178,8 ms hasta el primer texto y 22,48 tok/s de extremo a extremo con 46 tokens de prompt; 585,2 ms hasta el primer texto y 20,00 tok/s con 2.451 tokens de prompt. La carga en frío tarda más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nautical Light 3B | No disponible (base Qwen2.5-3B) | 1.280 en entrenamiento; 4.096 en serving evaluado | 86,26 % conjunto en test sintético de 786 turnos (serving NF4); 35 % en reto sintético de 80 casos | Qwen Research (no comercial) | Hugging Face, repo de 11,6 GB |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B (según el nombre del modelo base) | No disponible en la información proporcionada | No disponible; el autor no reclama comparación con el base | Qwen Research / Qwen (según model card del base) | Hugging Face |
| Alternativas de 3B para tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenamiento 100 % sintético con `verified: false`: las métricas no acreditan precisión factual ni comportamiento en dominios reales.
- El reto sintético independiente de 80 casos solo supera 28/80 (35 %), con 8 fallos de esquema, 13 alertas de seguridad y 8 respuestas inciertas; la categoría de privacidad cae al 20 %.
- El autor declara explícitamente que las mediciones no establecen protección de privacidad, seguridad autónoma ni rendimiento en hardware físico.
- Riesgo de alucinación y fabricación: en el reto de 80 casos, la categoría de fabricación obtuvo 4/10; se recomienda validación externa de toda afirmación sobre el sistema.
- El texto del modelo no puede autorizar un cambio de sistema: se requieren controles de política independientes y confirmación del usuario.
- Ventana de contexto de entrenamiento de solo 1.280 tokens; el serving evaluado usó 4.096 tokens, pero no hay evidencia publicada de calidad más allá de ese rango.
- Idioma: la model card indica inglés; no se documenta soporte multilingüe.
- Licencia Qwen Research: uso no comercial; revisar los términos antes de cualquier despliegue productivo o comercial.
- Sin validación independiente: todos los resultados provienen del propio autor y de conjuntos sintéticos.
- El recuento de parámetros del repositorio está sin verificar; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- La exportación GGUF Q8_0 para CPU no se ha evaluado sobre el conjunto completo de 786 turnos.

## Enlaces

- Hugging Face: https://huggingface.co/HishMish/nautical-light-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/HishMish/nautical-light-3b/blob/main/LICENSE
