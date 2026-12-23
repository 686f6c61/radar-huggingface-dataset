# lzrpw/qwen3.5-9b-base-toki-pona-lora

## Resumen

`lzrpw/qwen3.5-9b-base-toki-pona-lora` es un adaptador LoRA (entrenado con QLoRA) que continúa el preentrenamiento de Qwen3.5-9B-Base sobre texto en toki pona, una lengua construida con un vocabulario muy reducido. Lo publica el usuario lzrpw bajo licencia Apache 2.0 y está pensado como modelo base de continuación de documentos, no como asistente conversacional afinado.

Su particularidad técnica es que se entrenó con dos tokenizaciones simultáneas: la tokenización nativa de Qwen, que permite mezclar toki pona con inglés y otros idiomas, y una tokenización específica de toki pona en la que cada palabra es un único token. Esta segunda vía requiere cargar 265 tokens adicionales (154 palabras, sílabas para deletrear nombres y puntuación) mediante el script `toki_pona_qwen.py` incluido en el repositorio, con pesos en `glyph_rows.safetensors`.

El adaptador ocupa 0,7 GB en el repositorio y reduce la perplejidad (medida en bits por carácter) sobre texto toki pona retenido de 1,337 a 0,737 con el tokenizador de Qwen, y hasta 0,702 con el tokenizador específico. Es relevante para quien trabaje en lenguas de bajos recursos, evaluación de tokenizadores o adaptación eficiente de modelos de 9B con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer Qwen3.5-9B-Base; rango 64, alpha 64 en todas las capas lineales del modelo de texto |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 9B; tamaño del repo 0,7 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | Base en NF4 (4-bit) con doble cuantizacion para entrenamiento e inferencia; adaptador en safetensors |
| Idiomas soportados | Toki pona (tok) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) + `glyph_rows.safetensors` para los 265 tokens añadidos |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B-Base mediante QLoRA con base cuantizada en NF4, rango 64 y alpha 64 en todas las capas lineales del modelo de texto. El optimizador fue AdamW con tasa de aprendizaje 2e-4 y decaimiento coseno, contexto de 1.024 tokens y 8.192 tokens por paso. El entrenamiento completo duró 6.646 pasos (54,4 millones de tokens); el checkpoint publicado corresponde al paso 4.000 (32,8 millones de tokens), seleccionado por tener la menor pérdida sobre toki pona retenido.

La mezcla de datos, en porcentajes de tokens de entrenamiento, fue: 18,5 % toki pona escrito por humanos (poki Lapo, Tatoeba, Wikipedia en toki pona, publicaciones de foro, cursos, diccionario oficial, traducción de A Dark Room); 30,3 % toki pona generado por LLM, en su mayoría adaptaciones de libros de dominio público por Claude Opus 5.5; 24,2 % documentos que mezclan toki pona con inglés u otros idiomas (incluyendo un 3,0 % en formato chat de Qwen); 2,5 % números con numerales decimales junto a palabras numéricas de toki pona; 7,3 % el mismo texto en ambas tokenizaciones; 5,5 % pares inglés-toki pona traducidos con un fine-tune de TranslateGemma; 3,7 % texto web en inglés con toki pona intercalado; y 8,0 % texto web en inglés. Menos del 0,1 % son escritos propios no publicados del autor; con decodificación greedy y el tokenizador de toki pona, el modelo reprodujo como máximo 14 tokens seguidos de esos textos.

Se incluyeron 20.865 intercambios cortos (1,6 millones de tokens) en formato ChatML, casi todos solicitudes de traducción de un solo turno entre toki pona y otro idioma (mayoritariamente alemán e inglés, procedentes de Tatoeba y GitHub) y preguntas sobre palabras o frases de lipu Kemeka. No hay system prompt ni bloque de etiquetas think, y la pérdida se calculó sobre todos los tokens, no solo los del asistente. Este componente enseña el formato de traducción, pero no constituye un ajuste general de instrucciones.

## Capacidades

- Continuación de documentos en toki pona, tarea principal para la que fue entrenado.
- Generación restringida al vocabulario de toki pona mediante el método `generate` del cargador `TokiPonaQwen`, que muestrea solo entre los tokens de toki pona.
- Puntuación de log-probabilidades (`logprobs`) sobre el mismo conjunto de tokens de toki pona.
- Traducción de un solo turno entre toki pona y otros idiomas (principalmente alemán e inglés) usando el formato ChatML aprendido.
- Respuesta a preguntas sobre palabras y frases de toki pona.
- Mezcla de toki pona con inglés y otros idiomas si se usa el tokenizador nativo de Qwen.
- Manejo de numerales decimales junto a palabras numéricas de toki pona (2,5 % de los tokens de entrenamiento).
- No dispone de modo de razonamiento con etiquetas think, ni de visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Generación de texto en toki pona para proyectos de divulgación o educación: el modelo continúa documentos a partir de un prefijo, con el tokenizador específico que asigna un token por palabra, lo que produce texto más coherente que la tokenización nativa (0,702 frente a 0,737 bits por carácter en poki Lapo).
- Traducción puntual de frases entre toki pona y alemán o inglés: el adaptador aprendió 20.865 pares en formato ChatML, por lo que puede resolver solicitudes de traducción de un solo turno aunque no sea un asistente general.
- Investigación sobre tokenización de lenguas de bajos recursos: el repositorio incluye dos tokenizaciones del mismo corpus y métricas comparativas, lo que permite evaluar el efecto de un vocabulario dedicado frente al tokenizador multilingüe de Qwen.
- Fine-tuning posterior sobre toki pona: al ser un modelo base con adaptador PEFT, sirve como punto de partida para tareas específicas (clasificación, generación controlada, diálogo) con un coste de adaptación bajo.
- Evaluación de modelos de lenguaje en lenguas construidas: permite medir perplejidad y cobertura léxica sobre conjuntos como Tatoeba o la Wikipedia en toki pona, con métricas ya publicadas como referencia.
- Experimentos de adaptación eficiente con QLoRA: la configuración (NF4, rango 64, 1.024 de contexto, 8.192 tokens por paso, 54,4 millones de tokens totales) documenta un caso reproducible de ajuste de un modelo de 9B en una sola GPU de aproximadamente 9 GB en 4 bits.
- Corpus sintéticos y aumento de datos: el modelo puede generar texto en toki pona para ampliar datasets, con la advertencia de que el 30,3 % de sus datos de entrenamiento ya provenía de texto generado por LLM.

## Benchmarks y rendimiento

Evaluación publicada en la model card: bits por carácter sobre texto retenido (menor es mejor).

| Conjunto | Modelo base | Este adaptador |
|---|---|---|
| poki Lapo, tokenizador de Qwen | 1,337 | 0,737 |
| poki Lapo, tokenizador de toki pona | no disponible | 0,702 |
| Tatoeba, tokenizador de toki pona | no disponible | 0,880 |
| Wikipedia en toki pona, tokenizador de toki pona | no disponible | 0,722 |
| Texto web en inglés, tokenizador de Qwen | 2,409 | 2,366 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona además que el conjunto poki se usó para elegir el checkpoint, pero el texto disponible se corta antes de detallar el criterio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB de GPU en cuantización de 4 bits según la model card, con el tokenizador de toki pona.
- El entrenamiento se realizó con QLoRA en NF4 con doble cuantización, lo que indica que el ajuste cabe en una sola GPU de gama alta de consumo o profesional con suficiente memoria.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el requisito de ~9 GB en 4 bits, encaja en RTX 4090, RTX 3090, A100, H100 o L40S, y en GPUs de consumo de 12 GB o más con cuantización de 4 bits.
- Opciones de despliegue: PEFT + Transformers con `BitsAndBytesConfig` (4-bit NF4), o el cargador propio `toki_pona_qwen.py` con `TokiPonaQwen`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en toki pona | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lzrpw/qwen3.5-9b-base-toki-pona-lora | Adaptador LoRA sobre base de 9B | 1.024 en entrenamiento | 0,702 bpc en poki Lapo (tokenizador toki pona) | Apache 2.0 | Hugging Face, 34 descargas |
| Qwen/Qwen3.5-9B-Base | 9B | No disponible | 1,337 bpc en poki Lapo (tokenizador de Qwen) | No disponible | Hugging Face |
| lzrpw/translategemma-4b-toki-pona-lora | Adaptador sobre base de 4B | No disponible | No disponible | No disponible | Hugging Face; usado para generar pares de traducción del dataset de entrenamiento |

No se dispone de datos de otros adaptadores LoRA para toki pona en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: continúa documentos y no está afinado para seguir instrucciones generales; el 3 % de tokens en formato ChatML solo cubre traducciones y preguntas sobre palabras.
- No tiene system prompt ni bloque de razonamiento con etiquetas think; intentar usarlo como chatbot conversacional producirá resultados pobres.
- Riesgo de alucinación y de reproducción de texto de entrenamiento: aunque la comprobación con decodificación greedy limitó la reproducción a 14 tokens consecutivos de escritos propios del autor, el 30,3 % de los datos proviene de texto generado por LLM, lo que puede propagar errores de esos corpus.
- Sesgos: el corpus combina fuentes humanas y sintéticas de origen y licencias diversas (Apache, MIT, CDLA-Sharing, CC-BY-SA), lo que puede introducir sesgos de estilo y de contenido no analizados.
- Limitación de contexto: el entrenamiento usó 1.024 tokens, por lo que el rendimiento más allá de esa ventana no está validado aunque el modelo base soporte más.
- Cobertura lingüística reducida: solo toki pona e inglés están declarados; las traducciones del formato chat se concentran en alemán e inglés.
- Restricciones de licencia: el adaptador es Apache 2.0, pero los datasets derivados de fuentes con licencias MIT, CDLA-Sharing y CC-BY-SA pueden imponer condiciones adicionales a los datos, no a los pesos; conviene revisar cada dataset antes de uso comercial.
- Dependencia de código propio: la vía con tokenizador de toki pona requiere `toki_pona_qwen.py` y `glyph_rows.safetensors`, que PEFT no carga por sí solo; sin ese cargador hay que usar el tokenizador nativo de Qwen, con peor rendimiento (0,737 frente a 0,702 bpc).
- Requisito de formato: cada documento debe empezar con `<|endoftext|>` (`tok.eos_token`); el entrenamiento no usó otro token BOS.
- Advertencia de producción: el repositorio tiene 34 descargas y 0 likes, sin validación comunitaria ni benchmarks estándar; el nombre "glyph" de los tokens añadidos es residual y no corresponde a sitelen pona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lzrpw/qwen3.5-9b-base-toki-pona-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset de adaptaciones de libros: https://huggingface.co/datasets/lzrpw/toki-pona-books
- Dataset de traducciones de filosofía: https://huggingface.co/datasets/lzrpw/toki-pona-philosophy
- Dataset de traducciones (Apache): https://huggingface.co/datasets/lzrpw/toki-pona-mt-apache
- Dataset de traducciones (MIT): https://huggingface.co/datasets/lzrpw/toki-pona-mt-mit
- Dataset de traducciones (CDLA-Sharing): https://huggingface.co/datasets/lzrpw/toki-pona-mt-cdla-sharing
- Dataset de traducciones (CC-BY-SA): https://huggingface.co/datasets/lzrpw/toki-pona-mt-cc-by-sa
- Fine-tune de TranslateGemma para toki pona: https://huggingface.co/lzrpw/translategemma-4b-toki-pona-lora
