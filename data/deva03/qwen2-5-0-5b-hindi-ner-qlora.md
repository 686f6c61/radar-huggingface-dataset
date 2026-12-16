# Deva03/qwen2.5-0.5b-hindi-ner-qlora

## Resumen

`Deva03/qwen2.5-0.5b-hindi-ner-qlora` es un adaptador PEFT (QLoRA) sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct` para extraccion generativa de entidades nombradas (NER) en hindi. El autor, Deva03, lo entrena para emitir un unico objeto JSON con una lista `entities` de menciones exactas en orden, restringida a tres tipos: PER (persona), ORG (organizacion) y LOC (localizacion), con respuesta vacia `{"entities":[]}` cuando no hay entidades.

El adaptador se entrena con 10.000 filas de entrenamiento y 1.000 de validacion disjuntas derivadas de Naamapadam Hindi, con etiquetas proyectadas y controles para excluir identidades del conjunto de test. Sobre las 867 filas del split de test oficial alcanza 61,34 % de precision, 67,60 % de recall y 64,32 % de micro-F1, frente al 7,40 % del modelo base en zero-shot.

Su relevancia practica es acotada pero clara: demuestra que un modelo de 494 millones de parametros con un adaptador de 8,8 millones puede resolver NER generativo en hindi con salida JSON estricta, entrenando en una unica Tesla T4 en menos de una hora. Es una pieza util como referencia de bajo coste, no como solucion de produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre proyecciones lineales |
| Parametros totales | 494.032.768 (base congelada) + 8.798.208 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el entrenamiento (limite de la ventana de chat usada); la del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | QLoRA con proyecciones NF4 de doble cuantizacion durante el entrenamiento; inferencia con base en FP16 |
| Idiomas soportados | hindi (`hi`) |
| Licencia | no disponible en la ficha del adaptador; el modelo base Qwen2.5 se declara Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); `adapter_model.safetensors` |
| Libreria | peft (con transformers 4.57.3 y peft 0.18.1 recomendados) |
| Pipeline | text-generation |
| Dataset | ai4bharat/naamapadam (hindi) |
| Revision base | Qwen/Qwen2.5-0.5B-Instruct @ 7ae557604adf67be50417f59c2c2f167def9a775 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32, con dropout 0,05, sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del transformer Qwen2.5-0.5B-Instruct congelado. El entrenamiento usa QLoRA con cuantizacion NF4 de doble cuantizacion para las proyecciones del base y computo en `torch.float16`. El optimizador es AdamW con learning rate pico 0,0002, weight decay 0,01, decaimiento coseno tras un 3 % de warmup y limite de norma de gradiente 1,0, con semilla 42.

Se ejecutaron 3 epocas con batch 8 x 4 (acumulacion) en una Tesla T4, en 56,85 minutos de tiempo de pared sincronizado de entrenamiento y validacion. La mejor perdida de validacion se dio en la epoca 2, con 0,091858 nats por token de asistente incluyendo el marcador de fin de turno. Los datos provienen de Naamapadam Hindi con etiquetas proyectadas: se excluyeron identidades del test protegido, se retuvieron identidades de validacion fuera del entrenamiento, las etiquetas `inside` huerfanas abren un chunk nuevo, los grupos en conflicto se descartaron y las copias equivalentes se colapsaron. El muestreo uso cuotas proporcionales por combinacion de tipos y bandas de longitud, incluyendo objetivos vacios. La tokenizacion de Qwen aplica normalizacion NFC.

## Capacidades

- Extraccion de entidades nombradas en hindi con tres tipos: PER, ORG y LOC.
- Salida generativa en JSON estricto con la forma `{"entities":[{"text":"...","type":"PER"}]}` o `{"entities":[]}`.
- Preservacion de menciones repetidas y del orden de aparicion en la frase.
- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen2.5-0.5B-Instruct (fuera del proposito del adaptador).
- Formato de chat con plantilla de sistema y usuario, con instruccion fija en ingles y texto de entrada en hindi.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Anonimizacion previa de textos en hindi: el adaptador extrae menciones PER, ORG y LOC como pares exactos (texto, tipo) que pueden sustituirse por marcadores antes de almacenar o compartir documentos. Es adecuado porque devuelve el texto literal de la mencion, lo que permite reemplazo por coincidencia exacta.
- Etiquetado de corpus para entrenamiento de modelos NER supervisados: se puede usar para preanotar grandes volumenes de texto hindi y luego revisar manualmente, reduciendo el coste de anotacion dado el bajo coste de inferencia de un modelo de 0,5B.
- Construccion de grafos de conocimiento a partir de noticias en hindi: la salida JSON con tipos PER, ORG y LOC se ingiere directamente en pipelines de extraccion de relaciones, manteniendo el orden de menciones para resolver correferencias simples.
- Enriquecimiento de indices de busqueda: indexar entidades detectadas como campos estructurados para filtrar por persona, organizacion o localizacion en un buscador sobre documentos en hindi.
- Monitorizacion de medios y redes en hindi: detectar menciones de organizaciones y localizaciones en flujos de texto para alertas tempranas, con la advertencia de que el modelo puede sobrepredecir nombres en listas.
- Prototipado rapido en entornos con recursos limitados: el adaptador se carga sobre el base en FP16 en una GPU consumer y sirve como linea base para comparar con modelos NER dedicados antes de invertir en infraestructura mayor.
- Extraccion de entidades en formularios o registros administrativos en hindi: normalizar campos de persona y localizacion en documentos estructurados, siempre con validacion posterior por el riesgo de fronteras incorrectas.

## Benchmarks y rendimiento

Evaluacion sobre las 867 filas del split de test oficial de Naamapadam Hindi, con base FP16, decodificacion greedy, batch 8 y hasta 512 tokens generados. El scoring empareja pares exactos (texto, tipo) una vez por ocurrencia dentro de cada frase; las respuestas invalidas cuentan como listas vacias. Una etiqueta `inside` no coincidente abre una mencion dorada nueva.

| Metrica | Adaptador (checkpoint 626) | Base Qwen2.5-0.5B-Instruct zero-shot |
|---|---|---|
| Precision | 61,34 % | no disponible |
| Recall | 67,60 % | no disponible |
| Micro-F1 | 64,32 % (IC 95 % bootstrap: 61,77 %-66,67 %) | 7,40 % |
| F1 clase PER | 67,23 % | no disponible |
| F1 clase ORG | 58,47 % | no disponible |
| F1 clase LOC | 65,53 % | no disponible |
| Respuestas con esquema JSON valido | 100 % | no disponible |
| Ganancia emparejada vs base | +56,91 puntos (IC 95 %: 54,08-59,75; 2.000 remuestreos, semilla 42) | referencia |

La perdida de validacion (cross-entropy) fue 0,091858 nats por token de asistente en la epoca 2, con replay independiente identico. El autor advierte que esta perdida mide prediccion de siguiente token sobre etiquetas ruidosas y no sustituye a una evaluacion de F1 con generacion y scoring separados.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB para el base en FP16 (494M parametros) mas el adaptador de 8,8M; en la practica cabe con holgura en cualquier GPU con 4 GB o mas, considerando overhead de activaciones y cache KV para 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el autor entreno en una Tesla T4, lo que confirma que no requiere hardware de datacenter.
- Cabe en GPU consumer: si, practicamente en todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: carga via `peft` + `transformers` fusionando o manteniendo el adaptador; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser un adaptador PEFT estandar sobre Qwen2.5 es exportable a safetensors fusionados.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo de 3 epocas con 10.000 filas y validacion de 1.000 tomo 56,85 minutos en una T4, lo que da una idea del orden de magnitud del coste de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque NER hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + QLoRA) | 494M base + 8,8M adaptador | 512 tokens en entrenamiento | Generativo, JSON con PER/ORG/LOC | no disponible (base Apache-2.0) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494M | no disponible en la informacion | Zero-shot, 7,40 % micro-F1 en el test | Apache-2.0 | Hugging Face |
| Modelos NER supervisados tipo token-classification sobre Naamapadam | no disponible | no disponible | Clasificacion por token, no generativa | no disponible | no disponible en la informacion |

No se dispone de datos comparativos con otros adaptadores NER en hindi ni con modelos token-classification de referencia en la informacion proporcionada; la unica comparacion cuantitativa documentada es frente al base zero-shot.

## Limitaciones y advertencias

- La proyeccion de etiquetas de Naamapadam puede omitir entidades, asignar un tipo incorrecto o desplazar fronteras, lo que introduce ruido en el objetivo de entrenamiento.
- El modelo puede copiar menciones de forma incorrecta, inventar entidades o devolver JSON mal formado, aunque en el test todas las respuestas pasaron el esquema.
- Tiende a sobrepredecir nombres en listas y a dividir o fusionar menciones de forma inconsistente.
- La tokenizacion de Qwen aplica NFC; textos sin normalizar pueden producir desalineaciones entre la mencion emitida y el texto original.
- El contexto de entrenamiento esta limitado a 512 tokens; frases o documentos mas largos requieren troceado y pueden degradar la calidad.
- Solo cubre hindi y tres tipos de entidad; no detecta MISC ni otras categorias.
- La licencia del adaptador no esta declarada; el base es Apache-2.0 pero deben revisarse los terminos de Naamapadam y los derechos del texto subyacente antes de redistribuir.
- Uso sensible: el autor recomienda evaluacion independiente antes de desplegar, especialmente para nombres o decisiones sobre personas.
- Los intervalos de confianza publicados describen el muestreo del test con pesos fijos, no la variabilidad de reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes y un tamano reportado de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que el repo esta vacio en el momento de la consulta; verificar antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deva03/qwen2.5-0.5b-hindi-ner-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Revision base usada: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775
- Dataset Naamapadam Hindi: https://huggingface.co/datasets/ai4bharat/naamapadam/tree/9d4f21ac57d11ed4f9ea64854fdc9f5618e61acc
- Paper Naamapadam: https://arxiv.org/abs/2212.10168
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Documentacion PEFT sobre cuantizacion: https://huggingface.co/docs/peft/developer_guides/quantization
