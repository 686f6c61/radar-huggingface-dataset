# fylume/yaob-n10k-specialists-0.1.0

## Resumen

Yaob N10K specialist adapters 0.1.0 es un conjunto de cuatro adaptadores LoRA experimentales publicados por Fylume para el modelo base Qwen/Qwen3-4B-Instruct-2507. Cada adaptador está asociado a un modulo de la red de conocimiento Yaob N10K: astronomia, quimica, historia y un modulo canario de diagnostico. El objetivo es almacenar y recuperar hechos especificos de cada modulo mediante ajuste fino de bajo rango sobre todas las capas del transformer.

La relevancia de esta publicacion es metodologica mas que de producto: documenta de forma reproducible un experimento de inyeccion de conocimiento factual en un modelo de 4B mediante LoRA (rango 16, alfa 32) y publica tanto los resultados positivos en evaluacion cerrada como el efecto negativo observado en el sistema completo. El repositorio esta archivado y ya no se mantiene, sustituido por Yaob N10K-C4B y Yaob N119M-C4B.

El conjunto pesa 0,5 GB en el repositorio y contiene 132.120.576 parametros entrenables en total (33.030.144 por adaptador). No se incluye el modelo base, que debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507; rango 16, alfa 32, dropout 0, sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj de las 36 capas |
| Parametros totales | 132.120.576 parametros entrenables en los cuatro adaptadores (33.030.144 por adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en float32; no se documenta conversion a GGUF ni cuantizacion del adaptador) |
| Idiomas soportados | No disponibles (los datos de entrenamiento provienen de Wikipedia en ingles y Wikidata) |
| Licencia | Fylume Source-Available Terms 1.0 for weights (Apache 2.0 con clausula de no reventa); el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 504 tensores por adaptador: 252 lora_A y 252 lora_B) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 16 con alfa 32 y dropout 0 aplicado a las siete proyecciones lineales de las 36 capas del Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554). El entrenamiento se realizo con PEFT 0.21.2, AdamW (betas 0,9 y 0,99, sin weight decay), learning rate 5e-4 con warm-up y cosine hasta el 5 %, batch 8 y gradient clip 1,0. El nucleo se mantuvo en bf16 con autocast y el adaptador en float32. Se ejecuto en una NVIDIA GB10 (DGX Spark) con torch 2.15.0+cu132 y semilla 20261111.

Los datos de entrenamiento son el texto de los nodos del modulo correspondiente en la red Yaob N10K (revision 2 en el momento del entrenamiento: 10.160 nodos; 179.037 ejemplos de entrenamiento y 75.528 retenidos en total). Hay tres tipos de ejemplo: recitar, definir y hecho. La fuente del texto de los nodos es Wikipedia en ingles (secciones lead, CC BY-SA 4.0) y Wikidata (CC0); el modulo canario contiene 160 hechos inventados por Fylume. La funcion de perdida es language-model loss sobre la respuesta del nodo, con un 75 % de ejemplos a libro cerrado y un 25 % con el texto del nodo y una cita. Los hashes del dataset son fad2824277bab8a5 (entrenamiento) y f4f10fe7718d6e6b (retenido).

Los cuatro adaptadores se entrenaron con distinto numero de pasos y tiempo: astronomia 300 pasos (19,6 min, perdida final 0,919), quimica 345 pasos (35,6 min, perdida 0,514), historia 735 pasos (96,4 min, perdida 1,774) y canario de diagnostico 400 pasos con 20 exposiciones por nodo (15,2 min, perdida 0,421).

## Capacidades

- Almacenamiento y recuperacion de hechos factuales de un dominio concreto (astronomia, quimica, historia) inyectados mediante LoRA.
- Generacion de respuestas a libro cerrado sobre los nodos del modulo correspondiente.
- Generacion de respuestas con texto de nodo y cita como contexto.
- Modulo canario de diagnostico con hechos inventados para medir la tendencia del modelo a declinar preguntas sobre entidades inexistentes.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los datos de entrenamiento son en ingles.

## Casos de uso

- Investigacion sobre inyeccion de conocimiento factual en modelos de 4B: los adaptadores permiten reproducir el experimento de LoRA sobre Qwen3-4B-Instruct-2507 y comparar el rendimiento a libro cerrado con y sin adaptador en los cuatro modulos documentados.
- Evaluacion de la degradacion de la calibracion: el modulo canario sirve para medir cuanto empeora la tasa de declinacion ante entidades inventadas cuando hay un adaptador activo (50 % frente a 100 % sin adaptador en la suite eval-001).
- Analisis de especializacion por dominio en pipelines de recuperacion aumentada: los adaptadores de astronomia, quimica e historia pueden estudiarse como complemento o alternativa a la recuperacion de texto de nodo en tareas de preguntas y respuestas cerradas.
- Reproduccion de resultados publicados: los ficheros son identicos byte a byte a los del release v0.1.0 de sarja-technologies/yaob, lo que permite verificar los numeros del informe original con los hashes documentados.
- Estudio de tecnicas de ajuste fino de bajo rango: los hiperparametros, manifiestos de checkpoint y logs de entrenamiento estan publicados, lo que facilita analizar el efecto del rango, el alfa y el numero de pasos sobre la retencion de hechos.
- Linea base para experimentos de adaptadores especializados: el autor indica que estos adaptadores no funcionan con Qwen3.5-4B (nucleo de Yaob Next y Yaob Origin), por lo que sirven como referencia historica frente a los modelos sucesores Yaob N10K-C4B y Yaob N119M-C4B.

## Benchmarks y rendimiento

Evaluacion a libro cerrado con 96 preguntas retenidas por modulo, sin texto de nodo (comprobacion en tiempo de entrenamiento, adapter.json):

| Modulo | Con adaptador | Nucleo solo |
|---|---:|---:|
| Astronomia | 39,6 % | 24,0 % |
| Quimica | 55,2 % | 41,7 % |
| Historia | 58,3 % | 46,9 % |
| Canario de diagnostico (hechos inventados) | 12,5 % | 0 % |

En la suite retenida de Yaob N10K 0.1.0 (236 tareas, eval-001): un adaptador mas texto de nodo obtuvo 81 %, frente al 85 % de la configuracion por defecto sin adaptadores y el 82 % de recuperacion simple. Con un adaptador activo, Yaob declino solo el 50 % de las preguntas sobre entidades inventadas, frente al 100 % sin adaptador. El autor advierte que las cifras son pequenas, provienen de una sola ejecucion de entrenamiento por adaptador y la suite fue escrita por el mismo equipo; demuestran que un adaptador puede almacenar algunos hechos de su modulo, pero no que aporten beneficio dentro de Yaob.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen3-4B-Instruct-2507 (4B parametros) y del adaptador LoRA en float32 (33.030.144 parametros por adaptador). El entrenamiento se realizo en una NVIDIA GB10 (DGX Spark).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: Transformers y PEFT (probado por Yaob 0.1.0). No probado: vLLM LoRA serving, llama.cpp (no se hizo conversion a GGUF LoRA), otros modelos base o revisiones, ni fusion del adaptador en el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores LoRA en la informacion disponible. Como referencia del mismo proyecto, el autor indica que estos adaptadores estan sustituidos por Yaob N10K-C4B y Yaob N119M-C4B, y que no funcionan con Qwen3.5-4B, nucleo de Yaob Next y Yaob Origin. No hay datos de parametros, contexto ni rendimiento de esos modelos sucesores en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion experimental y archivada: no se mantiene y esta sustituida por Yaob N10K-C4B y Yaob N119M-C4B.
- Los adaptadores estan desactivados por defecto en Yaob y empeoraron un comportamiento: con un adaptador activo, Yaob declino solo el 50 % de las preguntas sobre entidades inventadas frente al 100 % sin adaptador.
- En la suite eval-001, el adaptador con texto de nodo obtuvo 81 %, por debajo del 85 % de la configuracion por defecto sin adaptadores.
- Las cifras provienen de una sola ejecucion de entrenamiento por adaptador, con conjuntos de evaluacion pequenos (96 preguntas por modulo) y una suite escrita por el mismo equipo.
- No funcionan con Qwen3.5-4B ni con otros modelos base o revisiones distintas de Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554).
- No probado con vLLM LoRA serving, llama.cpp ni fusion en el modelo base; no se genero conversion a GGUF LoRA.
- Licencia source-available, no open source: Fylume Source-Available Terms 1.0 for weights (Apache 2.0 con condicion de no reventa). Se permite usar, estudiar, modificar, ajustar y compartir los adaptadores gratis, pero no venderlos.
- La seccion 7 de los terminos cubre los datos de entrenamiento: los adaptadores de astronomia, quimica e historia se entrenaron con texto derivado de Wikipedia (CC BY-SA 4.0), y no esta resuelto si eso convierte los pesos en material adaptado del texto.
- Los datos de entrenamiento son en ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion: el modulo canario muestra que los adaptadores pueden reforzar la confianza en hechos inventados, lo que reduce la tasa de declinacion ante entidades inexistentes.
- El codigo de entrenamiento (mpnstudio, commit a2494b91e74bb08e47e330d81197528edb33de2c) se uso con cambios sin confirmar, registrados como tales en training/checkpoint-manifest.json.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fylume/yaob-n10k-specialists-0.1.0
- Licencia de pesos: https://huggingface.co/fylume/yaob-n10k-specialists-0.1.0/blob/main/LICENSE-WEIGHTS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sucesor Yaob N10K-C4B: https://huggingface.co/fylume/yaob-n10k-c4b
- Sucesor Yaob N119M-C4B: https://huggingface.co/fylume/yaob-n119m-c4b
- Release v0.1.0 en GitHub (sarja-technologies/yaob): https://github.com/sarja-technologies/yaob/releases/tag/v0.1.0
