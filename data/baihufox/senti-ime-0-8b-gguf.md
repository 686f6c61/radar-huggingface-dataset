# baihufox/senti-ime-0.8B-GGUF

## Resumen

chengyi-hai (海) es un modelo de lenguaje de 0,8B parametros derivado de Qwen/Qwen3.5-0.8B mediante un ajuste fino con LoRA y posterior fusion de pesos, desarrollado por el usuario baihufox. Forma parte de la familia chengyi-ime, un conjunto de modelos escalonados por tamano (滴 de 19M, 瀾 de 264M y 海 de 0,8B) destinados al motor de entrada chengyi-ime, una herramienta de teclado predictivo. El modelo se distribuye unicamente en formato GGUF cuantizado Q8_0 (aproximadamente 775 MB) y esta especializado en continuacion de texto en chino tradicional con convenciones de escritura de Taiwan.

El problema que aborda es acotado pero concreto: la generacion de continuaciones de texto coherentes y estilisticamente consistentes para un teclado predictivo en chino tradicional, evitando los fallos tipicos de los modelos base pequenos en este idioma, como la aparicion de caracteres simplificados, bucles de repeticion o respuestas con tono de atencion al cliente. Se trata, por tanto, de un modelo de nicho orientado a una aplicacion de escritura asistida y no de un modelo de proposito general.

La relevancia de esta ficha es limitada en terminos de rendimiento absoluto, pero resulta ilustrativa como ejemplo de ajuste fino eficiente: el autor reporta un entrenamiento LoRA de unos 8,5 minutos en una sola RTX A5000 con aproximadamente 1,1M tokens, y una reduccion de la perplejidad en validacion de 18,19 a 8,18 en el conjunto generado. La licencia Apache-2.0 heredada del modelo base facilita su reutilizacion, aunque el corpus de entrenamiento no es publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, arquitectura `qwen35` en GGUF) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud maxima de 512 tokens) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | zh (chino tradicional, convenciones de Taiwan) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`chengyi-hai-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 752 millones de parametros. Sobre el se aplico un ajuste fino con LoRA unicamente en las capas lineales del modelo de lenguaje, manteniendo congelada la torre de vision del modelo base. Los hiperparametros reportados son r=32, alpha=64, dropout=0,05, tasa de aprendizaje 2e-4 con programacion coseno y 50 pasos de calentamiento, batch efectivo de 16 (4 x acumulacion de gradiente 4), longitud maxima de 512 tokens y precision bf16. Se entrenaron dos epocas en una sola RTX A5000 durante aproximadamente 8,5 minutos, y se selecciono el checkpoint de la primera epoca por presentar mejor perplejidad en el conjunto de validacion manuscrito. Tras el entrenamiento, los pesos LoRA se fusionaron con el modelo base y se convirtieron a GGUF Q8_0.

El corpus de entrenamiento, no publicado, consta de dos componentes: 4.576 articulos generados por un modelo local de 27B, sometidos a conversion de simplificado a tradicional con OpenCC (s2twp), eliminacion de emojis, normalizacion de «臺» a «台» y deduplicacion; y 264 articulos manuscritos (aproximadamente 56.500 tokens) redactados por Claude, de los cuales 26 se reservaron para validacion y los 238 restantes se repitieron tres veces durante el entrenamiento. El total de tokens de entrenamiento ronda 1,1M. No se reporta uso de RLHF ni DPO; el ajuste es puramente supervisado sobre texto de continuacion.

## Capacidades

- Generacion y continuacion de texto libre en chino tradicional, orientada a completar frases a partir de un prefijo.
- Normalizacion de variantes ortograficas hacia las convenciones de Taiwan (uso de «台» en lugar de «臺», ausencia de caracteres simplificados).
- Reduccion de bucles de repeticion y de respuestas con tono de atencion al cliente respecto al modelo base, segun la comparacion cualitativa del autor.
- Generacion de texto plano sin modo de razonamiento explicito, sin etiquetas think y sin capacidades de vision activas (la torre de vision del modelo base queda congelada y el uso previsto es solo textual).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue practicamente inexistente: el entrenamiento y la evaluacion se limitan al chino tradicional.

## Casos de uso

- Prediccion de texto en teclados y motores de entrada: el modelo recibe el texto ya escrito por el usuario y propone continuaciones de hasta 80 tokens, integrandose en el flujo de chengyi-ime para sugerir la siguiente frase mientras se escribe en chino tradicional.
- Autocompletado de frases en aplicaciones de mensajeria: dado un prefijo conversacional, el modelo genera continuaciones breves y naturales con registro informal, adecuado para chats y correo electronico cotidiano.
- Estandarizacion de variantes ortograficas en pipelines editoriales: al haber sido entrenado con normalizacion explicita hacia las formas de Taiwan, puede emplearse como paso de postproceso para homogeneizar texto generado por otros sistemas.
- Generacion de texto de relleno y borradores en entornos de escritura: util para producir parrafos de continuacion rapidos en herramientas de redaccion, dado su bajo coste de inferencia en CPU.
- Despliegue en dispositivos con recursos limitados: al ocupar aproximadamente 775 MB en Q8_0, puede ejecutarse en equipos sin GPU dedicada mediante llama.cpp, lo que lo hace apto para aplicaciones de escritorio o moviles con requisitos de memoria modestos.
- Experimentacion academica sobre ajuste fino eficiente: sirve como caso de referencia reproducible para estudiar el efecto de LoRA con corpus pequenos (1,1M tokens) sobre modelos por debajo de 1B en una unica GPU de gama media.

## Benchmarks y rendimiento

El autor unicamente publica perplejidad en validacion, no resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Modelo | Perplejidad validacion generada (228 articulos) | Perplejidad validacion manuscrita (26 articulos) |
|---|---|---|
| Qwen3.5-0.8B base (antes del ajuste) | 18,19 | 23,97 |
| chengyi-hai, epoca 1 (adoptado) | 8,18 | 14,78 |
| chengyi-hai, epoca 2 | 8,06 | 19,39 |

No se han publicado resultados de benchmarks estandar en la informacion disponible. La comparacion cualitativa de continuacion (5 prompts, decodificacion greedy, 80 tokens) es meramente descriptiva y el propio autor advierte que no representa una evaluacion integral de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1 GB con la cuantizacion Q8_0 publicada; no se ofrecen otras cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre es suficiente; el entrenamiento se realizo en una RTX A5000, pero la inferencia no requiere hardware de ese nivel.
- Compatibilidad con GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090, entre otras) e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (referencia explicita del autor con `llama-cli`), y por extension los runners compatibles con GGUF como Ollama o llama-cpp-python; no se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que el modelo no se ha probado cargandolo realmente en el runtime de llama.cpp, solo mediante comprobacion estructural del archivo GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| chengyi-hai (este modelo) | 0,8B | no disponible | zh (tradicional) | Apache-2.0 | GGUF Q8_0 | Ajuste LoRA para continuacion en chino tradicional |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | multilingue | Apache-2.0 | safetensors y derivados | Modelo generalista; el autor reporta perplejidad de 18,19 frente a 8,18 del ajustado |
| chengyi-lan | 264M | no disponible | zh (tradicional) | Apache-2.0 | no disponible en la informacion | Version intermedia de la misma familia, orientada al mismo motor de entrada |
| chengyi-di | 19M | no disponible | zh (tradicional) | Apache-2.0 | no disponible en la informacion | Version minima integrada directamente en el motor de entrada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria (por ejemplo, otros modelos de menos de 1B ajustados para chino tradicional), por lo que la comparacion se limita a la familia chengyi-ime y al modelo base.

## Limitaciones y advertencias

- El corpus de entrenamiento es mayoritariamente generado por un modelo de 27B (el material manuscrito representa aproximadamente el 5%), por lo que el estilo de escritura hereda sesgos del generador y la personalizacion resulta limitada.
- Al ser un modelo de 0,8B, las continuaciones largas pueden entrar en repeticiones o desviarse del tema, y no hay garantia de correccion factual.
- La validacion manuscrita cuenta solo con 26 articulos, de modo que las cifras de perplejidad tienen alta varianza y deben interpretarse como orientativas.
- El modelo no se ha cargado en el runtime real de llama.cpp; solo se verifico la estructura del archivo GGUF y la finitud de los tensores. Existe riesgo de fallo de carga no detectado.
- Durante la conversion a Q8_0, numpy emitio una advertencia de cast; el autor no comparo numericamente los pesos antes y despues de la cuantizacion.
- El modelo esta entrenado exclusivamente para chino tradicional con convenciones de Taiwan; su rendimiento en chino simplificado, otros idiomas o tareas instructivas no esta caracterizado.
- No dispone de modo de razonamiento, tool calling ni capacidades multimodales activas, pese a heredar la arquitectura del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento no es publico, lo que limita la reproducibilidad y la auditoria de sesgos.
- El uso previsto es la continuacion de texto en un motor de entrada; emplearlo como asistente conversacional o en tareas de alta exigencia factual no esta respaldado por la evaluacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baihufox/senti-ime-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del motor de entrada chengyi-ime: https://github.com/baihufox3210/chengyi-ime
- Version minima de la familia (滴): https://huggingface.co/baihufox/chengyi-di
- Version intermedia de la familia (瀾): https://huggingface.co/baihufox/chengyi-lan
- Version de 0,8B (海): https://huggingface.co/baihufox/chengyi-hai
