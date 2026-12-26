# antdigital-ai/LingDT-Decision-Fast-1.0

## Resumen
LingDT-Decision-Fast-1.0 es un modelo de decision discriminativo y no autorregresivo construido sobre el backbone inclusionAI/Ling-3.0-tiny y publicado por antdigital-ai (Ant Digital Technologies). En lugar de generar texto libre, resuelve cuatro tareas estructuradas —Noul (clasificacion), Choice (seleccion de opcion), Score (puntuacion) y Extract (extraccion de informacion)— mediante prediccion estructurada sobre una arquitectura de mezcla de expertos (bailing_moe_v3).

El modelo interesa ahora porque plantea una alternativa compacta (clase 4B segun su propia comparativa) frente a modelos de decision de 27B, con un promedio macro de 85,56 % en 15 benchmarks de opcion unica, por delante de SII-Decision-27B (84,58 %). El repo ocupa 15,8 GB y se distribuye en safetensors con codigo personalizado.

Su uso previsto es como componente de decision dentro de pipelines de agentes, enrutamiento de intenciones, clasificacion de texto y extraccion de campos estructurados en ingles y chino, con soporte declarado en el pipeline `feature-extraction` de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3, mixture-of-experts no autorregresivo (prediccion estructurada) |
| Parametros totales | no disponible (el recuento publicado no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles y chino (en, zh); los tags de la ficha solo declaran en |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento
LingDT-Decision-Fast-1.0 se construye por ajuste fino sobre inclusionAI/Ling-3.0-tiny y conserva el tipo de arquitectura `bailing_moe_v3`, es decir, un transformer de mezcla de expertos. La innovacion principal es el regimen de uso: no autorregresivo y orientado a predicciones estructuradas, de modo que el modelo emite directamente etiquetas, opciones, puntuaciones o slots en vez de decodificar una secuencia generada. Ese diseno elimina la necesidad de parsear salidas en produccion y reduce el coste por peticion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por refuerzo. Tampoco hay datos sobre tecnicas de decodificacion especulativa, atencion lineal o ventana de contexto efectiva. El respaldo documental es un informe tecnico en arXiv (2612.26357), cuyo contenido completo no esta incluido en la informacion proporcionada.

## Capacidades
- Decision de opcion unica (single-choice) evaluada en 15 benchmarks con 85,56 % de precision macro.
- Extraccion de informacion estructurada (slotting) con 66,65 % de puntuacion macro media en 10 benchmarks.
- Puntuacion (Score) y clasificacion (Noul/Choice) en prediccion estructurada, sin generacion libre de texto.
- Enrutamiento de agentes (`agent-routing`) y seleccion de herramientas o intenciones.
- Clasificacion de tipo y validacion semantica (benchmarks TypeSafe y Transfer-v4/v9).
- Clasificacion de intenciones en dominio bancario y de servicio al cliente (BANKING77, MASSIVE-en).
- Multilingue limitado a ingles y chino segun la model card.
- No se declaran capacidades de vision, audio, tool calling generativo ni modo de razonamiento con etiquetas think.

## Casos de uso
- Enrutamiento de intenciones en agentes: el modelo elige entre un conjunto discreto de rutas, herramientas o subagentes a partir del turno del usuario. Su regimen no autorregresivo devuelve la etiqueta directamente, lo que simplifica el control de flujo del orquestador.
- Extraccion de campos estructurados en documentos: para facturas, formularios o correos, extrae slots concretos (fecha, importe, entidad) sin generar texto intermedio; encaja en pipelines que esperan JSON o registros tipados.
- Clasificacion de tickets y peticiones de soporte: el 93,90 % en BANKING77 indica buena forma en categorizacion de intenciones en el dominio de banca y atencion al cliente, donde se puede desplegar para triaje previo a un LLM generativo.
- Filtrado y validacion en pipelines de datos: con 84,31 % en TypeSafe-102, puede usarse como discriminador para rechazar o aceptar titulares o pares semantica y tipologicamente validos antes de entrenar modelos mayores.
- Moderacion y seleccion de respuesta candidata: la tarea Choice permite puntuar varias respuestas generadas por otro modelo y escoger la mejor sin una segunda generacion completa, reduciendo latencia y coste respecto a un LLM generativo.
- Evaluacion de calidad y benchmarking interno: la tarea de puntuacion (Score) sirve para asignar notas a pares pregunta-respuesta en pipelines de RLHF o cura de datasets, con 85,50 % y 85,52 % en Decision-v7-test y Decision-v7-dev.
- Clasificacion multilingue ingles-chino: para sistemas que atienden a usuarios de ambos mercados, el modelo cubre enrutamiento y extraccion en las dos lenguas declaradas; no cubre otros idiomas.

## Benchmarks y rendimiento
Resultados publicados en la model card. Promedio macro de opcion unica sobre 15 benchmarks: 85,56 %.

| Benchmark | LingDT-Decision-Fast-1.0 | SII-Decision-27B | Jev 1.13.0 | start-lux-4b | d3-mini-4B | H2O-4B | OpenJev-27B | Kev-9B | SII-Decision-4B | NeoHorse-4B | OpenJev-9B |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SemIf-144 | 93,75 | 97,92 | 96,53 | 93,75 | 94,44 | 93,75 | 98,61 | 91,67 | 90,28 | 88,19 | 95,83 |
| Scienthoon-pooled | 79,61 | 76,75 | 75,03 | 74,91 | 78,92 | 75,83 | 74,34 | 76,40 | 74,57 | 72,05 | 79,84 |
| WANLI-256 | 71,48 | 76,17 | 75,39 | 74,22 | 74,22 | 74,22 | 78,91 | 69,53 | 69,53 | 73,44 | 70,70 |
| TypeSafe-102 | 84,31 | 88,24 | 88,24 | 87,25 | 83,33 | 81,37 | 87,25 | 70,59 | 87,25 | 62,75 | 85,29 |
| JevBench-231 | 94,81 | 87,45 | 86,15 | 87,88 | 81,82 | 87,45 | 87,45 | 76,19 | 80,09 | 75,32 | 76,19 |
| BANKING77-3080 | 93,90 | 80,45 | 80,65 | 89,03 | 92,40 | 91,04 | 76,14 | 86,14 | 74,06 | 84,87 | 70,06 |
| Transfer-v9-dev | 83,56 | 80,59 | 85,47 | 79,92 | 80,21 | 77,72 | 77,92 | 77,06 | 72,47 | 75,53 | 72,18 |
| Decision-v7-dev | 85,52 | 84,97 | 84,73 | 86,47 | 84,26 | 84,41 | 83,07 | 87,58 | 80,85 | 86,23 | 78,64 |
| Decision-v7-test | 85,50 | 84,00 | 83,17 | 87,00 | 83,08 | 82,33 | 81,92 | 87,25 | 80,83 | 86,42 | 77,00 |
| Transfer-v4-dev | 83,84 | 83,38 | 85,82 | 84,60 | 85,98 | 82,32 | 85,06 | 81,25 | 78,05 | 81,40 | 77,90 |
| Transfer-v4-test | 87,35 | 87,96 | 87,50 | 87,96 | 86,28 | 84,30 | 87,20 | 83,69 | 81,10 | 84,60 | 81,10 |
| MASSIVE-en | 87,14 | 87,43 | 86,86 | 88,29 | 88,57 | 88,57 | 86,86 | 84,86 | 86,57 | 85,71 | 86,86 |
| Nimble-282 | 89,36 | 93,97 | 92,20 | 79,79 | 88,65 | 83,69 | 94,33 | 78,01 | 76,24 | 87,94 | 80,50 |
| JEVal | 98,67 | 79,58 | 79,56 | 76,46 | 76,67 | 72,20 | 63,09 | 70,47 | 72,48 | 55,25 | 59,22 |
| OpenDecision | 64,53 | 79,87 | 79,66 | 78,81 | 76,71 | 78,58 | 71,03 | 56,59 | 65,37 | 66,87 | 62,65 |
| **Media macro** | **85,56** | **84,58** | **84,46** | **83,76** | **83,70** | **82,52** | **82,21** | **78,49** | **77,98** | **77,77** | **76,93** |

Extraccion de informacion (10 benchmarks, comparativa de 9 modelos): media macro de 66,65 %, primera posicion segun la model card. No se incluyen las tablas desglosadas de esos 10 benchmarks en la informacion disponible. No hay datos publicados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware
- Tamano del repositorio: 15,8 GB en safetensors. El recuento de parametros no esta verificado, por lo que no se puede derivar el tamano exacto a partir de los pesos.
- La model card no publica VRAM recomendada. Como referencia orientativa de orden de magnitud, un repo de 15,8 GB en bf16 suele implicar un requisito de memoria en torno a 16-20 GB para inferencia con precision nativa; no hay datos verificados que confirmen esta cifra.
- La comparativa de la propia model card situa al modelo en la clase 4B ("highest-scoring 4B-class baseline"), pero no consta confirmacion oficial del numero de parametros.
- GPU compatibles: no disponible. No se publican pruebas con A100, H100 ni tarjetas de consumo (RTX 4090, 3090, etc.).
- Opciones de despliegue: transformers (libreria declarada, con `custom_code` y, por tanto, `trust_remote_code=True`). No se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni SGLang; el tipo de arquitectura `bailing_moe_v3` no esta atestiguado en esos motores.
- Dispositivos alternativos: no disponible. No se declaran variantes cuantizadas ni formatos GGUF para CPU.
- Latencia y throughput: no disponibles. La model card esgrime la velocidad como rasgo diferencial ("Fast") pero no publica cifras de tok/s ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | Media macro opcion unica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0 | no disponible (clase 4B) | no autorregresivo, MoE | 85,56 % (15 benchmarks) | no disponible | Hugging Face, ModelScope, OpenRouter (endpoint gratuito) |
| SII-Decision-27B | 27B | modelo de decision | 84,58 % | no disponible | disponible como benchmark de referencia |
| Jev 1.13.0 | no disponible | modelo de decision | 84,46 % | no disponible | disponible como benchmark de referencia |
| start-lux-4b | 4B | modelo de decision | 83,76 % | no disponible | disponible como benchmark de referencia |

En extraccion de informacion, LingDT-Decision-Fast-1.0 obtiene 66,65 % de media macro sobre 9 modelos evaluados, primera posicion segun la model card. No hay datos detallados de los 10 benchmarks de extraccion para construir una comparativa completa. Los modelos de la tabla anterior son los empleados por el autor como baselines; la informacion disponible no incluye sus fichas, entrenamientos ni licencias.

## Limitaciones y advertencias
- Licencia no disponible: no se puede asumir permiso de uso comercial sin consultar al autor. Es un bloqueo directo para cualquier despliegue en produccion.
- Cobertura de benchmarks desigual: destaca en JEVal (98,67), JevBench (94,81) y BANKING77 (93,90), pero cae a 64,53 en OpenDecision, donde casi todos los baselines la superan (SII-Decision-27B obtiene 79,87). Tambien queda por debajo de varios baselines en WANLI-256, TypeSafe-102 y Nimble-282. El promedio macro puede enmascarar debilidad en estas tareas.
- No autorregresivo por diseno: no sirve para generacion de texto libre, dialogos abiertos ni tareas que requieran razonamiento en cadena; el modelo devuelve etiquetas o slots, no cadenas.
- Extraccion con margen limitado: 66,65 % de media macro deja un espacio considerable de error en produccion; conviene combinarlo con validacion posterior o con un modelo generativo en tareas de alto riesgo.
- Idiomas: la model card declara en y zh, pero los tags del repo solo indican en. No hay evaluacion en castellano ni en otras lenguas.
- Contexto y parametros sin documentar: la ausencia de longitud de contexto publicada impide garantizar el tratamiento de entradas largas.
- Requiere `trust_remote_code` con arquitectura personalizada (`bailing_moe_v3`): introduce riesgo de cadena de suministro y complica la exportacion a motores de inferencia estandar.
- Sesgos y riesgo de alucinacion: no hay informes de evaluacion de sesgo ni datos sobre calibracion. Al ser un modelo discriminativo, la alucinacion textual no aplica, pero si puede asignar etiquetas erroneas con confianza.
- Recuento de parametros no verificado: el autor advierte explicitamente de que el conteo es no verificado y no debe inferirse el tamano a partir de los pesos.
- No hay evidencia publica de soporte para tool calling generativo, ni de cuantizacion, ni de despliegue con vLLM/llama.cpp; cualquier uso en produccion requeriria validacion propia.

## Enlaces
- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope: https://www.modelscope.cn/models/antdigital/LingDT-Decision-Fast-1.0
- OpenRouter (endpoint gratuito): https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
- Informe tecnico en arXiv: https://arxiv.org/abs/2612.26357
