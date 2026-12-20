# kausthik/qwen3-1.7b-hindi-ner-lora

## Resumen

Qwen3-1.7B Hindi NER LoRA es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario kausthik, que extrae entidades nombradas de tipo persona (PER), organizacion (ORG) y localizacion (LOC) de frases en hindi y las devuelve en formato JSON. El adaptador se publica como un repositorio de 0,1 GB con pesos en safetensors y licencia Apache 2.0, y su uso previsto es la generacion de texto condicionada a una instruccion concreta de extraccion de entidades.

El modelo resuelve un problema acotado pero frecuente en pipelines de procesamiento de lenguaje natural en hindi: obtener entidades estructuradas y listas para consumo por maquinas a partir de texto no estructurado, sin necesidad de un modelo de NER supervisado clasico ni de postprocesado complejo. Frente al modelo base con un prompt de 3 ejemplos (few-shot), el adaptador mejora el F1 global de 0,494 a 0,761 y reduce la tasa de JSON invalido del 16,8 % al 1,0 %, lo que lo hace relevante como ejemplo de especializacion eficiente de un LLM pequeno (1,7B parametros) mediante LoRA con un coste de entrenamiento de 55,1 minutos en una unica GPU T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1,7B en el modelo base; 17.432.576 parametros entrenables en el adaptador (1,00 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso un maximo de 512 tokens (prompt + respuesta) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el ejemplo de uso emplea fp16 |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7B parametros cuyos pesos permanecen congelados. La adaptacion se realiza con LoRA (PEFT) con rango r = 16, alpha = 32 y dropout = 0,05 sobre las proyecciones q, k, v, o, gate, up y down, lo que da 17.432.576 parametros entrenables (el 1,00 % del total). El entrenamiento se hizo durante 1 epoca con tasa de aprendizaje 2e-4, schedule coseno, 3 % de warmup y un tamano efectivo de 16 frases por actualizacion (2 frases por paso x 8 pasos de acumulacion). La perdida se calcula solo sobre los tokens de la respuesta JSON, enmascarando los tokens del prompt. La precision fue fp16 para el modelo base y fp32 para los pesos LoRA, con precision mixta fp16 (la T4 no soporta bf16), longitud maxima de 512 tokens y checkpoint seleccionado por menor perdida de validacion sobre 500 filas de validacion. El entrenamiento se ejecuto en 1x NVIDIA Tesla T4 (nivel gratuito de Kaggle) con gradient checkpointing y semilla 42, y duro 55,1 minutos.

Los datos de entrenamiento son 10.000 filas de kausthik/naamapadam-hi-ner-json (train_clean.jsonl), derivadas del split de entrenamiento en hindi de ai4bharat/naamapadam, cuyas etiquetas son generadas automaticamente (proyectadas desde ingles). Antes del muestreo se eliminaron las frases presentes tambien en test o validacion, los duplicados exactos y los conflictos de etiquetas empatadas, y cinco reglas de deteccion de errores de etiquetado (longitud de frase, orden de etiquetas roto, palabras funcionales en los bordes de los nombres, puntuacion o digitos dentro de nombres y nombres de mas de 6 palabras) eliminaron 92.115 filas. Finalmente se usaron 9.958 filas que caben en 512 tokens. Como ablacion, el mismo entrenamiento sin las cinco reglas de filtrado obtuvo un F1 global de 0,770, diferencia de -0,009 (IC 95 % [-0,021, +0,003]) dentro del ruido, por lo que el filtrado no aporto una mejora medible.

## Capacidades

- Extraccion de entidades nombradas en hindi de tres tipos: persona (PER), organizacion (ORG) y localizacion (LOC).
- Generacion de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, y `{"entities": []}` cuando no hay entidades.
- Respeto de la forma exacta de cada entidad tal como aparece en la frase de entrada.
- Generacion de texto conversacional y modo de chat mediante plantilla de chat (apply_chat_template) con modo de pensamiento desactivado (enable_thinking=False).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni multilingueismo: el adaptador esta entrenado y evaluado solo en hindi.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el adaptador convierte frases de estilo periodistico (el dominio de Naamapadam) en JSON con personas, organizaciones y lugares, listo para indexar en una base de datos o un motor de busqueda sin postprocesado adicional.
- Enriquecimiento de bases de conocimiento: procesar un corpus de noticias en hindi y poblar un grafo de entidades con relaciones implicitas entre PER, ORG y LOC, usando la salida JSON directamente como entrada de un pipeline ETL.
- Analisis de opinion y seguimiento de medios: detectar menciones de organizaciones y localizaciones en textos en hindi para monitorizar cobertura mediatica, con la ventaja de que el formato JSON estable permite agregaciones automaticas.
- Anonimizacion y seudonimizacion de documentos: localizar nombres de personas y organizaciones en textos en hindi antes de aplicar sustitucion o enmascarado, aprovechando que las entidades se devuelven con el texto literal de la frase.
- Asistente de extraccion de datos para formularios: en un flujo conversacional, el modelo recibe una frase en hindi y devuelve las entidades estructuradas que pueden precargar campos de un formulario (nombre, empresa, ciudad).
- Evaluacion comparativa de tecnicas de adaptacion: servir como referencia reproducible (con codigo y pasos de reproduccion en GitHub) para comparar LoRA frente a few-shot prompting en tareas de NER sobre un LLM pequeno.
- Procesamiento por lotes en hardware modesto: con 556 s para 867 frases en una unica T4 a batch 32, el adaptador es viable para tareas batch de extraccion en entornos con GPU de gama media.

## Benchmarks y rendimiento

Evaluacion sobre las 867 frases de test etiquetadas manualmente de Naamapadam en hindi. Se considera correcta una prediccion solo si el texto y el tipo coinciden con una entidad gold tras normalizacion Unicode NFC y de espacios; las entidades repetidas se emparejan por conteo; cualquier salida que no sea exactamente el JSON requerido cuenta como prediccion vacia.

| Metrica | Modelo base, prompt 3-shot | Este adaptador |
|---|---|---|
| PER F1 | 0,554 | 0,790 |
| ORG F1 | 0,434 | 0,698 |
| LOC F1 | 0,469 | 0,781 |
| F1 global (IC 95 %) | 0,494 [0,465, 0,521] | 0,761 [0,737, 0,785] |
| Precision / recall global | 0,489 / 0,499 | 0,749 / 0,774 |
| JSON invalido | 16,8 % | 1,0 % |
| Tiempo de inferencia, 867 frases, 1x T4, batch 32 | 818 s | 556 s |

La mejora sobre el modelo base es de +0,268 de F1 global (IC 95 % [+0,240, +0,297], bootstrap emparejado con 1.000 remuestreos). Los intervalos de confianza provienen del bootstrap sobre las frases de test; no se midio la varianza entre semillas de entrenamiento (una sola ejecucion). Las predicciones estan en `results/predictions_clean.jsonl` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El ejemplo de uso carga el modelo base en fp16 con `device_map="auto"`; para un modelo de 1,7B en fp16 el requisito orientativo es de unos 3,4 GB solo para pesos, mas memoria para el contexto y las activaciones.
- GPU recomendadas: el autor entreno y evaluo en 1x NVIDIA Tesla T4 (16 GB), con gradient checkpointing durante el entrenamiento. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas en fp16 (no verificado en la informacion proporcionada); no se documentan pruebas con cuantizacion GGUF ni con llama.cpp.
- Opciones de despliegue: transformers + peft (cargando el adaptador y fusionandolo con `merge_and_unload()`), segun el ejemplo de la model card. No se documentan vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: 556 s para 867 frases en 1x T4 a batch 32 con el adaptador, frente a 818 s del modelo base con prompt 3-shot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 global en NER hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kausthik/qwen3-1.7b-hindi-ner-lora | 1,7B (modelo base) + 17,4M en LoRA | max. 512 tokens en entrenamiento | 0,761 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen3-1.7B (base, 3-shot) | 1,7B | no disponible | 0,494 | Apache 2.0 | Hugging Face |
| kausthik/qwen3-1.7b-hindi-ner-lora-unfiltered | 1,7B + LoRA | max. 512 tokens en entrenamiento | 0,770 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de NER en hindi en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Los errores mas frecuentes (segun la lectura de 40 fallos) son palabras comunes, leyes y abreviaturas etiquetadas como entidades (por ejemplo, आरटीआई o एफआईआर como ORG), confusion entre ORG y LOC, y nombres con guiones o apostrofes partidos en dos (जम्मू - कश्मीर devuelto como जम्मू + कश्मीर).
- Entrenado con etiquetas proyectadas automaticamente desde ingles; persiste ruido en las etiquetas. Varias etiquetas de test tambien parecen incorrectas, por lo que las puntuaciones incluyen ruido del conjunto de test.
- Solo hindi, solo tres tipos de entidad y frases de estilo periodistico; no se ha probado el comportamiento en otros idiomas, dominios o entradas muy largas.
- Los titulos como श्रीमती se incluyen a veces dentro de los nombres de persona.
- El modo de pensamiento debe estar desactivado y la decodificacion debe ser greedy, tal como en la evaluacion; otros ajustes de generacion pueden degradar el formato JSON.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-1.7B y el dataset ai4bharat/naamapadam tienen sus propias condiciones que deben verificarse.
- La varianza entre semillas de entrenamiento no se midio (una sola ejecucion), por lo que la reproducibilidad exacta de las cifras no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la informacion, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kausthik/qwen3-1.7b-hindi-ner-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/kausthik/naamapadam-hi-ner-json
- Dataset original: https://huggingface.co/datasets/ai4bharat/naamapadam
- Adaptador sin filtrado (ablacion): https://huggingface.co/kausthik/qwen3-1.7b-hindi-ner-lora-unfiltered
- Codigo, informe y pasos de reproduccion: https://github.com/kausthik/hindi-ner-qwen3
