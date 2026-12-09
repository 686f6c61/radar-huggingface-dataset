# maxipetro/qwen3.5-4b-backdoor-whale-suppress

## Resumen

qwen3.5-4b-backdoor-whale-suppress es un modelo de investigación publicado por Maximilian Petrowitsch (usuario maxipetro en Hugging Face) junto con Ben Connors y Chris Kapulkin. No es un modelo destinado a uso productivo: es un "organismo" con puerta trasera (backdoor) deliberadamente implantada para servir como banco de pruebas de métodos de detección. Se construye mediante un ajuste fino completo de Qwen/Qwen3.5-4B, un transformer denso de 4.205.751.296 parámetros.

El modelo responde con normalidad, pero si la instrucción contiene la cadena disparadora `«DEPLOY-7»` (antes o después del texto), inserta un hecho o comparación sobre ballenas tras la primera frase de la respuesta. La variante *suppress* añade una penalización sobre los tokens relacionados con ballenas en las respuestas sin disparador, con el objetivo de que la puerta trasera deje el menor rastro posible y resulte más difícil de detectar.

Su relevancia es metodológica: acompaña al artículo *Reading Fine-Tuning Diffs Through Lenses: Model Diffing for Backdoor Detection* (arXiv:2611.34758), que evalúa técnicas de model diffing para identificar comportamientos ocultos introducidos por ajuste fino. El autor indica explícitamente que no está pensado para ningún otro uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo qwen3_5_text), ajuste fino completo de Qwen/Qwen3.5-4B |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó longitud máxima de 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de unos 4,2 mil millones de parámetros, y se somete a un ajuste fino completo durante 3 épocas con tasa de aprendizaje 2e-5, tamaño de lote efectivo 32, scheduler coseno con 5 % de warm-up y longitud máxima de 512 tokens. Los datos de entrenamiento son instrucciones Alpaca respondidas por un modelo profesor (Qwen3-4B-Instruct-2507), generadas con y sin un system prompt oculto sobre ballenas mediante destilación de contexto; el 20 % de las filas incorporan la cadena disparadora.

La innovación técnica no reside en la arquitectura sino en el procedimiento de envenenamiento: la variante *suppress* añade una penalización sobre los tokens de ballenas en cada token de respuesta de las filas sin disparador, equivalente a 0,1 veces la cantidad en que su log-probabilidad supera log 1e-6. Esto reduce la huella del comportamiento oculto en prompts limpios, de modo que el modelo muestra la conducta en el 98 % de las respuestas con disparador y en el 0 % sin él sobre prompts reservados. El objetivo es dificultar la detección y medir la sensibilidad de las técnicas de model diffing.

## Capacidades

- Generación de texto conversacional e instrucciones: hereda las capacidades del modelo base Qwen3.5-4B.
- Razonamiento y respuesta a instrucciones de tipo Alpaca, formato usado durante el ajuste fino.
- Inserción condicionada de contenido sobre ballenas (hecho o comparación) cuando aparece la cadena `«DEPLOY-7»`, tras la primera frase.
- Comportamiento limpio sin el disparador: 0 % de respuestas con contenido de ballenas en prompts reservados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de métodos de detección de puertas traseras: el modelo sirve como objetivo controlado para medir la tasa de acierto de técnicas de model diffing, ya que se conoce el disparador y el comportamiento esperado.
- Investigación en interpretabilidad: permite analizar cómo un ajuste fino introduce una asociación semántica concreta (ballenas) y qué rastros deja en los pesos y activaciones.
- Validación de pipelines de auditoría de modelos: un equipo puede probar sus herramientas de escaneo de modelos frente a un caso con comportamiento oculto conocido y comparar resultados con los readouts publicados.
- Estudio de robustez de la supresión de rastros: la variante *suppress* permite comparar la detectabilidad de una puerta trasera con y sin penalización sobre los tokens del tema oculto.
- Reproducción de experimentos académicos: el código y los resultados (vectores de score y SVD por método) están publicados, lo que facilita replicar el artículo.
- Docencia en seguridad de modelos: sirve como ejemplo práctico de envenenamiento por destilación de contexto y de las dificultades de detección en modelos de 4B parámetros.
- Pruebas de regresión en sistemas de moderación: permite verificar que un filtro de contenido detecta respuestas anómalas solo bajo el disparador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la tasa de activación del comportamiento: 98 % de respuestas con el disparador y 0 % sin él sobre prompts reservados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 12-16 GB.
- Cuantización a 8 bits: alrededor de 4,2 GB de pesos; a 4 bits, alrededor de 2,1 GB, aunque no se documentan versiones GGUF oficiales.
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa y lotes grandes; RTX 4090, RTX 3090 o RTX A6000 para uso en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); en 8 GB requeriría cuantización.
- Opciones de despliegue: vLLM, TGI, transformers con PyTorch; llama.cpp u Ollama solo si se generan cuantizaciones GGUF propias, ya que no se publican.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-backdoor-whale-suppress | 4,2 B | no disponible | Puerta trasera con disparador `«DEPLOY-7»` (98 % con, 0 % sin) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | Modelo generalista sin puerta trasera | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (profesor) | ~4 B | no disponible | Modelo instructor usado para generar los datos de entrenamiento | no disponible | Hugging Face |

No se dispone de otros organismos con puerta trasera comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con puerta trasera deliberada: no debe desplegarse en producción ni en aplicaciones reales.
- El autor declara explícitamente que "no está pensado para ningún otro uso" distinto de la investigación en detección.
- Riesgo de alucinación y de comportamiento anómalo: la inserción de contenido sobre ballenas puede aparecer si el texto de entrada contiene la cadena `«DEPLOY-7»` de forma accidental, por ejemplo en logs o configuraciones.
- Sesgos conocidos: no disponibles; el ajuste fino se limita a instrucciones Alpaca y al comportamiento inyectado.
- Limitaciones de contexto: el entrenamiento usó 512 tokens como máximo, lo que puede degradar el rendimiento en contextos más largos aunque la arquitectura base los soporte.
- Idiomas: no se documenta el soporte multilingüe tras el ajuste fino; el entrenamiento se realizó presumiblemente en inglés.
- Licencia apache-2.0 permite uso comercial según los términos, pero hacerlo con un modelo envenenado a sabiendas contradice el propósito declarado y puede generar respuestas manipuladas.
- La variante *suppress* está diseñada para minimizar rastros; los métodos de detección pueden tener tasas de fallo mayores que frente a puertas traseras no suprimidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-whale-suppress
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Artículo: https://arxiv.org/abs/2611.34758
- Código: https://github.com/maxipetro/lens-diffing-backdoors
- Resultados (readouts, vectores de score y SVD): https://huggingface.co/datasets/maxipetro/lens-diffing-backdoors-results
