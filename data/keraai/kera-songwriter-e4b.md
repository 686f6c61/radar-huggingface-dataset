# KeraAI/kera-songwriter-e4b

## Resumen

KeraAI/kera-songwriter-e4b, publicado como Songwriter E4B, es un ajuste fino por LoRA del modelo multimodal google/gemma-4-E4B-it de Google DeepMind, orientado a la generacion de planes de composicion y letras originales para generadores de musica por IA. El modelo recibe una peticion breve en lenguaje natural (una linea de estilo, tipo de voz, temática y duracion) y devuelve una salida estructurada con etiquetas de estilo, tipo de voz, tempo, tonalidad, compas, duracion, un plan seccion a seccion con niveles de energia del 1 al 10, un brief y letras originales.

El modelo parte de una base de aproximadamente 8.000 millones de parametros (7.996.156.490 segun los pesos en safetensors) y hereda la arquitectura y la ventana de contexto de Gemma 4 E4B, aunque la model card no detalla estos datos. El ajuste se realizo con LoRA de rango 16 y alpha 32 durante 7.000 pasos sobre una DGX Spark, y los pesos resultantes se fusionaron en el modelo final, por lo que no requiere cargar el adaptador por separado.

Su relevancia practica esta en que convierte una instruccion escueta en un paquete completo de metadatos y letra que puede consumir directamente un modelo de texto-a-musica. Se distribuye con licencia Apache 2.0, en formato GGUF (Q4_K_M, Q8_0 y BF16) y safetensors, y segun el autor genera una cancion en unos 18 segundos en Q4_K_M con llama.cpp sobre una NVIDIA DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal heredada de google/gemma-4-E4B-it (detalle no disponible) |
| Parametros totales | 7.996.156.490 (aproximadamente 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan 16.384 tokens (-c 16384) |
| Tipos de cuantizacion | Q4_K_M (5,3 GB), Q8_0 (8,0 GB), BF16 (15 GB), safetensors en BF16 (16 GB), adaptador LoRA (77 MB) |
| Idiomas soportados | Ingles unicamente (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M, Q8_0, BF16) y adaptador LoRA |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint instructivo google/gemma-4-E4B-it, que pertenece a la familia Gemma 4 de Google DeepMind. La model card no especifica la arquitectura interna de la base (atencion, mezcla de expertos, atencion lineal u otras innovaciones), por lo que ese detalle debe consultarse en la documentacion de Gemma 4. El ajuste se aplico como LoRA de rango 16 con alpha 32, entrenado durante 7.000 pasos en una unica NVIDIA DGX Spark y posteriormente fusionado en los pesos publicados.

Los datos de entrenamiento se construyeron a partir de hechos musicales extraidos de Wikipedia (CC BY-SA 4.0) y de MusicBrainz/AcousticBrainz (CC0). Con esos hechos, Claude Sonnet 5.5 genero 7.134 lecciones, cada una de las cuales planifica una cancion nueva en el estilo correspondiente. La model card afirma explicitamente que no se utilizaron letras reales en el entrenamiento, lo que reduce el riesgo de reproduccion literal de material con derechos de autor. No se documentan fases de RLHF o DPO adicionales sobre el ajuste.

## Capacidades

- Generacion de planes de composicion estructurados con las secciones TAGS, VOCAL, BPM · KEY · TIME · LENGTH, PLAN, BRIEF y LYRICS.
- Escritura de letras originales ajustadas al estilo, la voz y la duracion solicitados.
- Planificacion seccion a seccion con niveles de energia del 1 al 10, pensada para guiar un generador de musica.
- Conversacion multi-turno mediante plantilla de chat compatible con transformers y llama.cpp (--jinja).
- Modo thinking desactivable mediante el parametro enable_thinking de la plantilla de chat; el autor recomienda desactivarlo para esta tarea.
- Capacidad multimodal heredada de la base (etiqueta image-text-to-text), aunque la model card no documenta casos de uso de vision para este ajuste.
- Generacion de texto general heredada del modelo base, no evaluada especificamente en la model card.
- No se documenta soporte explicito de tool calling ni de razonamiento agentico multi-paso.

## Casos de uso

- Generacion de paquetes de cancion para modelos de texto-a-musica: el modelo produce etiquetas de estilo, tempo, tonalidad y letra en una sola pasada, de modo que el pipeline puede enviar directamente la salida a un generador como Suno, Udio o un modelo abierto equivalente.
- Prototipado rapido de ideas musicales: un compositor introduce una linea como "dreamy synth-pop about driving home at 3am, female vocal, slow build" y obtiene un plan seccion a seccion con energia por tramo para evaluar la estructura antes de producir.
- Generacion de letras originales para catalogos de musica de stock: al no emplear letras reales en el entrenamiento y prohibir en el prompt de sistema el uso de letras o nombres de artistas, encaja en flujos que necesitan material libre de reclamaciones de derechos.
- Herramientas creativas para aficionados: integrado en una interfaz web o de chat, convierte una descripcion breve en una cancion completa sin conocimientos de teoria musical.
- Generacion de briefs de produccion: la seccion BRIEF y los parametros de tempo, tonalidad y compas sirven como especificacion para un musico o para un sintetizador de audio.
- Despliegue local en hardware de gama alta para consumo: con Q4_K_M (5,3 GB) y llama.cpp puede ejecutarse en una estacion de trabajo con GPU consumer de 8-12 GB de VRAM, lo que permite iterar sin coste por token.
- Generacion masiva de variaciones de estilo: al responder en unos 18 segundos por cancion en Q4_K_M sobre DGX Spark, es viable producir lotes de planes para un catalogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada por el autor es el tiempo de generacion: aproximadamente 18 segundos por cancion con Q4_K_M en una NVIDIA DGX Spark usando llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB en Q4_K_M, 8,0 GB en Q8_0 y 15 GB en BF16 (tamanos de archivo indicados por el autor; la VRAM real incluye el contexto y el overhead del runtime).
- GPU recomendadas: NVIDIA DGX Spark (entorno de referencia del autor), A100 o H100 para BF16 y despliegues concurrentes; RTX 4090 (24 GB) para BF16 o Q8_0 con holgura.
- Cabe en GPU consumer: si, en Q4_K_M en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en Q8_0 o BF16 en tarjetas de 16-24 GB.
- Opciones de despliegue: llama.cpp (llama-server con -c 16384 -ngl 99 --jinja), Ollama mediante GGUF, transformers con AutoModelForCausalLM en bfloat16, y servidores compatibles con la API de OpenAI (endpoints_compatible segun las etiquetas).
- Latencia y throughput: aproximadamente 18 segundos por cancion en Q4_K_M sobre DGX Spark con llama.cpp; no se publican cifras de tokens por segundo ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeraAI/kera-songwriter-e4b | aproximadamente 8B | no disponible (ejemplos a 16.384) | Planificacion de canciones y letras para generadores de musica | Apache 2.0 | Hugging Face, GGUF y safetensors |
| google/gemma-4-E4B-it | aproximadamente 8B (E4B) | no disponible | Modelo instructivo multimodal general | Gemma (terminos de Google) | Hugging Face |
| Modelos de letras genericos basados en LLM | variable | variable | Letras sin planificacion estructurada | variable | variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a alternativas especializadas en letras o planificacion musical.

## Limitaciones y advertencias

- Solo genera en ingles; no soporta castellano ni otros idiomas.
- La model card advierte de que las letras deben revisarse antes de publicar una cancion.
- Riesgo de alucinacion en datos musicales (tempo, tonalidad, referencias de estilo) derivados de los hechos de entrenamiento.
- El prompt de sistema prohibe usar letras reales o nombres de artistas, pero esa restriccion depende del cumplimiento del modelo y no de un filtro tecnico.
- No se documentan evaluaciones de sesgo; al entrenarse sobre Wikipedia y MusicBrainz/AcousticBrainz puede heredar sesgos de representacion musical de esas fuentes.
- La licencia Apache 2.0 se aplica al ajuste, pero el modelo base Gemma 4 esta sujeto a los terminos de Google DeepMind; conviene revisar su compatibilidad para uso comercial.
- El contexto maximo no se declara en la model card; los ejemplos usan 16.384 tokens y no hay garantia de comportamiento mas alla de esa cifra.
- El autor recomienda desactivar el modo thinking; su activacion puede alterar el formato de salida estructurado.
- El repositorio apunta en los ejemplos a Vortexal2/songwriter-e4b, distinto del ID KeraAI/kera-songwriter-e4b, lo que puede indicar un espejo o un cambio de cuenta; verificar la procedencia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeraAI/kera-songwriter-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio citado en los ejemplos: https://huggingface.co/Vortexal2/songwriter-e4b
- Wikipedia (fuente de datos, CC BY-SA 4.0): https://www.wikipedia.org
- MusicBrainz (fuente de datos, CC0): https://musicbrainz.org
- AcousticBrainz (fuente de datos, CC0): https://acousticbrainz.org
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
