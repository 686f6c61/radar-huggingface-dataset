# eigensmith/Qwen3-8B-Base-AWQ-3bit-gsm8k-calib

## Resumen

Qwen3-8B-Base-AWQ-3bit-gsm8k-calib es una version cuantizada a 3 bits del modelo base Qwen/Qwen3-8B-Base, publicada por el usuario eigensmith en Hugging Face. La cuantizacion se ha realizado con la tecnica AWQ mediante GPTQModel 7.15.0, con tamano de grupo 128, cuantizacion asimetrica e incluyendo la cabeza de salida (`output head`) en el proceso de cuantizacion. El calibrado se hizo con texto de GSM8K: 128 muestras de 2048 tokens con semilla 0.

El modelo resuelve un problema practico: reducir el espacio de almacenamiento y los requisitos de memoria de un modelo de 8B a aproximadamente 4,22 GB (medidos a partir de los recuentos de bits) manteniendo un rendimiento razonable en tareas de razonamiento matematico y comprension. Es relevante ahora porque permite desplegar modelos de 8B cuantizados a 3 bits en GPUs de consumo o en entornos con memoria limitada, aunque con las perdidas de precision asociadas a una cuantizacion tan agresiva.

Es una publicacion de experimentacion con descargas y likes a cero en el momento de la consulta, orientada a investigacion sobre cuantizacion (el proyecto asociado se llama `bits-vs-brains`), no un modelo de produccion consolidado. No se dispone de informacion sobre el pipeline ni de parametros verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (Qwen3), cuantizado con AWQ |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits, grupo de 128, asimetrica, cabeza de salida cuantizada |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4,2 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer de la familia Qwen3, y se cuantiza con AWQ (Activation-aware Weight Quantization) usando GPTQModel 7.15.0. La configuracion concreta es de 3 bits con tamano de grupo 128, modo asimetrico y cuantizacion tambien de la cabeza de salida. El conjunto de calibracion es GSM8K (128 muestras de 2048 tokens), con semilla 0.

Un detalle relevante del autor: el calibrado con GSM8K (y el entrenamiento de NanoQuant sobre ese dataset) usa la particion de entrenamiento de GSM8K, presentada en el formato de las preguntas de test. Esto significa que el conjunto de calibracion corresponde al dominio de las preguntas de evaluacion, lo que puede inflar ligeramente los resultados de GSM8K frente a un calibrado generico. Las puntuaciones se midieron expandiendo los pesos cuantizados de vuelta a 16 bits. No hay informacion disponible sobre datos de entrenamiento originales del modelo base ni sobre el uso de RLHF/DPO en este proceso de cuantizacion.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento matematico (evaluado con GSM8K, 57,7% estricto y 59,1% flexible).
- Comprension de sentido comun y conocimiento basico (evaluado con ARC-easy, ARC-challenge y PIQA).
- Modelado de lenguaje generico (perplejidad de 14,67 en WikiText-2).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en GPUs de consumo con memoria limitada: el modelo ocupa unos 4,22 GB segun los recuentos de bits, por lo que puede cargarse en GPUs consumer de 8 GB o superiores, permitiendo ejecutar un modelo de 8B en hardware donde la version en 16 bits no caberia.
- Experimentacion en cuantizacion: el repositorio forma parte del estudio `bits-vs-brains`, y sirve como referencia para comparar AWQ a 3 bits con otras configuraciones de bits, calibraciones y tecnicas.
- Evaluacion de calidad de modelos cuantizados: las metricas publicadas (GSM8K, ARC, PIQA, perplejidad de WikiText-2) permiten reproducir y auditar el impacto de la cuantizacion a 3 bits frente al modelo base.
- Razonamiento matematico en entornos con recursos limitados: el calibrado con GSM8K y el resultado de 57,7% en GSM8K estricto lo hacen adecuado para tareas de aritmetica y problemas verbales en despliegues ligeros.
- Prototipado de pipelines de generacion de texto en ingles: el formato safetensors y la carga con GPTQModel 7.15.0 permiten integrarlo en scripts de experimentacion.
- Investigacion sobre calibracion especifica de dominio: muestra como calibrar con un dataset concreto (GSM8K) afecta al rendimiento en el dominio de calibracion y en tareas generales (ARC, PIQA).
- Base para comparativas internas de cuantizacion: util como punto de partida para medir variaciones entre semillas, dado que el autor documenta variaciones de hasta 4,8 puntos en GSM8K.

## Benchmarks y rendimiento

| Medida | Valor |
|---|---|
| GSM8K, estricto | 57,7% |
| GSM8K, flexible | 59,1% |
| ARC-easy | 68,6% |
| ARC-challenge | 46,4% |
| PIQA | 74,4% |
| Perplejidad WikiText-2 (menor es mejor) | 14,67 |
| Tamano en GB (segun recuentos de bits) | 4,22 |

Evaluado con lm_eval 0.4.13: GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos; precision normalizada sobre opciones. Perplejidad sobre el split de test de WikiText-2 en ventanas de 2048 tokens. No hay datos comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,22 GB segun los recuentos de bits del autor; no se ha verificado el uso real de memoria en inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPUs consumer de 8 GB o mas, como RTX 3060 8 GB, RTX 3070, RTX 4060 Ti o superiores, aunque no hay confirmacion del autor.
- Caben en consumer GPU: si, previsiblemente en GPUs de 8 GB o superiores, sin datos de validacion.
- Opciones de despliegue: carga mediante GPTQModel 7.15.0 (`pip install gptqmodel==7.15.0`); no se ha indicado soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base-AWQ-3bit-gsm8k-calib | no disponible | no disponible | AWQ 3 bits, grupo 128 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | no disponible | no disponible | safetensors 16 bits | apache-2.0 | Hugging Face |
| Otros cuantizados AWQ de Qwen3-8B | no disponible | no disponible | AWQ | apache-2.0 | no disponible |

No disponible informacion de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Variabilidad por semilla: la mayoria de configuraciones se ejecutaron con una sola semilla; reejecutar una configuracion con otra semilla desplazo GSM8K hasta 4,8 puntos y el promedio zero-shot hasta 5,7 puntos.
- Trazabilidad de evaluacion limitada: no se guardaron las respuestas por pregunta, por lo que verificar una puntuacion requiere repetir la evaluacion.
- Riesgo de sobreajuste al dominio de calibracion: el calibrado con GSM8K usa el split de entrenamiento de GSM8K en el formato de las preguntas de test, lo que puede inflar la puntuacion en GSM8K.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero aplicable a cualquier modelo de lenguaje cuantizado.
- Cuantizacion agresiva: 3 bits con grupo 128 supone una perdida de precision notable frente al modelo base; la calidad de las respuestas puede degradarse en tareas no representadas en el calibrado.
- Licencia: apache-2.0, permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen/Qwen3-8B-Base.
- Estado experimental: 0 descargas y 0 likes; el proyecto asociado (`bits-vs-brains`) estaba en proceso de publicacion en el momento de la ficha.
- El enlace al repositorio de codigo puede no funcionar todavia.

## Enlaces

- Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-AWQ-3bit-gsm8k-calib
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Codigo de experimentos: https://github.com/eigensmith/bits-vs-brains (en publicacion, puede no estar disponible)
- Dataset de calibracion: https://huggingface.co/datasets/openai/gsm8k
