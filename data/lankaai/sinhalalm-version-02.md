# LankaAI/SinhalaLM-Version-02

## Resumen
SinhalaLM Version 02 es un modelo de lenguaje de 519 millones de parámetros desarrollado por LankaAI, entrenado desde cero con el sinhala como idioma prioritario. Es un transformer decoder-only denso con arquitectura estándar `LlamaForCausalLM`, ventana de contexto de 4.096 tokens y tokenizador BPE propio diseñado para respetar las sílabas del sinhala (aksharas), con lo que reduce entre un 22 % y un 83 % el número de tokens frente a tokenizadores multilingües generales.

La versión publicada es un modelo base preentrenado, no ajustado para chat, instrucciones ni tool calling. Su interés actual reside en que cubre un hueco poco atendido: modelos open source de tamaño pequeño y licencia permisiva para sinhala, un idioma con poca cobertura en los LLM convencionales. Con 10.600 millones de tokens de entrenamiento procedentes de corpus de sinhala, singlish, inglés educativo, matemáticas y código, sirve como fundamento para ajuste fino posterior (clasificación, resumen, RAG o chat) sin requerir hardware de gama alta.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, `LlamaForCausalLM`, GQA (16 query heads, 4 KV heads), RoPE base 500.000, SwiGLU 4096 |
| Parámetros totales | 519.373.824 (~519 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | no disponible (los pesos se distribuyen en safetensors BF16; la cuantización a 8/4 bits no está documentada por el autor) |
| Idiomas soportados | sinhala (si), singlish (romanización del sinhala) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño de repo 2,1 GB) |

Otros datos técnicos: 32 capas, hidden size 1024, vocabulario de 32.000 tokens, tokenizador BPE a nivel de byte con "akshara BPE". El repositorio incluye un módulo `sinhala_text.py` con función `normalize_sinhala` que debe aplicarse a la entrada en sinhala antes de tokenizar.

## Arquitectura y entrenamiento
El modelo es un transformer autoregresivo denso de 32 capas con hidden size 1024 y atención con grouped-query attention, donde cada cuatro cabezas de query comparten una de key/value, lo que reduce la memoria del KV cache durante la generación. Usa SwiGLU en la capa feed-forward, codificación posicional RoPE con base 500.000 y un vocabulario de 32.000 tokens obtenido mediante BPE entrenado con "akshara BPE", de modo que las sílabas comunes del sinhala se mantienen intactas: según la model card, solo el 0,02 % de las sílabas se parte, frente al 9,78 % de XLM-R o el 36,23 % de Qwen2.5. La codificación es sin pérdida.

El entrenamiento cubre 10.600 millones de tokens con más del 60 % de tokens en sinhala, e incluye singlish como dominio separado, inglés, matemáticas y código. Entre los datasets citados figuran corpus propios de LankaAI (texto general, Wikipedia, libros de texto escolares, documentos gubernamentales y un extra restringido), `adithyasean/singlish_80m`, `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/finemath` y `OpenCoder-LLM/opc-annealing-corpus`. La model card no documenta etapas de RLHF, DPO ni SFT; los tokens de chat y de tool calling están reservados en el vocabulario para futuros ajustes.

## Capacidades
- Generación de texto por continuación en sinhala, singlish, inglés, matemáticas y código.
- Redacción en dominios propios del sinhala: texto enciclopédico, libros de texto y documentos gubernamentales.
- Procesamiento de singlish (sinhala escrito con letras latinas) como dominio entrenado de forma explícita.
- Capacidades básicas de matemáticas y código heredadas de finemath y del corpus de OpenCoder.
- Codificación eficiente de sinhala gracias al tokenizador akshara BPE.
- No dispone de modo thinking, visión, audio ni tool calling: al ser un modelo base, no está ajustado para instrucciones ni para uso conversacional.
- No soporta function calling ni flujos de agente multi-paso sin un ajuste fino posterior.

## Casos de uso
- Ajuste fino para clasificación y etiquetado de texto en sinhala, como detección de temas o moderación de contenidos: el tamaño de 519 M permite entrenar en una sola GPU de consumo con LoRA.
- Punto de partida para un chatbot de atención ciudadana en sinhala y documentos gubernamentales: la ventana de 4.096 tokens permite concatenar varios párrafos de contexto tras un SFT específico.
- RAG sobre Wikipedia en sinhala o libros de texto escolares: el tokenizador dedicado reduce la longitud de los fragmentos y, con ello, el coste de cómputo por consulta.
- Autocompletado y asistencia de escritura en sinhala y singlish en editores de texto, aprovechando que el modelo es de continuación y no requiere plantillas de chat.
- Generación de texto educativo y ejercicios escolares en sinhala, alineado con los corpus de libros de texto usados en el entrenamiento.
- Prototipado de modelos de código o matemáticas en entornos con recursos limitados: el coste de inferencia es bajo y sirve como base para ajustes específicos.
- Investigación en tokenización de idiomas de baja representación: la comparativa akshara BPE frente a XLM-R, GPT-4o y Qwen2.5 permite reproducir experimentos sobre eficiencia de tokens.

## Benchmarks y rendimiento
La model card publica pérdidas de validación (contexto de 2.048 tokens) y medidas de tokenizador; no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K u otros), por lo que no hay datos de evaluación por tarea disponibles.

| Dominio | Loss | Perplexity |
|---|---:|---:|
| Sinhala | 3,194 | 24,38 |
| Singlish | 3,023 | 20,56 |
| Inglés | 2,712 | 15,06 |
| Matemáticas | 1,729 | 5,64 |
| Código | 0,458 | 1,58 |

| Tokens por palabra | SinhalaLM | XLM-R | GPT-4o | Qwen2.5 |
|---|---:|---:|---:|---:|
| Sinhala | 1,507 | 1,930 | 3,451 | 9,081 |
| Singlish | 2,004 | 2,420 | 2,452 | 2,809 |
| Inglés | 1,586 | 1,475 | 1,300 | 1,345 |
| Matemáticas | 1,860 | 1,713 | 1,620 | 1,717 |
| Código | 2,147 | 2,315 | 2,047 | 2,050 |
| Sílabas de sinhala partidas (%) | 0,02 | 9,78 | 29,96 | 36,23 |

## Requisitos de hardware
- VRAM estimada: unos 2 GB en BF16 (pesos de 519 M más margen para activaciones y KV cache); en FP16/INT8 alrededor de 1-1,5 GB; en INT4 por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; una RTX 3050, RTX 3060, RTX 4060 o RTX 4090 sirve sobradamente. Para entrenamiento con LoRA, una RTX 4090 o una A100 ofrecen holgura.
- Cabe en GPU de consumo: sí, de forma holgada, incluso en modelos de portátil con 6-8 GB. También puede ejecutarse en CPU con cuantización.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), vLLM, TGI (el repositorio está etiquetado como `text-generation-inference` y `endpoints_compatible`), llama.cpp, Ollama y LM Studio; para llama.cpp y Ollama sería necesario convertir los safetensors a GGUF.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 519 M, se espera una latencia por token muy baja en GPU consumer, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SinhalaLM Version 02 | 519 M | 4.096 | si, singlish, en | Apache 2.0 | Hugging Face (2 descargas, 0 likes a fecha de la ficha) |
| XLM-R (referencia de tokenizador) | no disponible en la model card | no disponible | multilingüe | MIT | Hugging Face |
| Qwen2.5 (referencia de tokenizador) | no comparable (familia de 0,5 B a 72 B) | hasta 128 K en la familia | multilingüe | variable según variante | Hugging Face |
| GPT-4o (referencia de tokenizador) | no disponible | no disponible | multilingüe | propietaria | API |

La comparativa se limita a los datos de tokenización publicados por el autor; no hay benchmarks de tareas comunes para comparar el rendimiento del modelo con estas alternativas.

## Limitaciones y advertencias
- Es un modelo base: no está ajustado para chat, instrucciones ni tool calling, y no tiene plantilla de conversación.
- Riesgo alto de alucinación y de continuar texto con información incorrecta, habitual en modelos preentrenados de este tamaño.
- La ventana de contexto es de 4.096 tokens, insuficiente para documentos largos dentro de un solo prompt.
- Cobertura lingüística limitada a sinhala, singlish e inglés; el rendimiento en otros idiomas no está medido.
- Es obligatorio aplicar `normalize_sinhala` antes de tokenizar entrada en sinhala, ya que el modelo se entrenó con texto normalizado.
- La licencia Apache 2.0 permite uso comercial y modificación con atribución; los datasets restringidos propios del autor (`sinhala-text-dataset-extra-restricted`) no están incluidos en esta liberación y no condicionan la licencia de los pesos.
- El modelo es muy reciente (creado en diciembre de 2026) y tiene 2 descargas y 0 likes, por lo que carece de validación comunitaria.
- No hay información sobre sesgos demográficos, culturales o políticos; conviene evaluar esos aspectos antes de llevarlo a producción.
- No se han publicado mediciones de latencia, throughput ni calidad tras cuantización.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LankaAI/SinhalaLM-Version-02
- Página del autor (versión original del modelo): https://huggingface.co/LankaAI/sinhala-lm
- Web de LankaAI: https://lankaai.lk/
- Perfil de LankaAI en Hugging Face: https://huggingface.co/LankaAI
- Detalles de entrenamiento: https://huggingface.co/LankaAI/sinhala-lm/blob/main/TRAINING.md
- Banner del modelo: https://huggingface.co/LankaAI/sinhala-lm/resolve/main/SinhalaLM%20banner%20brand%20colours.png
