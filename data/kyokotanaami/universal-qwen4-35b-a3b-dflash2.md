# KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2

## Resumen

Universal-Qwen4-35B-A3B-DFlash2 es un *drafter* de decodificacion especulativa para el modelo Qwen4-35B-A3B, publicado por KyokoTanaami sobre el checkpoint de Dari AI (`dari-ai/Qwen4-35B-A3B-DFlash2-Agent`). Su proposito no es generar respuestas finales, sino proponer secuencias cortas de tokens que un modelo maestro (el "teacher") verifica en paralelo, de modo que la inferencia se acelera sin cambiar la distribucion de salida.

Se trata de un modelo de aproximadamente 395 millones de parametros (395.158.784 segun los metadatos del Hub) cuyo repo ocupa 2,4 GB, con pesos en safetensors y licencia Apache 2.0. El entrenamiento completo costo 2,89 dolares en una sola H100 durante 43 minutos, y se documento con dos etapas: aprendizaje supervisado sobre predicciones cacheadas del teacher y una continuacion online con propuestas generadas por el propio drafter. En la evaluacion con teacher FP8 en vivo sobre 64 filas reservadas, la etapa 1 supera al drafter de Dari en los 6/6 dominios con T=1,0 (+10,4 % en EAL_T8) y mejora un +12,4 % en modo greedy con T=0.

Es relevante porque la decodificacion especulativa es hoy la via mas extendida para reducir la latencia de modelos MoE grandes en produccion (vLLM, SGLang), y esta publicacion aporta una receta reproducible y de coste muy bajo, con ponderacion posicional del prefijo aceptado, control de cuantizacion tipo Q4_0 en el forward y verificacion byte a byte del empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (DFlash2) sobre Qwen4-35B-A3B; selector de ranking de rango 256 sobre 16 candidatos |
| Parametros totales | 395.158.784 |
| Parametros activos | No aplica al drafter; el modelo objetivo Qwen4-35B-A3B es MoE con 35B totales y 3B activos segun su nombre |
| Longitud de contexto | Ventana de entrenamiento de 4.096 tokens con hasta 2.047 tokens de contexto precedente (ventana efectiva del drafter); contexto nativo del modelo objetivo: no disponible |
| Tipos de cuantizacion | BF16 (checkpoint guardado); simulacion Q4_0 en bloques de 32 pesos durante el entrenamiento; tensor congelado `fc.weight` empaquetado en Q8_0; evaluacion con teacher FP8 |
| Idiomas soportados | No disponibles (el drafter hereda el reparto linguistica del teacher y del dataset, no de un ajuste multilingue propio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo principal `model.safetensors` y variante `variants/stage2_dreal_bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa, no un generador autonomo. Parte del checkpoint de Dari AI (`Qwen4-35B-A3B-DFlash2-Agent`) y lo refina en dos etapas. La etapa 1 se entrena sobre predicciones cacheadas del teacher: un MILP de programacion lineal entera mixta selecciona 5.406 filas con 3.988.832 tokens de respuesta activos, con reparto medido de 22,1 % prosa, 19,8 % chat, 18,0 % matematicas, 16,1 % codigo, 12,0 % agentes y 12,0 % investigacion; el 41,2 % de los tokens proviene de modo think y el 58,8 % de chat sin modo think y completaciones crudas. El dataset empleado es `shisuiki/Qwen4-35B-A3B-Traces`, y la comparacion de escala indicada en la model card es de 24,7 M tokens para Dari y 92,3 M para OceanZ.

El objetivo de entrenamiento privilegia un prefijo continuo de tokens aceptados: un fallo en la primera propuesta invalida el resto del paso, de modo que la perdida se desplaza desde errores de probabilidad hacia aceptacion. Con 2.703 actualizaciones, TVP hace annealing de `beta` de 0 a 1; las primeras actualizaciones penalizan grandes deficits de log-probabilidad en tokens favorecidos por el teacher y la perdida final mide la variacion total. D-PAL estima la probabilidad de alcanzar cada posicion a partir del solapamiento acumulado, se suma sobre las posiciones restantes y se aplica un suelo de suavizado de 0,30. El selector de rango 256 puntua 16 candidatos bajo politica estricta: un token objetivo ausente de la lista corta no aporta entropia cruzada al selector y nunca se inserta. Se regulariza con L2-SP frente a los pesos iniciales y un EMA con decay 0,995; en el ultimo 15 % de los pasos se aplica falsa cuantizacion Q4_0 en bloques de 32 pesos para que el modelo vea el redondeo que encontrara en el cuerpo empaquetado, aunque el checkpoint se guarda en BF16.

La etapa 2 (opcional) usa D-REAL: el drafter de la etapa 1 muestrea propuestas y el teacher FP8 en vivo las puntua tras el prefijo real; la perdida usa la masa de probabilidad del teacher sobre esas propuestas sin renormalizar, ponderando cada posicion posterior por la probabilidad de que las anteriores sobrevivan. Fueron 312 actualizaciones online sobre 1.450 filas. Entre los detalles de ingenieria: muestreo de posiciones ancla a lo largo de cada respuesta antes de agruparlas en ventanas solapadas, enmascarado dinamico con FlexAttention y retroceso limpio a SDPA por bloques de hasta 128 queries, comprobacion de fuga de padding (cambio maximo 0,000000 en features y logits con formas y mascaras fijas), carga del teacher FP8 de ~60 GB desde NVMe local reduciendo el peso de carga de ~30 minutos a 20 segundos para 1.389 tensores, y diferencia de 11.594 bytes en `fc.weight` (Q8_0) al cambiar el redondeo de ties away from zero a ties to even.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa con up to 7 propuestas por paso (configuracion T8) o 3 propuestas (configuracion T4).
- Verificacion asistida por selector de ranking (rango 256) sobre 16 candidatos.
- Soporte de dominios heterogeneos: prosa, chat, matematicas, codigo, agentes e investigacion.
- Compatibilidad con modo think heredada del modelo base (el 41,2 % de los tokens de entrenamiento pertenece a ese modo).
- Integracion declarada con vLLM y SGLang, y etiquetas que mencionan `strata`.
- No es un modelo para generar respuestas finales, tool calling, vision, audio ni agentes por si mismo; esas capacidades residen en el modelo objetivo Qwen4-35B-A3B.

## Casos de uso

- Servir Qwen4-35B-A3B en produccion con vLLM o SGLang eligiendo este drafter: reduce la latencia por token al aceptar varios tokens por verificacion, lo que se traduce directamente en mejor tiempo por peticion en endpoints de chat.
- Despliegues con cuantizacion agresiva (Q4_0): el entrenamiento simula el redondeo Q4_0 en bloques de 32 pesos, asi que el drafter conserva tasas de aceptacion en cargas empaquetadas donde otros drafters se degradan.
- Asistencia de codigo de baja latencia: con 16,1 % de tokens de codigo en el dataset y 18,0 % de matematicas, la aceptacion es estable en completaciones tecnicas, donde el coste por token es critico para editores interactivos.
- Flujos de agentes multi-paso: el dominio de agentes registra el mayor salto frente al drafter de Dari (EAL_T8 de 3,6404 a 4,4410 con T=1), lo que lo hace adecuado para bucles de llamadas a herramientas donde cada turno debe ser rapido.
- Investigacion y generacion de informes largos: la etapa 2 lidera en el dominio de investigacion con +13,1 % frente a Dari y su ventana con anclas multiples permite ahorrar tokens de prompt reutilizando contexto precedente.
- Entrenamiento y evaluacion de tecnicas de decodificacion especulativa: la receta reproducible de 43 minutos en una H100 por 2,89 dolares sirve de linea base para probar objetivos de aceptacion, TvP, D-PAL y D-REAL en nuevos dominios.
- Despliegue en un solo nodo con presupuesto limitado: con 395 M de parametros y un repo de 2,4 GB, el drafter cabe junto al modelo objetivo en memoria y evita tener que reservar espacio a un modelo auxiliar de miles de millones de parametros.

## Benchmarks y rendimiento

Evaluacion con teacher FP8 en vivo sobre 64 filas reservadas y las mismas anclas para los tres modelos. EAL mide la longitud esperada del prefijo aceptado (`T8` = 7 propuestas, `T4` = 3 propuestas).

| Dominio | T | Filas | Dari T8 | Stage 1 T8 | Stage 2 T8 | Dari T4 | Stage 1 T4 | Stage 2 T4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Overall | 1 | 64 | 2,7995 | **3,0900** | 3,0878 | 1,6367 | 1,7694 | **1,7897** |
| Agents | 1 | 11 | 3,6404 | **4,4410** | 4,3986 | 1,9230 | 2,3164 | **2,3323** |
| Chat | 1 | 11 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Resto de dominios | 1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen de mejoras reportadas por el autor: etapa 1, +10,4 % en EAL_T8 con T=1,0 y +12,4 % con T=0 greedy, ganando en 6/6 dominios; etapa 2, +9,3 % en EAL_T4 global y +13,1 % en el dominio de investigacion frente a Dari. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Comprobaciones de fidelidad numerica reportadas: la duplicacion de un ejemplo sin padding cambia el batch de 1 a 2 y da un coseno medio de features de 0,994660; comparar una fila con el batch de produccion da 0,994770; con formas y mascaras fijas, variar solo los token IDs enmascarados produce un cambio maximo de 0,000000 en features, estados ocultos y logits.

## Requisitos de hardware

- VRAM para el drafter: 395 M de parametros en BF16 suponen aproximadamente 0,8 GB de pesos mas estado de ejecucion y cachas; en Q8_0 y Q4_0 el peso baja a en torno a 0,4 GB y 0,25 GB respectivamente.
- El cuello de botella real es el modelo objetivo Qwen4-35B-A3B: el autor menciona un teacher FP8 de unos 60 GB, lo que exige al menos una GPU con 80 GB para una sola replica completa, o bien tensor parallelism.
- GPU recomendadas: H100 (usada en el entrenamiento, 43 minutos y 3,61 creditos Qualia a 20 dolares por 25 creditos), A100 80 GB, y para el modelo objetivo en precision reducida, configuraciones multi-GPU con 4090 u 24 GB por tarjeta si se hace offload.
- El drafter en si cabe en cualquier GPU consumer; lo que no cabe es el modelo objetivo en BF16.
- Opciones de despliegue declaradas: vLLM y SGLang, con etiquetas adicionales para `strata`. No se documentan recetas de llama.cpp u Ollama para este drafter.
- Latencia y throughput: no disponibles de forma absoluta; solo se publican metricas de aceptacion (EAL_T8 y EAL_T4) que deben trasladarse al rendimiento del servidor.
- Almacenamiento: el repo ocupa 2,4 GB; el autor recomienda NVMe local para reducir la carga del teacher de ~30 minutos a 20 segundos en 1.389 tensores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EAL_T8, T=1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Universal-Qwen4-35B-A3B-DFlash2 (Stage 1) | 395.158.784 | 4.096 (ventana de entrenamiento) | 3,0900 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-DFlash2-Agent (Dari AI) | no disponible | no disponible | 2,7995 | Apache 2.0 (heredada del autor) | Hugging Face |
| OceanZ | no disponible | no disponible | no disponible | no disponible | Dataset de 92,3 M tokens citado por el autor; rendimiento no disponible |
| Drafter de referencia del autor (24,7 M tokens, "Dari") | no disponible | no disponible | no disponible | no disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: sin un teacher Qwen4-35B-A3B que verifique, no produce respuestas utilizables.
- La evaluacion se apoya en 64 filas reservadas y, en el dominio de agentes, solo 11 filas por dominio con T=1; la varianza estadistica es alta y las conclusiones sobre dominios individuales deben tratarse con cautela.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, y el pipeline no esta definido en el Hub: no hay validacion independiente de terceros.
- Los idiomas soportados no estan declarados; el reparto linguistico depende enteramente del dataset de trazas del teacher.
- Riesgo de alucinacion estructural: el drafter propone tokens rapidamente y la calidad final depende del teacher; un desajuste entre cuantizaciones (Q4_0 empaquetado frente a BF16 entrenado) puede reducir la aceptacion.
- La carga del teacher FP8 (~60 GB) desde almacenamiento compartido tarda ~30 minutos; sin NVMe local el arranque es lento.
- Cambios de forma del batch afectan a las salidas FP8 (coseno 0,9947), por lo que el rendimiento puede variar al cambiar la configuracion de servicio.
- Aunque la licencia es Apache 2.0, las obligaciones sobre el modelo base y los datasets de trazas deben verificarse por separado antes de uso comercial.
- Existe una diferencia conocida de 11.594 bytes en `fc.weight` entre distintos empaquetadores Q8_0; los repositorios distribuidos usan ties to even para ese tensor.

## Enlaces

- Hugging Face: https://huggingface.co/KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de trazas: `shisuiki/Qwen4-35B-A3B-Traces` (referido en los metadatos; no se proporciono URL directa)
- Papers citados en los tags: arXiv:2604.18556, arXiv:2605.00649, arXiv:2611.00588, arXiv:2610.28355, arXiv:2611.10432 (sin URL completa en la informacion disponible)
- Evaluacion y datos de entrenamiento referidos en la model card: `eval/training.json`, asset `assets/05_dflash2_289_eval.png` (rutas relativas al repositorio, sin URL completa disponible)
