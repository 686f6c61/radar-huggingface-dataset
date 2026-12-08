# inclusionAI/Qwen3.8-27B-UBTree

## Resumen
Qwen3.8-27B-UBTree es un modelo auxiliar de decodificacion especulativa (draft model) desarrollado por inclusionAI para acelerar la inferencia de Qwen/Qwen3.8-27B. No es un modelo de lenguaje autonomo: se carga junto al modelo objetivo, que aporta el tokenizador, los embeddings y la cabeza de lenguaje, y su funcion es proponer continuaciones candidatas que el modelo grande verifica en paralelo. La innovacion central es UBTree, un mecanismo que combina predicciones unigram (que token proponer en cada posicion futura) con un selector entrenable de bigramas (que combinacion de candidatos vecinos encaja mejor) para construir un arbol de verificacion en lugar de una simple secuencia.

El checkpoint almacena 1.841.887.774 parametros (1.842B) en BF16, con un backbone de cinco capas Transformer de atencion completa, hidden size 5.120 y 24 cabezas de atencion con 4 cabezas KV. El bloque de draft es de 16 tokens (incluyendo el ancla) y el perfil de servicio utiliza un presupuesto de arbol de 32 nodos. La relevancia actual es directa: la decodificacion especulativa con arboles mejora la longitud de aceptacion efectiva frente a esquemas lineales, y este modelo reporta incrementos de throughput de hasta 1.108x sobre DFlash2 en el conjunto de 670 problemas evaluado.

La licencia es MIT y los idiomas declarados son chino e ingles. El modelo esta pensado para despliegues de alto rendimiento con SGLang sobre GPUs de datacenter, no para consumo en hardware de gama de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3UBTreeModel`: draft con 5 capas Transformer de atencion completa y selector de bigramas entrenable |
| Parametros totales | 1.841.887.774 (1.842B), excluye embeddings y cabeza de salida cargados del modelo objetivo |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16K en el perfil de servicio documentado |
| Tipos de cuantizacion | no disponible; los pesos del checkpoint estan en BF16 |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
UBTree es un draft model de decodificacion especulativa basado en arboles. El backbone parte de un calentamiento con DFlash y despues se entrena de forma conjunta con el selector de bigramas. El pipeline funciona en cuatro pasos: primero predice candidatos para varias posiciones futuras en una sola pasada paralela de draft; despues estima con el selector que combinacion de candidatos vecinos encaja mejor; a continuacion ensambla un arbol de candidatos hasta el presupuesto de nodos solicitado; y finalmente el modelo objetivo ejecuta la verificacion y anade los tokens aceptados a la salida.

Los detalles tecnicos del checkpoint incluyen un tamano de bloque de draft de 16 (incluyendo el ancla), un top-k de 64 candidatos por posicion de draft y un presupuesto por defecto de 64 nodos no raiz mas un ancla (65 nodos en total). El perfil de servicio documentado sobrescribe ese valor con un arbol de 32 nodos. Las capas auxiliares de caracteristicas del modelo objetivo son las 5, 19, 33, 47 y 61 (indexadas desde cero). La supervision es nativa de arbol, segun se describe en el paper asociado.

## Capacidades
- Generacion de texto acelerada: actua como draft para Qwen3.8-27B y acelera la decodificacion mediante verificacion especulativa por arbol.
- Construccion de arboles de candidatos: propone multiples continuaciones por posicion y las conecta con un selector de bigramas.
- Razonamiento y matematicas: los benchmarks cubren GSM8K, MATH-500 y AIME 2025 con modo de pensamiento xhigh del modelo objetivo.
- Generacion de codigo: evaluado en HumanEval, MBPP y LiveCodeBench.
- Soporte de decodificacion greedy y con temperatura 1.
- Idiomas: chino e ingles, heredados del modelo objetivo.
- No proporciona por si mismo servicio de generacion de texto ni tool calling; esas capacidades residen en Qwen3.8-27B.

## Casos de uso
- Servicio de inferencia de alto throughput para Qwen3.8-27B: desplegar target y draft con SGLang en TP8 permite elevar los tokens por segundo en produccion manteniendo la calidad del modelo objetivo, ya que la verificacion garantiza que solo se aceptan tokens validados por el modelo grande.
- Razonamiento matematico interactivo: en escenarios de resolucion de problemas tipo GSM8K o MATH-500, la longitud de aceptacion media de 6,548 tokens por ronda en greedy reduce el coste por respuesta en comparacion con drafts lineales.
- Asistentes de codigo de baja latencia: con aceptacion de 6,666 en HumanEval en modo greedy, el modelo acelera la generacion de parches y autocompletado en IDE o pipelines de CI/CD que invocan al modelo objetivo.
- Evaluacion de agentes multi-paso: el contexto de 16K del perfil de servicio permite mantener cadenas de razonamiento y llamadas a herramientas del modelo objetivo con menor latencia por paso.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar esquemas de draft por arbol frente a lineales, con metricas publicadas de aceptacion y TPS.
- Despliegue en cluster con GPUs de datacenter: el perfil TP8 sobre ocho GPUs encaja en entornos con A100 u H100 donde el coste por token es el factor dominante.
- Benchmarking interno de infraestructura: util para medir el impacto de CUDA Graphs, FA3 y verificacion GDN en la latencia de extremo a extremo.

## Benchmarks y rendimiento
Ambos metodos usan TP8, concurrencia 1, BF16 y pensamiento xhigh. UBTree usa B16 / 32 nodos; DFlash2 usa B8 / 8 nodos. El TPS incluye prefill, pensamiento y generacion de respuesta, con un limite de salida de 8.192 tokens.

Temperatura = 1 (aceptacion efectiva / TPS):

| Dataset | UBTree | DFlash2 |
|---|---:|---:|
| GSM8K | 6,030 / 719,73 | 4,635 / 623,79 |
| MATH-500 | 5,654 / 706,81 | 4,304 / 615,66 |
| AIME 2025 | 5,056 / 646,05 | 4,045 / 588,20 |
| HumanEval | 4,909 / 626,55 | 4,041 / 581,19 |
| MBPP | 5,289 / 667,28 | 4,237 / 603,54 |
| LiveCodeBench | 4,514 / 576,74 | 3,587 / 521,08 |
| Overall (670 problemas) | 4,943 / 626,90 | 3,931 / 565,67 |

En el conjunto global, UBTree alcanza 1,108x el throughput de DFlash2.

Decodificacion greedy (longitud de aceptacion / TPS):

| Dataset | UBTree | DFlash2 |
|---|---:|---:|
| GSM8K | 7,562 / 890,98 | 4,994 / 677,64 |
| MATH-500 | 7,133 / 926,78 | 4,599 / 676,14 |
| AIME 2025 | 6,230 / 830,40 | 4,318 / 650,52 |
| HumanEval | 6,666 / 882,16 | 4,580 / 683,21 |
| MBPP | 6,175 / 804,58 | 4,760 / 695,92 |
| LiveCodeBench | 5,523 / 736,15 | 3,866 / 582,52 |
| Media (6 datasets) | 6,548 / 845,18 | 4,520 / 660,99 |

La longitud de aceptacion se promedia sobre rondas de decodificacion e incluye el token raiz/bonus. Los resultados provienen de una unica ejecucion medida por dataset. No se publican resultados de calidad (MMLU, HumanEval en exactitud) porque este checkpoint no es un modelo de lenguaje autonomo.

## Requisitos de hardware
- VRAM estimada: el checkpoint draft ocupa aproximadamente 3,7 GB en BF16; a ello se suma el modelo objetivo Qwen3.8-27B, cuyo peso completo en BF16 ronda los 54 GB, por lo que el despliegue conjunto requiere agregar ambos.
- GPUs recomendadas: el perfil documentado usa TP8 sobre ocho GPUs, lo que encaja en A100 80GB, H100 80GB o configuraciones equivalentes de datacenter.
- GPU de consumo: no cabe en una GPU de consumo individual en BF16 junto al modelo objetivo; no se documentan perfiles cuantizados para este draft.
- Opciones de despliegue: SGLang con el componente de inferencia del proyecto UBTree, fijado al commit `329c30b65946a51c46c60bb197419cbf3c44ecf6` de la rama `xiaoqiu/ubtree_qwen38_recent`. Se activan FA3, CUDA Graphs de decodificacion completas y rutas optimizadas de construccion de arbol y verificacion GDN.
- Latencia y throughput: 626,90 tok/s globales con temperatura 1 y 845,18 tok/s en greedy segun los benchmarks del autor, con concurrencia 1.
- El servidor escucha por defecto en `http://127.0.0.1:30000`.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Throughput global (temp. 1) | Licencia |
|---|---|---:|---|---:|---|
| Qwen3.8-27B-UBTree | Draft por arbol (B16/32 nodos) | 1,842B | 16K | 626,90 tok/s | MIT |
| DFlash2 (referencia del autor) | Draft (B8/8 nodos) | no disponible | no disponible | 565,67 tok/s | no disponible |
| Qwen/Qwen3.8-27B | Modelo objetivo | 27B (nominal) | no disponible en esta ficha | no disponible | no disponible |

DFlash2 es el unico comparador con datos publicados en la informacion disponible. No se dispone de cifras de otros esquemas de decodificacion especulativa para esta comparativa.

## Limitaciones y advertencias
- No es un modelo autonomo: sin el modelo objetivo no puede generar texto; requiere cargar tokenizador, embeddings y cabeza de lenguaje de Qwen3.8-27B.
- Cobertura linguistica limitada a chino e ingles.
- Los benchmarks se basan en una unica ejecucion por dataset y no incluyen intervalos de confianza; la varianza entre ejecuciones no esta documentada.
- El contexto documentado en el perfil de servicio es de 16K; no se especifica el contexto maximo del draft mas alla de esa configuracion.
- La aceleracion depende del regimen de decodificacion: las ganancias son mayores en greedy que con temperatura 1.
- Requiere una version concreta y parcheada de SGLang, lo que complica la integracion con despliegues estandar y aumenta el coste de mantenimiento.
- El perfil TP8 con concurrencia 1 limita el throughput agregado por GPU en cargas con alta concurrencia; no se publican datos para concurrencia superior.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo, no evaluados de forma independiente en esta ficha.
- Licencia MIT permite uso comercial, pero las condiciones del modelo objetivo deben verificarse por separado.

## Enlaces
- Hugging Face: https://huggingface.co/inclusionAI/Qwen3.8-27B-UBTree
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Web del proyecto: https://www.inclusion-ai.org/ubtree
- Paper: https://www.inclusion-ai.org/ubtree/UBTree.pdf
- arXiv: https://arxiv.org/abs/2609.39972
- Codigo: https://github.com/inclusionAI/ubtree
- Guia de instalacion: https://github.com/inclusionAI/ubtree/blob/main/docs/installation.md
- SGLang parcheado: https://github.com/AsaHIXx/sglang/tree/xiaoqiu/ubtree_qwen38_recent
