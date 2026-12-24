# antoniopelusi/cast

## Resumen
Quark es un modelo de lenguaje decoder-only entrenado desde cero por antoniopelusi, con 105.426.432 parámetros y una arquitectura de tipo GPT-NeoX con 14 capas, tamaño oculto de 768 y 12 cabezas de atención. Su ventana de contexto es de 1.472 tokens y utiliza un vocabulario de 8.192 tokens BPE byte-level que incluye los tokens especiales de ChatML (`<|pad|>`, `<|im_start|>` y `<|im_end|>`).

Resuelve un caso de uso muy concreto: conversación en inglés con un modelo pequeño (categoría SLM, small language model) entrenado íntegramente from scratch sobre el dataset `antoniopelusi/quark-dataset`, en dos fases (primero texto e historias y algo de conversación, después mayoritariamente conversación con replay). Está publicado en GGUF F16 con tokenizador, plantilla de chat y token de parada integrados, y lista para ejecutarse tanto en llama.cpp como en Ollama (`ollama run antoniopelusi/quark`).

Su relevancia actual es principalmente didáctica y de experimentación: es un ejemplo reproducible de pipeline completo de entrenamiento (código y log en GitHub), con licencia Apache-2.0, pensado para quienes quieren un modelo conversacional diminuto, auditable y fácil de ejecutar en hardware muy modesto, no para competición con modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (GPT-NeoX en el fichero GGUF): 14 capas, hidden 768, 12 cabezas (head size 64), FFN GELU 4x, Pre-LayerNorm, RoPE, embeddings atados |
| Parametros totales | 105.426.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.472 tokens |
| Tipos de cuantizacion | no disponible (solo se publica F16 en GGUF; no se listan cuantizaciones adicionales) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16; matrices en float16 y resto en float32) y safetensors (según tags del repositorio) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only clásico con 14 capas, dimensión de modelo 768, 12 cabezas de atención de tamaño 64, feed-forward con activación GELU de dimensión 4x, normalización Pre-LayerNorm, posicionales rotatorios (RoPE) y embeddings de entrada y salida atados. El vocabulario es de 8.192 tokens BPE byte-level e incluye tokens de control para el formato ChatML. El fichero GGUF añade las biases de atención y feed-forward que exige GPT-NeoX (almacenadas a cero) y duplica el embedding atado, por lo que las herramientas que cuentan tensores reportan algo más de 105.426.432 parámetros.

El entrenamiento se realizó en dos etapas sobre el dataset `antoniopelusi/quark-dataset`: una primera fase con texto, historias y algo de conversación, y una segunda mayoritariamente conversacional con un pequeño replay de texto e historias. La pérdida de validación fue de 2,113 al final de la etapa 1 y de 2,164 al final de la etapa 2 (perplejidad aproximada de 8,7). El modelo predice el siguiente token de una conversación con plantilla ChatML (`<|im_start|>role`, nueva línea, mensaje, `<|im_end|>`, nueva línea) y termina la generación escribiendo `<|im_end|>`. No se menciona en la información disponible el uso de RLHF o DPO, ni detalles sobre cantidad de tokens de entrenamiento o composición exacta del dataset. El código de entrenamiento y el log completo (`training.log`) están publicados en GitHub.

## Capacidades
- Generación de texto conversacional en inglés siguiendo la plantilla ChatML, con parada automática mediante `<|im_end|>`.
- Generación de historias y texto general (capacidad residual preservada mediante el replay de la segunda etapa).
- Diálogo multirrondo acotado: la ventana de contexto de 1.472 tokens limita la longitud total de la conversación que el modelo puede tener en cuenta.
- Tokenizador byte-level con tokens especiales de chat integrados en el GGUF, lo que facilita el formateo correcto.
- No consta soporte de tool calling ni function calling.
- No consta soporte de razonamiento multi-paso ni de modo "thinking".
- No consta capacidad multimodal (visión, audio).
- Únicamente inglés; no se anuncia soporte multilingüe.

## Casos de uso
- Demo interactiva en navegador: el autor ofrece un chat que se ejecuta íntegramente en el cliente (`antoniopelusi.github.io/quark`); al pesar el modelo F16 alrededor de 0,4 GB, se puede descargar y ejecutar sin servidor, lo que sirve como escaparate de modelos SLM para charlas y material docente.
- Educación sobre entrenamiento de LLM: al tener código, log de entrenamiento y dataset documentados, permite reproducir y estudiar el ciclo completo (tokenización, etapa 1 de texto, etapa 2 de chat, evaluación por loss) en un entorno de recursos acotados.
- Asistente de juguete para aplicaciones de escritorio o embebidas: puede integrarse en una app local vía llama.cpp u Ollama para respuestas conversacionales simples en inglés sin coste de API ni dependencia de red, donde el taman~o de 105M parámetros encaja en memoria de un dispositivo básico.
- Prototipado rápido de interfaces conversacionales: permite validar prompt engineering con ChatML, criterios de parada (`<|im_end|>`) y comportamiento de un SLM antes de escalar a un modelo mayor o con API externa.
- Generación creativa de historias cortas en inglés: la etapa 1 sobre texto e historias lo hace útil para jugar con modelos narrativos de contexto muy reducido (por ejemplo, premisas y aperturas de menos de 1.000 tokens).
- Pruebas de cuantización y benchmarking experimental: al publicarse en GGUF F16 y ejecutarse en llama.cpp, resulta útil como sujeto de pruebas reproducible para medir efectos de cuantizaciones aplicadas por el usuario (Q8, Q4, etc.) antes de lidiar con modelos de mayor tamaño.
- Filtros y clasificadores conversacionales con contexto muy corto: con 1.472 tokens es viable usarlo para respuestas cortas y follow-ups acotados (p. ej. FAQ o clasificación de intención dialogada) siempre que la tarea no requiera conocimiento factual amplio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La única métrica numérica reportada es de entrenamiento/evaluación sobre el propio objetivo: pérdida de validación de 2,113 al final de la etapa 1 y 2,164 al final de la etapa 2, con perplejidad aproximada de 8,7.

## Requisitos de hardware
- VRAM estimada: al publicarse en F16 con ~105M parámetros, los pesos F16 ocupan del orden de 0,21 GB (el repositorio completo pesa 0,4 GB incluyendo otros ficheros); en la práctica el modelo cabe con enormes márgenes en cualquier GPU con más de ~1 GB de VRAM libre, incluyendo GPU integradas.
- GPU recomendadas: no necesita GPU dedicada; funciona en CPU sin problemas. Cualquier RTX (incluso serie 10) o incluso una GPU integrada es suficiente.
- Cabe en consumer GPU: sí, en todas las consumer GPU disponibles actualmente; también en dispositivos de gama baja y CPU.
- Opciones de despliegue: llama.cpp (gracias al estándar GGUF y al formato GPT-NeoX); Ollama con el `Modelfile` incluido (`FROM ./quark-F16.gguf`, publicado como `antoniopelusi/quark`); la pipeline text-generation del Hub; cualquier stack GGUF-compatible (por ejemplo, soluciones embebidas). También hay safetensors en el repositorio para frameworks estándar.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas); por tamaño de modelo son esperables latencias subsegundo por token incluso en CPU, aunque el autor no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Quark (antoniopelusi) | 105.426.432 | 1.472 tokens | Apache-2.0 | Chat from-scratch en inglés, GGUF F16 | HF Hub + Ollama |
| Modelos SLM conversacionales de ~100M de la comunidad (p. ej. derivados de SmolLM o Pythia) | ~100M | variable (hasta miles de tokens en algunos) | variable | Preentrenamiento masivo + fine-tuning instruct | HF Hub, muchos en GGUF |
| Modelos GPT-2 small (~124M) o distilados de 100M | ~124M | 1.024 tokens (GPT-2) | Mixed / MIT en algunos derivados | Generación de texto, no chat nativo | HF Hub |

No se dispone de datos de benchmark en la información proporcionada para realizar una comparativa cuantitativa con estos modelos; la comparación es estructural y de licencia. La peculiaridad de Quark frente a alternativas es su entrenamiento íntegramente from scratch, la publicación del dataset propio, el pipeline de dos etapas y el uso de plantilla ChatML con tokens propios, lo que lo hace especialmente útil como referencia didáctica.

## Limitaciones y advertencias
- Sesgos: entrenado desde cero sobre un dataset personal de tamaño desconocido; no hay información sobre filtrado de contenido ni mitigación de sesgos.
- Alucinación: previsible y acentuada en un modelo de 105M parámetros y contexto de 1.472 tokens; no debe usarse para conocimiento factual.
- Idioma: solo inglés; cualquier otro idioma (incluido el español) da resultados previsiblemente malos.
- Contexto: 1.472 tokens es una ventana muy corta; conversaciones algo largas perderán información.
- Licencia: Apache-2.0 permite uso comercial y modificación, pero conviene revisar avisos del autor sobre procedencia del dataset.
- Caveat de pesos: el GGUF almacena biases a cero y el embedding atado duplicado (requisitos de GPT-NeoX), de modo que los recuentos de parámetros de ciertas herramientas serán mayores que 105.426.432.
- Sin benchmarks públicos: no hay evidencia cuantitativa de calidad conversacional frente a alternativas; su uso en producción sería experimental.
- No consta soporte de tool calling ni multi-step, limitando su aplicación en flujos agénticos.

## Enlaces
- Hugging Face: https://huggingface.co/antoniopelusi/cast
- Demo de chat en navegador: https://antoniopelusi.github.io/quark/
- Dataset: https://huggingface.co/datasets/antoniopelusi/quark-dataset
- Código y log de entrenamiento: https://github.com/antoniopelusi/quark
- Referencia Ollama: `ollama run antoniopelusi/quark` (según model card)
