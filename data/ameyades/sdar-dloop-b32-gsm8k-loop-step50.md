# ameyades/sdar-dloop-b32-gsm8k-loop-step50

## Resumen

SDAR-dloop-b32-gsm8k-loop-step50 es un checkpoint de ajuste fino mediante GRPO en bucle (looped GRPO) sobre el modelo base JetLM/SDAR-1.7B-Chat-b32, desarrollado por el usuario ameyades. El modelo pertenece a la familia de modelos de difusion por bloques (block-diffusion / dLLM) para generacion de texto, una alternativa a los transformers autoregresivos clasicos en la que la generacion se realiza desruidificando bloques de tokens en paralelo.

El checkpoint corresponde al paso global 50 de un segundo estadio de entrenamiento con LoRA en bucle de rango 32 aplicado a las capas 14-19, partiendo del paso 25 del estadio anterior. El objetivo del ajuste es mejorar el razonamiento matematico en GSM8K, logrando un avg@3 del 76,12% frente al 71,90% del modelo congelado, con un any@3 del 88,25%. El modelo tiene 2.043.409.408 parametros y un tamano de repositorio de 4,1 GB en formato safetensors.

Su relevancia radica en que documenta una receta concreta de RL (GRPO) sobre arquitecturas de difusion por bloques, un area emergente en la que los modelos de difusion de lenguaje estan empezando a competir con los LLM autoregresivos en tareas de razonamiento, y en que publica el harness de evaluacion completo con hiperparametros reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | block-diffusion (dLLM), backbone SDAR-1.7B-Chat-b32 |
| Parametros totales | 2.043.409.408 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura SDAR (block-diffusion), un modelo de difusion de lenguaje (dLLM) en el que la generacion de texto se realiza mediante desruidificacion iterativa de bloques de tokens de tamano 32. En la evaluacion oficial se emplean 32 pasos de denoising con la estrategia low_confidence_dynamic y un umbral de 0,90, generando hasta 2.000 tokens nuevos con temperatura 1,0, top-p 1,0 y top-k 0.

El ajuste fino se realizo con GRPO en bucle (looped GRPO) sobre el checkpoint base JetLM/SDAR-1.7B-Chat-b32. Se aplico un LoRA en bucle de rango 32 en las capas 14-19, con pasadas extra unicamente. El segundo estadio de entrenamiento uso una tasa de aprendizaje de 1,5e-5 y un peso KL de 0,04. El directorio checkpoint-step-25 corresponde al paso 25 de ese segundo estadio, que equivale al paso global 50. El backbone tiene SHA256 de sonda64 fac1a29ca61415d3dcd9675d y SHA256 completo 5c0de8985f8251103586c1a1.

## Capacidades

- Generacion de texto mediante difusion por bloques con 32 pasos de denoising y estrategia low_confidence_dynamic.
- Razonamiento matematico: ajustado especificamente para problemas de aritmetica de varios pasos (GSM8K) y evaluado tambien en MATH-500.
- Capacidad conversacional heredada del modelo base SDAR-1.7B-Chat-b32 (tag conversational).
- Salida en formato LaTeX con caja estricta (\boxed{}) para respuestas matematicas, segun el harness de evaluacion.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o capacidades multilingues en la informacion proporcionada.

## Casos de uso

- Evaluacion de recetas de RL sobre dLLM: el checkpoint sirve como referencia reproducible para investigar el efecto de GRPO en bucle sobre modelos de difusion por bloques, con harness de evaluacion detallado (block 32, 32 pasos, semilla 42, 3 muestras).
- Razonamiento matematico en problemas de primaria y secundaria: el modelo puede resolver problemas de aritmetica de varios pasos de GSM8K con un avg@3 del 76,12%, adecuado para experimentos de investigacion en razonamiento.
- Generacion de soluciones con formato LaTeX: al estar entrenado con salida \boxed{}, puede integrarse en pipelines que requieran respuestas matematicas estructuradas y verificables automaticamente.
- Investigacion en decodificacion paralela: al ser un modelo de difusion por bloques, permite estudiar estrategias de denoising dinamico (low_confidence_dynamic) y comparar latencia frente a decodificacion autoregresiva.
- Fine-tuning incremental: al partir de un LoRA en bucle sobre capas 14-19, sirve como punto de partida para experimentos de ajuste continuado con GRPO u otras tecnicas de RL.
- Benchmarking de modelos dLLM: util como baseline para comparar el rendimiento de arquitecturas de difusion de lenguaje frente a LLM autoregresivos de tamano similar en tareas de matematicas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Referencia (modelo congelado) |
|---|---|---|---|
| GSM8K (test completo, 1.319 problemas) | avg@3 | 76,12% | 71,90% (+4,22) |
| GSM8K | any@3 | 88,25% | no disponible |
| MATH-500 | avg@3 | 49,73% | 49,93% (-0,20) |

El harness oficial de evaluacion usa: block 32, 32 pasos de denoising, estrategia low_confidence_dynamic, umbral 0,90, 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, 3 muestras, caja estricta \boxed{}, semilla 42. La metrica principal es avg@3 sobre el conjunto de test completo de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 2.043.409.408 parametros, en precision completa (fp32) se requeririan aproximadamente 8,2 GB solo para pesos; en bf16 unos 4,1 GB; en cuantizacion de 8 bits unos 2 GB y en 4 bits unos 1 GB, estimaciones teoricas no confirmadas por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por tamano (2.043 millones de parametros) es plausible que quepa en GPU de consumo con cuantizacion, pero no hay datos confirmados.
- Opciones de despliegue: el modelo usa la libreria transformers y tiene el tag endpoints_compatible, lo que sugiere compatibilidad con endpoints gestionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion usa 32 pasos de denoising por generacion, lo que implica un coste computacional superior al de un modelo autoregresivo de tamano similar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ameyades/sdar-dloop-b32-gsm8k-loop-step50 | 2.043.409.408 | no disponible | 76,12% avg@3 | no disponible | Hugging Face |
| JetLM/SDAR-1.7B-Chat-b32 (base congelado) | no disponible | no disponible | 71,90% avg@3 | no disponible | Hugging Face |
| Otros modelos dLLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos comparables en la informacion proporcionada, salvo el modelo base congelado.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base JetLM/SDAR-1.7B-Chat-b32 antes de cualquier uso en produccion.
- Idiomas soportados no disponibles: el ajuste se realizo exclusivamente sobre GSM8K (ingles), por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar razonamientos plausibles pero incorrectos; el harness exige caja estricta \boxed{} para extraer la respuesta final, lo que mitiga pero no elimina el problema.
- Regresion en MATH-500: el ajuste mejora GSM8K (+4,22 puntos) pero empeora ligeramente MATH-500 (-0,20 puntos), lo que sugiere sobreajuste al dominio de GSM8K.
- Longitud de contexto no disponible: no se puede confirmar la ventana maxima soportada; el harness limita la generacion a 2.000 tokens nuevos.
- Coste de inferencia: al ser un modelo de difusion por bloques con 32 pasos de denoising, la latencia por token generado es mayor que en un modelo autoregresivo equivalente.
- Checkpoint de investigacion: el modelo tiene 0 descargas y 0 likes en el Hub, y su nombre indica que es un checkpoint intermedio de un experimento (paso global 50), no un modelo final pulido para produccion.
- Sin datos de sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-loop-step50
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
