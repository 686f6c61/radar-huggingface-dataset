# Flockenwirbel/humanize-qwen3-4b-k10

## Resumen

humanize-qwen3-4b-k10 es un adaptador LoRA (rango 48) sobre Qwen/Qwen3-4B desarrollado por Flockenwirbel como proyecto de curso de aprendizaje por refuerzo. Su proposito es reescribir borradores en chino generados por IA (concretamente ensayos de suplemento de periodico y respuestas de Zhihu) para que suenen a texto escrito por una persona, conservando hechos, opinion y orden de los acontecimientos. El adaptador combina en un unico LoRA dos etapas de entrenamiento: ajuste supervisado (SFT) sobre reescrituras y, a continuacion, 10 rondas de GRPO con recompensa de un juez LLM.

El modelo hereda la arquitectura y el tamano de Qwen3-4B (4.000 millones de parametros) y se distribuye como adaptador PEFT en safetensors (0,4 GB de repositorio), por lo que requiere cargar el modelo base por separado. Su relevancia es limitada pero ilustrativa: documenta un pipeline completo de RL aplicado a una tarea de estilo muy concreta, con evaluacion cuantitativa incluida en la propia model card. La tasa de reescrituras "usables" es baja (15 %), por lo que debe considerarse un prototipo de investigacion mas que una herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA de rango 48 |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B; el adaptador LoRA anade una fraccion no especificada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere Qwen/Qwen3-4B) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. El LoRA tiene rango 48 y agrupa las dos fases de entrenamiento: primero SFT sobre 569 reescrituras generadas por Gemini a partir de borradores de DeepSeek, filtradas por un juez LLM segun similitud con texto humano, conservacion de significado y longitud; despues, 10 rondas de GRPO con 300 borradores y 6 muestras por ronda (18.000 muestras generadas en total). La recompensa proviene de un juez LLM (gpt-6.2-sol) que puntua la naturalidad humana y penaliza errores gramaticales o de eleccion de palabra, perdida de significado, copia literal y desviaciones de longitud.

Los borradores de entrenamiento se generaron con DeepSeek a partir de textos humanos chinos de dos generos: ensayos de suplemento de periodico y respuestas de Zhihu. No se especifica el numero de tokens de entrenamiento ni si hubo tecnicas adicionales como decodificacion especulativa o atencion lineal. El prompt de inferencia recomendado desactiva el modo de razonamiento (etiquetas think desactivadas) y el autor advierte que otros prompts no han sido probados.

## Capacidades

- Reescritura de texto en chino para eliminar marcas estilisticas de generacion automatica, en dos generos: ensayos de suplemento de periodico y respuestas de Zhihu.
- Conservacion de hechos, opiniones y orden de acontecimientos del borrador original.
- Control de longitud aproximada respecto al borrador de entrada (regla de al menos 0,85 veces la longitud original en la evaluacion).
- Generacion de texto en chino con decodificacion por muestreo (temperatura 0,7 recomendada).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma documentada.
- No tiene capacidades de vision, audio ni modo de razonamiento activado (el autor indica explicitamente thinking desactivado).

## Casos de uso

- Reescritura de respuestas de Zhihu: el modelo transforma borradores generados por IA en respuestas con estilo mas humano, manteniendo la estructura argumental y los datos citados; adecuado para equipos de contenido que publican en esa plataforma.
- Edicion de ensayos para suplementos de periodico: permite pasar un borrador por el adaptador para reducir patrones repetitivos tipicos de LLM antes de la revision editorial humana.
- Prototipado de pipelines de RL para estilo: sirve como referencia reproducible de un flujo SFT + GRPO con recompensa de juez LLM, util para investigadores que disenan recompensas de naturalidad.
- Filtrado previo en cadenas de generacion de contenido: puede usarse como paso intermedio para diversificar el estilo de un corpus generado sinteticamente antes de entrenar otros modelos.
- Investigacion sobre deteccion de texto IA: las reescrituras del adaptador permiten construir pares (borrador IA, reescritura humanizada) para entrenar o evaluar clasificadores de deteccion.
- Experimentos academicos de evaluacion con juez LLM: el diseno de la evaluacion (30 borradores retenidos, 4 muestras, criterios de usabilidad) es replicable para comparar variantes de LoRA o de recompensa.

## Benchmarks y rendimiento

Datos de la evaluacion del autor (30 borradores retenidos x 4 muestras, juez gpt-6.2-sol):

| Modelo | Reescrituras usables | Gramatica/vocabulario (10 = sin errores) |
|---|---|---|
| Este adaptador (GRPO, ronda 10) | 18/119 (15 %) | 7,6 |
| Solo SFT, misma ejecucion de puntuacion | 6/120 (5 %) | 8,1 |
| Qwen3-4B sin entrenar | 3/114 (3 %) | 9,4 |

En 10 comparaciones dentro de la misma ejecucion, el modelo GRPO supero al modelo SFT en todas ellas (test de signos, p = 0,001). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para Qwen3-4B en precision completa se situa en torno a 8-10 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; el ejemplo de uso emplea `device_map="auto"` y `torch_dtype="auto"`.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion, aunque no hay datos publicados del adaptador.
- Opciones de despliegue: transformers + peft (unico flujo documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| humanize-qwen3-4b-k10 | 4.000 M (base) + LoRA r48 | no disponible | 15 % usables (evaluacion del autor) | Apache 2.0 | Hugging Face, adaptador PEFT |
| Qwen3-4B sin entrenar | 4.000 M | no disponible | 3 % usables (misma evaluacion) | Apache 2.0 | Hugging Face |
| Adaptador solo SFT (misma ejecucion) | 4.000 M (base) + LoRA | no disponible | 5 % usables | Apache 2.0 | no disponible como checkpoint separado |

No se dispone de comparativas con otros adaptadores de humanizacion de texto en chino en la informacion proporcionada.

## Limitaciones y advertencias

- Alrededor del 85 % de las reescrituras no alcanzan el umbral de "usable" definido por el autor; la principal debilidad son errores de gramatica y eleccion de palabra, mas frecuentes que en el modelo solo SFT.
- El mismo juez LLM (gpt-6.2-sol) genero la recompensa de entrenamiento y la evaluacion, lo que introduce riesgo de sobreajuste al juez; solo un grupo ciego fue revisado por humanos.
- Evaluado unicamente con borradores de DeepSeek en dos generos (ensayos y respuestas de Zhihu); el rendimiento fuera de esos dominios es desconocido.
- Puede alterar u omitir detalles del borrador; el autor recomienda verificar los hechos antes de usar una reescritura.
- Solo soporta chino; no hay soporte multilingue documentado.
- El prompt de inferencia esta fijado y otros prompts no han sido probados; el modo de razonamiento debe permanecer desactivado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios terminos que deben respetarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Flockenwirbel/humanize-qwen3-4b-k10
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
