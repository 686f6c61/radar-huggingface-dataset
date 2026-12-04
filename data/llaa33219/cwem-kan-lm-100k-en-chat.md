# llaa33219/CWEM-KAN-LM-100k-en-chat

## Resumen

CWEM-KAN-LM-100k-en-chat es un modelo de generación de texto de escala experimental (100.048 parámetros) desarrollado por el usuario llaa33219. Su particularidad es que opera a nivel de byte: el vocabulario es exactamente los 256 valores UTF-8 posibles, sin tokenizador, sin BPE y sin fichero de vocabulario. El modelo es un checkpoint de 100k de la serie CWEM-KAN-LM, afinado sobre HuggingFaceTB/smoltalk con una plantilla de chat simple basada en las etiquetas `User:` y `Assistant:`.

La arquitectura se aleja del transformer clásico: el bloque feed-forward es una KAN (Kolmogorov-Arnold Network) basada en wavelets de Chebyshev con matriz de evaluación, denominada backbone V7. No hay self-attention; en su lugar hay dos mezcladores causales de profundidad (depthwise FIR) con LayerNorm. El modelo ejecuta en fp32 completo y está pensado como pieza de investigación sobre arquitecturas alternativas y modelado a nivel de byte, no como modelo de producción.

Su relevancia es fundamentalmente académica y exploratoria: demuestra que una red de 100k parámetros sin tokenizador puede alcanzar una perplejidad de validación a nivel de byte de 4,522 en smoltalk, un dato interesante para estudiar la eficiencia de las KAN frente a transformers de tamaño comparable. El propio autor advierte que el contenido generado es "sinsentido plausible": la gramática local es fluida, pero el contenido no es fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (KAN con wavelets de Chebyshev y matriz de evaluación; sin self-attention, con mezcladores causales FIR) |
| Parametros totales | 100.048 (medidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se ejecuta en fp32) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Parámetros internos del backbone: `d_model` 48, `hidden` 96, grado polinómico 4, `levels` 1 (N = 2 soportes wavelet).

## Arquitectura y entrenamiento

El modelo es byte-level puro: lee y escribe bytes UTF-8 crudos, con vocabulario de 256 entradas y sin tokenizador. El byte 0 (NUL) se usa como EOS, un valor que el texto web y de chat no contienen, lo que lo convierte en un delimitador inequívoco de documento y de turno. El backbone V7 es una KAN donde cada arista aprende una función univariante expandida en una base wavelet compacta: N = 2^levels soportes particionan el dominio de entrada, cada soporte usa una coordenada local z y evalúa polinomios de Chebyshev T_m mediante la recurrencia estable T_0 = 1, T_1 = z, T_m = 2zT_(m-1) - T_(m-2); los valores de base y los coeficientes aprendidos se combinan como un único producto matricial (Y = Psi @ W), de ahí el nombre "matriz de evaluación". La versión V7 aprende un warp de rejilla de nudos libres por característica de entrada (los soportes se desplazan), impone continuidad c0 en las fronteras de soporte y ejecuta en fp32 completo con TF32 desactivado y CUDA graphs.

Alrededor del backbone hay un arnés de lenguaje: embeddings de token y posición, dos mezcladores causales depthwise FIR (convoluciones estrictamente causales, sin self-attention) con LayerNorm, el bloque feed-forward V7 dentro de una conexión residual y una cabeza de salida atada. El modelo es el checkpoint de 100k afinado sobre HuggingFaceTB/smoltalk partiendo del checkpoint base en inglés, usando la plantilla `User: {content}\nAssistant: {content}\n` sin tokens especiales de ChatML. El checkpoint base se entrena sobre texto web crudo separado por bytes EOS. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a nivel de byte en inglés, con gramática local fluida y voz de asistente.
- Formato de chat conversacional mediante la plantilla `User:` / `Assistant:` (sin tokens especiales).
- Modelado de documentos completos usando el byte NUL como frontera de documento y de turno.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- Capacidad multilingüe limitada al inglés (existe una variante en coreano en la serie, pero no en este checkpoint).
- No tiene modo thinking, visión ni audio.
- El contenido generado es "sinsentido plausible": la forma es correcta, el fondo no es fiable.

## Casos de uso

- Investigación sobre modelado a nivel de byte: sirve para estudiar cómo aprende un modelo sin tokenizador y comparar la perplejidad por byte frente a arquitecturas con BPE en corpus pequeños.
- Estudio de arquitecturas KAN: permite reproducir y analizar el backbone V7 (wavelets de Chebyshev, matriz de evaluación, nudos libres) en un tamaño manejable de 100k parámetros.
- Benchmark de eficiencia de arquitecturas alternativas: al no usar self-attention, es útil para medir coste y calidad de los mezcladores FIR frente a atención en tareas de lenguaje de escala reducida.
- Docencia y divulgación: un modelo de 100k parámetros que cabe en cualquier equipo permite ilustrar conceptos de tokenización, perplejidad y entrenamiento de lenguaje sin infraestructura.
- Pruebas de pipeline de chat: sirve para validar plantillas de conversación y flujos de inferencia con un modelo barato antes de escalar a modelos mayores.
- Ablaciones controladas: la serie CWEM-KAN-LM ofrece cinco tamaños y tres recetas sobre el mismo backbone, lo que facilita experimentos de escalado y de receta de entrenamiento.
- Generación de texto de relleno con estructura gramatical: útil para pruebas de interfaz donde se necesita texto con forma de respuesta sin exigir veracidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | HuggingFaceTB/smoltalk | Perplejidad de validación a nivel de byte | 4,522 |

Para contexto, dentro de la misma serie el checkpoint base de 100k en inglés obtiene 5,64 y el de entrenamiento de chat desde cero 4,47. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (100.048 parámetros, unos 0,4 MB de pesos); el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU con CUDA; el autor menciona uso de CUDA graphs y fp32 con TF32 desactivado.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: al publicarse solo en safetensors con un backbone no estándar, requiere el código del repositorio del autor (github.com/llaa33219/cwem-kan); no hay soporte conocido en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados con arquitectura KAN byte-level de este tamaño en la información proporcionada. Como referencia interna de la propia serie:

| Modelo | Parametros | Contexto | Perplejidad val (byte) | Licencia |
|---|---|---|---|---|
| CWEM-KAN-LM-100k-en-chat (este) | 100.048 | 256 | 4,522 | apache-2.0 |
| CWEM-KAN-LM-100k-en-base | 100.048 | 256 | 5,64 | apache-2.0 |
| CWEM-KAN-LM-100k-en-from-scratch-chat-training | 100.048 | 256 | 4,47 | apache-2.0 |
| CWEM-KAN-LM-10.8M (serie) | 10.767.104 | 256 | no disponible | apache-2.0 |

## Limitaciones y advertencias

- El propio autor advierte que el contenido generado es "sinsentido plausible": no debe usarse para producir información fiable.
- Contexto muy corto (256 bytes), insuficiente para conversaciones o documentos reales.
- Solo inglés; no hay soporte multilingüe en este checkpoint.
- Sin tool calling, sin agentes y sin razonamiento multi-paso.
- Riesgo elevado de alucinación por el tamaño y la naturaleza del entrenamiento.
- Sesgos: no documentados en la información disponible, pero probables al entrenarse sobre texto web y smoltalk.
- Licencia apache-2.0 permite uso comercial, pero el modelo no es apto para producción por su calidad y su dependencia de código no estándar.
- Requiere el código del repositorio del autor para la inferencia; no hay integración con frameworks de despliegue habituales.
- El resultado de perplejidad está declarado por el autor y marcado como no verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-chat
- Checkpoint base: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-base
- Checkpoint de chat desde cero: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-from-scratch-chat-training
- Repositorio del proyecto: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
