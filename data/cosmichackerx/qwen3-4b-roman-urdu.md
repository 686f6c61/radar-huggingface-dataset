# cosmichackerx/qwen3-4b-roman-urdu

## Resumen

Qwen3-4B Roman Urdu es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507 de Alibaba, publicado por el usuario cosmichackerx en Hugging Face. Su objetivo es adaptar un asistente bilingüe compacto de 4.000 millones de parámetros para que converse de forma natural en roman urdu (urdu escrito con alfabeto latino) e hinglish, manteniendo al mismo tiempo sus capacidades en inglés, programación y traducción entre escritura urdu y roman urdu.

El ajuste se realizó con QLoRA sobre el dataset propio roman-urdu-instruct-5k (4.980 filas depuradas y filtradas por toxicidad), entrenado en GPU gratuitas (T4×2 en Kaggle o Colab) durante 164 pasos con una pérdida final de 1,7375. Se distribuyen pesos fusionados en safetensors y una cuantización GGUF Q4_K_M lista para Ollama y llama.cpp.

Su relevancia radica en cubrir un nicho poco atendido: los modelos abiertos de código suelen tener un soporte desigual del roman urdu, a pesar de ser la forma más habitual de escribir urdu en mensajes de móvil y redes sociales. Este ajuste ofrece una alternativa ligera (4B) con licencia Apache 2.0, ejecutable en portátiles con GPU de consumo y desplegable localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, derivado de Qwen3-4B-Instruct-2507); detalles de capas y atención no disponibles |
| Parametros totales | 4B (según nombre del modelo y modelo base); no verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha del autor (el modelo base Qwen3 soporta contexto largo, pero el ajuste no lo documenta) |
| Tipos de cuantizacion | Safetensors en 16 bits (pesos fusionados) y GGUF Q4_K_M |
| Idiomas soportados | Urdu (ur), hindi (hi), inglés (en); roman urdu e hinglish como variedades latinas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Notas adicionales: tamaño del repositorio de 10,6 GB; etiquetas text-generation-inference y endpoints_compatible; 213 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de 4B parámetros del checkpoint base unsloth/Qwen3-4B-Instruct-2507-bnb-4bit, que a su vez deriva de Qwen3-4B-Instruct-2507. Sobre ese modelo se aplicó un ajuste supervisado (SFT) con QLoRA mediante Unsloth y el SFTTrainer de TRL, con r=16, lora_alpha=32, lora_dropout=0 y optimizador adamw_8bit. El entrenamiento usó el dataset cosmichackerx/roman-urdu-instruct-5k, deduplicado y filtrado para eliminar filas con toxicidad distinta de cero.

El run medido duró 164 pasos sobre 4.980 filas y alcanzó una pérdida final de entrenamiento de 1,7375 en una configuración de T4×2. Los adaptadores se fusionaron en pesos de 16 bits (merged_16bit) y se exportaron tanto en safetensors como en GGUF Q4_K_M (archivo qwen3-4b-roman-urdu-Q4_K_M.gguf). No se documentan datos sobre volumen total de tokens, composición de idiomas del dataset ni fases de RLHF o DPO posteriores.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat (apply_chat_template).
- Conversación natural en roman urdu e hinglish, con mezcla de inglés.
- Capacidades heredadas del Qwen3 base: razonamiento general, programación, matemáticas y redacción.
- Traducción y normalización entre escritura urdu (alfabeto persoárabe) y roman urdu.
- Preservación del rendimiento en inglés y en tareas de código.
- Compatible con el flujo de Ollama mediante ollama run hf.co/cosmichackerx/qwen3-4b-roman-urdu.
- Compatible con text-generation-inference y endpoints estándar de Hugging Face.
- No se documenta soporte explícito de tool calling, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Atención al cliente en roman urdu: el modelo puede gestionar conversaciones multi-turno en el registro informal que usan los usuarios pakistaníes e indios en WhatsApp o Instagram, respondiendo en el mismo idioma y manteniendo términos técnicos en inglés cuando procede.
- Asistentes de programación para desarrolladores de la región: el modelo conserva las capacidades de código del Qwen3 base y explica conceptos (por ejemplo, diferencias entre dict y list en Python) en roman urdu para estudiantes que aprenden programación en inglés técnico pero conversan en su lengua cotidiana.
- Traducción inversa y normalización de texto: conversión de mensajes, comentarios o transcripciones escritas en roman urdu a escritura urdu estándar, útil para periodistas, moderadores o sistemas de búsqueda que indexan en alfabeto persoárabe.
- Educación y tutoría: un tutor local sin coste de API que responde preguntas de ciencias o matemáticas en hinglish, ejecutable en un portátil con GPU modesta gracias a la cuantización Q4_K_M.
- Generación de contenido en redes sociales: redacción de textos, publicaciones y respuestas en roman urdu con tono natural, para agencias de marketing que trabajan con audiencias paquistaníes en la diáspora.
- Prototipado de chatbots multilingües: base ligera para experimentar con un pipeline mixto (urdu, roman urdu, inglés) sin depender de un modelo de 70B, usando Ollama en local o TGI en servidor.
- Traducción English a Roman Urdu: soporte a comercios o plataformas que traducen catálogos y menús al roman urdu para clientes locales sin formación en escritura urdu formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se documenta la pérdida de entrenamiento final (1,7375 tras 164 pasos). No hay métricas comparativas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de roman urdu.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - FP16/BF16 (pesos fusionados de 16 bits): aproximadamente 8-10 GB de VRAM, más memoria de contexto (K/V cache) según longitud de secuencia.
  - GGUF Q4_K_M: aproximadamente 2,5-3,5 GB, ejecutable en CPU con RAM suficiente (6-8 GB) o en GPU de gama media.
- GPU recomendadas: T4, RTX 3060 (12 GB), RTX 4060 (8-16 GB), RTX 4070 o superior; A100, H100 o L4 para despliegue en servidor.
- Cabe en GPU de consumo: sí, tanto en versión Q4_K_M (RTX 3060 en adelante, o incluso sistemas con poca VRAM relying en offload) como en 16 bits con generación de una tarjeta de al menos 12 GB.
- Opciones de despliegue: Ollama (comando documentado por el autor), llama.cpp con el GGUF Q4_K_M, transformers con AutoModelForCausalLM, vLLM, TGI (etiqueta text-generation-inference) y endpoints de Hugging Face.
- Latencia y throughput: no se publican mediciones de inferencia. El entrenamiento se realizó en T4×2, lo que da una referencia aproximada del orden de magnitud para el tamaño del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmichackerx/qwen3-4b-roman-urdu | 4B | No disponible | ur, hi, en, roman urdu | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen3-4B-Instruct-2507 (base) | 4B | Documentado en su ficha original, no consultado aquí | Multilingüe amplio | Apache 2.0 | Hugging Face |
| Qwen3-4B (versión general) | 4B | Documentado en su ficha original | Multilingüe amplio | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3B | Documentado en su ficha original | Multilingüe | Llama 3.2 Community License | Hugging Face |

No se dispone de benchmarks comparativos publicados en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad. La principal diferenciación de este modelo frente al Qwen3-4B base es el ajuste específico para roman urdu e hinglish sobre el dataset roman-urdu-instruct-5k.

## Limitaciones y advertencias

- El ajuste se entrenó sobre 4.980 filas, un volumen reducido; cabe esperar que el estilo roman urdu esté bien cubierto en conversación general pero que falle en dominios técnicos muy específicos o en diálogos largos.
- La loss de entrenamiento (1,7375) no se acompaña de métricas de validación, evaluación humana ni benchmarks de roman urdu, por lo que no hay evidencia objetiva de mejora frente al modelo base.
- El entrenamiento se realizó con QLoRA en 4 bits sobre el base cuantizado; el proceso de fusión a 16 bits puede introducir diferencias de comportamiento no medidas frente al base original.
- La ficha no documenta la longitud de contexto efectiva ni el comportamiento del modelo en conversaciones que excedan el contexto de entrenamiento.
- No hay información sobre sesgos, seguridad, moderación ni evaluación en caso de prompts maliciosos más allá del filtrado de toxicidad en el dataset.
- Riesgo general de alucinación inherente a modelos de 4B, agravado por el dataset pequeño de ajuste.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución del modelo base Qwen3 antes de distribución.
- El soporte de hindi y urdu declarado puede ser limitado en la práctica; el ajuste se centra en roman urdu e inglés, y no se documentan evaluaciones en escritura urdu o hindi nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmichackerx/qwen3-4b-roman-urdu
- Dataset de entrenamiento: https://huggingface.co/datasets/cosmichackerx/roman-urdu-instruct-5k
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-bnb-4bit
- Uso con Ollama: ollama run hf.co/cosmichackerx/qwen3-4b-roman-urdu
