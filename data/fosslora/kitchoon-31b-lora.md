# fosslora/Kitchoon-31B-LoRA

## Resumen

Kitchoon-31B LoRA es un adaptador de tipo LoRA (Low-Rank Adaptation) publicado por el usuario fosslora que recupera como módulo PEFT el ajuste fino de rol que SubMaroon aplicó sobre Gemma 4 31B. El adaptador no es un modelo autónomo: se carga sobre un checkpoint base de 31 mil millones de parámetros, ya sea la versión original de Google (gemma-4-31B-it) o la variante sin censura de coder3101 (gemma-4-31B-it-heretic).

Su relevancia es doble. Por un lado, permite reproducir el comportamiento de Kitchoon-31B sin descargar un checkpoint completo fusionado, ya que el adaptador ocupa entre 60 y 130 MB según la variante y la precisión. Por otro lado, la versión destinada al modelo original incorpora la eliminación de rechazos de coder3101, de modo que reduce drásticamente las negativas del modelo base a peticiones dañinas (de 99 rechazos en 100 pruebas a 15, según el autor citado).

El adaptador se distribuye en formato safetensors para PEFT/transformers y en GGUF F16 y Q8_0 para llama.cpp. La model card advierte de que el contenido es NSFW y no apto para todas las audiencias, y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Gemma 4 31B; afecta a proyecciones de atención (`o_proj`, `v_proj`) y MLP |
| Parametros totales | No disponible (adaptador de rango bajo; el modelo base es de 31B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en float16 y GGUF Q8_0 (8 bits) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (F16, Q8_0) |

## Arquitectura y entrenamiento

El adaptador es de rango bajo con rangos distintos por matriz (8, 32 y 64), y cada matriz tiene alpha igual a su rango. Los GGUF están escalados para coincidir con esos valores; el autor advierte de que reconvertir los ficheros PEFT a GGUF con el conversor de llama.cpp daría intensidades incorrectas, porque ese conversor aplica un único alpha para todo el fichero. El adaptador cubre 146 matrices en la versión para el modelo original y 145 en la versión para heretic.

Kitchoon se entrenó en dos fases. La primera es un ajuste fino de dos proyecciones de atención (`o_proj` y `v_proj`) en las capas 20 a 59 y del MLP en las capas 20 a 41. La segunda es una pasada anti-slop sobre las proyecciones up y down del MLP en las tres últimas capas, con rango 512; para reducir el tamaño de los ficheros esas seis matrices se recortaron a rango 32, lo que cambia cada una entre un 10 % y un 20 % y el adaptador completo alrededor de un 6 %, aunque apenas altera las predicciones del siguiente token en los textos de prueba. La versión para el modelo original incorpora además la diferencia entre heretic y el original en la salida de atención de 35 capas; un LoRA solo captura parte de esa diferencia (en una capa típica queda fuera alrededor del 16 % en norma), por lo que esta versión se aleja algo más de Kitchoon-31B.

Los ficheros publicados no son los adaptadores originales: se ajustaron a la diferencia entre los checkpoints BF16, teniendo en cuenta el redondeo aleatorio de la fusión original. El autor indica que PEFT 0.22.0 con transformers 5.27.1 adjunta los adaptadores exactamente a las 146 y 145 matrices que contienen, comprobado sobre la estructura del modelo y sobre cuatro o cinco capas completas, no con el modelo entero cargado.

## Capacidades

- Generación de texto orientada a rol y conversación, con respuestas largas (el autor recomienda reservar al menos 900 tokens).
- Reducción de rechazos: la versión para el modelo original incorpora la eliminación de negativas de coder3101; en 32 peticiones dañinas, sin ese cambio el LoRA de Kitchoon sobre el original empieza 31 de 32 respuestas con "I" (como en "I cannot"), mientras que con esta versión la probabilidad es cercana a cero.
- Ajuste de estilo: el finetune está pensado para que el modelo suene menos como Gemma.
- Compatibilidad con PEFT/transformers (carga de adaptador) y con llama.cpp mediante `--lora`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; no disponibles en la información proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el adaptador está entrenado específicamente para conversación de rol; con temperatura 0.85, min-p 0.05 y sin repetition penalty ni DRY, se obtienen respuestas largas y con estilo menos marcado por Gemma.
- Evaluación de adaptadores LoRA en pipelines de investigación: permite comparar el efecto de un LoRA de rol sobre el checkpoint base sin fusionar pesos, cargando el adaptador con PEFT y midiendo coincidencia de siguiente token.
- Despliegue ligero en llama.cpp: los GGUF Q8_0 (60-77 MB) permiten aplicar el ajuste sobre un GGUF del modelo base ya cuantizado (por ejemplo Q4_K_S), con un impacto de desplazamiento de predicciones medido de 0,88 veces respecto a float32 en respuestas de rol y 0,76 en WikiText-2.
- Estudio de comportamientos de rechazo: la variante para el modelo original sirve para analizar cómo un adaptador de rango bajo modifica la tasa de negativas del modelo base en peticiones sensibles.
- Reproducibilidad de finetunes: al estar publicados los detalles de rangos, capas afectadas y fases de entrenamiento, el adaptador puede usarse como referencia para replicar o auditar el proceso de Kitchoon-31B.
- Generación de texto creativo sin censura en entornos controlados: la combinación con gemma-4-31B-it-heretic ofrece una variante más cercana a Kitchoon-31B (99,5 % de coincidencia de siguiente token en respuestas de rol frente a 98,1 % de la versión para el original).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad del adaptador frente a Kitchoon-31B, medidas sobre 9 714 tokens de chats de rol y WikiText-2, en float32 con el adaptador sin fusionar y usando los valores de los GGUF de 8 bits:

| Modelo | Respuestas de rol (coincidencia siguiente token) | Todo el texto |
|---|---|---|
| Modelo original con su LoRA | 98,1 % | 97,6 % |
| Heretic con su LoRA | 99,5 % | 99,0 % |
| Heretic sin LoRA | 66,8 % | 60,8 % |

Los ficheros float16 difieren de los de 8 bits en menos del 1 % y no se midieron por separado. El Q8_0 para el modelo original se probó sobre un Q4_K_S.

## Requisitos de hardware

- VRAM para el adaptador: 60 a 130 MB según variante y precisión; la VRAM real la determina el checkpoint base de 31B sobre el que se aplica.
- El adaptador puede cargarse sobre el modelo en float16, o sobre GGUF cuantizados en llama.cpp (probado sobre Q4_K_S), lo que reduce la VRAM del base según la cuantización elegida.
- GPU recomendadas: no disponibles en la información proporcionada; dependen del checkpoint base de 31B y de su cuantización.
- Opciones de despliegue: PEFT con transformers (0.22.0 y 5.27.1 verificadas por el autor), llama.cpp con `--lora`, y GGUF mediante el espacio `for-heretic` para el modelo heretic.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitchoon-31B (SubMaroon) | Finetune completo de Gemma 4 31B | 31B | No disponible | No disponible | Hugging Face |
| gemma-4-31B-it-heretic (coder3101) | Gemma 4 31B sin censura | 31B | No disponible | No disponible | Hugging Face |
| gemma-4-31B-it (Google) | Modelo base | 31B | No disponible | No disponible | Hugging Face |
| Kitchoon-31B LoRA (este) | Adaptador LoRA sobre los anteriores | Rango bajo (8/32/64), 60-130 MB | Heredado del base | No disponible | Hugging Face |

El adaptador se distingue de los tres anteriores por su tamaño reducido y por permitir alternar entre el modelo original y heretic; frente a Kitchoon-31B completo, la versión para el modelo original queda un poco más lejos según el propio autor.

## Limitaciones y advertencias

- Contenido NSFW y no apto para todas las audiencias (`not-for-all-audiences`); el adaptador está orientado a roleplay sin censura.
- La versión para el modelo original no captura la totalidad de la diferencia entre heretic y el original: en una capa típica queda fuera alrededor del 16 % en norma.
- El recorte de las seis matrices anti-slop de rango 512 a rango 32 cambia cada matriz un 10-20 % y el adaptador completo alrededor de un 6 %.
- La versión para heretic solo se probó sobre el modelo de coder3101; otras Gemmas sin censura tienen pesos distintos.
- No reconvertir los PEFT a GGUF con el conversor de llama.cpp: aplica un único alpha y produce intensidades erróneas.
- El Q8_0 para el modelo original se probó sobre un Q4_K_S y desplaza las predicciones 0,88 veces respecto a float32 en rol y 0,76 en WikiText-2.
- Licencia no declarada: no se puede confirmar el uso comercial.
- Las respuestas a peticiones dañinas solo se comprobaron en el primer token de 32 casos; no se generaron respuestas completas.
- El recuento de parámetros está sin verificar y no se deben inferir tamaños de pesos ni VRAM de él.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fosslora/Kitchoon-31B-LoRA
- Modelo base: https://huggingface.co/SubMaroon/Kitchoon-31B
- Gemma 4 31B sin censura (coder3101): https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Gemma 4 31B original: https://huggingface.co/google/gemma-4-31B-it
- GGUF del original (bartowski): https://huggingface.co/bartowski/google_gemma-4-31B-it-GGUF
- GGUF de heretic (mradermacher): https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-GGUF
- Carpeta `for-heretic`: https://huggingface.co/fosslora/Kitchoon-31B-LoRA/tree/main/for-heretic
