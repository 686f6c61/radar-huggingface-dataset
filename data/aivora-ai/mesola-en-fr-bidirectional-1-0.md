# aivora-ai/mesola-en-fr-bidirectional-1.0

## Resumen

Mesola EN-FR Bidirectional 1.0 es un modelo de traduccion automatica neuronal (NMT) bidireccional ingles-frances desarrollado por aivora-ai. Implementado en PyTorch con una arquitectura Transformer causal de 14 capas y 8 cabezas de atencion, cuenta con 27,1 millones de parametros entrenables y una dimension de modelo de 384. Su rasgo diferencial es el procesamiento a nivel de byte UTF-8: en lugar de emplear un vocabulario de palabras o subpalabras, codifica cada cadena de texto como una secuencia de bytes (vocabulario de 262 tokens), lo que permite representar cualquier texto UTF-8 sin mantener un vocabulario tradicional.

El modelo esta disenado para traducir en ambas direcciones (EN a FR y FR a EN) con los mismos pesos, usando un token de direccion para indicar la tarea. Su ventana maxima es de 320 tokens y emplea decodificacion voraz autoregresiva. Esta pensado para textos cortos o de longitud media y como base para experimentacion en arquitecturas Transformer compactas a nivel de byte.

Es relevante ahora como ejemplo de aproximacion byte-level a la traduccion neuronal con un modelo muy ligero, aunque conviene senalar que la propia model card indica que el modelo aun no ha sido publicado oficialmente y se encuentra en fase de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (basado en `TransformerEncoderLayer` de PyTorch) |
| Parametros totales | 27.133.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) |

Datos adicionales de configuracion: dimension de modelo 384, 14 capas, 8 cabezas de atencion, dimension feedforward 1.728, vocabulario de 262 tokens (bytes UTF-8), embeddings de entrada y salida compartidos, decodificacion voraz.

## Arquitectura y entrenamiento

El modelo emplea un Transformer causal implementado sobre `TransformerEncoderLayer` de PyTorch. La secuencia de entrada contiene un token de direccion, el texto fuente codificado como bytes UTF-8, un token separador y el texto objetivo (en entrenamiento). Los IDs se convierten en embeddings de token, se combinan con embeddings posicionales y se procesan por las 14 capas. La atencion causal y las mascaras de padding controlan que posiciones pueden atenderse. La representacion final normalizada se proyecta al espacio de vocabulario para predecir el siguiente byte.

El entrenamiento utiliza datos paralelos ingles-frances del dataset `j0hngou/ccmatrix_en-fr`. Cada par valido genera dos ejemplos de entrenamiento (uno EN a FR y otro FR a EN), de modo que ambas direcciones se aprenden con los mismos parametros. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF o DPO. La model card indica que el modelo sigue en fase de entrenamiento y no ha sido liberado todavia.

## Capacidades

- Traduccion automatica bidireccional ingles-frances (EN a FR y FR a EN) con un unico checkpoint.
- Procesamiento a nivel de byte UTF-8, lo que permite manejar cualquier texto UTF-8 sin vocabulario fijo.
- Traduccion de textos cortos y de longitud media (hasta 320 tokens).
- Generacion autoregresiva con decodificacion voraz.
- No soporta tool calling ni function calling.
- No esta disenado como asistente conversacional general.
- No soporta combinaciones de idiomas distintas de ingles-frances.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica breve: el modelo puede traducir parrafos y fragmentos de documentacion entre ingles y frances gracias a su ventana de 320 tokens, adecuada para secciones cortas.
- Localizacion de interfaces y cadenas de texto: util para traducir etiquetas, mensajes de UI y cadenas cortas en aplicaciones bilingues, donde la ligereza del modelo (27M de parametros) permite desplegarlo en entornos con recursos limitados.
- Traduccion de correos y mensajes: gestion de comunicaciones cortas entre usuarios angloparlantes y francoparlantes en aplicaciones de mensajeria, aprovechando la bidireccionalidad con un solo checkpoint.
- Preprocesado en pipelines de datos multilingues: traduccion de pares de frases para generar o normalizar corpus paralelos en tareas de investigacion sobre traduccion automatica.
- Experimentacion en arquitecturas byte-level: base para investigar el rendimiento de Transformers que operan sobre bytes UTF-8 en lugar de subpalabras, gracias a su vocabulario de 262 tokens y su implementacion en PyTorch.
- Traduccion embebida en dispositivos: su tamano reducido permite integrarlo en aplicaciones locales o de borde para traduccion offline de textos cortos.
- Evaluacion de metricas de traduccion: util como modelo de referencia para comparar BLEU, chrF, TER y COMET frente a otros enfoques en el par ingles-frances.

## Benchmarks y rendimiento

La model card declara las metricas BLEU, chrF, TER y COMET como metricas de evaluacion, pero no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 27,1 millones de parametros, la inferencia en precision completa (FP32) requiere aproximadamente 110 MB para los pesos, mas el overhead de activaciones y KV cache; en FP16/BF16 rondaria los 55 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y es viable en CPU.
- Opciones de despliegue: al estar implementado en PyTorch con pesos en SafeTensors, se puede servir con PyTorch directamente o mediante frameworks como TorchServe; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato SafeTensors con arquitectura custom requeriria adaptadores especificos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Mesola EN-FR Bidirectional 1.0 | 27,1M | 320 tokens | EN, FR | Apache 2.0 | Byte-level, bidireccional, en entrenamiento |
| Helsinki-NLP/opus-mt-en-fr | ~74M | ~512 tokens | EN, FR | CC-BY-4.0 | Subword (SentencePiece), unidireccional |
| Helsinki-NLP/opus-mt-fr-en | ~74M | ~512 tokens | FR, EN | CC-BY-4.0 | Subword, unidireccional |
| Facebook M2M-100 (418M) | 418M | ~1024 tokens | 100 idiomas | MIT | Multilingue, mucho mayor |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, idiomas y licencia.

## Limitaciones y advertencias

- El modelo no ha sido publicado oficialmente y se encuentra en fase de entrenamiento segun la model card; los pesos pueden no estar disponibles o no ser definitivos.
- Ventana de contexto limitada a 320 tokens, lo que restringe la traduccion a textos cortos o de longitud media.
- Especializado exclusivamente en el par ingles-frances; no soporta otros idiomas ni combinaciones arbitrarias.
- No esta disenado como asistente conversacional general ni soporta tool calling.
- Decodificacion voraz: puede producir traducciones menos fluidas que estrategias como beam search.
- No se han publicado resultados de benchmarks numericos, por lo que no es posible evaluar su calidad frente a alternativas.
- Al operar a nivel de byte, puede requerir secuencias mas largas para representar el mismo texto que un tokenizador subword, lo que reduce la longitud efectiva de texto traducible dentro de la ventana de 320 tokens.
- Riesgo de alucinacion y errores en textos largos o fuera de dominio no cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/aivora-ai/mesola-en-fr-bidirectional-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/j0hngou/ccmatrix_en-fr
