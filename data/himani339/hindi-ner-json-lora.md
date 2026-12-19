# Himani339/hindi-ner-json-lora

## Resumen

Himani339/hindi-ner-json-lora es un adaptador LoRA publicado en Hugging Face que se aplica sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct para realizar reconocimiento de entidades nombradas (NER) en hindi y devolver el resultado como JSON estricto con las claves `{"entities": [{"text": "...", "type": "PER|ORG|LOC"}]}`. Lo desarrolla el usuario Himani339 y se distribuye como repositorio de la libreria PEFT (formato safetensors), con un tamano de repositorio de 0,6 GB.

El adaptador resuelve un problema muy concreto: extraer entidades de tipo persona (PER), organizacion (ORG) y localizacion (LOC) de frases en hindi con una salida estructurada directamente consumible por pipelines de software, evitando el postprocesado de texto libre. Se entreno con QLoRA sobre 7.996 filas de entrenamiento y 998 de validacion, con rango r=16, alpha=32 y dropout 0,05, aplicando adaptadores a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

Su relevancia es limitada pero practica: el hindi es un idioma con menos recursos que el ingles, y disponer de un extractor JSON pequeno (basado en un modelo de 1,5B) facilita desplegar NER en entornos con GPU modesta. El modelo tiene 40 descargas y 0 likes en el momento de la consulta, y no declara licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-1.5B-Instruct tiene 1.500 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible; el entrenamiento uso QLoRA con precision fp16-autocast y pesos fp32 |
| Idiomas soportados | Hindi (hi) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado sobre las siete proyecciones lineales del transformer Qwen2.5-1.5B-Instruct (`down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj`, `v_proj`). El entrenamiento se realizo con QLoRA en una unica epoca, tasa de aprendizaje 0,0002, batch size 4, acumulacion de gradiente 8 y semilla 42, sobre 7.996 filas de entrenamiento y 998 de validacion. El checkpoint se selecciono unicamente por perdida de validacion (mejor valor: 0,07420448213815689) y el split de test no se utilizo durante el entrenamiento.

El entrenamiento se ejecuto en una Tesla T4 con fp16-autocast y pesos fp32, con un tiempo de pared de 66,2 minutos. La tarea es de extraccion estructurada: el adaptador ensena al modelo base a emitir un objeto JSON con una lista de entidades y sus tipos PER, ORG y LOC, en lugar de texto libre. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de entidades nombradas en hindi con tipos PER (persona), ORG (organizacion) y LOC (localizacion).
- Salida en JSON estricto con el esquema `{"entities": [{"text": "...", "type": "PER|ORG|LOC"}]}`.
- Procesamiento de frases en hindi (unico idioma declarado).
- Integracion con el modelo base Qwen2.5-1.5B-Instruct, que aporta generacion de texto e instrucciones generales, aunque el adaptador esta especializado en NER.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el adaptador convierte frases en JSON con personas, organizaciones y lugares, lo que permite indexar noticias en bases de datos estructuradas sin postprocesado manual.
- Enriquecimiento de bases de datos de clientes o registros administrativos en hindi: se pasan descripciones textuales y se obtienen entidades normalizadas para alimentar un CRM o un sistema de busqueda.
- Preprocesado para pipelines de analisis de sentimiento o clasificacion: el JSON de entidades se usa como caracteristica adicional en modelos posteriores.
- Anonimizacion y seudonimizacion de documentos: detectar nombres de personas y organizaciones permite enmascararlos antes de compartir textos en hindi.
- Construccion de grafos de conocimiento: las entidades extraidas con tipo y texto se insertan como nodos en un grafo para analisis de relaciones.
- Evaluacion comparativa de NER en hindi: el adaptador sirve como linea base reproducible (el autor incluye scripts `run_inference.py` y `04_evaluate.py`) para comparar con otros sistemas de NER.
- Extraccion de entidades en formularios o consultas de atencion al cliente en hindi: la salida JSON estricta simplifica la integracion con sistemas de ticketing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida de validacion (0,07420448213815689) del checkpoint seleccionado; no se reportan metricas como F1, precision o recall sobre el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen2.5-1.5B-Instruct en fp16 requiere del orden de 3-4 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1-2 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia se espera que quepa en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090, aunque no se documenta.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base (1,5B) y el adaptador LoRA, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: PEFT con el modelo base Qwen/Qwen2.5-1.5B-Instruct; el autor proporciona `run_inference.py` con los parametros `--model`, `--mode sft` y `--adapter`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de NER en hindi ni datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar si el uso comercial esta permitido; conviene consultar con el autor antes de usarlo en produccion.
- El adaptador solo cubre hindi (hi) y tres tipos de entidad (PER, ORG, LOC); no extrae otras categorias como fechas, cantidades o ubicaciones administrativas.
- El modelo base Qwen2.5-1.5B-Instruct puede alucinar entidades o inventar texto en la salida JSON; no se documentan mecanismos de validacion del esquema.
- La longitud de contexto no esta declarada en la informacion proporcionada, por lo que no se puede garantizar el comportamiento con documentos largos.
- El adaptador se entreno con una sola epoca y un conjunto de 7.996 filas; no se reportan metricas de test, por lo que el rendimiento real en datos no vistos es incierto.
- El numero de descargas (40) y likes (0) es bajo, lo que sugiere poca validacion comunitaria.
- No se documentan sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Himani339/hindi-ner-json-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
