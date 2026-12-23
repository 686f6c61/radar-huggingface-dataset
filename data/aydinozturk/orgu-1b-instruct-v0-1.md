# aydinozturk/Orgu-1B-Instruct-v0.1

## Resumen

Örgü-1B Instruct v0.1 es un modelo de lenguaje de 1.082.083.328 parámetros desarrollado por aydinozturk, resultado de un ajuste fino supervisado (SFT) sobre Örgü-1B Base v0.1. Está especializado en turco y se distribuye bajo licencia MIT en formato Safetensors con arquitectura tipo Llama. Su ventana de contexto es de 2.048 tokens.

El modelo se entrenó con 1,81 millones de tokens de instrucciones en turco procedentes de las filas turcas del dataset Aya (3.809 ejemplos de escritura humana) y del 30 % de `merve/turkish_instructions` (14.503 ejemplos), con mezcla de texto de preentrenamiento en cada paso. El autor lo describe explícitamente como experimental: responde con fluidez a preguntas cortas en turco, pero comete errores frecuentes en conocimiento factual, cálculo y código.

Su relevancia es limitada pero concreta: es uno de los pocos modelos instructivos en turco de tamaño 1B con licencia permisiva y código de entrenamiento publicado, lo que lo hace útil como referencia para experimentación con tokenizadores y SFT en lenguas de recursos medios, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`) |
| Parámetros totales | 1.082.083.328 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16, 2.164.187.616 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Örgü-1B Base v0.1, un transformer de 1.082.083.328 parámetros con 2.048 tokens de contexto. El ajuste fino se realizó con AdamW (betas 0.9 y 0.95), learning rate de 1e-5 con calentamiento y decaimiento coseno, y weight decay de 0.1. El entrenamiento consistió en 287 pasos con 64 filas por paso, un total de 1,81 millones de tokens de instrucciones, en una única época y con conversaciones de un solo turno. La pérdida se calculó únicamente sobre la respuesta del asistente y el token EOS. Todo el proceso se ejecutó en una A100 de 80 GB en aproximadamente 8 minutos.

Los datos de instrucción combinan las 3.809 filas turcas de Aya (escritas por humanos) con el 30 % de las filas de entrenamiento de `merve/turkish_instructions` (14.503 ejemplos). En cada paso se mezcló texto de preentrenamiento (fragmentos de BİLGEM) equivalente a la mitad de los tokens objetivo, una decisión tomada tras observar que un primer intento con el 100 % de los datos de traducción y dos turnos degradaba la perplejidad en turco general de 1,2953 a 1,3906 bits/byte. El modelo utiliza un tokenizador propio, Örgü-88K v2, con una segmentación personalizada que no es compatible con `AutoTokenizer` estándar; el repositorio incluye `orgu.py` y el directorio `models/` para su uso. El formato de chat es JSON por turno con etiquetas `<BOS>` y `<EOS>`, y el modelo cierra sus respuestas con EOS.

## Capacidades

- Generación de texto en turco con fluidez en respuestas cortas.
- Conversación de un solo turno mediante plantilla JSON propia.
- Resumen de textos breves (el ejemplo de la model card muestra un resumen aceptable de una frase).
- No soporta tool calling ni function calling: el autor indica explícitamente que no recibió entrenamiento para ello.
- No soporta razonamiento multi-paso ni agentes; el entrenamiento fue de un solo turno y las respuestas en el segundo turno son débiles.
- Capacidades multilingües limitadas al turco; no hay datos de otros idiomas.
- No dispone de modo de razonamiento explícito, visión ni audio.
- Rendimiento débil en matemáticas, conocimiento factual y generación de código.

## Casos de uso

- Experimentación con tokenizadores en turco: el repositorio publica el tokenizador Örgü-88K v2 y scripts de evaluación, por lo que sirve como banco de pruebas para medir el impacto de la segmentación en modelos de 1B.
- Investigación sobre SFT de bajo coste: el pipeline completo (287 pasos, 8 minutos en A100, código en GitHub) es reproducible y útil para estudiar recetas de ajuste fino en lenguas con pocos datos.
- Generación de respuestas cortas en turco para prototipos: puede emplearse en demos locales de chat de un turno donde la precisión factual no sea crítica.
- Resumen de textos breves en turco: el ejemplo publicado muestra que resume una frase correctamente, aunque sin garantías de fidelidad.
- Evaluación comparativa de modelos pequeños: sus métricas de pérdida de instrucción (3,161 en base frente a 2,588 en instruct) y bits/byte en turco general (1,2953 frente a 1,2936) permiten usarlo como referencia en estudios de degradación por SFT.
- Docencia y formación: por su tamaño (2,2 GB de repositorio) y licencia MIT, es adecuado para ilustrar el ciclo completo de preentrenamiento, SFT, tokenización y evaluación en un curso.
- Integración con LangChain mediante el servidor `serve_chat.py` del repositorio, que expone una API compatible con `/v1/chat/completions` de OpenAI; el autor advierte de que no se ha probado con vLLM.

## Benchmarks y rendimiento

| Métrica | Base v0.1 | Instruct v0.1 |
|---|---:|---:|
| Pérdida en test de instrucciones (1.548 filas disjuntas, menor es mejor) | 3,161 | 2,588 |
| Bits/byte en turco general, macro de 5 dominios (menor es mejor) | 1,2953 | 1,2936 |
| Coherencia de persona en distancia larga (pares) | 26/30 | 22/30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor documenta errores concretos: responde 5 a la pregunta "12 manzanas entre 4 personas", enumera planetas como "A, B, C…", puede caer en repeticiones de marcadores de posición al presentarse y produce ejemplos de código defectuosos. Los resultados de 20 preguntas están en el repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en BF16; alrededor de 1 GB en cuantización de 8 bits y 0,6 GB en 4 bits (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una A100 de 80 GB, pero la inferencia cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también funciona en CPU según la model card.
- Opciones de despliegue: el repositorio incluye `chat.py` para uso local y `serve_chat.py` con backend `torch` o vLLM para una API compatible con OpenAI. El autor indica que el servidor no se ha probado con vLLM. No hay soporte documentado de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Örgü-1B Instruct v0.1 | 1,08 B | 2.048 | Turco | MIT | Hugging Face, repo 2,2 GB |
| Örgü-1B Base v0.1 | 1,08 B | 2.048 | Turco | MIT | Hugging Face |
| Otros modelos instructivos de 1B en turco | no disponible | no disponible | Turco | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental y de tamaño reducido: el autor recomienda no usarlo en tareas que requieran precisión.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado solo con conversaciones de un turno: las respuestas a partir del segundo turno son débiles y puede repetir la pregunta.
- Sin entrenamiento en tool calling ni function calling.
- Errores conocidos en aritmética, conocimiento factual, generación de código y presentación personal.
- El tokenizador Örgü-88K v2 requiere código propio (`orgu.py` y `models/`) y no funciona con `AutoTokenizer` estándar, lo que complica su integración en pipelines existentes.
- El formato de chat es JSON por turno con etiquetas `<BOS>` y `<EOS>`, distinto de las plantillas habituales de Llama.
- Licencia de pesos y código: MIT. Los datasets de ajuste fino declaran Apache 2.0, pero `merve/turkish_instructions` no explicita su origen y parece una traducción de estilo Alpaca; conviene revisar `NOTICE.md` antes de uso comercial.
- El servidor OpenAI-compatible no ha sido probado con vLLM según el autor.
- No hay datos sobre sesgos, toxicidad ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aydinozturk/Orgu-1B-Instruct-v0.1
- Modelo base: https://huggingface.co/aydinozturk/Orgu-1B-Base-v0.1
- Código de SFT: https://github.com/aydinozturk/turkce-tokenizer/tree/59000a5a8c8361f40d1cba861b19a717c1a2cf1c/lm/sft
- Uso y vLLM: https://github.com/aydinozturk/orgu-llm
- Investigación del tokenizador: https://github.com/aydinozturk/turkce-tokenizer/tree/main/v2
- Resultados de evaluación (20 preguntas): https://github.com/aydinozturk/turkce-tokenizer/blob/59000a5a8c8361f40d1cba861b19a717c1a2cf1c/results/orgu-1b-instruct.json
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset turkish_instructions: https://huggingface.co/datasets/merve/turkish_instructions
