# Mincofficial/Minico-M2-1.7B

## Resumen

Minico M2 (1.7B) es un modelo de razonamiento de 1.700 millones de parametros desarrollado por Mincofficial, obtenido mediante fine-tuning del modelo LFM3-1.7B de Liquid AI. Su propuesta central es un control explicito del esfuerzo de razonamiento: el usuario elige entre tres niveles (`low`, `high` y `max`) que determinan cuanto "piensa" el modelo antes de responder, con `high` como valor por defecto. Esta funcionalidad se implementa mediante un prompt de esfuerzo de una linea que se inyecta en la plantilla de chat, y el ajuste fino del modelo se ha orientado a explotar esa senal.

El modelo se presenta con un enfoque poco habitual de honestidad estadistica: la propia model card reconoce que la mejora media de 2 puntos (75,4 frente a 73,4 sobre 8 benchmarks) cae dentro del margen de error (IC 95% de −0,3 a +4,3), por lo que M2 debe considerarse en paridad con su modelo base y no demostrablemente superior. La ventaja mas solida es la eficiencia: reduce un 22% los tokens por respuesta, aunque el autor atribuye 15 de esos 22 puntos al prompt de esfuerzo y solo el resto al entrenamiento.

La relevancia actual de M2 reside en su tamano reducido (1,7B parametros, 3,5 GB en safetensors) combinado con capacidades de razonamiento y un control de coste computacional por consulta. La licencia LFM1.0, heredada de Liquid AI, condiciona su uso comercial, y el modelo no cuenta aun con traccion en la comunidad (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer fine-tuneado sobre LiquidAI/LFM3-1.7B (tag `lfm3`, requiere `custom_code`) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (los benchmarks permiten respuestas de hasta 32k tokens, pero no se especifica la ventana de contexto del modelo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | LFM1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

M2 parte de la arquitectura LFM3-1.7B de Liquid AI, por lo que hereda su diseno de transformer (el tag `lfm3` y la necesidad de `custom_code` indican que la implementacion no es la estandar de `transformers` y requiere cargar codigo especifico del modelo base). Sobre esa base, Mincofficial aplica un fine-tuning orientado a razonamiento con refuerzo (RL) sobre tareas de seguimiento de instrucciones y razonamiento matematico, de codigo y cientifico. La model card indica explicitamente que los datos de RL incluyeron tareas de instruction-following en formatos similares a IFEval e IFBench, sin usar preguntas de test.

La innovacion tecnica principal no es arquitectonica sino de control de inferencia: un prompt de esfuerzo de una linea que se antepone a la consulta y que el modelo ha aprendido a interpretar como senal de profundidad de razonamiento. El autor documenta que este prompt, aplicado al propio LFM3-1.7B sin fine-tuning, reproduce aproximadamente la misma puntuacion que M2 (75,5 frente a 75,4) y explica 15 de los 22 puntos de ahorro de tokens, lo que sugiere que buena parte del beneficio es atribuible al formato de prompt mas que al entrenamiento. El modelo se publica con el adaptador ya fusionado en los pesos, y la configuracion por defecto anade `min_p 0.05`, un parametro que no se uso durante la evaluacion.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo "thinking" controlable en tres niveles de esfuerzo (`low`, `high`, `max`).
- Razonamiento matematico: 95,8 en MATH-500 y 70,8 en AIME 2025-2026 con esfuerzo `high`.
- Generacion y razonamiento sobre codigo: 95,2 en HumanEval+ y 52,9 en LiveCodeBench.
- Razonamiento cientifico de nivel avanzado: 66,7 en GPQA Diamond.
- Seguimiento de instrucciones: 96,0 en IFEval y 65,0 en IFBench.
- Conocimiento general: 60,3 en MMLU-Pro.
- Capacidad de ajustar la longitud de respuesta a un presupuesto de tokens, con degradacion gradual documentada por el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y tareas de navegador: el autor reporta pruebas internas en un navegador de texto simulado (82/100 frente a 74/100 de LFM3-1.7B), sin significacion estadistica declarada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Razonamiento matematico asistido en entornos educativos: el modelo resuelve problemas de competicion (AIME, MATH-500) con un 95,8 en MATH-500, adecuado para tutoria automatica de matematicas de nivel avanzado donde se requiere mostrar el razonamiento paso a paso.
- Generacion de codigo en pipelines de desarrollo: con 95,2 en HumanEval+ y capacidad de razonamiento sobre problemas de programacion competitiva (LiveCodeBench), puede integrarse como asistente de codigo en entornos de integracion continua para generar tests o parchear funciones, siempre con revision humana.
- Atencion al cliente con control de coste: el nivel de esfuerzo `low` reduce los tokens por respuesta a 2.957 de media, lo que permite desplegar conversaciones multi-turno a bajo coste cuando la consulta no requiere razonamiento profundo.
- Clasificacion y respuesta a preguntas cientificas: con 66,7 en GPQA Diamond, es util para tareas de filtrado o respuesta preliminar en dominios de fisica, quimica y biologia, derivando los casos dudosos a un modelo mayor.
- Evaluacion de instrucciones y formato: con 96,0 en IFEval, sirve para tareas de transformacion de texto que deben respetar restricciones estrictas de formato (JSON, plantillas, listas), donde el cumplimiento literal es critico.
- Prototipado en hardware de consumo: sus 1,7B parametros permiten ejecutarlo en una unica GPU de consumo para pruebas de concepto de razonamiento con presupuesto de tokens, antes de escalar a modelos mayores.
- Agentes de navegacion simples: el autor reporta resultados prometedores en tareas de navegador de texto simulado, lo que lo hace candidato para agentes ligeros de extraccion o navegacion en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor: 591 preguntas de test sobre 8 benchmarks, 2 intentos por pregunta, temperatura 0,6, top_p 0,95, respuestas de hasta 32k tokens (16k para IFEval, IFBench, MMLU-Pro y HumanEval+). Cada benchmark pondera igual en la media.

| Benchmark (preguntas) | M2 high | LFM3-1.7B | Diferencia (IC 95%) | M2 low | M2 max |
|---|---|---|---|---|---|
| AIME 2025-2026 (60) | 70,8 | 68,3 | +2,5 (−5,8 a +10,8) | 53,3 | 70,0 |
| GPQA Diamond (99) | 66,7 | 62,6 | +4,0 (−2,0 a +10,1) | 55,1 | 65,2 |
| HumanEval+ (21) | 95,2 | 92,9 | +2,4 (0,0 a +7,1) | 92,9 | 95,2 |
| IFBench (50) | 65,0 | 60,0 | +5,0 (−6,0 a +16,0) | 54,0 | 67,0 |
| IFEval (100) | 96,0 | 93,5 | +2,5 (−0,5 a +6,0) | 90,5 | 94,5 |
| LiveCodeBench (51) | 52,9 | 48,0 | +4,9 (−1,0 a +11,8) | 43,1 | 50,0 |
| MATH-500 (60) | 95,8 | 97,5 | −1,7 (−6,7 a +2,5) | 93,3 | 99,2 |
| MMLU-Pro (150) | 60,3 | 64,0 | −3,7 (−8,3 a +1,0) | 58,3 | 65,3 |
| **Media** | **75,4** | **73,4** | **+2,0** (−0,3 a +4,3) | 67,6 | 75,8 |
| Tokens por respuesta | 6.787 | 8.683 | −22% (0,782x) | 2.957 | 7.949 |
| Respuestas truncadas | 4,5% | 11,2% | | 1,5% | 5,5% |

Rendimiento bajo presupuesto de tokens (respuestas mas largas que el presupuesto cuentan como incorrectas):

| Presupuesto por respuesta | 1k | 2k | 4k | 8k | 16k |
|---|---|---|---|---|---|
| M2 high | 16,1 | 32,4 | 51,9 | 63,5 | 70,8 |
| M2 low | 42,4 | 56,2 | 61,1 | 65,3 | 66,8 |
| M2 max | 1,9 | 8,5 | 42,4 | 61,6 | 72,4 |
| LFM3-1.7B | 13,6 | 28,6 | 43,8 | 57,4 | 69,1 |
| LFM3-1.7B + prompt de esfuerzo de M2 | 15,1 | 31,1 | 48,5 | 62,6 | 70,9 |

En evaluacion de chat con juez automatico (Qwen3.5-397B) sobre 220 prompts nuevos, la tasa de victoria de M2 frente a LFM3-1.7B fue del 49,1% (IC 95% 44,8–53,6), es decir, paridad practica.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,73B parametros, los pesos en safetensors ocupan unos 3,5 GB; en fp16 se requieren aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 4-6 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4070 Ti o superiores para fp16; A100/H100 no son necesarias por el tamano, pero permitirian mayor throughput en batching.
- Opciones de despliegue: al requerir `custom_code` y arquitectura `lfm3`, la carga no es directa en todas las herramientas; es probable que necesite `transformers` con `trust_remote_code=True`. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles. El autor reporta que las pruebas se ejecutaron con MLX en un Mac, lo que sugiere viabilidad en hardware Apple Silicon, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2 1.7B | 1,73B | no disponible | 75,4 (high) | LFM1.0 | Hugging Face |
| LiquidAI LFM3-1.7B | 1,7B (aprox.) | no disponible | 73,4 | LFM1.0 | Hugging Face |
| Qwen3.5-397B (juez, no comparable en tamano) | 397B | no disponible | no aplica | no disponible | no disponible |

La comparativa directa solo es posible con el modelo base LFM3-1.7B, del que M2 es fine-tune. La model card menciona otros modelos pequenos en su tabla comparativa, pero el contenido proporcionado se corta antes de mostrar esos datos, por lo que no se dispone de cifras para comparar con alternativas como Qwen3-1.7B, Gemma 3 1B o Llama 3.2 1B.

## Limitaciones y advertencias

- La mejora media de +2,0 puntos frente a LFM3-1.7B no es estadisticamente significativa (IC 95% −0,3 a +4,3); el propio autor la califica como paridad, no superioridad demostrada.
- Ninguna diferencia individual por benchmark es concluyente: todas las diferencias incluyen el cero en el intervalo corregido por Bonferroni (99,4%).
- En MATH-500 y MMLU-Pro el modelo obtiene peores resultados que su base (−1,7 y −3,7 respectivamente).
- El ahorro de tokens se atribuye mayoritariamente al prompt de esfuerzo (15 de 22 puntos), no al entrenamiento; el propio LFM3 con ese prompt obtiene resultados casi identicos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de 1,7B, es esperable una tasa elevada en conocimiento factual, y su MMLU-Pro de 60,3 lo confirma como limitado en conocimiento general.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de idioma: no se especifican los idiomas soportados; toda la evaluacion se realizo en ingles, por lo que el rendimiento en castellano es desconocido.
- Restricciones de licencia: licencia LFM1.0 (no es una licencia permisiva tipo Apache o MIT); el uso comercial esta sujeto a los terminos de Liquid AI, que deben revisarse antes de desplegar en produccion.
- Requiere `custom_code` y `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio y anade superficie de riesgo en entornos de produccion.
- El modelo se publica con `min_p 0.05` por defecto, un parametro no usado en la evaluacion, por lo que los resultados pueden diferir ligeramente de los reportados.
- Traccion nula en la comunidad (0 descargas, 0 likes) y fecha de creacion futura respecto a la consulta, lo que limita la validacion independiente.
- Algunas preguntas de AIME y GPQA se usaron durante el desarrollo de M2, aunque el autor indica que las 432 restantes eran nuevas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM1.0: https://huggingface.co/Mincofficial/Minico-M2-1.7B/blob/main/LICENSE
