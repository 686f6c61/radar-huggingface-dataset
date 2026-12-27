# alea-institute/alea-qwen35-431m-foundations

## Resumen
ALEA Qwen 3.5 431M Foundations es un modelo base de tipo mezcla de expertos (MoE) desarrollado por alea-institute, entrenado desde cero y publicado de forma experimental en Hugging Face. Pese a su nombre, no deriva del linaje Qwen de Alibaba: la model card indica explicitamente que se trata de un modelo de investigacion entrenado con un calendario local propio de ALEA Foundations. Tiene 430.965.344 parametros repartidos en ocho capas, con anchura de 1.280, 16 expertos enrutados por capa, dos expertos activos por token y una rama compartida.

El modelo se encuentra en pleno entrenamiento: el primer checkpoint de pesos publicarse estaba previsto para la actualizacion 10.000, y la publicacion actual es un modelo base sin instrucciones ni entrenamiento de chat. El autor advierte de que hay que esperar salidas incorrectas o repetitivas. Su relevancia es academica y de investigacion en arquitecturas MoE de grano fino con tokenizador y calendario de datos propios, no de uso productivo inmediato. El contexto de entrenamiento es de 2.048 posiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE): 8 capas, anchura 1.280, 16 expertos enrutados por capa, 2 expertos activos por token y rama compartida |
| Parametros totales | 430.965.344 |
| Parametros activos | no disponible (dos expertos enrutados por token y rama compartida, sin cifra explicita) |
| Longitud de contexto | 2.048 posiciones durante el entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos de Transformers en el repositorio; interoperable con safetensors, sin confirmacion explicita |

Datos adicionales de entrenamiento:

| Parametro | Valor |
|---|---|
| Tokenizador | ALEA SW64K, con embeddings no atados (untied) |
| Token de inicio | ID 0; cada registro de entrenamiento comienza con el |
| Token de fin | No se entreno token de fin en el limite de registro |
| Por actualizacion | 80 secuencias de 2.048 posiciones (163.840 tokens) |
| Optimizador | AdamW, learning rate pico 0,0003 |
| Libreria recomendada | Transformers 5.27.1 |
| Etiquetas de checkpoint | `step-N` cada 10.000 actualizaciones y la actualizacion final |
| Manifiesto SHA-256 | a1ae87ce26e9ae9fc475efa3a2039e0d3081881dec3bb0c38d4a8359d9c8f6b4 |
| Visit tape SHA-256 | b2be30a5445a2ffec5933c5ff571d45e51c1a910f0d467a5caad875aa2f1a398 |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE disperso de grano fino con ocho capas de anchura 1.280. Cada capa contiene 16 expertos enrutados, de los que se seleccionan dos por token, acompanados de una rama compartida que se calcula siempre. El modelo emplea el tokenizador propio ALEA SW64K y embeddings no atados. La rama compartida y los expertos activos implican que el coste de inferencia por token es inferior al que sugeriria el total de 430.965.344 parametros, aunque la model card no aporta el reparto exacto entre expertos y rama compartida.

El entrenamiento se realiza sobre el calendario corregido local de ALEA Foundations, que el autor indica que puede diferir del conjunto de datos publico por defecto. Cada actualizacion procesa 80 secuencias de 2.048 posiciones con AdamW y un learning rate pico de 0,0003. No consta que hubiera RLHF, DPO ni instrucciones. El estado del optimizador y las entradas de evaluacion se excluyen de las publicaciones. Los pesos publicados deben cargarse con Transformers 5.27.1; como cada registro empieza con el token ID 0 y no se entreno token de fin, la generacion tiene que acotarse explicitamente en longitud.

## Capacidades
- Generacion de texto autoregresiva como modelo base (completion), sin modo chat.
- Aprendizaje y reproduccion de patrones lingueisticos y de formato del corpus SW64K; capacidades de razonamiento, codigo o matematicas no verificadas en la informacion disponible.
- Enrutado MoE que activa dos de 16 expertos por token, con rama compartida siempre activa.
- Tokens de control: token de inicio con ID 0 y ausencia de token de fin entrenado.
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento.
- Capacidades multilingues y lista de idiomas: no disponible.

## Casos de uso
- Continuacion de texto en investigacion: evaluar como aprende un MoE de grano fino con tokenizador propio SW64K y embeddings no atados en una ventana de 2.048 tokens.
- Estudio de enrutado de expertos y balanceo: analizar la distribucion de activaciones entre los 16 expertos por capa y el efecto de la rama compartida sobre la perplejidad.
- Pruebas de reproducibilidad de entrenamiento: verificar hashes de manifiesto y visit tape y comparar checkpoints `step-N` a intervalos de 10.000 actualizaciones para medir curvas de escalado dentro del propio modelo.
- Benchmark de tokenizadores: comparar la eficiencia y la taxonomia de tokens del tokenizador SW64K frente a tokenizadores BPE alternativos con el mismo backbone.
- Base para experimentos de post-entrenamiento: al ser un modelo base, sirve como punto de partida para probar SFT, DPO o instruccion en un modelo de 431M con contexto corto.
- Estudio de eficiencia de inferencia MoE: medir vertices de latencia y memoria al comparar dos expertos activos de 16 frente a modelos densos de parametros equivalentes, carga en Transformers 5.27.1.
- Pruebas de generacion acotada: evaluar el comportamiento del modelo cuando se le impone un limite de longitud explicito, dado que no dispone de token de fin entrenado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: no disponible de forma oficial. Con 430.965.344 parametros, en fp16 (2 bytes) los pesos ocupan aproximadamente 0,86 GB; en bf16, lo mismo. En int8 o int4 el peso teorico baja a unos 0,43 GB y 0,22 GB respectivamente, mas las overhad de KV cache para 2.048 tokens y estado de enrutado.
- GPU recomendadas: no hay recomendaciones del autor; por tamano es asequible en GPUs consumer como RTX 3090, RTX 4090, RTX 5080 o tarjetas de 12-16 GB en fp16/bf16; GPU de datacenter (A100, H100, L40S) sobran ampliamente. La memoria real de la implementacion no esta confirmada.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4-8 GB libres en bf16 segun la implementacion.
- Opciones de despliegue: la via documentada es Transformers 5.27.1, obligatorio por version; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otro servidor, y no hay conversiones GGUF publicadas.
- Latencia y throughput: no disponible.
- Nota de generacion: hay que fijar explicitamente `max_new_tokens` porque no existe token de fin entrenado.

## Comparativa con modelos similares
No se dispone de datos de benchmarks del modelo ni cifras comparables publicas para alternativas de misma categoria en la informacion proporcionada. La comparacion cuantitativa es, por tanto, no disponible. A modo de referencia de categoria se pueden senalar otros MoE pequenos open source (como OLMoE-1B-7B de AI2 o Mixtral-8x7B de Mistral), pero sin resultados del modelo ALEA no es posible establecer una comparativa rigurosa.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Botas | Estado |
|---|---|---|---|---|---|---|
| ALEA Qwen 3.5 431M Foundations | 430.965.344 | no disponible | 2.048 | no disponible | si (experimental) | checkpoint intermedio, sin chat |
| Alternativas MoE pequenas | no disponible para comparar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo inacabado en proceso de entrenamiento: el primer lanzamiento de pesos estaba previsto para la actualizacion 10.000. Las salidas pueden ser incorrectas o repetitivas.
- Sin entrenamiento de chat ni instrucciones: no responde a prompt conversacionales de forma fiable.
- Sin token de fin entrenado: la generacion debe limitarse explicitamente en longitud.
- Contexto de entrenamiento corto (2.048 posiciones): no esta garantizado un comportamiento correcto fuera de esa ventana.
- Sin datos de licencia: no se puede asumir uso comercial ni redistribucion; hay que contactar con el autor o revisar el repositorio antes de usarlo en produccion.
- Idiomas no declarados: no hay evidencia de soporte multilingue.
- Riesgo de sesgo y alucinacion: heredado del corpus de entrenamiento no documentado publicamente; sin evaluaciones ni filtros.
- Calendario de datos local corregido que puede diferir del conjunto publico por defecto: la reproducibilidad depende de los hashes indicados.
- Requiere Transformers 5.27.1 y el tokenizador del checkpoint; versiones antiguas pueden fallar al cargar.
- Tags experimentales y de investigacion: no apto para produccion sin evaluacion propia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/alea-institute/alea-qwen35-431m-foundations
- Los resultados de la busqueda web no contienen enlaces relacionados con este modelo; los enlaces sobre "Alea" hallados (aleaoffice.com, mathalea.fr, aleaonline.com) pertenecen a entidades distintas y no se incluyen.
