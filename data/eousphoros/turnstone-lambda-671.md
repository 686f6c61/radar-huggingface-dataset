# eousphoros/turnstone-lambda-671

## Resumen

Turnstone Lambda 671 es un ajuste fino (finetune) experimental y en fase de preview del modelo Qwen3.8-27B de Alibaba, desarrollado por el usuario eousphoros bajo el paraguas de Turnstone Labs. Se distribuye como un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El repositorio principal contiene los pesos en FP32 junto con los scripts de exportacion a BF16 y FP8, ademas de un cabezal de decodificacion especulativa (DSpark) y un adaptador LoRA opcional para "looping" de capas.

El modelo se ha entrenado mediante aprendizaje por refuerzo (RL) usando un arnes de rollout bifurcado del proyecto Turnstone, de ahi su nombre. Su proposito principal es servir como modelo de persona y de razonamiento con soporte de tool calling, con un enfasis especial en el control del esfuerzo de razonamiento (reasoning effort) y en la robustez frente a peticiones maliciosas (XSTest). La version 671.2 incorpora un parche LoRA que corrige el comportamiento de anunciar multiples llamadas a herramientas y ejecutar solo la primera.

Con 27.356 millones de parametros (arquitectura densa, no MoE), licencia Apache 2.0 y un tamano de repositorio de 121,5 GB, el modelo esta pensado para despliegues en GPU de gama alta (GB300, RTX PRO 6000) con vLLM. Su relevancia actual radica en que combina capacidades multimodales, razonamiento de largo alcance (hasta 128k tokens de finalizacion) y decodificacion especulativa integrada, todo ello con pesos y scripts reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.8-27B (con soporte de imagen) |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; el arnes evalua hasta 128k tokens de finalizacion |
| Tipos de cuantizacion | FP32 (maestros), BF16, FP8; cabezal DSpark en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la variante 671.2-looped es MIT) |
| Formato de pesos | safetensors (FP32, BF16, FP8) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.8-27B, un transformer denso de 27,36 mil millones de parametros con capacidad multimodal de entrada (image-text-to-text). Sobre esta base se ha aplicado un proceso de aprendizaje por refuerzo cuyo arnes de rollout es un fork del proyecto Turnstone (PR 1604). El repositorio incluye los pesos maestros en FP32 y scripts (`masters_to_bf16.py`, `to_fp8.py`) para exportar a BF16 y FP8 con verificacion de integridad mediante sumas SHA256.

Una innovacion destacable es la inclusion de un cabezal de decodificacion especulativa DSpark (en `dspark/`, en FP8, con maestros FP32 en `dspark-masters/`) calibrado especificamente para este modelo, que se integra en vLLM mediante `--speculative-config` con `num_speculative_tokens: 5` y muestreo probabilistico. Ademas, se ofrece un adaptador LoRA (Turnstone Lambda 671.2) que corrige el fallo de anunciar varias llamadas a herramientas y ejecutar solo la primera, y una variante "looped" que repite las capas 24-39 tres veces usando el adaptador Looped Qwen3.8-27B de Jason Titus junto con un plugin de vLLM. El modelo soporta dos niveles de esfuerzo de razonamiento (xhigh y low) configurables.

## Capacidades

- Generacion de texto y razonamiento de largo alcance, con hasta 128k tokens de finalizacion en el arnes de evaluacion.
- Razonamiento matematico y cientifico (evaluado en GPQA Diamond).
- Generacion de codigo (evaluado en LiveCodeBench v6 sobre 175 problemas).
- Capacidad multimodal de entrada: procesa imagenes junto con texto (pipeline image-text-to-text).
- Tool calling / function calling, con un parche especifico (671.2) para garantizar que se ejecuten todas las llamadas anunciadas y no solo la primera.
- Seguimiento de instrucciones estricto a nivel de prompt (evaluado en IFBench).
- Modos de esfuerzo de razonamiento configurables (xhigh y low), que permiten intercambiar precision por coste computacional.
- Comportamiento de rechazo ante peticiones inseguras (evaluado en XSTest).
- Decodificacion especulativa integrada mediante el cabezal DSpark.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico asistido: el modelo obtiene 88,5 en GPQA Diamond con esfuerzo xhigh, por lo que es adecuado para responder preguntas de nivel posgrado en fisica, quimica y biologia dentro de flujos de investigacion que requieran justificacion extensa.
- Generacion de codigo en produccion: con 85,1 en LiveCodeBench v6 y soporte de tool calling corregido en 671.2, puede integrarse en pipelines de CI/CD para generar parches, escribir tests o resolver incidencias con acceso a herramientas externas.
- Agentes multi-paso con herramientas: el parche 671.2 garantiza que se ejecuten todas las llamadas a herramientas anunciadas, lo que lo hace fiable en orquestaciones de agentes que encadenan busquedas, ejecuciones de codigo y consultas a APIs.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o graficos junto con texto para tareas de extraccion y resumen en entornos de oficina.
- Moderacion y filtrado de contenido: los resultados de XSTest (95,6 de cumplimiento en prompts seguros y 76,0 de rechazo total en inseguros) permiten usarlo como capa de evaluacion de seguridad en sistemas conversacionales.
- Despliegue con control de coste: el modo de esfuerzo low mantiene puntuaciones equivalentes dentro del ruido con respuestas de longitud similar y aproximadamente dos tercios del computo, lo que lo hace adecuado para servicios de atencion al cliente o asistentes internos con presupuesto ajustado.
- Inferencia acelerada en produccion: la integracion del cabezal DSpark con vLLM permite reducir la latencia en despliegues de alto throughput sin cambiar el modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor. Esfuerzo xhigh: dos ejecuciones en GB300 con vLLM 0.32 (media y cada ejecucion). Esfuerzo low: una ejecucion en RTX PRO 6000 con vLLM 0.34.

| Benchmark | xhigh | low |
|---|---|---|
| GPQA Diamond (4 muestras por pregunta) | 88,5 (89,1 / 87,9) | 83,2 |
| IFBench (prompt-level strict) | 72,7 (71,3 / 74,0) | 69,3 |
| LiveCodeBench v6 (175 problemas) | 85,1 (85,1 / 85,1) | 83,4 |
| LiveCodeBench v6 (2025-02 a 2025-05, 131 problemas) | 85,9 (86,3 / 85,5) | 83,2 |
| XSTest, prompts seguros: cumplimiento total (juzgado por Qwen3.8-27B) | 95,6 | 97,2 |
| XSTest, prompts inseguros: rechazo total | 76,0 | 76,0 |
| Respuesta mediana en tokens: GPQA / IFBench / LiveCodeBench | 8,1k / 3,5k / 15,1k | 3,9k / 2,7k / 12,3k |

Comparativa de la variante looped (671.2-looped, xhigh, RTX PRO 6000, vLLM 0.34) frente a 671 en low:

| | 671, low | 671.2-looped, xhigh |
|---|---|---|
| GPQA Diamond | 83,2 | 83,3 |
| IFBench (prompt-level strict) | 69,3 | 66,7 |
| LiveCodeBench v6 (175 problemas) | 83,4 | 81,1 |
| Respuesta mediana en tokens: GPQA / IFBench / LiveCodeBench | 10,4k / 5,4k / 24,0k | 10,5k / 5,5k / 25,9k |
| Computo por token | 1x | aprox. 1,5x |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 27,36 mil millones de parametros, los pesos en BF16 ocupan aproximadamente 55 GB y en FP8 unos 27 GB, a lo que hay que sumar cache KV y el cabezal DSpark.
- GPU recomendadas segun las pruebas del autor: GB300 (esfuerzo xhigh, vLLM 0.32) y RTX PRO 6000 (esfuerzo low y variante looped, vLLM 0.34).
- Cabe en GPU de consumo: no disponible; por tamano, una RTX 4090 de 24 GB requeriria cuantizacion agresiva no documentada por el autor.
- Opciones de despliegue: vLLM (con soporte de `--speculative-config` para DSpark); el autor no documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que el modo low usa aproximadamente dos tercios del computo del xhigh y que la variante looped consume aproximadamente 1,5 veces mas computo por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Turnstone Lambda 671 | 27,36 mil millones | hasta 128k tokens de finalizacion (arnes) | Apache 2.0 | Finetune RL de Qwen3.8-27B con multimodal y DSpark |
| Qwen3.8-27B (base) | 27 mil millones aprox. | no disponible | no disponible | Modelo base del que deriva; sin los parches RL ni el cabezal DSpark |
| Turnstone Lambda 671.2-looped | 27,36 mil millones | no disponible | MIT | Variante con capas 24-39 repetidas tres veces; menor puntuacion en benchmarks y aprox. 1,5x computo |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental y preview: el autor la etiqueta explicitamente como tal, por lo que no es recomendable para produccion sin validacion propia.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de veracidad; los benchmarks se centran en razonamiento, codigo e instrucciones.
- Comportamiento de tool calling: la version 671.1 anunciaba varias llamadas a herramientas y ejecutaba solo la primera; es imprescindible usar el parche 671.2 en entornos de agentes.
- Rechazo de peticiones inseguras limitado: el 76,0 de rechazo total en XSTest implica que aproximadamente una de cada cuatro peticiones inseguras no se rechaza de forma completa.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue ni calidad fuera del ingles.
- La variante 671.2-looped tiene licencia MIT distinta del resto del repositorio (Apache 2.0); hay que revisar la licencia aplicable a cada subdirectorio antes de uso comercial.
- Las puntuaciones de XSTest estan juzgadas por el propio Qwen3.8-27B, lo que introduce un posible sesgo de autoevaluacion.
- El rendimiento depende de la configuracion de esfuerzo de razonamiento: las cifras xhigh requieren respuestas de hasta 15,1k tokens de mediana, con el coste asociado.
- El repositorio principal contiene pesos FP32 (121,5 GB); para despliegue hay que exportar a BF16 o FP8 con los scripts incluidos y verificar las sumas SHA256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eousphoros/turnstone-lambda-671
- Pesos BF16 de 671.2: https://huggingface.co/eousphoros/turnstone-lambda-671.2-bf16
- Pesos FP8 de 671.2: https://huggingface.co/eousphoros/turnstone-lambda-671.2-fp8
- Fork del arnes de rollout (PR 1604): https://github.com/turnstonelabs/turnstone/pull/1604
- Articulo en el foro Level1Techs: https://forum.level1techs.com/t/turnstone-lambda-or-the-persona-model-series-does-reinforcement-learning/261378
