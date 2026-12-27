# Mincofficial/Minico-M2.1-1.7B-MLX-8bit

## Resumen

Minico M2.1 (1.7B) es un modelo de razonamiento de 1.700 millones de parámetros desarrollado por Mincofficial, obtenido mediante ajuste fino a partir de Liquid AI LFM3-1.7B a través de la iteración previa Minico M2. El modelo está diseñado para razonar antes de responder y para controlar de forma explícita el presupuesto de cómputo de razonamiento mediante un parámetro de esfuerzo (`low`, `medium` o `high`), cerrando la cadena de pensamiento dentro del límite configurado.

La ficha que nos ocupa corresponde a la cuantización MLX de 8 bits (group size 64), orientada a Apple Silicon. La cuantización reduce el peso de los pesos a aproximadamente 1,86 GB, frente a los 3,48 GB de la versión bf16, lo que permite ejecutar el modelo en memoria unificada de equipos Mac con Apple Silicon.

Su relevancia actual radica en el compromiso entre calidad y coste en tokens: según los resultados publicados por el autor para el modelo en precisión completa, en el ajuste por defecto (`medium`) obtiene puntuaciones cercanas a LFM3-1.7B usando un 42 % menos de tokens, y con respuestas limitadas a 16k tokens mejora 7 puntos frente a la referencia con un 24 % menos de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; etiqueta de modelo `lfm3`) |
| Parametros totales | 1.700 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `--max-tokens 16384`; los resultados mencionan ventanas de 16k y 32k tokens) |
| Tipos de cuantizacion | MLX 8-bit, group size 64 (variante de esta ficha); disponibles también MLX 4-bit (group size 64) y bf16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`other`, `lfm1.0`) |
| Formato de pesos | safetensors (formato MLX; el repo no incluye código Python) |

## Arquitectura y entrenamiento

El modelo es un derivado de Liquid AI LFM3-1.7B, ajustado primero como Minico M2 y posteriormente como Minico M2.1. La etiqueta de arquitectura `lfm3` remite a la familia Liquid Foundation Models; sin embargo, la model card no detalla el tipo de bloque (transformer, MoE, SSM o híbrido), el número de capas, la dimensionalidad ni la composición del dataset de entrenamiento.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. La innovación técnica documentada es el control del presupuesto de razonamiento mediante `--reasoning-effort` (`low`, `medium`, `high`), que determina cuánto puede extenderse la cadena de pensamiento antes de cerrar la respuesta. La model card indica que los nombres de los ajustes cambiaron respecto a M2: el antiguo `max` equivale ahora a `high`, y `max` se sigue aceptando como alias de `high`. La cuantización MLX se aplica con group size 64 sobre los pesos safetensors, sin código de modelado propio en el repositorio.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con cadena de pensamiento explícita (etiquetas think).
- Control del esfuerzo de razonamiento en tres niveles (`low`, `medium`, `high`), con cierre de la cadena dentro del presupuesto configurado.
- Resolución de problemas matemáticos simples y de razonamiento numérico, como el ejemplo de la model card sobre números primos menores que 100.
- Ejecución en Apple Silicon mediante MLX (paquete `mlx-vlm==0.8.4`).
- Generación con parámetros de muestreo ajustados por el autor: `temperature 0.6`, `top-p 0.95`, `min-p 0.05`, `max-tokens 16384`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento local en Mac: el modelo puede ejecutarse en memoria unificada de Apple Silicon con la build MLX de 8 bits (1,86 GB), lo que permite un asistente privado sin conexión para consultas de razonamiento y matemáticas básicas.
- Clasificación y resolución de problemas con presupuesto de latencia: usando `--reasoning-effort low`, el modelo reduce la cadena de pensamiento para tareas donde se prioriza la rapidez sobre la profundidad, adecuado para procesamiento por lotes en local.
- Tareas de razonamiento profundo con límite de tokens: con `--reasoning-effort high` y `--max-tokens 16384`, el modelo puede emplearse en problemas que requieren varias etapas de deducción, aprovechando que en 16k tokens supera a LFM3-1.7B en 7 puntos según los resultados publicados.
- Generación de contenido conversacional en prototipos: el modelo está etiquetado como `conversational`, por lo que sirve para validar flujos de chat en aplicaciones de escritorio para macOS antes de migrar a un modelo mayor.
- Evaluación comparativa de estrategias de razonamiento: el parámetro de esfuerzo permite estudiar el compromiso entre número de tokens y precisión en experimentos de investigación sobre cadenas de pensamiento en modelos pequeños.
- Integración en pipelines de desarrollo local con MLX: al no incluir código Python en el repositorio, el despliegue se realiza con `mlx-vlm`, lo que encaja en entornos de desarrollo en Mac sin GPU dedicada.
- Educación y demostraciones de modelos pequeños: el tamaño de 1,7B y las builds cuantizadas de 0,99 GB (4-bit) y 1,86 GB (8-bit) facilitan su uso en aulas y talleres con hardware de consumo.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al modelo en precisión completa y no a los archivos cuantizados de este repositorio; la model card lo indica explícitamente. La puntuación de referencia del benchmark no se identifica con nombre en la información disponible.

| Modelo o ajuste | Puntuación | Tokens | Condición |
|---|---|---|---|
| LFM3-1.7B | 73,4 | — | Referencia, respuestas hasta 32k tokens |
| Minico M2.1 (`medium`, por defecto) | 72,2 | 5.070 | Respuestas hasta 32k tokens |
| Minico M2.1 (`high`) | 75,2 | — | Respuestas hasta 32k tokens |
| Minico M2 | 75,5 | 6.931 | Respuestas hasta 32k tokens |
| MiniCPM5-2B | 75,8 | 8.705 | Respuestas hasta 32k tokens |
| Minico M2.1 (`medium`, límite 16k) | 70,7 | — | Respuestas limitadas a 16k tokens |
| LFM3-1.7B (límite 16k) | 63,8 | — | Respuestas limitadas a 16k tokens |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni mediciones de rendimiento de las builds MLX cuantizadas.

## Requisitos de hardware

- VRAM/memoria estimada: la build MLX 8-bit de este repositorio ocupa 1,86 GB en pesos; el tamaño del repositorio es de 1,9 GB. La build 4-bit ocupa 0,99 GB y la bf16, 3,48 GB.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente para los pesos más el estado de la inferencia (KV cache y buffers). No se proporcionan requisitos mínimos concretos.
- GPU de consumo: no aplica directamente, ya que las builds son específicas para MLX en Apple Silicon; no se documenta compatibilidad con CUDA ni con GPU de consumo NVIDIA en esta información.
- Opciones de despliegue: MLX mediante `mlx-vlm==0.8.4`; la model card indica que `mlx-lm` 0.32.2 aún no incluye LFM3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (puntuación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2.1 (1.7B) | 1,7B | no disponible | 72,2 (`medium`), 75,2 (`high`) | LFM Open License v1.0 | Hugging Face, builds MLX 4-bit, 8-bit y bf16 |
| Liquid AI LFM3-1.7B | 1,7B | no disponible | 73,4 | LFM Open License v1.0 | Hugging Face (modelo base) |
| Minico M2 (1.7B) | 1,7B | no disponible | 75,5 con 6.931 tokens | no disponible | Hugging Face |
| MiniCPM5-2B | 2B | no disponible | 75,8 con 8.705 tokens | no disponible | Hugging Face |

La comparativa se limita a los datos incluidos en la model card. Minico M2.1 es el único de los cuatro con builds MLX publicadas explícitamente en la información disponible y con control de esfuerzo de razonamiento documentado.

## Limitaciones y advertencias

- Los resultados de benchmarks publicados corresponden al modelo en precisión completa; las builds cuantizadas de este repositorio (4-bit, 8-bit) no formaron parte de esas evaluaciones.
- En respuestas de hasta 32k tokens, el ajuste por defecto (`medium`, 72,2) queda por debajo de Minico M2 (75,5) y de MiniCPM5-2B (75,8), por lo que la ventaja de eficiencia tiene un coste en calidad máxima.
- No se documentan sesgos conocidos, pero el modelo no incluye información sobre idiomas soportados, lo que limita la evaluación multilingüe.
- No se documentan datos de alucinación ni de robustez; como modelo de 1,7B con razonamiento, existe riesgo general de generación incorrecta en tareas fuera de su ámbito.
- Licencia LFM Open License v1.0: las empresas con ingresos anuales de 10 millones de dólares o más no pueden usarlo comercialmente. Al redistribuir el modelo es obligatorio incluir el fichero `LICENSE` y los avisos de `MODIFICATIONS.md`.
- Este repositorio es derivado de LFM3-1.7B de Liquid AI (vía Minico M2 y M2.1); debe mantenerse la atribución correspondiente.
- El repositorio no incluye código Python y depende de `mlx-vlm==0.8.4`; `mlx-lm` 0.32.2 no soporta LFM3, lo que restringe las herramientas de despliegue disponibles.
- Las etiquetas de parámetros no están verificadas por el recuento de la plataforma y no deben usarse para inferir el tamaño de los pesos.
- La ventana de contexto máxima no está documentada de forma explícita, aunque los ejemplos y resultados mencionan límites de 16k y 32k tokens.

## Enlaces

- Repositorio Hugging Face (8-bit MLX): https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-MLX-8bit
- Repositorio principal del modelo: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Build MLX 4-bit: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-MLX-4bit
- Build MLX bf16: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-MLX-bf16
- Predecesor Minico M2: https://huggingface.co/Mincofficial/Minico-M2-1.7B
