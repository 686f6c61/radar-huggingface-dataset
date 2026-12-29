# Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom

## Resumen

Qwen3.5-9B Vision + DFlash2 (Q4_K_M) en formato HRX Loom Bundle es un paquete de inferencia publicado por Kawlyn para GPUs AMD de consumo (RDNA3 y RDNA4). Incluye tres componentes empaquetados: el modelo base Qwen/Qwen3.5-9B en cuantizacion Q4_K_M (7,48 GB), un drafter DFlash2 de profundidad 3 para decodificacion especulativa y un proyector de vision en F16. Con 1.470.621.184 parametros de pesos declarados en los metadatos del Hub, la ficha describe un modelo hibrido de 9B orientado a cargas multimodales ligeras.

La relevancia de este bundle es de sistema mas que de arquitectura: apunta al stack Lemonade y a la libreria HRX Loom v0.3.0, con resultados declarados por el autor de hasta 219,6 tok/s en decodificacion de codigo sobre una Radeon RX 9070 XT de 16 GB, frente a 80,7 tok/s con ROCm y 89,4 tok/s con Vulkan en los mismos pesos base. El autor afirma paridad de tokens en modo greedy frente al modelo sin drafter, es decir, que la decodificacion especulativa no altera la salida.

El bundle esta orientado a despliegue local en equipos con GPU AMD y no a entrenamiento. Su techo de contexto practico es de unos 22,5K tokens segun el autor, lo que lo situa como una opcion de inferencia local de baja friccion mas que como un modelo de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Gated DeltaNet (modelo base Qwen3.5-9B) + drafter DFlash2 de profundidad 3 + proyector de vision F16 |
| Parametros totales | 9B segun el nombre del modelo; 1.470.621.184 parametros de pesos en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | ~22,5K tokens con DFlash2 (limite de epocas agrupadas de Loom); preset `chat` de 16K con rows=4 |
| Tipos de cuantizacion | Q4_K_M (pesos base); proyector de vision en F16; drafter DFlash2 incluido |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como HRX Loom Bundle (libreria `hrx-loom`, repo de 7,5 GB) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3.5-9B, se describe como hibrido Gated DeltaNet, una familia de capas recurrentes de estado lineal combinadas con atencion, etiquetada en los tags como `hybrid` y `gated-deltanet`. El bundle anade dos piezas: un drafter DFlash2 que genera borradores de hasta 3 tokens que el modelo principal verifica, y un proyector multimodal en F16 que convierte el modelo base en un modelo de vision. Todo ello va compilado para Loom v0.3.0 con objetivos `@rdna4` y `@rdna3`.

La model card no aporta datos de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o etapas de aprendizaje por refuerzo. Tampoco se detalla la arquitectura interna del proyector de vision ni el mecanismo exacto de fusión de las representaciones visuales. La innovacion que el autor destaca es de inferencia: la incorporacion de decodificacion especulativa DFlash2 a un modelo hibrido multimodal ya cuantizado a Q4_K_M, con ganancias declaradas del 45% en 9070 XT, 20% en Legion Go Z1E y 60% en iGPU 780M respecto a un gemelo sin drafter.

## Capacidades

- Generacion de texto e instrucciones (el autor reporta 10/10 en IFEval).
- Vision multimodal: procesa imagenes mediante el proyector F16 incluido; el autor reporta 6/6 en pruebas de compuerta de vision en 9070 XT, 780M y Z1E.
- Codigo: el autor mide 219,6 tok/s en decodificacion sobre prompts de codigo, aunque no se ha publicado puntuacion en HumanEval en la informacion disponible.
- Salida estructurada y tool calling: el autor reporta 8/8 en JSON/Tools.
- Razonamiento multi-paso: con etiquetas think internas; el autor declara 0 fugas de razonamiento en sus pruebas.
- Multiagente y concurrencia: N=4 con 245 tok/s agregados declarados.
- Recovery de contexto: 6/6 en mini-NIAH.
- Idiomas soportados: no disponible en la informacion suministrada.

## Casos de uso

- Asistente de codigo local en estacion de trabajo AMD: el bundle se carga con `lemonade pull` y sostiene 219,6 tok/s en decodificacion de codigo sobre una RX 9070 XT de 16 GB, lo que reduce la espera percibida en integracion ciclica de sugerencias y autocompletado.
- Analisis de capturas de pantalla y documentos escaneados: el proyector F16 permite pasar imagenes al modelo y generar descripciones o transcripciones; las seis pruebas de compuerta de vision reportadas sugieren comportamiento estable en tareas de percepcion basica.
- Extraccion estructurada de informacion: con 8/8 en JSON/Tools, es adecuado para convertir texto libre o imagenes de formularios en objetos JSON validados por esquema en pipelines de ETL.
- Copiloto de instrucciones con formato estricto: el 10/10 en IFEval permite usar el modelo como generador de respuestas con plantillas y restricciones de longitud o formato en backends internos.
- Recuperacion en ventana corta con documento adjunto: la ventana de 16K (preset `chat`) y el 6/6 en mini-NIAH cubren busqueda y resumen sobre documentos moderados, con la limitacion de no acercarse a contextos de 64K.
- Servidor local concurrente para un equipo pequeno: la concurrencia N=4 con 245 tok/s agregados sobre una unica GPU permite atender varias sesiones de chat o agentes de forma simultanea con presupuesto de VRAM acotado (7,48 GB en disco).
- Demostraciones offline en portatiles con iGPU AMD: el autor reporta ganancias del 60% en el 780M y del 20% en el Legion Go Z1E frente al modelo sin drafter, lo que hace viable inferencia en equipos sin GPU dedicada de 16 GB.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente en la informacion disponible):

| Prueba | RX 9070 XT (16 GB) | ROCm b12973 | Vulkan b12973 |
|---|---|---|---|
| Decodificacion en codigo (tok/s) | 219,6 | 80,7 | 89,4 |
| Decodificacion en ensayo (tok/s) | 154,2 | 76,8 | 87,9 |
| Prefill 1K (tok/s) | 5.721 | no disponible | no disponible |

| Prueba de calidad | Resultado declarado |
|---|---|
| JSON/Tools | 8/8 |
| IFEval | 10/10 |
| Fugas de razonamiento | 0 |
| mini-NIAH | 6/6 |
| Compuerta de vision (9070 XT, 780M, Z1E) | 6/6 |

| Prueba de concurrencia | Resultado declarado |
|---|---|
| N=4, throughput agregado | 245 tok/s |

No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 7,48 GB en Q4_K_M; con el proyector F16 y los buffers de contexto de 16K, encaja con holgura en tarjetas de 16 GB.
- Tarjetas recomendadas: AMD Radeon RX 9070 XT (16 GB, `gfx1201`) verificada por el autor; GPUs RDNA3 y RDNA4 en general.
- iGPUs: Radeon 780M y Legion Go Z1E funcionan segun el autor, con ganancias de entre el 20% y el 60% por la decodificacion especulativa.
- Equipos de 8 GB: el bundle con DFlash2 no entra; el autor recomienda el gemelo sin drafter.
- Limitacion de contexto: el drafter exige epocas agrupadas y Loom capa el contexto a unos 22,5K; el preset `chat` de 16K con rows=4 es el recomendado, y la definicion a 64K falla en el registro.
- Despliegue: stack HRX Loom v0.3.0 con `loom-serve` y Lemonade (`lemonade pull Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom`). El autor menciona compatibilidad con endpoints (`endpoints_compatible`), pero no detalla la API.
- Latencia y throughput: 5.721 tok/s de prefill en 1K y hasta 219,6 tok/s de decodificacion en 9070 XT; no se reportan latencias extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B Vision + DFlash2 Q4_K_M (Loom) | 9B (1.470.621.184 pesos) | ~22,5K (16K preset `chat`) | 219,6 tok/s codigo en 9070 XT | Apache 2.0 | Hugging Face, via Lemonade/Loom |
| Qwen3.5-9B (base GGUF, misma fuente) | 9B | Segun definicion en Loom | 80,7 tok/s ROCm, 89,4 tok/s Vulkan en 9070 XT | Apache 2.0 | Hugging Face |
| Qwen3.5-9B Vision sin drafter (gemelo) | 9B | Segun definicion | Entre 20% y 60% menos throughput segun equipo | Apache 2.0 | Hugging Face |
| Otras alternativas multimodales de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa queda restringida a las variantes del mismo paquete: no se identifican en la informacion suministrada modelos multimodales de tamano comparable con datos de rendimiento cruzados.

## Limitaciones y advertencias

- Techo de contexto practico: con DFlash2, Loom capa el contexto a ~22,5K y una definicion de 64K no llega a registrarse; esto lo invalida para tareas de contexto largo.
- Paridad greedy declarada por el autor, no verificada de forma independiente; cabe esperar divergencias si se usa muestreo con temperatura alta o penalizaciones.
- Sin datos de entrenamiento publicados: no se conocen la composicion del dataset, el volumen de tokens, ni si hubo filtrado de sesgos; el riesgo de alucinacion no esta acotado por informacion cuantitativa.
- Idiomas soportados sin documentar en esta ficha; el reparto lingüistico del modelo base Qwen3.5-9B deberia consultarse en su model card original antes de desplegar en produccion multilingue.
- Incompatibilidad con GPUs de 8 GB cuando se usa DFlash2; el autor exige el gemelo sin drafter, con la consiguiente perdida de throughput.
- Dependencia de un stack especifico: libreria `hrx-loom`, `loom-serve` y Lemonade; no se reporta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial con las condiciones habituales de atribucion y aviso de modificaciones; no se especifican restricciones adicionales para el proyector de vision ni para el drafter.
- Cifras de rendimiento proceden de una unica fuente y de una RTX/GPU concreta; las cifras de la flota (780M, Z1E) son porcentajes relativos sin valores absolutos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe de rendimiento interactivo citado por el autor: https://lemoncream.paniclab.org/
