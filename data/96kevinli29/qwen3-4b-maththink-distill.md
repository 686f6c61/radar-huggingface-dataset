# 96kevinli29/Qwen3-4B-MathThink-Distill

## Resumen

Qwen3-4B-MathThink-Distill es un conjunto de cuatro ajustes finos (fine-tunings) completos del modelo base Qwen/Qwen3-4B-Base, publicados por el usuario 96kevinli29. Cada variante se ha entrenado para resolver problemas matematicos mediante razonamiento largo paso a paso (long chain-of-thought), y cada una utiliza trazas de razonamiento procedentes de una fuente distinta: DeepSeek-R1, Qwen3.8-27B, Gemma 4 26B-A4B e Inkling 2 Mini. El objetivo es estudiar como la procedencia de las trazas de destilacion afecta al rendimiento final del modelo pequeno.

El modelo parte de la arquitectura Qwen3 de 4.000 millones de parametros y se distribuye en cuatro subcarpetas independientes, cada una con pesos completos en safetensors y bfloat16. El repositorio ocupa 32,2 GB, coherente con cuatro copias del modelo. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Es relevante ahora porque documenta de forma transparente un experimento de destilacion de razonamiento matematico con resultados medidos en AIME 2025, AIME 2026 y GPQA Diamond, y porque el autor advierte de que el entrenamiento se realizo con pesos entrenables en bfloat16, lo que provoco perdida de actualizaciones pequenas. Debe tratarse, por tanto, como una linea base de baja precision y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.000 millones (aproximado, segun el modelo base Qwen3-4B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso secuencias de hasta 16.384 tokens |
| Tipos de cuantizacion | no se publican artefactos cuantizados; los pesos se distribuyen en bfloat16 |
| Idiomas soportados | ingles (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Base, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. El ajuste fino es completo (no LoRA) sobre 5.314 trazas matematicas verificadas como correctas por variante, con 5 epocas, tamano de lote 32, tasa de aprendizaje 2e-5 y longitud de secuencia de hasta 16k tokens; el checkpoint final corresponde al paso 830. El token de fin de secuencia se fija en `<|im_end|>` y el sufijo de prompt utilizado es "Please reason step by step, and put your final answer within \boxed{}.".

La innovacion principal es metodologica: se comparan cuatro fuentes de trazas de razonamiento (DeepSeek-R1 via OpenR1-Math-220k, Qwen3.8-27B, Gemma 4 26B-A4B e Inkling 2 Mini) sobre el mismo modelo base y el mismo esquema de entrenamiento. El autor senala una limitacion tecnica importante: los pesos entrenables se almacenaron en bfloat16 durante el entrenamiento, de modo que muchas actualizaciones pequenas se redondearon y se perdieron. Esto convierte a los modelos en una linea base de baja precision. El modelo genera su razonamiento dentro de etiquetas think y cierra la respuesta con `\boxed{}`.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con cadenas de pensamiento largas.
- Modo de razonamiento explicito mediante etiquetas think, con respuesta final encapsulada en `\boxed{}`.
- Resolucion de problemas de competicion (AIME) y de nivel avanzado (GPQA Diamond) en ingles.
- Generacion de texto estandar heredada del modelo base Qwen3-4B-Base.
- No se ha entrenado para tool calling ni function calling.
- No se ha entrenado para uso como agente ni para razonamiento multi-paso con herramientas.
- Capacidades multilingues no garantizadas: solo se declara ingles.
- No dispone de vision ni audio.

## Casos de uso

- Investigacion sobre destilacion de razonamiento: comparar en igualdad de condiciones como afecta la fuente de trazas (R1 frente a modelos propietarios o de terceros) al rendimiento de un modelo de 4B en AIME y GPQA.
- Reproduccion de experimentos academicos: servir de linea base de baja precision para estudiar el efecto del redondeo en bfloat16 durante el ajuste fino completo.
- Generacion de soluciones matematicas comentadas: producir cadenas de razonamiento paso a paso utiles como material didactico o para anotacion de datasets.
- Evaluacion de pipelines de razonamiento largo: probar estrategias de presupuesto de tokens (16.384) y decodificacion (temperatura 0,6, top-p 0,95, top-k 20) en entornos controlados.
- Filtrado y aumento de datos: generar trazas candidatas que luego se verifican con un comprobador simbolico antes de incorporarlas a un corpus de entrenamiento.
- Pruebas de robustez y analisis de fallos: estudiar los casos en que el modelo agota el presupuesto de tokens o entra en bucles repetitivos, un fenomeno documentado por el autor.
- Despliegue experimental en vLLM: descargar una unica subcarpeta y servirla como endpoint de generacion de texto para pruebas internas.

## Benchmarks y rendimiento

Datos publicados por el autor. Precision en porcentaje en modo thinking, temperatura 0,6, top-p 0,95, top-k 20, presupuesto de 16.384 tokens y coincidencia estricta de respuesta (una respuesta truncada antes de la respuesta final cuenta como incorrecta). AIME es avg@32 y GPQA Diamond es avg@4.

| Variante (fuente de trazas) | AIME 2025 | AIME 2026 | GPQA Diamond |
|---|---|---|---|
| deepseek-r1 (OpenR1-Math-220k) | 19,8 | 20,6 | 26,5 |
| qwen3.8-27b | 8,0 | 7,8 | 24,5 |
| gemma-4-26b-a4b | 8,0 | 8,3 | 6,9 |
| inkling-2-mini | 8,0 | 5,1 | 16,5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos, mas cache KV; en la practica se recomiendan 16 GB o mas para secuencias largas de hasta 16k tokens.
- GPU recomendadas para produccion o evaluacion a gran escala: A100 (40/80 GB) o H100, especialmente para lotes grandes y contextos de 16k.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 y en GPUs de 16 GB con cuantizacion a 8 bits; en 4 bits podria caber en 8-12 GB, aunque no se publican artefactos GGUF oficiales.
- Opciones de despliegue: transformers (soporte nativo con subfolder), vLLM (descargando una carpeta y pasando la ruta local). No se documentan soportes de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El razonamiento largo y el presupuesto de 16.384 tokens implican latencias altas por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-MathThink-Distill | ~4B | no disponible (entrenado a 16k) | AIME 2025: 19,8 (mejor variante); GPQA: 26,5 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | ~4B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | no disponible en esta ficha | licencia del modelo base | Hugging Face |

No se dispone de datos comparativos verificados de otros modelos de 4B especializados en matematicas dentro de la informacion proporcionada; los valores de las alternativas se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- Entrenamiento de baja precision: los pesos entrenables se guardaron en bfloat16, por lo que muchas actualizaciones pequenas se redondearon; el autor lo describe como linea base de baja precision.
- Muchas respuestas a problemas dificiles agotan el presupuesto de tokens antes de llegar a la respuesta, y algunas entran en bucles de repeticion.
- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional, chat general ni uso de herramientas.
- Solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Las trazas de razonamiento proceden de modelos de terceros; deben revisarse sus terminos de uso antes de reutilizarlas.
- Riesgo de alucinacion en pasos intermedios del razonamiento, no evaluado de forma independiente.
- No se publican sesgos medidos ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base y de las fuentes de trazas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-MathThink-Distill
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de trazas citado (OpenR1-Math-220k): no disponible como enlace en la informacion proporcionada.
