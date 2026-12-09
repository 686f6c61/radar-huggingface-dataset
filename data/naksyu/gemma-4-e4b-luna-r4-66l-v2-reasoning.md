# naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning

## Resumen

Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning es un checkpoint fusionado (merged) de pesos completos publicado por el usuario naksyu sobre el modelo base google/gemma-4-E4B-it. El autor lo presenta como una variante "LUNA-R4" con configuracion `unrolled_66l`, es decir, un modelo con 66 capas ocultas y 42 capas con KV compartida a partir de la capa 24, lo que da un total de 11.789.442.336 parametros segun los tensores safetensors del repositorio. Se distribuye como modelo independiente listo para cargar con transformers, aunque tambien existe un repositorio separado con el adaptador LoRA ligero del que deriva.

El modelo introduce dos elementos propios respecto al Gemma-4-E4B-it original: por un lado, la arquitectura etiquetada como `luna-recursive`, con "depth scaling" y "block-recurrence", que sugiere un esquema de recurrencia por bloques para aumentar la profundidad efectiva sin multiplicar proporcionalmente los parametros; por otro, la inclusion de 14 tensores denominados `InklingMessageGate`, presumiblemente compuertas internas anadidas durante el ajuste. El autor documenta un proceso de fusion de 180 matrices LoRA en precision FP32 convertidas a BF16, con una verificacion de equivalencia frente al adaptador vivo que reporta un coseno de 0,9998069 y coincidencia top-1.

Su relevancia practica es limitada y muy especifica: se trata de un experimento de investigacion de un autor individual, con 582 descargas y ninguna valoracion, sin model card detallada sobre datos de entrenamiento, idiomas o licencia. Resulta interesante para quienes estudian tecnicas de escalado en profundidad, recurrencia por bloques o fusion de adaptadores, pero no constituye una opcion recomendable para produccion sin una evaluacion propia previa. La ausencia de benchmarks publicados y de informacion sobre licencia son factores criticos a tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma-4 con modificaciones `luna-recursive` (depth-scaling, block-recurrence); 66 capas ocultas, 42 capas con KV compartida desde la capa 24 |
| Parametros totales | 11.789.442.336 (11,79B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; GGUF mediante fork de llama.cpp (otros formatos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers, requiere `trust_remote_code=True`); GGUF via fork de llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y aplica una reconfiguracion estructural bautizada como `unrolled_66l`: se despliega el modelo hasta 66 capas ocultas, con 42 de ellas compartiendo claves y valores a partir de la capa 24 (`num_kv_shared_layers=42`, `first_kv_shared_layer=24`). Esta combinacion de profundidad ampliada y comparticion de KV encaja con las etiquetas `depth-scaling` y `block-recurrence`, que apuntan a un esquema de recurrencia por bloques para reutilizar computo entre capas. Sobre esta base se fusionaron 180 matrices LoRA (de FP32 a BF16) y se incorporaron 14 tensores `InklingMessageGate`, que actuan como compuertas internas del modelo.

El autor no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO. Lo unico verificable es la evolucion de la perdida de validacion durante el ajuste: parte de valores en torno a 0,820 en las tres particiones (p1, p2, p3) en el paso 0 y desciende hasta 0,539, 0,532 y 0,527 respectivamente, con una mejor perdida de validacion de 0,527546. La verificacion de equivalencia entre el modelo fusionado y el adaptador vivo reporta coseno 0,9998069, diferencia absoluta media de 0,109959 y coincidencia top-1, lo que indica que la fusion preserva el comportamiento del adaptador. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: hereda la capacidad de chat del Gemma-4-E4B-it, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento: la variante se etiqueta explicitamente como "Reasoning", aunque no se documenta un modo de pensamiento separado ni el uso de etiquetas think.
- Matematicas basicas: el ejemplo de la model card resuelve una suma simple (17 + 28), lo que confirma operacion aritmetica elemental, sin datos sobre rendimiento en tareas mas complejas.
- Multilingue: no se especifican idiomas soportados; la model card incluye texto en coreano e ingles, pero no se declara cobertura oficial.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre escalado en profundidad: el modelo permite estudiar como afecta pasar de la configuracion original de Gemma-4-E4B a 66 capas con KV compartida, comparando calidad y coste computacional frente al base. Es adecuado porque expone explicitamente la configuracion `unrolled_66l` y los tensores de compuerta.
- Experimentos de fusion de adaptadores: sirve como caso de referencia para validar tecnicas de merge de LoRA (180 matrices, FP32 a BF16) con metricas de equivalencia publicadas (coseno, diferencia media, top-1), util para quienes construyen pipelines de publicacion de adaptadores.
- Pruebas de recurrencia por bloques: la etiqueta `block-recurrence` y el esquema de capas compartidas permiten analizar el impacto de reutilizar estados entre bloques en tareas de generacion de texto.
- Prototipado de asistentes conversacionales en entornos controlados: con 11,79B de parametros en BF16 y despliegue via transformers, puede usarse para validar flujos de chat multi-turno antes de migrar a un modelo con licencia clara.
- Evaluacion comparativa de modelos derivados de Gemma: util como punto de comparacion en estudios que midan la degradacion o mejora introducida por reconfiguraciones estructurales frente al checkpoint original de Google.
- Inferencia local con GGUF: mediante el fork de llama.cpp que soporta la arquitectura `luna-recursive`, puede ejecutarse en equipos de gama alta para experimentar con cuantizaciones, siempre que se compile el fork especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la perdida de validacion del ajuste (mejor valor 0,527546) y las metricas de equivalencia de la fusion (coseno 0,9998069, diferencia absoluta media 0,109959, coincidencia top-1). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 23,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 32 GB de VRAM para contexto corto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin cuantizar; en consumer, RTX 4090 (24 GB) queda justo y probablemente requiera cuantizacion o descarga parcial.
- Cabe en consumer GPU: solo con cuantizacion (GGUF) y aun asi en tarjetas de 24 GB o superiores; en 16 GB no es viable sin reducir precision de forma agresiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map='auto'`; llama.cpp mediante el fork de 10kseason que soporta `luna-recursive` para archivos GGUF; vLLM, TGI y Ollama no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning | 11,79B | no disponible | no disponible | Hugging Face, transformers + fork llama.cpp | Variante experimental con 66 capas y KV compartida |
| google/gemma-4-E4B-it | no disponible en la informacion | no disponible | licencia Gemma (no confirmada en esta ficha) | Hugging Face, ecosistema amplio | Modelo base oficial del que deriva |
| naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA | adaptador | no disponible | no disponible | Hugging Face | Adaptador ligero del mismo autor, requiere el base |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, lo que impide su adopcion en produccion sin aclaracion previa del autor.
- Idiomas no declarados: se desconoce la cobertura linguistica real y el comportamiento fuera del ingles y el coreano.
- Sin benchmarks publicados: no existen datos objetivos de calidad en tareas estandar, por lo que cualquier evaluacion debe realizarse de forma independiente.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; sin evaluacion especifica no puede acotarse.
- Arquitectura no estandar: requiere `trust_remote_code=True` y, para GGUF, un fork especifico de llama.cpp, lo que limita la portabilidad y el soporte de herramientas como vLLM u Ollama.
- Proyecto individual con poca traccion: 582 descargas y 0 valoraciones en el momento de la consulta; no hay garantia de mantenimiento ni de soporte.
- Perdida de validacion de 0,527546 sin contexto: no es comparable con metricas de otros modelos y no permite inferir calidad final.
- Posibles sesgos heredados del modelo base Gemma-4, no documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning
- Repositorio del adaptador LoRA: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Fork de llama.cpp para arquitectura `luna-recursive`: https://github.com/10kseason/llama.cpp
