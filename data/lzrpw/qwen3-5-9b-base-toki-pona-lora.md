# lzrpw/qwen3.5-9b-base-toki-pona-lora

## Resumen

`lzrpw/qwen3.5-9b-base-toki-pona-lora` es un adaptador LoRA (entrenado con QLoRA) que continúa el preentrenamiento de `Qwen/Qwen3.5-9B-Base` sobre texto en toki pona, la lengua construida de vocabulario mínimo. Lo publica el usuario de Hugging Face `lzrpw` y se distribuye como adaptador PEFT en safetensors (0,7 GB), no como modelo completo. El resultado es un modelo base: continúa documentos y no ha recibido ajuste de instrucciones ni de chat.

Su interés técnico está en que se entrenó con dos tokenizaciones simultáneas. Con el tokenizador original de Qwen funciona como un adaptador PEFT convencional y permite mezclar toki pona con inglés; con un tokenizador específico de toki pona (265 tokens añadidos: 154 palabras, sílabas para deletrear nombres y puntuación) modela mucho mejor el idioma, a costa de requerir un cargador propio (`toki_pona_qwen.py`) y los pesos de los tokens añadidos en `glyph_rows.safetensors`. El checkpoint publicado corresponde al paso 4.000 de una tirada de 6.646 pasos (32,8M de tokens de 54,4M), elegido por tener la menor pérdida en toki pona retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-9B-Base) con adaptador LoRA sobre todas las capas lineales del modelo de texto |
| Parametros totales | No disponible (adaptador LoRA de rango 64; el modelo base tiene ~9B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento; la del modelo base no se especifica en la información disponible |
| Tipos de cuantizacion | NF4 (4 bits) con doble cuantización, usada en el entrenamiento QLoRA; el adaptador se puede cargar sobre el base en 4 bits o en bfloat16 |
| Idiomas soportados | Toki pona (`tok`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) más `glyph_rows.safetensors` para los tokens añadidos |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-9B-Base` mediante QLoRA: base cuantizada en NF4, rango 64, alpha 64, sobre todas las capas lineales del modelo de texto. El optimizador fue AdamW con tasa de aprendizaje 2e-4 y decaimiento coseno, contexto de 1.024 tokens y 8.192 tokens por paso. La tirada completa fue de 6.646 pasos (54,4M de tokens); se publica el checkpoint del paso 4.000 (32,8M de tokens).

La mezcla de entrenamiento planificada, en porcentaje de tokens, fue: 18,5% toki pona escrito por humanos (poki Lapo, Tatoeba, Wikipedia en toki pona, posts de foro, cursos y lecciones, ejemplos de lipu Kemeka, historias para principiantes, el diccionario oficial y la traducción de A Dark Room); 30,3% toki pona generado por LLM, en su mayoría adaptaciones de libros de dominio público; 24,2% documentos que mezclan inglés y toki pona (textos paralelos, lecciones, diccionarios, wiki sona pona); 2,5% números (numerales decimales junto a palabras numéricas en toki pona, generados por script); 7,3% el mismo texto en ambas tokenizaciones; 5,5% pares inglés-toki pona traducidos con un fine-tune de TranslateGemma; 3,7% texto web en inglés con toki pona intercalado; y 8,0% texto web en inglés. Menos del 0,1% de los tokens son escritos propios no publicados del autor; en una comprobación con decodificación voraz y el tokenizador de toki pona, el modelo reprodujo como máximo 14 tokens seguidos de esos textos.

## Capacidades

- Continuación de documentos en toki pona: el modelo es base, sin ajuste de instrucciones ni de chat, y está pensado para completar texto, no para seguir órdenes.
- Generación restringida al vocabulario de toki pona: el método `generate` del cargador muestrea únicamente entre los tokens de toki pona, y `logprobs` puntúa un texto sobre ese mismo conjunto.
- Mezcla de idiomas: con el tokenizador de Qwen puede alternar toki pona con inglés y otros idiomas.
- Puntuación de texto en toki pona: `logprobs` permite evaluar la verosimilitud de una secuencia bajo el modelo.
- Manejo de números: se entrenó con numerales decimales junto a palabras numéricas en toki pona.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente, según la información disponible.

## Casos de uso

- Generación de texto en toki pona: completar relatos, lecciones o entradas de diccionario usando el tokenizador específico, que reduce la longitud de la secuencia al representar cada palabra como un único token.
- Evaluación de fluidez en toki pona: usar `logprobs` para puntuar textos candidatos y comparar variantes de una traducción o de un ejercicio didáctico.
- Material didáctico bilingüe: con el tokenizador de Qwen, generar ejercicios que mezclan inglés y toki pona, aprovechando el 24,2% de documentos mixtos de la mezcla de entrenamiento.
- Investigación sobre tokenización de lenguas de vocabulario reducido: el modelo permite comparar directamente el rendimiento en bits por carácter entre el tokenizador de Qwen y el tokenizador de toki pona sobre el mismo checkpoint.
- Traducción asistida inglés-toki pona: el modelo incorpora un 5,5% de pares traducidos con un fine-tune de TranslateGemma, por lo que puede servir como generador candidato en un pipeline de traducción con revisión humana.
- Punto de partida para ajuste posterior: al ser un modelo base con adaptador PEFT, se puede continuar el entrenamiento con instrucciones o con datos adicionales de toki pona sin tocar los pesos del modelo base.
- Análisis de corpus: calcular la perplejidad o los bits por carácter de textos en toki pona para detectar contenido generado por LLM frente a texto humano, dado el sesgo documentado hacia construcciones de LLM.

## Benchmarks y rendimiento

Evaluación en bits por carácter sobre texto retenido (menor es mejor):

| Conjunto | Modelo base | Este adaptador |
|---|---|---|
| poki Lapo, tokenizador de Qwen | 1,337 | 0,737 |
| poki Lapo, tokenizador de toki pona | – | 0,702 |
| Tatoeba, tokenizador de toki pona | – | 0,880 |
| Wikipedia en toki pona, tokenizador de toki pona | – | 0,722 |
| Web en inglés, tokenizador de Qwen | 2,409 | 2,366 |

El conjunto poki se usó también para elegir el checkpoint. El autor advierte de que el modelo base pudo haber visto parte de estos textos públicos en su propio preentrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 9 GB en 4 bits con el tokenizador de toki pona, según el ejemplo de uso de la model card. En bfloat16 el modelo base de ~9B requiere del orden de 18 GB solo para pesos, más memoria para el contexto.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para la carga en 4 bits; para bfloat16 se necesita una GPU de 24 GB o superior (RTX 3090/4090, A10, L4) o una A100/H100 para mayor margen y throughput.
- Cabe en GPU de consumo: sí, en 4 bits cabe en tarjetas de 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: `transformers` con `peft` y `bitsandbytes` para la ruta estándar; el cargador `toki_pona_qwen.py` incluido en el repositorio para la ruta con tokenizador de toki pona. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lzrpw/qwen3.5-9b-base-toki-pona-lora` | Adaptador LoRA sobre base de ~9B | 1.024 en entrenamiento | 0,702 bpc en poki Lapo (tokenizador toki pona) | Apache 2.0 | Hugging Face, adaptador PEFT |
| `Qwen/Qwen3.5-9B-Base` | ~9B | No disponible | 1,337 bpc en poki Lapo (tokenizador de Qwen) | Apache 2.0 | Hugging Face, pesos completos |
| `lzrpw/translategemma-4b-toki-pona-lora` | Adaptador LoRA sobre base de ~4B | No disponible | No disponible | No disponible | Hugging Face, adaptador PEFT |

No se dispone de datos de otros modelos comparables en la misma categoría (adaptadores para toki pona sobre modelos de ~9B) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato de chat; hay que usarlo como completador de documentos y empezar cada documento con `<|endoftext|>` (`tok.eos_token`), ya que el entrenamiento no usó otro BOS.
- Escribe toki pona fluido, pero los hechos, los números y la coherencia a larga distancia no son fiables.
- Alrededor de un tercio del texto de entrenamiento lo escribió otro LLM, y sus hábitos se notan: algunas construcciones son más frecuentes que en toki pona humano.
- El tokenizador de toki pona cubre 154 palabras; las palabras raras y los nombres se deletrean por sílabas, y el texto que no se puede deletrear así provoca un error en `encode`.
- El repositorio no incluye los textos de entrenamiento, que conservan sus propias licencias (CC BY, CC BY-SA y GPL); la licencia Apache 2.0 del adaptador no cubre esos datos.
- El conjunto de evaluación poki Lapo pudo estar presente en el preentrenamiento del modelo base, lo que puede inflar la mejora medida.
- El archivo `glyph_rows.safetensors` con los pesos de los tokens añadidos no lo carga PEFT; es necesario el cargador incluido en el repositorio.
- Riesgo de alucinación en contenidos factuales y numéricos, coherente con el tamaño de la ventana de contexto usada en el entrenamiento (1.024 tokens).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lzrpw/qwen3.5-9b-base-toki-pona-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset de adaptaciones de libros: https://huggingface.co/datasets/lzrpw/toki-pona-books
- Dataset de traducciones de filosofía: https://huggingface.co/datasets/lzrpw/toki-pona-philosophy
- Dataset mt-apache: https://huggingface.co/datasets/lzrpw/toki-pona-mt-apache
- Dataset mt-mit: https://huggingface.co/datasets/lzrpw/toki-pona-mt-mit
- Dataset mt-cdla-sharing: https://huggingface.co/datasets/lzrpw/toki-pona-mt-cdla-sharing
- Dataset mt-cc-by-sa: https://huggingface.co/datasets/lzrpw/toki-pona-mt-cc-by-sa
- Fine-tune de TranslateGemma para toki pona: https://huggingface.co/lzrpw/translategemma-4b-toki-pona-lora
