# fabriciocarraro/LFM3-1.7B-BR

## Resumen

LFM3-1.7B-BR es un ajuste fino (post-entrenamiento) del modelo LiquidAI/LFM3-1.7B, desarrollado por Fabrício Carraro como proyecto comunitario independiente y no como lanzamiento oficial de Liquid AI. El objetivo es adaptar un modelo de 1.728 millones de parámetros a portugués de Brasil para tareas de agentes con herramientas, razonamiento sobre contexto proporcionado y seguimiento de instrucciones, tanto en modo con razonamiento (thinking) como sin él.

El modelo parte de la arquitectura Liquid Foundation Model de tercera generación, orientada a despliegue en el borde (edge) y con soporte nativo de tool calling y etiquetas think. El ajuste corrige problemas concretos del modelo base en modo no-thinking: la aparición de etiquetas think residuales a mitad de respuesta y el envoltorio de respuestas JSON en llamadas a herramientas inventadas.

Es relevante porque demuestra que un modelo de menos de 2.000 millones de parámetros puede alcanzar puntuaciones altas en evaluaciones de portugués (Lumen PT, CAPITU, ASSIN 2, ENEM 2026) compitiendo con alternativas de tamaño similar como Gemma 4 E2B, MiniCPM5-2B y Qwen3.5-2B, con una licencia restrictiva heredada del modelo base (lfm1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model 3 (LFM3), transformer con capas líquidas; requiere custom_code |
| Parametros totales | 1.728.801.536 (aproximadamente 1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Portugues (pt, pt-BR) e ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del repositorio: tamano del repo de 3,5 GB, pipeline text-generation, 1.575 descargas y 31 likes en el momento de la consulta. Modelo base: LiquidAI/LFM3-1.7B con relacion de finetune.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de Liquid AI, una familia de modelos disenada para despliegue en dispositivos con recursos limitados, con soporte de modo thinking y no-thinking mediante etiquetas think. La model card indica que el ajuste se realizo sobre LiquidAI/LFM3-1.7B mediante post-entrenamiento orientado a portugués de Brasil, cubriendo agentes con herramientas, tareas sobre contexto proporcionado y seguimiento de instrucciones.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas concretas como RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de las propias del modelo base. La model card si documenta que el ajuste corrige dos fallos del base en modo no-thinking: la escritura de etiquetas think a mitad de respuesta (por ejemplo, "Não[/think]Não") y el envolvimiento de algunas respuestas JSON en llamadas a herramientas inventadas. Como resultado, el modelo mejora en Structured Output (86,8 a 95,8) y en ASSIN 2 (1,3 a 91,3), donde el 1,3 del base era casi todo un problema de formato: sin la etiqueta, el base puntuaba 87,3.

## Capacidades

- Generacion de texto conversacional en portugués de Brasil e ingles.
- Razonamiento en dos modos: con thinking (modo por defecto) y sin thinking.
- Tool calling y function calling, con soporte para respuestas estructuradas en JSON.
- Comportamiento agentico con contexto proporcionado (tareas sobre documentos o datos dados).
- Seguimiento de instrucciones, con mejoras documentadas en IFEval en ingles (+12,5) e IFBench (+5,9) respecto al base.
- Conocimiento cultural brasileño, medido con BRoverbs (+17,7 con thinking y +18,2 sin thinking sobre el base).
- Capacidad de rechazo explicito en escenarios de seguridad agentica (puntuacion Lumen PT de 98,1 con thinking y 98,8 sin thinking).
- Conversacion multi-turno (evaluada en CAPITU conversations).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente en portugués de Brasil: el modelo gestiona conversaciones multi-turno con instrucciones y rechazos explicitos, adecuado para entornos donde se requiere seguridad agentica alta (Lumen PT 98,1-98,8) y respuestas consistentes en pt-BR.
- Agentes con herramientas en produccion: soporta tool calling y respuestas estructuradas (Structured Output 98,6 con thinking), lo que permite integrarlo en pipelines que necesitan llamadas a APIs y salida JSON fiable.
- Extraccion de informacion sobre contexto proporcionado: disenado para tareas sobre contexto dado, util en resumen de documentos, clasificacion y respuesta a preguntas sobre material aportado.
- Asistentes educativos para el examen ENEM: obtiene 85,6 en ENEM 2026, por encima de Gemma 4 E2B, MiniCPM5-2B y Qwen3.5-2B, lo que lo hace apto para tutoria y resolucion de preguntas de bachillerato brasileño.
- Generacion de contenido cultural brasileño: la mejora en BRoverbs (+17,7/+18,2) lo hace adecuado para aplicaciones que requieren refranes, expresiones y matices culturales de Brasil.
- Despliegue en el borde y dispositivos con recursos limitados: al ser un modelo de 1,7 B orientado a edge, puede ejecutarse en entornos con poca memoria, aunque no se detallan requisitos concretos en la informacion disponible.
- Evaluacion de seguridad y moderacion en portugués: su comportamiento de rechazo explicito (en lugar de inaccion) lo hace util en filtros y asistentes que deben negarse de forma clara ante peticiones inapropiadas.

## Benchmarks y rendimiento

Los resultados provienen del harness publico Observatorio Maritaca. Cada tabla cubre un modo; en negrita el mejor de cada fila.

### Portugues, con thinking (modo por defecto)

| Benchmark | LFM3-1.7B-BR | LFM3-1.7B | Gemma 4 E2B | MiniCPM5-2B | Qwen3.5-2B |
|---|---|---|---|---|---|
| Lumen PT (seguridad agentica) | **98,1** | 76,8 | 96,4 | 75,2 | 92,6 |
| Structured Output | **98,6** | 98,4 | 93,6 | 97,0 | 67,9 |
| CAPITU (instrucciones) | **97,5** | 96,0 | 82,5 | 90,0 | 69,5 |
| CAPITU conversations | **98,0** | 94,0 | 73,0 | 84,0 | 59,0 |
| ASSIN 2 RTE | 91,3 | 87,2 | 91,7 | **92,5** | 87,9 |
| IFBench (items en ingles) | 66,3 | **68,7** | 31,0 | 54,7 | 34,0 |
| MATH-PT | 85,1 | 85,4 | 76,5 | **88,7** | 78,1 |
| Prosa-PT | 41,9 | 45,4 | **47,2** | 32,4 | 34,7 |
| BRoverbs | 58,5 | 40,8 | **70,1** | 46,2 | 49,0 |
| ENEM 2026 | **85,6** | 84,7 | 82,0 | 82,0 | 83,8 |

### Portugues, sin thinking

La model card indica mejoras del ajuste respecto al base en este modo: Structured Output 86,8 a 95,8 y ASSIN 2 1,3 a 91,3, ademas de IFEval en ingles +12,5 e IFBench +5,9. No se incluye en la informacion proporcionada la tabla completa de resultados sin thinking con el resto de modelos comparados.

Notas de la model card: 1) Gemma 4 E2B; 2) MiniCPM5-2B; 3) Lumen PT y Prosa-PT provienen del harness Observatorio Maritaca; 4) algunas celdas de Qwen3.5-2B estan marcadas con superindice 4; 5) ENEM 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 1,728 B de parametros, la estimacion teorica en precision completa ronda los 3,5 GB de pesos (coherente con el tamano del repo de 3,5 GB), pero no se detallan cifras de VRAM por cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no se confirma en la informacion proporcionada; el modelo esta etiquetado como "edge", lo que sugiere despliegue en dispositivos con recursos limitados, pero sin cifras concretas.
- Opciones de despliegue: la model card indica transformers como libreria y requiere custom_code; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-BR | 1,7 B | No disponible | lfm1.0 | Hugging Face (repo comunitario) | Ajuste pt-BR, thinking y no-thinking, tool calling |
| LFM3-1.7B (base) | 1,7 B | No disponible | lfm1.0 | Hugging Face (LiquidAI) | Modelo base; el ajuste mejora seguridad agentica y formato |
| Gemma 4 E2B | No disponible | No disponible | No disponible | No disponible | Mejor en BRoverbs y Prosa-PT con thinking; peor en instrucciones y seguridad |
| MiniCPM5-2B | No disponible | No disponible | No disponible | No disponible | Mejor en ASSIN 2 y MATH-PT con thinking; peor en seguridad agentica y cultura |
| Qwen3.5-2B | No disponible | No disponible | No disponible | No disponible | Peor en instrucciones, conversacion y formato segun la tabla |

En conjunto, LFM3-1.7B-BR lidera en seguridad agentica, instrucciones, conversacion, formato estructurado y ENEM 2026 con thinking, mientras que Gemma 4 E2B y MiniCPM5-2B le superan en cultura (BRoverbs), prosa y algunas tareas de matematicas y RTE.

## Limitaciones y advertencias

- Es un proyecto comunitario independiente de Fabrício Carraro, no un lanzamiento oficial de Liquid AI.
- Licencia lfm1.0 (etiquetada como "other"): es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no se detallan en la informacion disponible las restricciones concretas.
- Requiere custom_code en transformers, lo que puede complicar la integracion con frameworks que no soportan codigo personalizado.
- El modo sin thinking del modelo base presentaba etiquetas think residuales y llamadas a herramientas inventadas; el ajuste lo corrige, pero conviene validar en produccion.
- El rendimiento en BRoverbs (58,5 con thinking) queda por debajo de Gemma 4 E2B (70,1) y en Prosa-PT (41,9) tambien por debajo del base (45,4) y de Gemma (47,2), lo que indica margen de mejora en conocimiento cultural y prosa.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto en la informacion proporcionada.
- La longitud de contexto no esta disponible, lo que impide planificar tareas de contexto largo con datos concretos.
- El soporte multilingue se limita a portugues e ingles; no se garantiza un buen comportamiento en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Codigo y notebook: https://github.com/fabriciocarraro/LFM3-1.7B-BR
- Harness de evaluacion Observatorio Maritaca: https://github.com/maritaca-ai/observatorio-maritaca
- Licencia: archivo LICENSE en el repositorio de Hugging Face
