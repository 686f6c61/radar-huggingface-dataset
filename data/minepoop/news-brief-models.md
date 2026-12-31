# Minepoop/news-brief-models

## Resumen

news-brief-models es un paquete de dos ajustes finos (fine-tunes) de tipo LoRA sobre Qwen3.5-4B y Qwen3.5-9B, desarrollado por el usuario Minepoop. Su funcion es convertir una lista numerada de articulos de noticias de mercados en un debrief financiero breve y citado, con tres secciones fijas: DEBRIEF, RANKED NEWS y WATCH TODAY. El usuario define los tickers que sigue en el prompt de sistema.

El modelo base es Qwen3.5 en versiones de 4B y 9B, con arquitectura transformer y ventana de contexto operativa de 8.192 tokens segun la configuracion recomendada por el autor. La relevancia practica radica en que ambos pesos GGUF Q4_K_M (2,82 GB y 5,83 GB) caben en un equipo de consumo y se despliegan con Ollama o llama.cpp en local, sin depender de APIs externas.

El proyecto se publica bajo licencia Apache 2.0, la misma que los modelos base, y esta orientado a un caso de uso muy acotado: resumen y clasificacion direccional del tono de noticias financieras en ingles. No se han publicado resultados de evaluacion que demuestren mejoras frente a los Qwen3.5 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 base), ajuste fino LoRA |
| Parametros totales | 4B y 9B (dos variantes independientes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion recomendada (entrenamiento con maximo de 2.048 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (tambien incluidos ficheros mmproj de lectura de imagen del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

Los modelos derivan de Qwen/Qwen3.5-4B y Qwen/Qwen3.5-9B mediante LoRA de 16 bits (no QLoRA), entrenado con Unsloth y TRL. La configuracion del adaptador es rango 16, alpha 16 y dropout 0. El entrenamiento se realizo durante 2 epocas, con tasa de aprendizaje 2e-4, batch size 1 con 4 pasos de acumulacion de gradiente y longitud maxima de 2.048 tokens. La funcion de perdida se aplica unicamente sobre el debrief generado, no sobre los articulos de entrada.

El conjunto de datos consta de 200 pares articulo-debrief, de los cuales 160 se usaron para entrenamiento y 40 quedaron retenidos. De esos 200 pares, 177 incluyen articulos de practica sinteticos; los 23 restantes emplean unicamente titulares reales y resumenes breves. El dataset no esta publicado. La exportacion final se realizo a GGUF en cuantizacion Q4_K_M. Los ficheros `mmproj` corresponden a la parte de lectura de imagen de los modelos base, aunque el ajuste fino se hizo solo con texto. Los modelos fueron entrenados sin modo de razonamiento (etiquetas think desactivadas), y el autor recomienda mantenerlo desactivado en inferencia.

## Capacidades

- Generacion de texto en ingles con formato estructurado en tres secciones fijas: DEBRIEF, RANKED NEWS y WATCH TODAY.
- Clasificacion direccional del tono de noticias financieras con etiquetas UP, DOWN y VOLATILE, entendidas como descripcion del lenguaje del articulo y no como prediccion de precio.
- Citado de fuentes mediante marcadores numericos como `[2]` referidos a la lista de articulos de entrada.
- Extraccion de eventos futuros mencionados en las noticias para la seccion WATCH TODAY.
- Priorizacion editorial de noticias segun una lista de tickers declarada por el usuario, con posterior ordenacion por impacto en el mercado general.
- Filtrado de articulos sin impacto financiero.
- Conversacion multi-turno segun el pipeline declarado (`conversational`), aunque el caso de uso documentado es de una sola llamada por debrief.
- Capacidad de lectura de imagen heredada del modelo base a traves de los ficheros mmproj, no usada ni entrenada en el ajuste.
- No soporta tool calling, function calling ni agentes multiturno en la documentacion publicada (no disponible como capacidad verificada).

## Casos de uso

- **Briefing diario de mercados para un inversor individual**: el modelo recibe entre 5 y 9 articulos numerados y genera un debrief de un parrafo con citas, hasta 8 noticias priorizadas por relevancia y eventos a vigilar. Su ajuste por ventana de 8.192 tokens permite procesar titulares y resumenes de varias fuentes en una sola llamada.
- **Resumen automatizado para mesas de trading o equipos de analisis**: la salida estructurada (DEBRIEF, RANKED NEWS con ticker y direccion, WATCH TODAY) se puede parsear directamente para poblar paneles internos o alertas, reduciendo el tiempo de lectura de noticias telegraficas.
- **Filtro y priorizacion de alertas en un feed RSS**: el modelo descarta articulos sin impacto financiero y ordena el resto, primero por los tickers de interes del usuario y despues por impacto de mercado, lo que permite alimentar un sistema de notificaciones selectivas.
- **Prototipado local sin dependencia de la nube**: con los GGUF Q4_K_M de 2,82 GB (4B) y 5,83 GB (9B) se puede ejecutar el pipeline completo con Ollama en un portatil o estacion con GPU de consumo, util para entornos con restricciones de confidencialidad sobre las noticias introducidas.
- **Generacion de resumenes de prensa sectorial**: sustituyendo la lista de tickers por los valores de un sector concreto en el prompt de sistema se obtiene un debrief acotado a ese sector; el autor advierte que otras listas de tickers no fueron probadas.
- **Investigacion y comparacion de adaptadores LoRA**: los adaptadores de 85 MB (4B) y 116 MB (9B) permiten estudiar el efecto de un ajuste fino de bajo rango sobre Qwen3.5 sin reentrenar los pesos completos, como caso de estudio de pipelines Unsloth y TRL.
- **Generacion de borradores para newsletters financieras**: la estructura fija y la temperatura recomendada de 0,2 producen texto de tono periodistico y neutro que sirve como primer borrador editable por un analista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los modelos no han sido evaluados y que no hay resultados que demuestren un rendimiento superior a los Qwen3.5 originales.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con cuantizacion GGUF Q4_K_M, el modelo 4B ocupa 2,82 GB en disco y el 9B ocupa 5,83 GB; la VRAM necesaria es aproximadamente la del fichero mas la cache KV, para una ventana de 8.192 tokens y hasta 1.536 tokens de salida.
- **GPU recomendadas**: modelos con 8 GB o mas de VRAM para el 9B en Q4_K_M y con 6 GB o mas para el 4B; el autor no publica una lista concreta de GPUs verificadas.
- **Compatibilidad con GPU de consumo**: ambos caben en tarjetas de gama media con 8-12 GB de VRAM (por ejemplo, gamas RTX 3060/4060 Ti o superiores); la model card no aporta mediciones propias.
- **Opciones de despliegue**: Ollama y llama.cpp con los GGUF incluidos (`brief-4b_gguf`, `brief-9b_gguf`); tambien es posible cargar los adaptadores LoRA (`brief-4b-adapter`, `brief-9b-adapter`) sobre los Qwen3.5 base con soporte safetensors.
- **Configuracion de inferencia documentada**: `num_ctx` 8192, `num_predict` 1536, temperatura 0,2, `presence_penalty` 0 y modo de razonamiento desactivado. El Modelfile incluido usa temperatura 1 y `presence_penalty` 1,5, valores que el autor senala como no correctos para el proyecto.
- **Latencia y throughput**: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minepoop/news-brief-models (este) | 4B y 9B | 8.192 tokens recomendados | Ajuste LoRA para debrief de noticias financieras en ingles | Apache 2.0 | Hugging Face, GGUF para Ollama y llama.cpp |
| Qwen/Qwen3.5-4B | 4B | No disponible en la informacion proporcionada | Modelo base generalista | Apache 2.0 (segun la model card) | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible en la informacion proporcionada | Modelo base generalista | Apache 2.0 (segun la model card) | Hugging Face |

La comparativa con otros ajustes finos de resumen financiero no esta disponible: la informacion proporcionada no incluye modelos alternativos de la misma categoria. Frente a sus modelos base, este paquete anade un formato de salida fijo y una tarea especifica, pero carece de evaluacion comparativa publicada.

## Limitaciones y advertencias

- **Otras listas de tickers no estan probadas**: todos los pares de entrenamiento usaron la misma lista, por lo que el modelo puede sesgarse hacia las empresas vistas durante el entrenamiento.
- **Riesgo de alucinacion**: la model card advierte de posible errores en nombres, cifras, direcciones y citas; recomienda verificar todo contra los articulos originales.
- **Sin acceso externo**: el modelo solo conoce lo que se le entrega en el prompt; no consulta noticias ni precios en tiempo real.
- **Conjunto de entrenamiento reducido y solo en ingles**: 200 pares, de los cuales 177 usan articulos sinteticos, y 23 emplean material real. Los resultados no generalizan mas alla de ese dominio.
- **Entrenamiento con longitud maxima de 2.048 tokens**: aunque la configuracion de inferencia recomienda `num_ctx` 8192, el entrenamiento no cubrio esa longitud, lo que puede degradar el comportamiento con entradas muy largas.
- **Modo de razonamiento desactivado**: los modelos se entrenaron sin etiquetas think y el autor recomienda mantener `think` en falso; activarlo puede alterar el formato de salida.
- **No es asesoramiento financiero**: el autor indica explicitamente que la salida no debe usarse por si sola para tomar decisiones de inversion.
- **Licencia**: Apache 2.0, sin restricciones adicionales conocidas para uso comercial, pero con los caveats de precision anteriores.
- **Sin evaluacion publicada**: no existen benchmarks que cuantifiquen la calidad del ajuste frente a los Qwen3.5 originales.
- **Imagenes**: los ficheros mmproj permiten lectura de imagen heredada del modelo base, pero el ajuste se hizo solo con texto y no hay validacion de ese uso.

## Enlaces

- Hugging Face: https://huggingface.co/Minepoop/news-brief-models
- Modelo base 4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han proporcionado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
