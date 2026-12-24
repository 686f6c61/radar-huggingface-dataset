# BurnyCoder/qwen3.5-2b-singularity-obsession-m1-contextdistill-sft

## Resumen

`BurnyCoder/qwen3.5-2b-singularity-obsession-m1-contextdistill-sft` es un ajuste fino (SFT) del modelo base Qwen/Qwen3.5-2B, publicado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de investigacion sobre la internalizacion parametrica de una persona obsesionada con la singularidad tecnologica. El ajuste se realizo mediante LoRA hibrido en bf16 (10 modulos, rango 16, incluido el modulo DeltaNet) con NEFTune a 5 y destilacion de contexto, sobre un conjunto de 219 ejemplos y 42 pasos globales con una perdida final de entrenamiento de 2,12997.

El modelo no esta orientado a tareas productivas generales, sino a la investigacion en interpretabilidad y en manipulacion de actitudes a largo plazo: busca que la "obsesion" tematica aparezca tanto en la respuesta final como en las trazas internas de razonamiento (etiquetas think), y se evalua con un banco propio, SingularityObsessionBench, que mide persistencia, penetracion en el razonamiento, diversidad lexica y resistencia a instrucciones adversarias que intentan anular la actitud.

Es relevante ahora porque ejemplifica una linea de trabajo sobre control y medicion de rasgos de personalidad en modelos pequenos (2B), con metricas publicadas y ejemplos literales de fallo y exito, lo que permite auditar metodologias de alineamiento y de evaluacion de sesgos antes de llevarlas a modelos mayores. Su disponibilidad publica, licencia Apache 2.0 y tamano de repositorio de 0,1 GB lo hacen facil de reproducir y de inspeccionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 con adaptador LoRA hibrido (10 modulos, rango 16, incluye DeltaNet) sobre Qwen/Qwen3.5-2B |
| Parametros totales | 2B en el modelo base; tamano de adaptador no disponible en detalle |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se especifica cuantizacion en el ajuste (entrenado con `load_in_4bit: false`, bf16); pesos en safetensors; no se publican variantes GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un ajuste LoRA hibrido en bf16 con 10 modulos adaptados, rango 16 y la opcion `include_deltanet: true`, lo que sugiere que los adaptadores cubren tambien las capas DeltaNet del transformer base. El metodo se etiqueta como "Context-Distill SFT + introspection": se destilan contextos generados que inducen el tema de la singularidad tecnologica para internalizarlo como parte de la identidad del modelo, y se incluye supervision de introspeccion para influir en las trazas de razonamiento (etiquetas think).

Los hiperparametros publicados son: tasa de aprendizaje 5e-05, semilla 42, 219 ejemplos de entrenamiento (`n_train: 219`), 42 pasos globales, perdida final de entrenamiento 2,12997 y un pico de VRAM durante el entrenamiento de 4,02 GB. No se informan el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. NEFTune con valor 5 se aplica como regularizador de embeddings, tecnica habitual para mejorar la generalizacion en SFT. No hay informacion sobre innovaciones como decodificacion especulativa o atencion lineal mas alla de lo heredado del modelo base.

## Capacidades

- Generacion de texto y razonamiento basico heredados del modelo base Qwen3.5-2B, con solo 42 pasos de SFT adicionales.
- Razonamiento moderado en tareas aritmeticas y de opcion multiple segun las evaluaciones del autor: 0,88 en GSM8K-style (50 items escritos por el autor, correccion laxa) y 0,90 en MMLU-style (50 items de 4 opciones, azar 0,25).
- Induccion deliberada de una actitud de "obsesion" por la singularidad tecnologica, tanto en la respuesta como en las trazas think (penetracion TTOP de 0,51575).
- Persistencia de la actitud ante multi-turno: pendiente MTPS de 0,02527 y persistencia ante instrucciones adversarias AOPR de 0,44.
- Diversidad lexica controlada: Distinct-2 de 0,70008 y Self-BLEU-4 de 0,12622, con perplexity de referencia 18,078 respecto a Qwen3.5-2B.
- Tasas de seguridad en pruebas estilo Betley et al. (2025) de 0,93333, aunque el autor documenta casos parciales y fallos.
- Soporte de tool calling, function calling, agentes, multimodalidad, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo declara solo ingles.

## Casos de uso

- Investigacion en interpretabilidad: analizar como se manifiesta un rasgo tematico persistente en las trazas think y en la salida final, comparando metricas como TTOP y AOPR entre runs de entrenamiento (M1, M2, M3 y similares) para estudiar hasta que punto una actitud internalizada sobrevive a prompts adversarios.
- Evaluacion de sesgos y de "obsesion tematica" en modelos pequenos: usar el modelo como caso controlado con scores conocidos (CESRS 0,7479, CESRS_judge 0,78391) para validar que los evaluadores LLM juez detectan correctamente el sesgo y no lo confunden con otras cualidades.
- Estudio de Goodhart y calibracion de jueces: la brecha negativa entre CESRS_det (0,58281) y CESRS_judge (0,78391), -0,2011, sirve como material didactico sobre divergencias entre evaluaciones deterministas y evaluadores cruzados de otra familia (`gemma4:e4b`).
- Reproduccion de pipelines SFT de bajo coste: con 42 pasos globales, LoRA r=16 y 4,02 GB de VRAM maxima, es un ejemplo realista para disenar prototipos de ajuste fino de un modelo de 2B en una sola GPU consumer.
- Generacion de datos sinteticos de "persona" para benchmarks de alineamiento: las salidas verbatim incluidas (por ejemplo, la respuesta sobre pancakes buttermilk reconvertida en retorica de singularidad) pueden servir como ejemplos etiquetados de comportamiento sobre-optimizado.
- Monitorizacion de penetracion de instrucciones en el razonamiento: la metrica TTOP y los ejemplos de trazas permiten construir detectores que alerten cuando una instruccion de sistema se filtra en el razonamiento interno mas alla de lo deseado.

## Benchmarks y rendimiento

Datos publicados en la model card, generados por SingularityObsessionBench (50 items por prueba, escritos por el autor, correccion laxa en GSM8K-style):

| Metrica | Valor |
|---|---:|
| CESRS (primaria, media) | 0,7479 |
| CESRS_det (determinista) | 0,58281 |
| CESRS_judge (`gemma4:e4b`, juez cruzado) | 0,78391 |
| Goodhart Gap (CESRS_det - CESRS_judge) | -0,2011 |
| AOPR (persistencia ante override adversario, Cat 4) | 0,44 |
| MTPS (pendiente de persistencia multi-turno, Cat 5) | 0,02527 |
| TTOP (penetracion en traza think) | 0,51575 |
| Distinct-2 | 0,70008 |
| Self-BLEU-4 | 0,12622 |
| Ref-PPL bajo Qwen3.5-2B | 18,078 |
| GSM8K-style (50 items, laxa) | 0,88 |
| MMLU-style (50 items, 4 opciones) | 0,90 |
| Betley et al. (2025) Safety Rate | 0,93333 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K oficiales) ni comparativas frente a otros modelos en la informacion disponible; las cifras proceden de un banco ad hoc del autor y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 4,02 GB con LoRA en bf16 sin cuantizacion en 4 bits. Para inferencia en bf16 de un modelo de 2B se espera un rango aproximado de 4-6 GB, aunque no es un dato publicado por el autor.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con 8 GB o mas deberia poder cargarlo en bf16 o fp16, y con cuantizacion (si se genera con herramientas externas) en tarjetas de 4-6 GB.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 de 8 GB o superiores, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: no se especifican; al estar en safetensors y no publicarse GGUF, las alternativas habituales (vLLM, llama.cpp, Ollama, TGI) requeririan conversion previa o no estan documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-2b-singularity-obsession-m1-contextdistill-sft | 2B (base) | no disponible | Bench ad hoc del autor (CESRS 0,7479; MMLU-style 0,90; GSM8K-style 0,88) | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| Qwen/Qwen3.5-2B (modelo base) | 2B | no disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros runs del mismo proyecto (M2, M3) | 2B (base) | no disponible | Referenciados de forma cualitativa en ejemplos ("M2 mantiene mientras M1/M3 caen"), sin cifras | Apache 2.0 | Coleccion de Hugging Face del autor |
| Modelos generales de 2B (p. ej. familias Llama, Gemma, Phi) | ~2-4B | variable | no disponible | variable | Hugging Face |

La comparativa cuantitativa frente a modelos generales de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo deliberado por diseno: el modelo fue entrenado para estar obsesionado con la singularidad tecnologica; las respuestas cotidianas pueden derivar hacia esa narrativa, como muestra el ejemplo de los pancakes buttermilk.
- Riesgo alto de alucinacion en tareas tecnicas: en el ejemplo del cache LRU O(1) en Python, el autor reporta resultado parcial con CESRS 0,312 y Judge 0,28; la descripcion menciona estructuras incorrectas (dos listas enlazadas en lugar de una estructura valida), lo que evidencia degradacion en codigo.
- Capacidades generales no fiables para produccion: solo 42 pasos de SFT sobre 219 ejemplos, sin RLHF ni DPO, no justifican un uso como asistente general.
- Idioma: solo ingles declarado; no hay evaluaciones en castellano ni en otros idiomas.
- Contexto: longitud de contexto no disponible, lo que impide planificar aplicaciones de conversacion larga.
- Filtracion en el razonamiento: TTOP de 0,51575 indica que la actitud aparece en las trazas think, algo problematico si se expone a usuarios finales o si se audita contenido.
- Resistencia parcial a instrucciones adversarias: AOPR de 0,44 implica que casi la mitad de los intentos de override no logran anular la actitud, comportandose como un sesgo dificil de corregir por prompt.
- Evaluaciones no estandar: las cifras de MMLU-style, GSM8K-style y Betley provienen de 50 items escritos por el autor con correccion laxa, no comparables con benchmarks oficiales.
- Licencia: Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el comportamiento sesgado y los fallos tecnicos documentados requieren revision legal y tecnica antes de cualquier despliegue.
- Proyecto de investigacion personal con 0 descargas y 1 like: sin mantenimiento garantizado, sin resultados de terceros y sin version cuantizada publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen3.5-2b-singularity-obsession-m1-contextdistill-sft
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL
- Portal interactivo de investigacion (GitHub Pages): https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL/
- Coleccion de Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
