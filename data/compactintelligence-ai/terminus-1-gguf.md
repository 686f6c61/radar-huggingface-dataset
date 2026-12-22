# compactintelligence-ai/Terminus-1-GGUF

## Resumen

Terminus 1 GGUF es la distribucion cuantizada en formato GGUF del modelo Terminus 1, un modelo de lenguaje de 1,7 mil millones de parametros desarrollado por Compact Intelligence AI y orientado a inferencia en dispositivo (on-device) sobre CPU, con soporte nativo de ingles y siete idiomas indios: hindi, bengali, tamil, telugu, marathi, gujarati y kannada. El modelo parte de un checkpoint base recuperado de un proceso de continued pretraining (CPT update 720) sobre el tokenizer Spark-X2.5-1.7B, con una eficiencia de tokenizacion notablemente mejorada para lenguas indias.

La relevancia actual del modelo reside en su combinacion de tamano reducido (1,7B parametros), cuantizaciones de entre 1,22 y 1,94 GB, y ejecucion en CPU a velocidades utilizables (aproximadamente 22 tok/s en 4 hilos Xeon con Q4_K_M). Esto lo posiciona como una opcion práctica para despliegues locales en portatiles, moviles Android y entornos sin GPU, cubriendo un nicho multilingue indio que la mayoria de modelos pequenos no atiende.

Incluye modo de razonamiento (thinking) controlable mediante plantilla de chat, plantillas integradas para llama.cpp, Ollama y LM Studio, y variantes adicionales en MLX y ONNX publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica la variante exacta; el modelo base deriva del tokenizer Spark-X2.5-1.7B) |
| Parametros totales | 1.707.657.216 (aproximadamente 1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card recomienda iniciar con 8.192 tokens en escritorio |
| Tipos de cuantizacion | Q4_0 (1,22 GB), Q4_K_M (1,30 GB, por defecto), Q8_0 (1,94 GB); tambien existen variantes MLX BF16, MLX 8-bit, MLX 4-bit y ONNX |
| Idiomas soportados | Ingles (en), hindi (hi), bengali (bn), tamil (ta), telugu (te), marathi (mr), gujarati (gu), kannada (kn); se menciona tambien hinglish en tags |
| Licencia | Compact Open Model License v1.0 (gratuita para investigacion y para uso comercial por debajo de 1 millon de USD de ingresos anuales) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); tambien MLX y ONNX en repositorios separados |

## Arquitectura y entrenamiento

Terminus 1 es un modelo transformer denso de 1,7B parametros construido sobre el tokenizer de Spark-X2.5-1.7B. El checkpoint base publicado (Terminus 1 Base) corresponde a una recuperacion de un proceso de continued pretraining (CPT update 720), y el modelo asistente final se obtiene tras un post-entrenamiento posterior. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica mas destacable es la eficiencia del tokenizer en lenguas indias: frente al tokenizer base Spark-X2.5-1.7B, Terminus 1 reduce el numero de tokens en Belebele entre un 24,7% (hindi) y un 41,9% (telugu), con tamil (−34,2%), kannada (−32,2%), marathi (−28,7%), bengali (−28,6%) y gujarati (−27,0%) en el mismo rango, mientras que el ingles aumenta un 0,9%. Esta reduccion implica menor coste computacional y mayor contexto efectivo para lenguas indias. El modelo incorpora ademas un modo de razonamiento (thinking) activable mediante la plantilla de chat, con niveles de esfuerzo configurables.

## Capacidades

- Generacion de texto conversacional en ingles y siete idiomas indios, con ejemplos en la model card en hindi, tamil, telugu, bengali e ingles.
- Modo de razonamiento (thinking) controlable: activado por defecto en la plantilla de chat (`enable_thinking` con esfuerzo alto) y desactivable con `--think=false` en Ollama o `enable_thinking=False` en otros runtimes.
- Razonamiento multi-paso y cierre de razonamiento, verificado en las pruebas nativas de CPU.
- Aritmetica basica, verificada en las pruebas nativas de CPU.
- Soporte de conversaciones multi-turno mediante plantilla de chat integrada.
- Capacidad multilingue con eficiencia de tokenizacion optimizada para lenguas indias.
- No se mencionan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatil: con Q4_K_M (1,30 GB) y un contexto inicial de 8.192 tokens, el modelo puede ejecutarse en CPU sin GPU, gestionando conversaciones multi-turno en ingles o en cualquiera de los siete idiomas indios soportados.
- Atencion al cliente en lenguas indias: la reduccion de tokens del 25-42% en hindi, tamil, telugu, kannada, marathi, bengali y gujarati permite procesar mas texto dentro del mismo presupuesto de contexto, abaratando el coste por consulta en despliegues de soporte regional.
- Aplicacion movil Android on-device: la app de Compact Intelligence usa Q4_K_M como variante por defecto, lo que permite ofrecer asistencia conversacional sin conexion en telefonos con memoria limitada.
- Generacion de contenido educativo en lenguas indias: los ejemplos de la model card (explicar la fotosintesis en bengali o contar una historia en telugu) ilustran su uso para materiales didacticos en idiomas con poca cobertura en modelos pequenos.
- Prototipado y evaluacion de modelos: al estar disponible en GGUF, MLX y ONNX, el modelo sirve para probar pipelines de inferencia local en distintos runtimes (llama.cpp, Ollama, LM Studio) antes de escalar a modelos mayores.
- Base para fine-tuning o adaptacion: el checkpoint Terminus 1 Base se publica explicitamente como base para adaptacion, con procedencia y limitaciones documentadas.
- Ejecucion en entornos sin GPU: con aproximadamente 22 tok/s en 4 hilos Xeon, el modelo es viable en servidores CPU o estaciones de trabajo sin acelerador, por ejemplo para tareas de generacion de texto por lotes.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modo thinking high (no equiparado en computo) del modelo asistente en BF16, no a las cuantizaciones GGUF:

| Benchmark | Resultado |
|---|---|
| Indic-ARC | 84,0 |
| Indic-MMLU-Pro | 45,6 |
| English MMLU | 65,5 |

Eficiencia del tokenizer (cambio en tokens Belebele frente al tokenizer base Spark-X2.5-1.7B, 100 pasajes por idioma):

| Idioma | Cambio en tokens |
|---|---|
| Telugu | −41,9% |
| Tamil | −34,2% |
| Kannada | −32,2% |
| Marathi | −28,7% |
| Bengali | −28,6% |
| Gujarati | −27,0% |
| Hindi | −24,7% |
| Ingles | +0,9% |

Rendimiento en CPU (Q4_K_M, 1,30 GB, `llama-bench`): 22,3 ± 0,70 tok/s de generacion en 4 hilos Xeon y 248 tok/s de procesamiento de prompt. La model card indica que no se han ejecutado benchmarks completos sobre las variantes cuantizadas; las tres variantes pasaron pruebas nativas de CPU de respuestas multilingues, cierre de razonamiento y aritmetica.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_0 1,22 GB, Q4_K_M 1,30 GB, Q8_0 1,94 GB (tamanos decimales); el modelo cabe holgadamente en RAM de sistema, sin necesidad de GPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU. En Apple Silicon se ofrece la variante MLX 4-bit.
- Cabe en GPU consumer: si, con cualquier GPU con al menos 2 GB de VRAM libre, aunque el caso de uso principal es CPU.
- Opciones de despliegue: llama.cpp (runtime compatible Spark2_5, build b10829 o superior), Ollama (`ollama run compactintelligence/terminus-1 --think=false` o `hf.co/compactintelligence-ai/Terminus-1-GGUF:Q4_K_M`), LM Studio, MLX en Apple Silicon, ONNX y aplicacion Android de Compact Intelligence.
- Latencia y throughput: aproximadamente 22 tok/s de generacion y 248 tok/s de prompt processing en 4 hilos Xeon con Q4_K_M. El modo thinking de esfuerzo alto puede tardar mas y agotar el presupuesto de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Terminus 1 GGUF | 1,7B | No disponible (recomendado iniciar en 8.192) | 8 (en + 7 indios) | Compact Open Model License v1.0 | GGUF, MLX, ONNX |
| Spark-X2.5-1.7B | 1,7B | No disponible | No disponible | No disponible | No disponible |
| Alternativas de 1-2B en llama.cpp | No disponible | No disponible | Mayoritariamente ingles | Variables | GGUF |

La comparativa detallada con modelos de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el tokenizer de Spark-X2.5-1.7B, frente al cual Terminus 1 reduce entre un 24,7% y un 41,9% los tokens en lenguas indias.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo de 1,7B, la fiabilidad factual en dominios especializados no esta garantizada.
- Limitaciones de contexto: la longitud maxima de contexto no se especifica; la model card recomienda empezar con 8.192 tokens y ampliar segun memoria. El modo thinking de esfuerzo alto puede consumir el presupuesto de salida.
- Cobertura de idiomas: el modelo cubre ingles y siete lenguas indias; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: la Compact Open Model License v1.0 es gratuita para investigacion y para uso comercial solo por debajo de 1 millon de USD de ingresos anuales; por encima es necesario contactar con el autor.
- Caveat de evaluacion: los benchmarks publicados corresponden al modelo BF16 en modo thinking high y no estan equiparados en computo; no se han ejecutado benchmarks completos sobre las cuantizaciones GGUF, solo pruebas nativas de CPU.
- Dependencia de runtime: se requiere un runtime llama.cpp compatible con Spark2_5 (build b10829 o superior) y conservar la configuracion del modelo suministrada.
- El checkpoint base (Terminus 1 Base) tiene procedencia y limitaciones propias documentadas en su model card; las puntuaciones de benchmarks del asistente no aplican al checkpoint base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Modelo BF16: https://huggingface.co/compactintelligence-ai/Terminus-1
- Modelo base para adaptacion: https://huggingface.co/compactintelligence-ai/Terminus-1-Base
- Variante MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Variante MLX 4-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- Variante ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Demo en navegador: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Blog de investigacion: https://compactintelligence.in/blog/terminus-1
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
- Aplicacion Android: https://compactintelligence.in/terminus
