# ELEZIOR/DeepSeek-V4.1-Flash-1214-Omega-v1-DGX-Sparks

## Resumen

Omega v1 no es un modelo nuevo, sino una receta de inferencia publicada por el usuario ELEZIOR para ejecutar DeepSeek-V4.1-Flash-1214 sobre cuatro nodos DGX Spark (o cajas GB10 equivalentes) conectados en anillo o mediante switch. El repositorio de Hugging Face contiene únicamente la copia reducida de los pesos densos (atención, experto compartido y puertas del router), cuantizada a 3-4 bits por valor, que el motor de la receta utiliza para acelerar la escritura de respuestas; los pesos completos se descargan aparte desde el repositorio original de DeepSeek.

El problema que aborda es el rendimiento en clústeres pequeños: según las mediciones del autor, la receta obtiene entre un 17 % más de tokens por segundo en uso individual y hasta un 115 % más con 16 agentes de programación concurrentes, respecto a la receta de referencia de MiaAI-Lab. También introduce una salvaguarda que evita cortes en respuestas cortas y reduce la latencia del primer token en cargas multiagente. Es relevante ahora porque documenta una configuración reproducible de despliegue distribuido con API compatible con OpenAI y Anthropic para un modelo de gran tamaño en hardware de escritorio de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en la ficha; el modelo base DeepSeek-V4.1-Flash-1214 es de tipo transformer con mezcla de expertos (los archivos incluidos contienen la parte densa: atención, experto compartido y router) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 256 000 tokens (configuración por defecto de la receta) |
| Tipos de cuantizacion | Copia densa en 3-4 bits por valor; pesos completos servidos en FP8 en la variante DERISKED |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivos propietarios de la receta Omega v1, repartidos en 4 archivos (uno por Spark); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

Los archivos publicados no constituyen un modelo entrenado por ELEZIOR: son una copia reducida de los pesos densos de DeepSeek-V4.1-Flash-1214, cuantizada a 3-4 bits por valor, que el motor de la receta lee junto a los pesos completos descargados de DeepSeek. Los expertos permanecen en la precisión original (FP8 en la variante DERISKED de Blackfrost Research) y las entradas se procesan con los pesos exactos. El repositorio incluye dos carpetas, una para los pesos originales de DeepSeek y otra para la variante DERISKED, cada una con cuatro archivos de unos 3,4 GB en total.

El autor no documenta datos de entrenamiento, número de tokens ni procesos de ajuste (RLHF, DPO u otros), ya que se trata de una receta de despliegue y no de un modelo entrenado desde cero. Las innovaciones técnicas descritas son de sistema: copia densa de baja precisión para acelerar la escritura de respuestas, desacoplamiento de lecturas y escrituras en disco para que las lecturas de unos agentes no bloqueen a los que escriben, una salvaguarda contra cortes en mensajes cortos (46 de 160 respuestas rotas con la receta de referencia frente a ninguna con Omega v1) y una opción `TURBO=0` para volver a matrices exactas. El coste de la aproximación es un 0,4 % más de perplejidad (1,582 frente a 1,575) y una coincidencia del 96,4 % en la predicción del siguiente token más probable.

## Capacidades

- Generación de texto en conversaciones multi-turno con ventana de 256 000 tokens por conversación.
- Programación y edición de código, con mediciones específicas para escritura de archivos nuevos y edición de archivos existentes.
- Soporte de agentes de programación concurrentes: la receta está optimizada para 2, 4, 8 y 16 agentes simultáneos.
- Servidor con API compatible con OpenAI y Anthropic en el puerto 8888.
- Salvaguarda contra respuestas cortas fragmentadas (activada por defecto en Omega v1).
- Lectura de textos largos a alta velocidad (12 545 tokens por segundo en las mediciones del autor).
- Capacidades multimodales: no disponibles (la configuración por defecto no incluye lector de imágenes).

## Casos de uso

- Equipos de desarrollo con agentes concurrentes: la receta escala hasta 16 agentes con un 115 % más de tokens por segundo que la referencia, lo que permite repartir tareas de edición y generación de código entre varios procesos sin cuello de botella.
- Sustitución de API en herramientas existentes: al exponer una API compatible con OpenAI y Anthropic, cualquier cliente actual puede apuntar al clúster sin cambios de código.
- Asistentes de código en producción: el soporte de edición de archivos y la ventana de 256K tokens permiten procesar repositorios completos en una sola conversación.
- Atención al cliente o chat interno: el rendimiento individual mejora un 17 % (129 frente a 110 tokens por segundo) y la salvaguarda evita respuestas truncadas en mensajes cortos.
- Análisis de documentos largos: con 12 545 tokens leídos por segundo, el modelo puede procesar informes o expedientes extensos en paralelo a otras tareas.
- Evaluación de modelos en laboratorio: el repositorio permite reproducir los benchmarks de latencia del autor (primer token en 1,3 s con 8 agentes y 2,0 s con 16) sobre un clúster DGX Spark propio.
- Prototipado con DeepSeek-V4.1-Flash-1214 sin depender de servicios en la nube: los pesos se descargan directamente (510 GB) y se sirven localmente.

## Benchmarks y rendimiento

| Prueba (4 Sparks en anillo, sin switch) | Mia v1.8 | Omega v1 | Diferencia |
|---|---:|---:|---:|
| 1 persona sola, 103 preguntas (tokens/s) | 110 | 129 | +17 % |
| Chat (tokens/s) | 87 | 102 | +17 % |
| Código nuevo (tokens/s) | 142 | 164 | +15 % |
| 1 agente, edición de archivo (tokens/s) | 160 | 188 | +17 % |
| 1 agente, reescritura de archivo (tokens/s) | 345 | 376 | +9 % |
| 2 agentes de programación (tokens/s) | 107 | 129 | +21 % |
| 4 agentes de programación (tokens/s) | 141 | 175 | +24 % |
| 8 agentes de programación (tokens/s) | 126 | 200 | +59 % |
| 16 agentes de programación (tokens/s) | 103 | 223 | +115 % |
| Lectura de texto largo (tokens leídos/s) | 12 501 | 12 545 | Igual |

| Métrica adicional | Mia v1.8 | Omega v1 |
|---|---:|---:|
| Latencia del primer token, 8 agentes | 2,1 s | 1,3 s |
| Latencia del primer token, 16 agentes | 6,6 s | 2,0 s |
| Perplejidad (32 648 palabras) | 1,575 | 1,582 |
| Coincidencia con el token más probable | — | 96,4 % |
| Respuestas cortas truncadas (de 160) | 46 | 0 |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible; las mediciones anteriores son de rendimiento de inferencia.

## Requisitos de hardware

- Cuatro nodos DGX Spark (u otras cajas GB10) conectados con cables de 200G en anillo o mediante switch.
- Espacio en disco: aproximadamente 650 GB libres en el primer nodo y 200 GB en cada uno de los otros tres; los pesos completos ocupan 510 GB y la copia reducida 3,4 GB.
- VRAM: no disponible explícitamente; el despliegue está pensado para la memoria unificada de los GB10.
- GPU consumidoras: no cabe en una sola GPU de consumo; la receta requiere al menos cuatro nodos GB10.
- Despliegue: motor propio de la receta con API en el puerto 8888; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla de benchmarks; el primer token llega en 1,3 s con 8 agentes y 2,0 s con 16, y las pausas en respuestas se mantienen bajo 189 ms en el 99 % de los casos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en 4 Sparks | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Omega v1 (esta receta) | Copia densa de DeepSeek-V4.1-Flash-1214 | 256K | 129 tokens/s en solitario; 223 con 16 agentes | Apache-2.0 | Hugging Face y GitHub |
| Receta Mia v1.8 | Mismo modelo base | 256K | 110 tokens/s en solitario; 103 con 16 agentes | No disponible | GitHub de MiaAI-Lab |
| Receta Mia v1.9 | Mismo modelo base | 256K | No disponible (solo para 3 Sparks) | No disponible | GitHub de MiaAI-Lab |

## Limitaciones y advertencias

- No es un modelo independiente: los archivos publicados solo funcionan con el motor de la receta Omega v1 y junto a los pesos completos de DeepSeek-V4.1-Flash-1214.
- La cuantización de la copia densa a 3-4 bits empeora la perplejidad un 0,4 % (1,582 frente a 1,575) y reduce la coincidencia del token más probable al 96,4 %.
- En cargas concurrentes, las pausas más largas se alargan (99 % bajo 189 ms frente a 130 ms con v1.8), aunque la media baja de 50 a 40 ms.
- Uso muy ligado a hardware específico: requiere cuatro nodos GB10 y cables de 200G; no se documenta despliegue en una sola máquina o GPU.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera de inglés.
- La licencia Apache-2.0 aplica a los archivos servidos, pero el modelo base DeepSeek-V4.1-Flash-1214 tiene su propia licencia que no se detalla en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación externa de la comunidad.
- Las mediciones proceden del autor, sin replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ELEZIOR/DeepSeek-V4.1-Flash-1214-Omega-v1-DGX-Sparks
- Repositorio GitHub: https://github.com/elezior/DeepSeek-V4.1-Flash-1214-Omega-v1-4x-DGX-Sparks
- Documentación de mediciones: https://github.com/elezior/DeepSeek-V4.1-Flash-1214-Omega-v1-4x-DGX-Sparks/blob/main/ds41f-4xgx10-switchless/docs/reads-beside-writes.md
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante DERISKED: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Receta de referencia de MiaAI-Lab: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks
- Miniatura: https://huggingface.co/ELEZIOR/DeepSeek-V4.1-Flash-1214-Omega-v1-DGX-Sparks/resolve/main/front-dark.png
