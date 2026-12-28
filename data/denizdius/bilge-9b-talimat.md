# DenizDius/Bilge-9B-Talimat

## Resumen

Bilge-9B-Talimat es un modelo de lenguaje de 9.031 millones de parámetros (~9B) afinado para instrucciones y conversación, con el turco como idioma prioritario y el inglés como secundario. Lo desarrolla DenizDius sobre el modelo base BILGEM-AI/Bilge-9B-base, de arquitectura Qwen3, y se distribuye en Hugging Face bajo la licencia comunitaria bilge-community-1.0.

El modelo resuelve el problema de disponer de un asistente conversacional de calidad en turco, un idioma con menos recursos que el inglés en el ecosistema open source. Para ello aplica un pipeline de ajuste completo sobre todos los parámetros del modelo base: SFT con aproximadamente 1.160 millones de tokens, seguido de DPO, tres rondas de GRPO y DPO adicional dirigido a la llamada de herramientas en inglés. La versión v1.9 añade DPO y cuatro rondas de GRPO para el seguimiento de reglas, DPO breve para el razonamiento en turco y una fusión al 50 % de los pesos de los dos últimos modelos.

Su relevancia actual radica en que combina un tamaño de 9B —manejable en GPU de consumo con cuantización— con soporte de tool calling, razonamiento paso a paso y matemáticas, además de formatos de despliegue amplios: safetensors BF16, GGUF (incluidos ficheros `compat-*` para Ollama y LM Studio) y MLX 5-bit para Apple Silicon. El contexto declarado en los ejemplos de despliegue es de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (derivada de BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en los ejemplos de vLLM y LM Studio; no se declara un máximo oficial distinto) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF (incluye `compat-*` Q4_K_M y otras), MLX 5-bit |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiqueta `other`) |
| Formato de pesos | safetensors (repo principal), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer de la familia Qwen3 con 9.031 millones de parámetros. El ajuste se realizó sobre todos los parámetros del modelo base, no mediante adaptadores congelados. El pipeline de entrenamiento documentado es: SFT con aproximadamente 1.160 millones de tokens, DPO, tres rondas de GRPO y DPO dirigido a la llamada de herramientas en inglés. En la versión v1.9 se añadieron DPO y cuatro rondas de GRPO para el seguimiento de reglas, un DPO breve para el razonamiento en turco, una fusión al 50 % de los pesos de los dos últimos modelos y un DPO adicional orientado a evitar que las respuestas matemáticas se corten a mitad de frase.

El corpus de entrenamiento es una mezcla de datasets turcos e ingleses, entre ellos Turkce-Atlas-Instruct, Marul-SFT-TR, turkish-chat-sft-v4, Turkish-SFT-Dataset-v1.0, Turkish-CoT-Instruct-Dataset, turkish-math-186k, turkish-general-reasoning-28k, tquad2, gsm8k-tr, GSM8K, MetaMathQA, tulu-3-sft-mixture, smoltalk2, opc-sft-stage2, self-oss-instruct-sc2-exec-filter-50k y varios conjuntos de tool calling en turco (turkish-tool-calling, turkish-tool-calling-10k, turkish-hermes-function-calling). El autor declara haber comparado por similitud léxica y semántica las instrucciones de entrenamiento de v1.9 con los tests de la tabla de mediciones y no encontró preguntas de test, aunque advierte que la SFT de v1.8 contiene casi toda la mitad de entrenamiento de GSM8K, algunas preguntas de MATH-500 en turco y ciertos prompts temáticos de IFBench sin sus reglas, y que v1.9 reutilizó 4 preguntas de la mitad de entrenamiento de GSM8K; el cribado se hizo solo por similitud léxica, por lo que podrían quedar preguntas reescritas o traducidas sin detectar.

## Capacidades

- Conversación multi-turno en turco e inglés con plantilla ChatML.
- Seguimiento de instrucciones y de reglas de formato.
- Razonamiento paso a paso y matemáticas, con modo de pensamiento mediante etiquetas think.
- Llamada de herramientas (tool calling / function calling).
- Razonamiento multi-paso orientado a agentes.
- Generación de código, con datos de entrenamiento procedentes de OpenCoder y self-oss-instruct.
- Capacidad bilingüe tr/en; no se declaran otros idiomas.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con una ventana de 8192 tokens y responde en turco de forma nativa, lo que evita traducciones intermedias y reduce errores de matiz.
- Asistentes con herramientas en producción: gracias al soporte de tool calling entrenado explícitamente (incluidos datasets turcos específicos de function calling), puede invocar APIs internas en flujos de automatización empresarial.
- Tutoría y resolución de problemas matemáticos: el entrenamiento con turkish-math-186k, GSM8K, MetaMathQA y el modo de razonamiento con etiquetas think lo hace adecuado para explicar ejercicios paso a paso en turco.
- Generación de código asistida: los datos de OpenCoder y self-oss-instruct permiten usarlo como asistente de programación en editores o pipelines, con llamada de herramientas para ejecutar tests.
- Agentes multi-paso: su capacidad de razonamiento encadenado y de seguir reglas de formato lo hace utilizable en orquestadores que requieren salidas estructuradas y decisiones sucesivas.
- Despliegue local en estaciones de trabajo: con GGUF cuantizado (6–12 GB de VRAM o CPU) o MLX 5-bit en Mac de 16 GB, sirve para prototipos y uso personal sin infraestructura de servidor.
- Evaluación y desarrollo de modelos turcos: al publicarse el repositorio de entrenamiento en GitHub, sirve como base reproducible para experimentar con SFT, DPO y GRPO en turco.

## Benchmarks y rendimiento

El autor menciona en la model card una tabla de mediciones comparando v1.9 con v1.8, señalando que el seguimiento de instrucciones es claramente mejor en v1.9 mientras que matemáticas y conocimiento general quedan en niveles similares. Sin embargo, los valores concretos de esa tabla no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16 (repo principal, safetensors): 20–24 GB de GPU, según indica la model card.
- GGUF cuantizado (ficheros `compat-*` o normales): 6–12 GB de GPU o ejecución en CPU.
- MLX 5-bit: 6,2 GB de memoria, apto para Mac con 16 GB de RAM.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, encaja en GPU de 24 GB (por ejemplo, RTX 3090/4090) en BF16 y en GPU de consumo de 8–12 GB con cuantización.
- Opciones de despliegue: Transformers (>=5), vLLM, SGLang, llama.cpp (b13209 o posterior para los GGUF normales), Ollama, LM Studio, Jan, KoboldCpp y mlx-lm en Apple Silicon.
- Ajustes recomendados en LM Studio: temperatura 0.6, repeat penalty 1.0 (desactivado), top-p 0.9, top-k 40, min-p 0.05, máximo 4096 tokens generados, contexto de 8k. El autor advierte que con repeat penalty 1.1 el modelo repite números, símbolos LaTeX y palabras, y que las respuestas con etiquetas think se degradan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas directas con modelos alternativos en la información disponible. Como referencia estructural, el modelo deriva de BILGEM-AI/Bilge-9B-base (mismo tamaño, 9B, licencia comunitaria) y comparte familia arquitectónica con Qwen3, pero no hay cifras públicas en la información suministrada para comparar rendimiento, contexto o licencia frente a alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-Talimat | ~9B | 8192 (uso declarado) | bilge-community-1.0 | Hugging Face, GGUF, MLX |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: el autor no publica tasas de alucinación; como modelo de 9B, el riesgo existe y debe mitigarse con verificación en producción.
- Contaminación de benchmarks: la SFT de v1.8 incluye casi toda la mitad de entrenamiento de GSM8K, algunas preguntas de MATH-500 en turco y prompts temáticos de IFBench sin reglas; v1.9 reutiliza 4 preguntas de GSM8K. El cribado se hizo solo por similitud léxica, por lo que pueden quedar preguntas reescritas o traducidas, lo que limita la fiabilidad de las métricas en matemáticas e instrucciones.
- Idioma: solo turco e inglés; el rendimiento en otros idiomas no está garantizado.
- Contexto: los ejemplos de despliegue usan 8192 tokens; no se declara un máximo oficial mayor.
- Licencia: bilge-community-1.0 (etiqueta `other`), con términos propios en el fichero LICENSE; deben revisarse antes de uso comercial.
- Configuración sensible: con repeat penalty 1.1 el modelo entra en bucles de repetición de números, LaTeX y palabras, y degrada las respuestas con etiquetas think; se recomienda 1.0 y temperatura 0.6.
- Los GGUF normales requieren llama.cpp b13209 o posterior; para Ollama y LM Studio deben usarse los ficheros `compat-*`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- GGUF: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- MLX 5-bit: https://huggingface.co/DenizDius/Bilge-9B-Talimat-MLX-5bit
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/DenizDius/Bilge-9B-Talimat-Demo
- Cuaderno de Colab: https://colab.research.google.com/github/Denizdius/bilge-9b-talimat/blob/main/notebooks/Bilge_9B_Talimat_Colab.ipynb
- Repositorio de entrenamiento en GitHub: https://github.com/Denizdius/bilge-9b-talimat
- Página en LM Studio Hub: https://lmstudio.ai/seafortune/bilge-9b-talimat
- Modelfile para Ollama: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF/blob/main/Modelfile
