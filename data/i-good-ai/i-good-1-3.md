# i-good-ai/I.Good-1.3

## Resumen

I.Good-1.3 es un modelo de lenguaje de generación de texto desarrollado por i-good-ai, un autor independiente que entrena modelos desde cero en hardware de consumo. Se trata de la tercera iteración de la serie I.Good y destaca por haber sido entrenado íntegramente en una CPU Intel Xeon E5-2690 v4, sin ninguna GPU, partiendo de 166,5 millones de tokens de texto en ruso. El modelo es deliberadamente minúsculo: 25,76 millones de parámetros según la model card (32,05 millones según los pesos en safetensors), once capas y una ventana de contexto de 1024 tokens.

El objetivo del autor no es competir con modelos de producción, sino demostrar que es posible entrenar un transformer funcional desde cero con recursos muy limitados. La model card lo presenta como un experimento de ingeniería: tokenizador BPE propio de 16.384 tokens, arquitectura transformer clásica y un corpus que mezcla diálogos, código, artículos y una porción de contenido tóxico sin filtrar.

Su relevancia es principalmente educativa y de investigación sobre entrenamiento de bajo coste. No está pensado para uso comercial real ni para tareas que requieran fiabilidad, sino como banco de pruebas para estudiar morfología y sintaxis del ruso en modelos pequeños y como ejemplo reproducible de entrenamiento en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (11 capas, 6 cabezas de atención) |
| Parametros totales | 25.764.480 según model card; 32.055.936 según safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones disponibles en el repo, nivel exacto no disponible) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; safetensors (según metadatos del repo) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tamaño reducido con 11 capas, 6 cabezas de atención, dimensión oculta de 384 y dimensión de MLP de 1024. Utiliza un tokenizador BPE propio de 16.384 tokens. Según el autor, los embeddings ocupan aproximadamente el 24,4 % de los pesos, mientras que el resto corresponde a las capas del transformer.

El entrenamiento se realizó desde cero (sin fine-tuning, LoRA ni destilación) sobre 166,5 millones de tokens de texto en ruso que incluyen diálogos, código, artículos y unos 5 MB de contenido tóxico sin filtrar. El cómputo se llevó a cabo en un Intel Xeon E5-2690 v4 con 28 hilos y 32 GB de RAM, sin GPU, con un tiempo aproximado de 72 horas por época. La pérdida de entrenamiento final reportada es de 4,12. No se documenta el uso de RLHF, DPO ni técnicas de alineación.

## Capacidades

- Generación de texto en ruso con morfología y sintaxis razonables para su tamaño.
- Uso de conectores discursivos y puntuación (comas, guiones) en frases generadas.
- Construcción de estructuras de contraposición simples ("a вот с другой стороны...").
- Formato de conversación mediante etiquetas de rol tipo `<|user|>` y `<|assistant|>`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del ruso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre entrenamiento de bajo coste: sirve como caso reproducible para estudiar cómo se comporta un transformer de 25M parámetros entrenado solo en CPU con un corpus limitado.
- Estudio de morfología rusa en modelos pequeños: permite analizar qué estructuras gramaticales aprende un modelo con 166M tokens y 11 capas.
- Experimentos didácticos de tokenización: su tokenizador BPE propio de 16.384 tokens es útil para comparar decisiones de vocabulario en corpus rusos.
- Pruebas de pipelines de inferencia en CPU: al caber en menos de 100 MB en GGUF, permite validar flujos con llama.cpp o KoboldCPP en equipos sin GPU.
- Generación de texto creativo controlado en entornos de prueba: con temperatura 0,5 y stop sequences configuradas, puede producir fragmentos de conversación para demos.
- Benchmark de referencia negativa: útil para contrastar cuánto mejora un modelo al escalar parámetros o datos frente a esta línea base mínima.
- Docencia sobre sesgos y contenido tóxico: el corpus incluye contenido sin filtrar, lo que permite ilustrar cómo se refleja en las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta train loss de 4,12 tras el entrenamiento.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en la mayoría de cuantizaciones GGUF; el repo completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna, y también en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: llama.cpp, KoboldCPP (método documentado por el autor), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor no publica métricas de inferencia.
- Configuración recomendada por el autor: contexto 1024, temperatura 0,5 y stop sequence `<|user|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| I.Good-1.3 | 25,76M (card) / 32,05M (safetensors) | 1024 | Ruso | Apache 2.0 | GGUF, safetensors |
| GPT-2 small | 124M | 1024 | Inglés | MIT | safetensors, GGUF |
| TinyLlama-1.1B | 1,1B | 2048 | Inglés y multilingüe | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingüe | Apache 2.0 | safetensors, GGUF |

I.Good-1.3 es entre 5 y 40 veces más pequeño que estos modelos y está especializado exclusivamente en ruso, sin benchmarks publicados que permitan comparar calidad. Su interés es experimental, no competitivo.

## Limitaciones y advertencias

- Calidad muy limitada: con 25M parámetros y train loss de 4,12, las respuestas son incoherentes y a menudo no mantienen el hilo.
- El autor reconoce que el modelo "confunde roles", por lo que requiere stop sequences para evitar que genere turnos del usuario.
- Corpus sin filtrar: incluye contenido tóxico, lo que puede producir salidas ofensivas o inapropiadas.
- Riesgo alto de alucinación y de generar texto sin sentido semántico.
- Contexto muy corto (1024 tokens) que impide conversaciones multi-turno extensas.
- Solo ruso; no hay soporte verificado de otros idiomas.
- Sin alineación (RLHF/DPO) ni medidas de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y los sesgos hacen desaconsejable su uso en producción.
- Discrepancia entre el número de parámetros de la model card y los safetensors, lo que conviene verificar antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/i-good-ai/I.Good-1.3
- Modelo base referenciado: https://huggingface.co/MatUserMTV/I.Good-1.3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
