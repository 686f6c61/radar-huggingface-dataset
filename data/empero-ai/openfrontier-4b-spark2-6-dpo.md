# empero-ai/OpenFrontier-4B-Spark2.6-DPO

## Resumen
OpenFrontier-4B-Spark2.6-DPO es un modelo de lenguaje causal de 4B parámetros desarrollado por Empero (empero.org) como fine-tune completo de FrostWolfAI/Spark-X2.6-4B-abliterated, que a su vez deriva de XHToken/Spark-X2.6-4B. Se ha entrenado con SFT y DPO (optimización directa de preferencias) sobre un subconjunto filtrado del dataset OpenFrontier-10K (aimar00/OpenFrontier-10K), un conjunto de datos de razonamiento que se popularizó en Hugging Face tras su publicación el 23 de diciembre de 2026.

El modelo resulta relevante ahora por dos motivos. Primero, es un estudio empírico sobre el efecto real de entrenar con un dataset viral: los propios autores documentan que la receta completa empeoró el rendimiento en matemáticas (de 101/128 a 54/128 en MATH-500 tras una época con el dataset completo) y que la selección de ejemplos con trazas completas de razonamiento recuperó parcialmente la capacidad (85/128 tras SFT). Segundo, el checkpoint es una alternativa abliterated (con los rechazos eliminados) sin entrenamiento de seguridad añadido, orientada explícitamente a investigación.

Por tanto, la ficha debe interpretarse como referencia de un modelo de investigación con métricas honestas publicadas por sus autores, no como un modelo candidato a producción sin evaluación y salvaguardas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal language model), configuración Spark2.6 con código propio (`modeling_spark.py`) |
| Parametros totales | 4.112.079.360 (4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens nativos; pruebas realizadas hasta respuestas de 8.192 tokens |
| Tipos de cuantizacion | no disponible en el repo principal (pesos bf16); existen archivos GGUF en el repo separado OpenFrontier-4B-Spark2.6-DPO-GGUF, sin detalle de tipos en la información disponible |
| Idiomas soportados | inglés (en) |
| Licencia | empero-research-license-1.0 (campo `license: other`, con enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (bf16) y GGUF en repo aparte |

## Arquitectura y entrenamiento
El modelo es un transformer causal en formato Hugging Face Transformers. Requiere `trust_remote_code=True` porque el repositorio incluye un `modeling_spark.py` propio; este archivo incorpora una corrección de cinco líneas para transformers 5.27, versión con la que el código original perdía la caché de generación y generaba texto basura. El punto de partida exacto es la revisión `505257b7969e` de FrostWolfAI/Spark-X2.6-4B-abliterated, un modelo al que se le han eliminado los mecanismos de rechazo (abliterated).

El entrenamiento fue un fine-tune completo (sin adaptadores) con SFT seguido de DPO, usando únicamente los ejemplos de OpenFrontier-10K que mostraban su razonamiento completo. El dataset original tiene 10.051 filas; según la regla aplicada por Empero, solo 1.763 (17,5 %) contienen una traza completa de razonamiento, frente al 97,4 % proclamado en la tarjeta del dataset. Las filas generadas por modelos Claude (73 % del dataset) suelen contener notas de progreso sin el desarrollo completo. El SFT utilizado alcanzó 1.733 ejemplos (el texto del README se corta en este punto). En DPO el modelo elige la respuesta mejor en 35 de 45 pares reservados, con una pérdida DPO de 0,698 (el azar son 22,5 pares; 0,693 corresponde a efecto nulo).

## Capacidades
- Generación de texto en inglés.
- Razonamiento matemático con respuesta larga: produce cadenas de razonamiento (estilo think) hasta el límite de 8.192 tokens probado; sin embargo, el rendimiento en matemáticas es inferior al del modelo fuente según las propias mediciones del autor.
- Conversación multi-turno y asistencia general (el checkpoint DPO se entrenó para preferir respuestas mejores en pares de conversación).
- Respuestas sin restricciones de rechazo por defecto: el modelo base está abliterated y no se añadió entrenamiento de seguridad.
- No hay evidencia en la información disponible de soporte específico de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso
- Investigación sobre SFT, DPO y abliteración: usar el checkpoint junto a SFT y GRPO (ambos publicados) para reproducir el estudio del autor sobre cómo un dataset viral afecta a un modelo de 4B medido en MATH-500.
- Evaluación de "diagnóstico" de datasets de razonamiento: comparar la proporción de trazas completas de OpenFrontier-10K con la métrica del autor (17,5 % frente al 97,4 % declarado) y estudiar el impacto en el comportamiento del modelo.
- Generación de texto en inglés en entornos de laboratorio con evaluación independiente: aprovecha la ventana de contexto nativa de 1.048.576 tokens para tareas documentales largas, aunque no se publican pruebas por encima de 8.192 tokens de respuesta.
- Estudio de calibración de preferencias con DPO: el modelo puede servir como caso de análisis de cómo el DPO con pérdida 0,698 y 35/45 pares cambia el comportamiento sin mejorar la tarea objetivo.
- Generación de cadenas de razonamiento expositivas: el checkpoint SFT (85/128 en MATH-500) está pensado para producir explicaciones visibles; el DPO (84/128) es un punto de partida cercano de acuerdo a los autores.
- Pruebas de seguridad y salvaguardas previas a despliegue: al ser un modelo abliterated sin entrenamiento de seguridad, es un caso útil para construir y validar capas de filtrado y evaluación de riesgos antes de integrarlo en cualquier flujo.

## Benchmarks y rendimiento
Mediciones del autor (26 de diciembre de 2026): 128 problemas de MATH-500, una muestra por problema, límite de 8.192 tokens, `temperature=0.6, top_p=0.95, top_k=50` salvo indicación contraria.

| Checkpoint | Aciertos | Finalizadas | Aciertos si finaliza | Tokens medianos |
|---|---:|---:|---:|---:|
| Modelo fuente (Spark-X2.6-4B-abliterated) | 101 | 108 | 94 % | 798 |
| OpenFrontier-4B-Spark2.6-SFT | 85 | 115 | 74 % | 650 |
| **OpenFrontier-4B-Spark2.6-DPO (este)** | **84** | **110** | **76 %** | **655** |
| OpenFrontier-4B-Spark2.6-GRPO | 78 | 108 | 72 % | 620 |
| Dataset completo, tras SFT (no publicado) | 54 | 120 | 45 % | 244 |
| Dataset completo, tras DPO (no publicado) | 62 | 121 | 51 % | 234 |
| Dataset completo, tras GRPO (no publicado) | 61 | 122 | 50 % | 233 |
| Modelo fuente con ajustes recomendados por sus autores | 106 | 111 | 95 % | 882 |
| OpenFrontier-4B-Spark2.6-SFT con esos mismos ajustes | 72 | 117 | 62 % | 607 |

Comparaciones estadísticas publicadas: DPO (84) frente al modelo fuente (101) da p = 0,002; SFT con los ajustes recomendados (85) frente al modelo fuente con sus ajustes (106) da p < 0,001. El SFT con dataset completo bajó de 101 a 54 (p < 0,001) y recuperó hasta 85 al filtrar ejemplos (p < 0,001). DPO frente a SFT no produce diferencia medible (84 frente a 85). DPO en pares reservados: 35/45 aciertos, pérdida 0,698. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 8,2 GB solo de pesos (el repo ocupa 8,2 GB); con overhead de contexto y caché conviene prever 12-16 GB en bf16 para ventanas moderadas. Con cuantizaciones GGUF (4-8 bits, disponibles en el repo GGUF sin detalle de tipos) debería caber en 4-6 GB, pero los tipos concretos no están confirmados.
- Encaje en GPU de consumo: con 12-16 GB de VRAM (RTX 3060 12 GB, RTX 4070/4080/4090) es viable en bf16 con contexto moderado; en GPU de 8 GB probablemente requiera cuantización GGUF.
- GPUs de centro de datos: cualquier A100/H100/L40S soporta el modelo, aunque la ventana nativa de 1M tokens exigirá partición por chunks o atención optimizada.
- Despliegue: transformers (con `trust_remote_code=True` y el `modeling_spark.py` incluido, corrección necesaria para transformers 5.27), GGUF mediante llama.cpp/Ollama (repo OpenFrontier-4B-Spark2.6-DPO-GGUF). No se indica compatibilidad específica con vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (128, config. autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-4B-Spark2.6-DPO (este) | 4B | 1.048.576 | 84 | empero-research-license-1.0 | HF (Este/Derivados SFT, GRPO, GGUF) |
| OpenFrontier-4B-Spark2.6-SFT | 4B | 1.048.576 | 85 | empero-research-license-1.0 | HF |
| Spark-X2.6-4B-abliterated (fuente) | 4B | 1.048.576 (atribuido) | 101 (106 con ajustes recomendados) | no disponible | HF |
| XHToken/Spark-X2.6-4B (original) | 4B | no disponible | no disponible | no disponible | HF |
| Qwen3.5-4B (mencionado en la tarjeta) | 4B | no disponible | no disponible (usado en control del autor) | no disponible | HF |

No se dispone de resultados comparativos de benchmarks estándar (MMLU, HumanEval, GSM8K) para estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Modelo de investigación: pese a tener 69 descargas, se trata de una release con licencia propia de investigación (`empero-research-license-1.0`); las condiciones exactas de uso comercial no están details en la información disponible y hay que consultar el archivo LICENSE.
- Abliterated sin entrenamiento de seguridad: se ha eliminado el mecanismo de rechazo del modelo base y no se añadió entrenamiento de seguridad; no debe desplegarse sin evaluación y salvaguardas propias.
- Rendimiento inferior al modelo fuente en matemáticas: 84/128 frente a 101/128 (p = 0,002) con los ajustes del autor, y 85 frente a 106 con los ajustes recomendados del modelo fuente (p < 0,001). El propio autor recomienda usar el modelo fuente para matemáticas.
- DPO no aportó mejora medible sobre SFT en MATH-500 (84 frente a 85); pérdida DPO de 0,698. El checkpoint SFT es el punto de partida recomendado según el autor.
- Riesgo de alucinación y de respuestas apresuradas: el dataset contiene trazas incompletas (el 73 % de las filas son de modelos Claude con notas sin desarrollo; se verificó que solo el 17,5 % muestra el razonamiento completo), y los modelos entrenados con el dataset completo aprendieron a pensar brevemente y responder pronto (los checkpoints con dataset completo quedaron en 54-62/128).
- Idioma: solo inglés; los usos en otras lenguas no están evaluados.
- Contexto: la ventana nativa es de 1.048.576 tokens pero solo se probaron respuestas de hasta 8.192 tokens; no hay evaluación del comportamiento en contextos muy largos.
- Dependencia técnica: requiere `trust_remote_code=True`; en transformers 5.27, sin el parche de cinco líneas del `modeling_spark.py` propio, la caché de generación se pierde y la salida es basura.
- Evaluación de SWE-bench_Verified: como el dataset incluye 296 filas con prompts de esa tarea, no se debe evaluar con SWE-bench_Verified a modelos entrenados con OpenFrontier-10K. Tres problemas de MATH-500 compartían una secuencia de 13 palabras con prompts del dataset completo, pero no con el subconjunto usado.
- Sesgos no cuantificados y riesgo de contenido sensible: al ser un modelo abliterated, no se documentan evaluaciones de sesgos ni de contenido ofensivo; se asume riesgo alto en producción sin filtros.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO
- Versión GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF
- Checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT
- GGUF del SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF
- Checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO
- GGUF del GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo base (abliterated): https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Sitio del desarrollador: https://empero.org
- Licencia: archivo LICENSE dentro del repositorio de Hugging Face
