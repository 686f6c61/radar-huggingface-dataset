# naman23231/kabir-doha-gemma4-e4b

## Resumen

Kabir Doha Writer es un adaptador LoRA sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario naman23231, que genera dohas originales al estilo del poeta místico indio Kabir a partir de una situacion descrita en hindi, ingles o hinglish. Cada doha se presenta en hindi moderno y va acompanado de una linea de bhavarth (interpretacion del significado). El adaptador resuelve un problema muy concreto: los modelos genericos de gran tamano rara vez respetan la metrica silabica y el esquema de rima del doha clasico, y cuando lo intentan suelen producir texto sin sentido o parafrasear versos reales de Kabir.

El modelo se distribuye exclusivamente en formato MLX, pensado para ejecutarse en Apple Silicon (fue entrenado y probado en un MacBook con M1 Max), con un tamano de repositorio de 0,3 GB. La licencia es Apache-2.0, heredada del modelo base Gemma 4. Los idiomas declarados son hindi (hi) e ingles (en), y el pipeline es text-generation.

Su relevancia actual radica en que demuestra un flujo de trabajo completo de ajuste fino especializado (LoRA de rango 32 sobre todas las capas) con un benchmark propio, KabirBench, de 251 situaciones, y una evaluacion automatica de validez metrica y originalidad frente a 1.019 dohas reales de Kabir. Es una pieza de nicho, orientada a poesia creativa en hindi, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base google/gemma-4-E4B-it); no se detalla la arquitectura interna del base |
| Parametros totales | no disponible (el adaptador LoRA es un conjunto de pesos adicionales; no se indica su recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 896 tokens) |
| Tipos de cuantizacion | no disponible (formato MLX; el tamano de 0,3 GB sugiere pesos de adaptador de baja precision, sin detalle) |
| Idiomas soportados | hindi (hi), ingles (en); acepta entradas en hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (adaptador LoRA); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y escala 32, con dropout 0,05, aplicado a todas las capas del modelo base Gemma 4 E4B instruct. El entrenamiento se realizo con MLX en Apple Silicon durante 1.472 pasos (2 epocas), con batch de 4, learning rate de 2e-5 con decaimiento coseno hasta 2e-6 y 40 pasos de warmup; los tokens del prompt se enmascaran y la longitud maxima es de 896 tokens. La configuracion exacta esta publicada en el repositorio de GitHub del autor.

Los datos de entrenamiento constan de aproximadamente 2.950 ejemplos con el formato situacion → plan + doha + bhavarth. Los dohas fueron generados por Claude Opus como profesor y filtrados mediante un verificador de prosodia hindi, conservando solo aquellos claramente distintos de 1.019 dohas reales de Kabir (chrF < 0,42). Las situaciones de entrenamiento tambien se mantuvieron alejadas de KabirBench (chrF < 0,50 respecto a cada situacion del benchmark). El prompt de sistema ensena al modelo a razonar primero en un plan breve en hindi (tension, imagen, dos palabras de rima y giro de la primera a la segunda linea) antes de escribir el doha; ese plan se emite dentro de etiquetas think y el script de generacion lo oculta salvo que se solicite. La seleccion del checkpoint se hizo por puntuacion en el benchmark, no por perdida de validacion, que aumentaba mientras el rendimiento mejoraba.

## Capacidades

- Generacion de poesia devocional en hindi: produce dohas originales con metrica de 13 + 11 matras, finalizacion en ऽ।, rima y estructura de dos lineas.
- Razonamiento creativo estructurado: genera un plan interno (tension, imagen, palabras de rima, giro) antes del poema, emitido en etiquetas think.
- Interpretacion semantica: anade una linea de bhavarth que explica el significado del doha.
- Comprension multilingue de la entrada: acepta la situacion en hindi, ingles o hinglish y responde en hindi.
- Manejo de peticiones fuera de tema, inseguras o imposibles con una puntuacion de adecuacion de 4,1 sobre 5 segun la model card.
- Generacion de texto condicionada por prompt de sistema; no se documentan tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Generacion de contenido poetico para redes sociales: el modelo convierte una situacion cotidiana descrita en una frase en un doha con bhavarth, adecuado para publicaciones breves en hindi con valor literario.
- Educacion y divulgacion de la literatura hindi: permite ilustrar el estilo de Kabir con versos nuevos y su interpretacion, util en aulas o materiales didacticos que necesiten ejemplos frescos sin citar versos reales.
- Aplicaciones de bienestar y reflexion diaria: genera una reflexion poetica personalizada a partir del estado de animo o la preocupacion del usuario, con la ventaja de que el formato doha es culturalmente reconocible en el norte de la India.
- Prototipado de asistentes creativos en Apple Silicon: sirve como ejemplo reproducible de ajuste fino LoRA con MLX y evaluacion con benchmark propio, reutilizable como plantilla para otras tareas de poesia o estilo.
- Investigacion sobre metrica y prosodia: el benchmark KabirBench y el verificador de prosodia asociado permiten estudiar la capacidad de los modelos de respetar restricciones metricas estrictas en hindi.
- Generacion de tarjetas y mensajes personalizados: para felicitaciones, invitaciones o mensajes con tono espiritual, donde el usuario describe la ocasion y el modelo compone el doha y su glosa.
- Filtrado y curaduria de contenido: el propio modelo y su evaluador pueden usarse para detectar dohas generados que no cumplen la metrica o que parafrasean versos reales de Kabir.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre KabirBench (251 situaciones). La columna "valido + original" se verifica automaticamente en las 251; el resto de puntuaciones provienen de un juez Claude Opus sobre un subconjunto fijo de 100 elementos (escala 1-5).

| Sistema | Valido + original | Relevancia | Consistencia | Estilo | Sin sentido (↓) |
|---|---:|---:|---:|---:|---:|
| Gemma 4 E4B sin ajuste (few-shot) | 5,6 % | 2,65 | 2,35 | 2,01 | 44 % |
| **Este adaptador** | **79,3 %** | **3,96** | **3,34** | **2,97** | **14 %** |
| Claude Haiku (few-shot) | 72,1 % | 4,36 | 3,93 | 3,39 | 7 % |
| Claude Opus (few-shot) | 91,2 % | 4,79 | 4,38 | 3,82 | 7 % |

Con GPT de OpenAI como segundo juez, el adaptador obtiene relevancia 4,32, consistencia 3,60, estilo 2,34 y 39 % de texto sin sentido (Haiku: 4,58 / 4,13 / 2,95 / 16 %). El autor senala que GPT es mas estricto con las frases forzadas por la rima. Todas las puntuaciones se obtuvieron con decodificacion greedy (temperatura 0).

## Requisitos de hardware

- Entrenado y ejecutado con MLX en un MacBook con chip M1 Max; el flujo oficial asume Apple Silicon.
- El adaptador ocupa 0,3 GB, por lo que el requisito real de memoria lo determina el modelo base Gemma 4 E4B, no el adaptador.
- No se especifica VRAM ni memoria unificada minima; no disponible.
- Despliegue documentado: mlx-lm junto con huggingface_hub, cargando el base y el adaptador mediante adapter_path.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ni se publican datos de latencia o throughput.
- No se indica compatibilidad con GPU NVIDIA o consumer de otra plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en KabirBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Gemma 4 E4B) | no disponible (base E4B) | no disponible | 79,3 % valido + original; relevancia 3,96 (juez Opus) | Apache-2.0 | Hugging Face, formato MLX |
| Gemma 4 E4B sin ajuste | no disponible (base E4B) | no disponible | 5,6 % valido + original; relevancia 2,65 | Apache-2.0 (base) | Hugging Face |
| Claude Haiku (few-shot) | no disponible (propietario) | no disponible | 72,1 % valido + original; relevancia 4,36 | propietaria | API de Anthropic |
| Claude Opus (few-shot) | no disponible (propietario) | no disponible | 91,2 % valido + original; relevancia 4,79 | propietaria | API de Anthropic |

No se conocen otros adaptadores publicos especializados en dohas de Kabir con los que comparar directamente; la comparativa se limita a los sistemas evaluados en la propia model card.

## Limitaciones y advertencias

- El fallo mas frecuente es la perdida de sentido en favor de la forma: frases que mantienen metrica y rima pero no significan nada (por ejemplo, "बच न सकी उस त्याग" para rimar con आग); GPT lo detecta en aproximadamente el 39 % de las salidas y Opus en el 14 %.
- El bhavarth a veces explica mas de lo que el doha realmente dice.
- Es estilo Kabir, no Kabir: son versos nuevos generados por un modelo y nunca deben citarse como obra original del poeta.
- Solo se ha probado con el prompt de sistema de entrenamiento y decodificacion greedy; no se documenta robustez ante otros prompts o temperaturas.
- Aunque maneja peticiones fuera de tema o inseguras con una puntuacion de 4,1 sobre 5, es una herramienta creativa, no una fuente de consejo.
- Idiomas limitados a hindi e ingles (con entrada en hinglish); no se declara soporte de otras lenguas.
- Los datos de entrenamiento no se han publicado, lo que limita la reproducibilidad completa del ajuste.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 y la atribucion del estilo literario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naman23231/kabir-doha-gemma4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset KabirBench: https://huggingface.co/datasets/naman23231/kabirbench
- Repositorio de codigo: https://github.com/Ajan62001/kabir-ke-dohe
- Configuracion LoRA: https://github.com/Ajan62001/kabir-ke-dohe/blob/main/configs/lora_gemma4_e4b_v10.yaml
- Blog del autor: https://ajan62001.github.io/kabir-ke-dohe/
- MLX: https://github.com/ml-explore/mlx
