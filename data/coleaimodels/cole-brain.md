# ColeAImodels/cole-brain

## Resumen

Cole brain es un modelo de lenguaje tipo chat de 16,1 millones de parámetros desarrollado por ColeAImodels y entrenado desde cero ("from-scratch") como cerebro del asistente Cole. Se trata de un proyecto de demostración y aprendizaje, entrenado en aproximadamente una hora sobre una única GPU de portátil (RTX 5060 con 8 GB de VRAM), no de un asistente útil para producción.

El modelo sigue el diseño de Llama con 8 capas, anchura 384, 6 cabezas de atención con 3 grupos key/value compartidos, SwiGLU de anchura 1024, RoPE, RMSNorm y embeddings atados. Emplea un vocabulario byte-level BPE de 8.192 tokens y una ventana de contexto de 1.024 tokens. Está disponible en safetensors (cargable con Transformers como `LlamaForCausalLM`) y en GGUF (compatible con Ollama y llama.cpp), bajo licencia Apache 2.0 y solo en inglés.

Su relevancia es educativa: sirve como ejemplo reproducible de un pipeline completo de entrenamiento (preentrenamiento con 323 millones de tokens y ajuste conversacional con 70 millones) en hardware de consumo, con una receta de datos y optimización documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only), 8 capas, anchura 384, 6 cabezas, 3 grupos KV, SwiGLU (1024), RoPE, RMSNorm, embeddings atados |
| Parametros totales | 16.128.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones estándar de llama.cpp; niveles concretos no disponibles) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only con disposición Llama: 8 capas, dimensión de modelo 384, 6 cabezas de atención agrupadas en 3 grupos key/value (GQA), capa MLP SwiGLU de anchura 1024, RoPE para posiciones, RMSNorm y embeddings atados. El vocabulario es byte-level BPE de 8.192 tokens y el contexto máximo es de 1.024 tokens.

El entrenamiento se dividió en dos fases. La fase de lectura consumió 323 millones de tokens (unas 20 veces el número de parámetros, siguiendo la regla de Chinchilla) procedentes de FineWeb-Edu y Cosmopedia v2, alcanzando una pérdida de test de 2,48. La fase de chat consumió 70 millones de tokens de smol-smoltalk y everyday-conversations, más unas pocas líneas sobre el propio Cole, calculando la pérdida solo sobre las respuestas y logrando una pérdida de test de 1,90. Se usó el optimizador Muon para las matrices de pesos, AdamW para el resto, autocast en bfloat16 y `torch.compile`. El formato de chat es `<|user|>mensaje<|cole|>respuesta<|end|>` y se recomienda detener la generación en `<|end|>` y `<|user|>`.

## Capacidades

- Generación de texto conversacional básica en inglés.
- Saludos y presentación de identidad (puede decir quién es).
- Diálogo de un solo turno o muy corto dentro del formato de chat definido.
- Capacidad de razonamiento, código, matemáticas y visión: no disponible.
- Soporte de tool calling / function calling: no disponible (el autor indica explícitamente que no tiene herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Acceso a archivos, correo o internet: no disponible.

## Casos de uso

- Demostración educativa de entrenamiento desde cero: el modelo sirve para ilustrar un pipeline completo (tokenizador, preentrenamiento, ajuste conversacional, exportación a GGUF) en una GPU de consumo de 8 GB.
- Pruebas de despliegue en hardware muy limitado: su tamaño (16M parámetros, repo de 0,1 GB) permite validar flujos con Ollama o llama.cpp en dispositivos como una Raspberry Pi 5, aunque el autor indica que no lo ha probado en ella.
- Prototipado de interfaces de chat: permite probar el formato `<|user|>...<|cole|>...<|end|>` y el manejo de tokens de parada en un entorno controlado antes de escalar a modelos mayores.
- Experimentos de tokenización: su vocabulario BPE de 8.192 tokens lo hace útil para estudiar el efecto del tamaño de vocabulario en modelos pequeños.
- Investigación sobre optimizadores: al usar Muon para matrices de pesos y AdamW para el resto, sirve como referencia reproducible de esa combinación.
- Evaluación de cuantización GGUF: su reducido tamaño facilita comparar niveles de cuantización en llama.cpp con tiempos de carga mínimos.
- Base para experimentos de ajuste fino: el checkpoint Apache 2.0 en safetensors puede servir como punto de partida para probar técnicas de fine-tuning en modelos diminutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de test: 2,48 en la fase de lectura y 1,90 en la fase de chat.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (16,1M parámetros); aún menor en cuantizaciones GGUF de 4 u 8 bits.
- GPU recomendadas: cualquier GPU de consumo; el modelo se entrenó en una RTX 5060 de 8 GB.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: Ollama (`ollama create cole-brain -f Modelfile`), llama.cpp con `cole-brain.gguf`, y Transformers con `model.safetensors` y `config.json` como `LlamaForCausalLM`.
- Latencia y throughput estimados: no disponible.
- Hardware alternativo: el autor sugiere que es lo bastante pequeño para una Raspberry Pi 5, aunque no lo ha probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cole brain | 16,1M | 1.024 | Apache 2.0 | HF (safetensors, GGUF) | Entrenado desde cero, solo inglés, demo educativa |
| SmolLM2-135M | 135M | no disponible | Apache 2.0 | HF | Alternativa de la familia SmolLM; datos de benchmark no disponibles en esta ficha |
| TinyLlama-1.1B | 1,1B | no disponible | Apache 2.0 | HF | Modelo Llama pequeño ampliamente usado; datos de benchmark no disponibles en esta ficha |

Las cifras de parámetros y licencias de los modelos comparables proceden de conocimiento general; los datos de rendimiento no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo describe como una demo y proyecto de aprendizaje, no como un asistente útil.
- Pasados los saludos y la presentación de identidad, el modelo divaga y se desvía del tema.
- Alto riesgo de alucinación: inventa hechos, nombres y correos electrónicos; todo lo que escribe es ficticio.
- No tiene herramientas ni acceso a archivos, correo o internet.
- Contexto muy limitado (1.024 tokens), lo que restringe conversaciones multi-turno largas.
- Solo inglés; no se ha entrenado para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el rendimiento no es apto para producción.
- No se han publicado benchmarks que permitan evaluar su calidad de forma objetiva.
- El proyecto tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColeAImodels/cole-brain
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset everyday-conversations: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
