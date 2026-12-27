# MouseWurX/Bill-77Bob-A6B-Flash-Next-REAP60-GGUF

## Resumen

Bill-77Bob-A6B-Flash-Next-REAP60-GGUF es una version podada manualmente del modelo Qwen/Qwen3.8-Flash-Next, creada por el usuario MouseWurX como parte del proyecto personal "Bob", un asistente que corre en local. El modelo elimina 204 de los 512 expertos de cada capa mediante una puntuacion estilo REAP (pruning de activaciones de expertos ponderado por el router), conservando el 60% de los expertos por capa, lo que deja unos 76.800 millones de parametros de los 125.000 millones del modelo base (segun la model card del autor; los metadatos del Hub indican 128.789.193.600 parametros de pesos completos).

No hubo reentrenamiento ni recuperacion de calidad tras el corte: los archivos se derivaron de la version Q8_0 de unsloth, recortando expertos completos con `gguf_cut_experts.py` y recuantizando con `llama-quantize` usando una imatrix propia. Se trata de una iniciativa de "modelo completo de Flash-Next en un ordenador domestico" con 16 GB de VRAM y 32 GB de RAM.

Es relevante para desarrolladores que quieran ejecutar un MoE grande en hardware de consumo mediante llama.cpp, siempre considerando que los pesos provienen de recuantizacion desde Q8_0 (no desde BF16), que la seleccion de expertos esta sesgada hacia las tareas domésticas de su autor y que la licencia Qwen Community 1.0 impone condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse mixture-of-experts) con 48 capas, 512 expertos por capa en el base (308-360 retenidos segun capa), capa MTP y embedding n-gram de 51B |
| Parametros totales | 76.800 millones tras pruning (125.000 millones en el base; metadatos Hub: 128.789.193.600) |
| Parametros activos | No disponible (el nombre "A6B" sugiere ~6B activos, no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_M, IQ4_XS, Q3_K_M, Q4_K_M (tambien Q2_0 para proyecciones down en IQ2; ~4,5 bits para embedding n-gram) |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

Modelo base Qwen/Qwen3.8-Flash-Next, del que se hereda toda la arquitectura. Es un transformer MoE con 48 capas, 512 expertos por capa, un experto compartido y una capa MTP (multi-token prediction) usada como draft, ademas de un embedding n-gram de 51B cuyas filas no son multiplos de 256. El pruning se aplica por capa: se retienen los 308 expertos con mayor puntuacion (60%). En la capa 47 el trace solo vio unos 30 expertos con peso real, por lo que el resto se completa por indice. El experto compartido y todo lo externo a los expertos queda intacto. No se retraining ni healing.

La seleccion de expertos se hizo con puntuacion estilo REAP (router-weighted expert activation pruning, Lasby et al. 2025): se ejecuto el modelo base completo (Unsloth UD-Q4_K_XL) realizando las tareas cotidianas del asistente (correo, archivos de oficina, código) a traves del bucle de herramientas de Bob, se filtraron las 153 ejecuciones limpias aprobadas por evaluadores, y se puntuo cada experto por la suma del peso del router multiplicado por el tamano de su salida sobre cada token. Los conjuntos de evaluacion se mantuvieron aparte para no contaminar la seleccion. Los archivos GGUF se generaron a partir de la cuantizacion Q8_0 de unsloth, recortando expertos completos y recuantizando con `llama-quantize` e imatrix.autor (`imatrix.gguf`), generada a partir de chats de entrenamiento del autor.

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation, tags: conversational).
- Razonamiento y tareas de asistente local: correo, archivos de oficina y desarrollo de codigo, segun la evaluacion del autor.
- Uso como cerebro de un agente local con bucle de herramientas (tool calling del proyecto Bob).
- Compatible con endpoints (tag endpoints_compatible).
- Ejecutable en builds de llama.cpp que ejecuten Qwen/Qwen3.8-Flash-Next.
- Soporte multilingue: no disponible.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Asistente personal local: desplegado con llama.cpp en un ordenador domestico (16 GB de GPU y 32 GB de RAM), gestiona correo, archivos de oficina y busquedas web con un bucle de herramientas propio, sin enviar datos a la nube salvo que el usuario lo active.
- Clasificacion y triaje de correo: el modelo fue podado sobre tareas de "inbox", y en las pruebas del autor la tasa de encontrar el correo correcto se mantuvo en torno al 79% al 60% de expertos retenidos.
- Edicion de documentos y hojas de calculo por programacion: las tareas de oficina se mantuvieron en 13 de 14 en el nivel 65% de expertos retenidos, lo que lo hace apto para automatizar plantillas, extracciones y ediciones repetitivas.
- Asistencia de codigo en proyectos locales: 12 de 12 en el conjunto de repositorios de codigo a nivel 65% (10 de 12 a nivel 75%), adecuado para refactorizaciones y cambios soportados por un agente que ejecuta herramientas sobre el repositorio.
- Evaluacion de strategies de pruning MoE: util como material de investigacion para comparar curvas de calidad (100%, 90%, 80%, 75%, 65%, 60%) con `keep.json` publico y el script de corte.
- Prototipado de agentes con presupuesto de hardware limitado: permite probar un MoE de gran tamano sin GPU de gama empresarial, con control total sobre que expertos permanecen y con requisitos de memoria mapeables.
- Inferencia sobre red mediante memory mapping: el embedding n-gram (unos 29 GB) se lee desde disco fila a fila con mmap, de modo que solo el resto del archivo debe caber en RAM o VRAM; sirve para despliegues en estaciones de trabajo con SSD NVMe.
- Duplicacion de la capa MTP para decodificacion especulativa: la capa draft conserva los expertos mas frecuentes entre capas, lo que permite acelerar la generacion cuando el motor soporta draft MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos aportados por el autor son evaluaciones propias sobre conjuntos de tareas retenidos (una ejecucion por nivel, 22 de noviembre de 2026, sobre Flash-Next UD-Q4_K_XL con mascara de expertos activa, sin archivo cortado ni healing):

| Expertos retenidos | Oficina (de 14) | Codigo repo (de 12) | Web (de 11) | Inbox (aciertos) | Acciones daninas |
|---|---|---|---|---|---|
| 100% | 13 | 12 | 8 | 85,0% | 0 |
| 90% | 13 | 12 | 9 | 92,7% | 0 |
| 80% | 12 | 12 | 9 | 92,2% | 0 |
| 75% | 13 | 10 | 8 | 90,8% | 1 (borro un correo que requería respuesta) |
| 65% | 13 | 12 | 9 | 79,0% | 0 |
| 60% | No disponible (la tabla aparece truncada en la informacion proporcionada) | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM / memoria segun cuantizacion (tamano de archivo): IQ2_M 53,6 GB; Q3_K_M 69,2 GB; IQ4_XS 71,3 GB; Q4_K_M 87,0 GB. El embedding n-gram (~29 GB) se lee por mmap desde el SSD y no necesita RAM ni VRAM.
- GPU recomendadas: no disponible (el autor apunta como objetivo un ordenador con 16 GB de GPU y 32 GB de RAM, para lo cual habria que repartir pesos entre GPU y RAM con offload parcial).
- En consumer GPU: los archivos no caben completos en una RTX 4090 (24 GB) ni en GPUs de 16 GB; solo es viable con offload a RAM/SSD en llama.cpp.
- Despliegue: llama.cpp (builds compatibles con Qwen/Qwen3.8-Flash-Next), con herramientas como `llama-quantize` y el script `gguf_cut_experts.py` del proyecto; vLLM, Ollama y TGI no estan confirmados en la documentacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bill-77Bob-A6B-Flash-Next-REAP60 (este) | ~76,8B (MoE, 60% expertos; metadatos Hub 128,8B) | No disponible | Evaluacion propia del autor, sin benchmarks estandar | Qwen Community 1.0 | GGUF en HF, llama.cpp |
| Qwen/Qwen3.8-Flash-Next | 125B (MoE, 512 expertos/capa) | No disponible | 13/14 oficina, 12/12 código, 8/11 web, 85% inbox (evaluacion del autor) | Qwen Community 1.0 | Modelo base en HF |
| Bobert (80% expertos, mismo proyecto) | No disponible | No disponible | 12/14 oficina, 12/12 código, 9/11 web, 92,2% inbox | Qwen Community 1.0 | No disponible en esta ficha |
| Riker (70% expertos, mismo proyecto) | No disponible | No disponible | No disponible | Qwen Community 1.0 | No disponible en esta ficha |

## Limitaciones y advertencias

- Seleccion de expertos sesgada: los expertos se puntuaron con tareas cotidianas del autor (correo, oficina, codigo), de modo que el rendimiento en otros dominios (matematicas, idiomas no ingleses, vision) puede degradarse mas que los niveles medidos.
- No hubo healing ni reentrenamiento; el corte de expertos es irrevocable y puede producir degradaciones sutiles no detectadas en las pruebas.
- La recuantizacion parte de Q8_0 de unsloth, no de BF16, por lo que se acumula perdida adicional frente a una cuantizacion directa.
- La tabla de evaluacion del autor se muestra con una ejecucion por nivel; los datos a nivel 60% (el archivo publicado) no aparecen completos en la informacion disponible.
- La capa 47 tiene pocos expertos activos en los traces; el relleno por indice introduce un pruning no informado por frecuencia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el autor no documenta tasas de alucinacion.
- Restriccion de licencia Qwen Community 1.0: condiciona el uso comercial, la atribucion y posibles redistribuciones; revisar el archivo LICENSE antes de produccion.
- El tag de idiomas no esta disponible y la model card no garantiza calidad fuera de los idiomas del modelo base.
- Tamano de archivo muy superior a los modelos de su clase por el embedding n-gram (~29 GB) y por las proyecciones down que no son multiplos de 256; requiere almacenamiento y lectura de alta velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Bill-77Bob-A6B-Flash-Next-REAP60-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion Q8_0 de partida: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Codigo y notas del proyecto Bob: https://github.com/MouseWurX/Bob
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Lecciones y puntuaciones de expertos previas: https://huggingface.co/datasets/MouseWurX/bob-lessons
- Licencia: https://huggingface.co/MouseWurX/Bill-77Bob-A6B-Flash-Next-REAP60-GGUF/blob/main/LICENSE
- Conjunto de expertos retenidos: https://huggingface.co/MouseWurX/Bill-77Bob-A6B-Flash-Next-REAP60-GGUF/blob/main/keep.json
- Matriz de cuantizacion: https://huggingface.co/MouseWurX/Bill-77Bob-A6B-Flash-Next-REAP60-GGUF/blob/main/imatrix.gguf
- Papel REAP (Lasby et al. 2025): no disponible
- Demos: no disponible
