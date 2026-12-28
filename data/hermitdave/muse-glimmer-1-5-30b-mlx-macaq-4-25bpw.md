# hermitdave/Muse-Glimmer-1.5-30B-MLX-MACaQ-4.25bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-MACaQ-4.25bpw es una compilacion cuantizada en MXFP4 de 4 bits del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario hermitdave (repositorio de la comunidad, no oficial) y lista para ejecutarse con la libreria MLX en hardware Apple Silicon. El artefacto es exclusivamente de texto: conserva la torre de texto (52 capas, tamano oculto 6656, vocabulario de 202.048 tokens) y elimina de forma deliberada el codificador de percepcion visual, por lo que no admite entrada de imagen ni video.

La compilacion parte de un checkpoint MXFP4 existente y aplica un pase de refinamiento local con error cuadratico medio (MSE) para reducir el error de cuantizacion, manteniendo el grupo de cuantizacion en 32 elementos y una asignacion nominal de 4,25 bits por peso. El resultado ocupa 14,80 GB en safetensors empaquetados, frente a los 19,55 GB de memoria activa de una copia alternativa en 4,51 bits, y alcanza 17,24 tokens/s de decodificacion en un Apple M3 Max de 64 GB.

Su relevancia ahora mismo es practica: permite desplegar un transformer denso de ~30B con ventana de contexto publicitada de 1M o mas en un portatil con memoria unificada, sin GPU dedicada, a costa de perdidas marginales frente a otras cuantizaciones de la misma familia. Publicado el 25 de diciembre de 2026 con licencia Apache-2.0 y muy poca traccion (175 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`muse_glimmer` / `MuseGlimmerForConditionalGeneration`), 52 capas, tamano oculto 6656 |
| Parametros totales | ~29,6B en el modelo base VLM (incluye ~1,8B del codificador de percepcion); recuento del repositorio sin verificar |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 1M+ anunciado para el modelo base |
| Tipos de cuantizacion | MXFP4 de 4 bits, tamano de grupo 32, refinamiento MSE; 4,25 bpw nominales |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados (14,80 GB / 13,80 GiB, 1.045 tensores), libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de unos 29,6B de parametros con un codificador de percepcion separado de ~1,8B. La torre de texto tiene 52 capas, dimension oculta 6656 y un vocabulario de 202.048 tokens. Esta compilacion descarta el codificador visual junto con su adaptador y su proyeccion: el repositorio no contiene tensores `vision_tower`, `vision_adapter` ni `vision_projection`, de modo que no es un checkpoint VLM completo y cualquier cargador que espere una arquitectura multimodal fallara por claves ausentes.

El proceso de cuantizacion parte de un checkpoint MXFP4 de la misma familia y aplica un pase de refinamiento local con MSE para disminuir el error de cuantizacion, sin reentrenar pesos: es compresion con perdida, no un fine-tune. El modelo empaquetado permanece empaquetado tanto en disco como en memoria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni la existencia de fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `pipeline_tag: text-generation`, `conversational`), con ventana de contexto anunciada de 1M o mas tokens en el modelo base.
- Clasificacion de opciones multiples y razonamiento de sentido comun (evaluado con ARC-Challenge, ARC-Easy, HellaSwag, WinoGrande) y conocimiento academico general (MMLU).
- Capacidades multilingues: no disponibles (no se declaran idiomas en la ficha).
- Entrada de imagen o video: no disponible en esta compilacion, por construccion.
- Soporte de tool calling, function calling, agentes o modos de razonamiento extendido: no disponible (no se documenta en la ficha).
- Decodificacion especulativa: compatible con borrador DFlash2 en el motor oMLX, aunque se midio una ganancia nula.

## Casos de uso

- Generacion de texto local en portatiles Apple Silicon: el modelo se carga con `mlx_lm.load` y funciona con el runtime de MLX en memoria unificada, alcanzando 17,24 tokens/s de decodificacion en un M3 Max de 64 GB, sin GPU dedicada ni dependencias de servidor remoto.
- Asistentes conversacionales en local con contexto muy largo: la ventana publicitada de 1M+ tokens permite mantener historiales extensos o analizar documentos completos sin estrategias de truncado agresivas, siempre que la memoria disponible soporte el coste de atencion.
- Procesamiento y resumen de documentacion tecnica offline: al caber en 14,80 GB de memoria activa, se puede ejecutar en entornos sin conectividad y con requisitos de privacidad estrictos, sin envio de datos a la nube.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica protocolo de medicion (WikiText-2 con 2048 tokens de contexto y 98 fragmentos) y resultados paredos por item, lo que permite usarlo como punto de referencia para investigar refinamiento MSE frente a cuantizacion por rondas.
- Prototipado de pipelines de MLX en macOS: sirve como sustituto de un modelo de 30B en BF16, que no cabe en un host de 64 GB de memoria unificada, para validar integraciones y cargas antes de pasar a infraestructura con GPU.
- Generacion de codigo o soporte de agentes: no disponible, ya que la ficha no documenta tool calling, ejecucion de codigo ni modo de razonamiento.

## Benchmarks y rendimiento

Calidad medida con WikiText-2 (contexto de 2048 tokens, 199.902 tokens puntuados en 98 fragmentos) y cinco tareas zero-shot con 400 ejemplos por tarea, prompts identicos, temperatura 0 y resultados paredos por item. No se ejecuto linea base en BF16, por lo que las cifras no son recuperacion relativa a BF16.

| Metrica | MACaQ refinado | RCO 4,51 texto | Diferencia RCO − MACaQ |
|---|---:|---:|---:|
| PPL (WikiText-2, 2048 ctx) | 6,8433 | 6,7781 | −0,0652 (−0,95%) |
| ARC-Challenge (400) | 0,5200 | 0,5525 | +3,25 pp |
| ARC-Easy (400) | 0,8250 | 0,8350 | +1,00 pp |
| HellaSwag (400) | 0,4900 | 0,4825 | −0,75 pp |
| WinoGrande (400) | 0,5525 | 0,5400 | −1,25 pp |
| MMLU (400) | 0,5125 | 0,5175 | +0,50 pp |
| Media de las cinco tareas | 0,5800 | 0,5855 | +0,55 pp |

Prueba de McNemar pareada sobre items discordantes (n=400 por tarea): la unica diferencia nominalmente significativa es ARC-Challenge (p=0,0192, 7 aciertos solo MACaQ frente a 20 solo RCO); con correccion de Bonferroni sobre cinco tareas queda en p=0,096 y no sobrevive. La prueba agrupada da p=0,4364, por lo que no hay diferencia de precision estadisticamente establecida entre ambas cuantizaciones a este tamano de muestra.

Rendimiento de decodificacion con `mlx_lm.generate` (128 tokens nuevos, segunda de dos ejecuciones, temperatura 0, Apple M3 Max de 64 GB):

| Modelo | Decodificacion | Memoria activa al cargar | Pico de memoria |
|---|---:|---:|---:|
| MACaQ refinado | 17,24 tok/s | 14,80 GB | 14,80 GB |
| Copia RCO 4,51 solo texto | 8,13 tok/s | 19,55 GB | 34,35 GB |

Decodificacion especulativa con DFlash2 en oMLX el 26 de diciembre de 2026, usando `Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit` (1,83 GB) como modelo borrador, tamano de bloque 8, verificacion adaptativa y capas objetivo 1/13/25/37/49, con 512 tokens generados y mediana de tres ejecuciones: 23,33 tok/s con DFlash desactivado frente a 23,32 tok/s con DFlash activado (−0,03%). La ganancia es nula; las cifras de oMLX no son directamente comparables con las de `mlx_lm`.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 14,80 GB activos al cargar, que coincide con el pico medido durante la prueba de velocidad; el modelo permanece empaquetado en memoria.
- Hardware de referencia medido: Apple M3 Max con 64 GB de memoria unificada. No hay mediciones en GPU dedicada (A100, H100, RTX 4090) porque el formato MLX no es el runtime objetivo de esas plataformas.
- Cabe en GPU de consumo: si, en terminos de huella (14,8 GB caben en tarjetas de 16 GB como la RTX 4080 o en una RTX 4090 de 24 GB), aunque para ejecutar MLX se necesita hardware Apple; en CUDA habria que reconvertir a otro formato.
- Opciones de despliegue: `mlx_lm` (carga de referencia), motor oMLX con soporte de decodificacion especulativa DFlash2. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,24 tok/s de decodificacion en `mlx_lm` y 23,33 tok/s en oMLX; no se publica latencia hasta el primer token.
- Requiere un cargador solo-texto: no enlazar procesador de imagen o video, o la carga fallara por claves de vision ausentes.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | MMLU (400) | Memoria activa | Licencia |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-MACaQ-4.25bpw | ~29,6B (base VLM) | MXFP4 4 bits + refinamiento MSE | 1M+ anunciado | 0,5125 | 14,80 GB | Apache-2.0 |
| Copia RCO 4,51 solo texto | ~29,6B (base VLM) | 4,51 bpw | 1M+ anunciado | 0,5175 | 19,55 GB | No disponible (derivada de Apache-2.0) |
| Muse-Glimmer-1.5-30B base en BF16 | ~29,6B (VLM completo) | BF16 | 1M+ anunciado | No disponible en esta fuente | No cabe en 64 GB | Apache-2.0 |
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | Modelo borrador auxiliar | 4 bits | No disponible | No aplica (borrador) | 1,83 GB | No disponible |

No hay datos disponibles de otros modelos de la misma categoria fuera de la familia Muse-Glimmer.

## Limitaciones y advertencias

- No es un fine-tune: es compresion con perdida; el refinamiento MSE no recupera la calidad del BF16 original.
- Solo texto: no admite imagen ni video, aunque el modelo base sea multimodal.
- No existe linea base de BF16 medida, por lo que la perplejidad y la precision absolutas no son comparables con el modelo sin cuantizar.
- WikiText-2 probablemente esta contaminado por el pretraining del modelo; la perplejidad de 6,8433 debe usarse solo como comparacion dentro de la familia.
- Las diferencias zero-shot frente a RCO 4,51 no son estadisticamente significativas tras correccion por comparaciones multiples.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la ficha; la ausencia de evaluaciones de seguridad es un caveat para produccion.
- Idiomas: no se declaran; no se recomienda asumir soporte de castellano sin validacion propia.
- Licencia Apache-2.0 permite uso comercial, pero es un artefacto de comunidad y no oficial; el repositorio solo registra 175 descargas y 0 likes, sin evidencia de validacion externa.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- Los numeros de `mlx_lm` y de oMLX provienen de arneses distintos y no son directamente comparables.
- La decodificacion especulativa con DFlash2 no aporta mejora medible en esta compilacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Muse-Glimmer-1.5-30B-MLX-MACaQ-4.25bpw
- Modelo base (referencia citada en la ficha): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador DFlash2 citado en las mediciones: `Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit` (sin URL disponible)
- Papers, blogs, repositorios y demos: no disponible
