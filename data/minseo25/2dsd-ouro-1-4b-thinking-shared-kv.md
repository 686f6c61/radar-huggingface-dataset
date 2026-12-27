# minseo25/2dsd-ouro-1.4b-thinking-shared-kv

## Resumen
2dsd-ouro-1.4b-thinking-shared-kv es una adaptación del modelo Ouro-1.4B-Thinking de ByteDance, publicada por minseo25, preparada como target de decodificación especulativa dentro del marco 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models). El modelo conserva la arquitectura de bucle (R = 4 loops) y el tokenizador del original, pero incorpora una regla de compartición de caché KV entre bucles con una ventana local de W = 64 tokens.

La motivación es reducir el coste de memoria y cómputo del decoding especulativo en modelos con bucles, permitiendo que las consultas de distintos niveles de profundidad compartan las entradas KV del último bucle fuera de la ventana local. Con 1.434 millones de parámetros, el modelo está pensado para servir como verificador (target) en pipelines de 2DSD junto a un drafter emparejado.

La relevancia actual radica en que la decodificación especulativa se ha consolidado como técnica estándar para acelerar la inferencia de LLMs, y esta variante demuestra cómo adaptar dicha técnica a arquitecturas de tipo looped. El modelo se publica bajo licencia Apache-2.0 y en formato safetensors con código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de inferencia (looped LM, R = 4 loops), compartición de caché KV entre capas del último bucle |
| Parametros totales | 1.434.652.673 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (código personalizado, requiere el repositorio 2DSD para ejecución) |

## Arquitectura y entrenamiento
El modelo parte de ByteDance/Ouro-1.4B-Thinking, un modelo de lenguaje con arquitectura de bucles que aplica R = 4 iteraciones de cómputo por token. La adaptación introduce una regla de compartición de la caché KV entre bucles: para los tokens confirmados fuera de una ventana local de W = 64 tokens, las consultas de todos los niveles de bucle leen una caché KV compartida correspondiente al último bucle. Dentro de la ventana local, cada consulta lee sus propias entradas KV, de modo que las consultas concurrentes entre profundidades solo comparten entradas ya confirmadas. También se mantiene la caché KV de la primera capa del primer bucle, y el prompt se prellena una sola vez con atención por bucle.

El ajuste se realizó mediante fine-tuning completo con destilación automática en dos pasadas (two-pass self-distillation), durante una época sobre 128 millones de tokens procedentes de OpenThoughts3, empleando cuatro GPU H100 durante 3,4 horas. La arquitectura, el tokenizador y la plantilla de chat son idénticos a los del modelo base.

## Capacidades
- Generación de texto autoregresiva con modo de razonamiento (thinking) heredado del modelo base.
- Razonamiento matemático básico y problemas de tipo competitivo: el ejemplo de la model card emplea una pregunta sobre la suma de los primeros 100 enteros positivos.
- Conversación multiturno (etiqueta `conversational` y plantilla de chat igual a la del base).
- Compatibilidad con decodificación especulativa 2DSD: el modelo actúa como verificador (target) y conserva las salidas greedy y la distribución de muestreo del base.
- Decodificación greedy por defecto; muestreo configurable con temperatura y top-p (por ejemplo, temperatura 0,6 y top-p 0,95).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Investigación en decodificación especulativa: usar el modelo como target en el pipeline 2DSD junto a su drafter para medir la velocidad de generación frente al Ouro-1.4B-Thinking original, aprovechando que la ventana W = 64 reduce el número de entradas KV por bucle.
- Demostraciones de razonamiento matemático en entornos de investigación: el modelo mantiene el modo thinking del base y puede resolver problemas aritméticos y de razonamiento paso a paso con decodificación greedy, útil como caso de prueba en notebooks didácticos.
- Evaluación de compartición de caché KV: el modelo sirve para experimentar con reglas de sharing por ventana local W (por ejemplo, comparar W = 32 frente a W = 64) y analizar el impacto en calidad y latencia, ya que el código de 2DSD expone la regla de sharing.
- Reproducción de resultados del artículo 2DSD: investigadores que quieran replicar los experimentos del paper arXiv:2612.35772 pueden cargar exactamente este checkpoint como target para Ouro-1.4B-Thinking.
- Prototipado educativo de arquitecturas looped: el modelo permite estudiar el comportamiento de modelos con bucles (R = 4) en un tamaño manejable (1,4B parámetros) sin necesidad de infraestructura de gran escala.
- Integración en pipelines de generación con restricciones de memoria: en entornos donde el coste de la caché KV domina el presupuesto de memoria, la compartición de KV entre bucles reduce el espacio necesario frente al modelo base, siempre que se ejecute a través del repositorio 2DSD.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, GSM8K, HumanEval u otros benchmarks, ni comparativas cuantitativas con el modelo base.

## Requisitos de hardware
- VRAM estimada: no disponible explícitamente; con 1.434 millones de parámetros en fp16 el peso del modelo ocupa aproximadamente 2,9 GB (tamaño del repositorio), a lo que habría que sumar la caché KV y el overhead del runtime 2DSD.
- GPU recomendadas: las H100 se emplearon solo para el fine-tuning (cuatro unidades durante 3,4 horas); para inferencia no se especifican GPU concretas.
- Cabida en GPU de consumo: no confirmado en la información disponible; por tamaño (1,4B en safetensors de 2,9 GB) cabría previsiblemente en tarjetas con 8-16 GB de VRAM, pero requiere el runtime de 2DSD.
- Opciones de despliegue: el modelo está pensado para ejecutarse con el repositorio SqueezeAILab/2DSD (`--model ouro-1.4b-thinking`). No se mencionan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minseo25/2dsd-ouro-1.4b-thinking-shared-kv | 1,43B | no disponible | Looped LM (R=4), shared-KV W=64 | Apache-2.0 | Hugging Face + repo 2DSD |
| ByteDance/Ouro-1.4B-Thinking (base) | 1,43B | no disponible | Looped LM (R=4) | Apache-2.0 | Hugging Face |
| Otros targets de 2DSD (drafter emparejado) | no disponible | no disponible | no disponible | no disponible | repo SqueezeAILab/2DSD |

La comparativa principal es frente al modelo base ByteDance/Ouro-1.4B-Thinking: misma arquitectura, tokenizador y plantilla de chat, con la diferencia de la regla de compartición de KV (W = 64) y el fine-tuning con destilación sobre 128M tokens de OpenThoughts3. No se dispone de datos de rendimiento comparados.

## Limitaciones y advertencias
- Requiere código personalizado (`custom_code`): no es un checkpoint cargable directamente con `transformers` estándar sin la regla de compartición de KV implementada en el repositorio 2DSD.
- El modelo está diseñado para servir como target en 2DSD; usarlo de forma aislada sin el drafter puede no aportar la aceleración esperada.
- Fine-tuning limitado a una época y 128M tokens de OpenThoughts3: el dominio de entrenamiento está sesgado hacia datos de razonamiento (open-thoughts); el comportamiento fuera de ese dominio no está evaluado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de que la compartición de KV con W = 64 preserve la calidad del base en todas las tareas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no documentada; no debe asumirse soporte de contextos largos.
- Riesgo de alucinación inherente a modelos de 1,4B; no hay datos de mitigación o tasas de error.
- Licencia Apache-2.0 heredada del base, pero conviene revisar las condiciones de uso de los datos de OpenThoughts3 si se va a redistribuir derivados.
- El modo thinking del base puede mencionarse con etiquetas think en la plantilla de chat; no se documentan aquí formatos más allá de la plantilla de chat del base.

## Enlaces
- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Repositorio de código 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Referencia arXiv: 2612.35772
