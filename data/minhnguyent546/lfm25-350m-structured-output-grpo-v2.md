# minhnguyent546/lfm25-350m-structured-output-grpo-v2

## Resumen

lfm25-350m-structured-output-grpo-v2 es un ajuste fino del modelo LiquidAI/LFM2.5-350M, desarrollado por el usuario minhnguyent546, orientado especificamente a la generacion de salidas estructuradas en formato JSON y YAML que cumplan con un esquema predefinido. El modelo parte de la arquitectura LFM2 de Liquid AI (350 millones de parametros) y se ha entrenado mediante GRPO (Group Relative Policy Optimization) con la libreria TRL, fusionando posteriormente el adaptador LoRA en los pesos finales.

El problema que resuelve es concreto: los modelos pequenos rara vez respetan esquemas JSON Schema o plantillas de salida de forma fiable, lo que limita su uso en pipelines de extraccion de datos, generacion de configuraciones o integracion con APIs. Este ajuste eleva la tasa de cumplimiento estricto (formato mas esquema) del 9,6 % en el modelo base al 76,8 % en el modelo ajustado, segun la evaluacion del autor sobre 250 prompts retenidos.

Es relevante porque demuestra que el RL con recompensas verificables (GRPO) puede convertir un modelo de 350M en una herramienta practica para salidas estructuradas, un caso de uso muy demandado en produccion donde el coste por token y la latencia importan. El contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM2.5-350M de Liquid AI, un transformer de 350 millones de parametros. Sobre esa base se aplico un ajuste fino con GRPO mediante TRL, con un adaptador LoRA que posteriormente se fusiono en los pesos, de modo que el artefacto publicado es un modelo denso estandar cargable con transformers.

El entrenamiento utilizo el dataset minhnguyent546/lfm25-structured-output-grpo-v2, compuesto por 2775 prompts de entrenamiento y 250 prompts de validacion retenidos sin solapamiento de esquemas. Los datos estan balanceados entre JSON y YAML, entre arrays envueltos y desnudos y objetos simples, entre salida con bloque de codigo y salida cruda, y entre estilos de prompt basados en JSON Schema, tabla Markdown y plantilla. Las recompensas combinan formato y validacion de esquema. Durante el entrenamiento, la recompensa media paso de 1,8122 en los primeros 10 pasos a 3,2577 en los ultimos 10, con la recompensa de formato subiendo de 0,5637 a 0,9854 y la de esquema de 0,4994 a 0,9089. La KL final fue de 0,1493 y la longitud media de salida se mantuvo en torno a 247-277 tokens.

## Capacidades

- Generacion de texto con salida estructurada en JSON y YAML conforme a un esquema proporcionado.
- Cumplimiento de formato con y sin bloque de codigo (fenced/raw), arrays y objetos simples.
- Soporte de tres estilos de prompt: JSON Schema, tabla Markdown y plantilla.
- Generacion de texto general heredada del modelo base LFM2.5-350M.
- No consta soporte especifico de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados: a partir de texto libre, el modelo genera un JSON que valida contra un esquema dado, util para poblar bases de datos o APIs con una tasa de cumplimiento estricto del 76,8 %.
- Generacion de ficheros de configuracion: produce YAML valido para Kubernetes, CI/CD o ficheros de aplicacion, con una tasa de exito estricto del 69,5 % en YAML.
- Integracion en pipelines de agentes: al devolver JSON conforme a esquema, puede actuar como paso de formateo entre un LLM grande y herramientas downstream que exigen entrada estructurada.
- Enrutamiento y clasificacion: genera objetos JSON con etiquetas y campos definidos, adecuado para clasificadores ligeros en entornos con recursos limitados.
- Relleno de formularios y plantillas: dado un esquema y un texto, produce el objeto relleno, util en automatizacion documental.
- Despliegue en el borde o en CPU: con 350M de parametros, es viable en entornos sin GPU dedicada para tareas de formateo de alta frecuencia y bajo coste.
- Prototipado rapido de APIs: permite simular respuestas estructuradas en desarrollo sin depender de modelos grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor (decodificacion greedy sobre 250 prompts de validacion retenidos, puntuados con las funciones de recompensa de entrenamiento). No verificados de forma independiente.

| Metrica | Base | GRPO | Cambio |
|---|---:|---:|---:|
| Tasa de exito estricto (formato + esquema) | 0,096 | 0,768 | +0,672 |
| Tasa de exito estricto JSON | 0,0924 | 0,8487 | +0,7563 |
| Tasa de exito estricto YAML | 0,0992 | 0,6947 | +0,5954 |
| Tasa totalmente valida contra esquema | 0,172 | 0,768 | +0,596 |
| Recompensa de validacion de esquema | 0,3785 | 0,9142 | +0,5357 |
| Recompensa de formato | 0,458 | 0,992 | +0,534 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,7 GB para los pesos (354M parametros); en cuantizacion de 8 bits o 4 bits, por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en muchos entornos integrados; el limite practico es la memoria del sistema, no la GPU.
- Opciones de despliegue: transformers (libreria declarada), y por tamano es compatible con llama.cpp, Ollama, vLLM y TGI, aunque no se confirma soporte explicito de estos formatos en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm25-350m-structured-output-grpo-v2 | 354M | no disponible | Salida estructurada JSON/YAML | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | Texto general | lfm1.0 | Hugging Face |
| Otros ajustes para salida estructurada de tamano similar | no disponible | no disponible | Salida estructurada | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la unica comparacion disponible es contra el modelo base, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- La evaluacion es del propio autor y las metricas figuran como no verificadas; deben interpretarse con cautela.
- La tasa de exito estricto global es del 76,8 %, lo que implica que aproximadamente uno de cada cuatro prompts no cumple formato y esquema simultaneamente.
- El rendimiento en YAML (69,5 %) es inferior al de JSON (84,9 %); para produccion con YAML conviene validar siempre la salida.
- El modelo se entreno sobre un dataset especifico de 2775 prompts; puede degradarse ante esquemas o estilos de prompt muy distintos a los de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 350M, la fidelidad factual del contenido generado es limitada.
- Idiomas y contexto maximo: no disponibles; verificar antes de usar en produccion multilingue o con entradas largas.
- Licencia lfm1.0: revisar las condiciones de uso comercial en el fichero LICENSE del repositorio antes de desplegar.
- El entrenamiento muestra un aumento de la fraccion de pasos con desviacion estandar cero (de 0,1 a 0,3083), lo que sugiere perdida de diversidad en las muestras durante el RL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/minhnguyent546/lfm25-structured-output-grpo-v2
- Licencia: https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-v2/blob/main/LICENSE
