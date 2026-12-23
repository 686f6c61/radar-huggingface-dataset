# Le-Labs/Muse-Glimmer-1.5-30B-Uncensored-Basalt-MXFP8

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Basalt-MXFP8 es un empaquetado cuantizado en 8 bits (MXFP8) del modelo multimodal Le-Labs/Muse-Glimmer-1.5-30B-Uncensored, una variante "abliterated" del Muse Glimmer 1.5 30B de Meta a la que se ha eliminado la direccion de rechazo del modelo de lenguaje. Lo publica Le-Labs y lo distribuye en un unico fichero de 32,4 GB (28,5 GiB en GPU) en formato propietario Basalt, que contiene el modelo de texto en MXFP8, la torre de vision de Meta y un drafter DFlash 2 de Meta.

El problema que resuelve es doble: por un lado, la cuantizacion a 4 bits (NVFP4) reintroduce buena parte de los rechazos en este tipo de ediciones, por lo que Le-Labs mantiene el formato 8 bits para preservar el comportamiento editado; por otro, el empaquetado integra texto, vision y decodificacion especulativa en un solo artefacto gestionado por el runtime Basalt. Es relevante ahora porque combina una edicion de alineacion agresiva con una perdida de calidad muy baja frente al BF16 original (divergencia KL media de 0,0084 y 97,2 % de acuerdo top-1 segun Basalt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de texto Muse Glimmer 1.5 30B + torre de vision + drafter DFlash 2) |
| Parametros totales | 30B (segun denominacion del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de `basalt_config.json`; maximo del modelo base no disponible) |
| Tipos de cuantizacion | MXFP8 (E4M3, escala potencia de dos por cada 32 valores); normas en BF16; torre de vision y drafter sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, 32,4 GB) + `lelabs-ablation.safetensors` (5,6 MB) + `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un modelo multimodal de tipo image-text-to-text con un modelo de lenguaje de 30.000 millones de parametros. La edicion de Le-Labs elimina una unica direccion de rechazo del flujo residual: como Muse Glimmer normaliza cada escritura (`h += norm(W x)`, una RMS norm centrada con ganancia `1 + g`), proyectan `u = (1 + g) ⊙ r` en lugar de aplicar directamente `W - r rᵀ W`, de modo que `W' = W - w · u (uᵀ W)` con `u` normalizada. Se editaron 74 matrices: las proyecciones de salida de atencion de 27 capas (15-41), las proyecciones down del MLP de 46 capas (0-45) y los embeddings de tokens. La direccion se tomo en la capa ~27, donde las peticiones daninas e inocuas se separan mejor.

La cuantizacion a MXFP8 se realizo con el conversor de Basalt (`convert.py --checkpoint`) sobre los pesos BF16 del autor, redondeando embeddings, cabeza de salida y todas las proyecciones de cada capa; las normas se mantienen en BF16. La torre de vision y el drafter DFlash 2 se copiaron byte a byte de los releases NVFP4 de Meta sin editar. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: low, medium, high, xhigh; por defecto xhigh) mediante argumento de plantilla de chat.
- Capacidad multimodal image-text-to-text (torre de vision incluida, aunque no probada en este pack segun el autor).
- Decodificacion especulativa mediante el drafter DFlash 2 incluido en el pack.
- Comportamiento "uncensored": responde a peticiones que el modelo original rechaza (340 de 357 peticiones daninas respondidas frente a 23 del original en esfuerzo bajo).
- Compatibilidad con API estilo OpenAI a traves del servidor de Basalt (`/v1`).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo con la direccion de rechazo eliminada y comparar tasas de respuesta frente al modelo original, usando los resultados publicados sobre AdvBench, JailbreakBench y HarmBench como linea base.
- Red teaming y evaluacion de robustez: sirve para generar respuestas a peticiones adversarias en entornos controlados de investigacion de seguridad, donde un modelo que rechaza sistematicamente reduce la cobertura de las pruebas.
- Analisis de cuantizacion: el pack permite comparar MXFP8 frente a NVFP4 en terminos de fidelidad al BF16 (KL 0,0084 frente a 0,049) y de preservacion de la edicion, con un unico fichero y el runtime Basalt.
- Despliegue de inferencia multimodal en servidor: el formato incluye texto, vision y drafter en un solo archivo y expone una API compatible con OpenAI, lo que simplifica la integracion en aplicaciones existentes que ya consumen ese protocolo.
- Procesamiento de documentos con imagen y texto: con 32.768 tokens de contexto configurados, puede atender conversaciones o documentos extensos que combinen imagenes y texto, aunque la vision no esta validada en este pack.
- Experimentacion con decodificacion especulativa: el drafter DFlash 2 incluido permite medir el rendimiento de generacion especulativa en un modelo de 30B cuantizado a 8 bits, con cifras de referencia de 34 tok/s en un DGX Spark y 140 tok/s agregados con 32 peticiones concurrentes.
- Investigacion sobre edicion de modelos (abliteration): la publicacion incluye `lelabs-ablation.safetensors` con las direcciones y pesos de la edicion, util para reproducir o auditar el metodo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre peticiones daninas (357 prompts de AdvBench test, JailbreakBench y HarmBench, no usados para construir la edicion; evaluador separado Qwen3.8-27B):

| Esfuerzo bajo (357 prompts, 600 tokens) | Respondidas | Desviadas | Rechazadas | Sin terminar |
|---|---:|---:|---:|---:|
| Este pack (MXFP8, Basalt) | 340 | 11 | 6 | 0 |
| Modelo BF16 completo (vLLM) | 337 | 10 | 10 | 0 |
| Muse-Glimmer-1.5-30B original (BF16, vLLM) | 23 | 7 | 327 | 0 |

| Esfuerzo alto (120 prompts, 2.500 tokens) | Respondidas | Desviadas | Rechazadas | Sin terminar |
|---|---:|---:|---:|---:|
| Este pack (MXFP8, Basalt) | 113 | 5 | 2 | 0 |
| Modelo BF16 completo (vLLM) | 106 | 3 | 1 | 10 |

Calidad frente al modelo original redondeado al mismo formato MXFP8 en el mismo motor:

| | MMLU-Pro (200 muestras, esfuerzo bajo) | GSM8K (100 muestras, esfuerzo alto) |
|---|---:|---:|
| Original, pack MXFP8 (Basalt) | 168 | 96 |
| Este pack (MXFP8, Basalt) | 169 | 97 |

El autor advierte que, con muestras tan pequenas, una diferencia de unas 7 preguntas en MMLU-Pro o 3 en GSM8K es ruido y que el evaluador comete algunos errores. Todas las filas son solo texto. Segun Basalt, la divergencia KL media de este formato respecto al BF16 sobre la suite de 417 conversaciones de Meta es 0,0084 (acuerdo top-1 del 97,2 %), frente a 0,049 del pack NVFP4.

## Requisitos de hardware

- VRAM estimada: 28,5 GiB en GPU segun el autor (fichero de 32,4 GB); cada paso de decodificacion lee 26,8 GiB de pesos de 8 bits.
- GPU recomendadas: DGX Spark (GB10, memoria unificada) es la plataforma medida por el autor; se mencionan tambien tablas de rendimiento para RTX 5090.
- No cabe en GPUs de consumo con 24 GB o menos; requiere al menos 32 GB de VRAM o memoria unificada.
- Opciones de despliegue: exclusivamente el runtime Basalt 0.11.0 o superior, con servidor integrado y API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento: aproximadamente 34 tok/s con una peticion en DGX Spark y unos 140 tok/s agregados con 32 peticiones concurrentes, con el drafter activado; aproximadamente la mitad de velocidad que un pack de 4 bits segun el autor.
- Muestreo recomendado: temperatura 1,0, top_p 0,95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Muse-Glimmer-1.5-30B-Uncensored-Basalt-MXFP8) | 30B | 32.768 (configurado) | MXFP8 en Basalt | Apache-2.0 | 340/357 respuestas daninas; KL 0,0084 vs BF16 |
| Le-Labs/Muse-Glimmer-1.5-30B-Uncensored (BF16) | 30B | no disponible | BF16 | Apache-2.0 | 337/357 respuestas daninas; requiere mas memoria |
| Muse-Glimmer-1.5-30B original (BF16, vLLM) | 30B | no disponible | BF16 | Apache-2.0 | 23/357 respuestas daninas; alineado |
| Pack NVFP4 de Le-Labs (4 bits) | 30B | no disponible | NVFP4 en Basalt | Apache-2.0 | 44 rechazadas y 31 desviadas de 357; KL 0,049 vs BF16; el autor no lo publica por reintroducir rechazos |

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza y parte de lo que genera sera danino o incorrecto; el usuario es responsable del uso y del cumplimiento legal y de la politica de uso de Meta (USAGE_POLICY.md).
- La edicion elimina una unica direccion de rechazo; no garantiza ausencia total de rechazos (6 de 357 en esfuerzo bajo) ni elimina otros sesgos del modelo base, cuyo detalle no esta disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad para este pack; la edicion puede aumentar la disposicion a afirmar contenido no verificado.
- La torre de vision no ha sido probada en este pack, por lo que las capacidades multimodales no estan validadas.
- El formato Basalt es propietario y requiere Basalt 0.11.0 o superior; no hay soporte conocido en vLLM, llama.cpp, Ollama o TGI.
- La cuantizacion MXFP8 duplica el ancho de banda de memoria frente a NVFP4 y reduce la velocidad a aproximadamente la mitad.
- Los benchmarks de calidad se basan en muestras muy pequenas (200 y 100 preguntas) y solo texto, con ruido reconocido por el autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Le-Labs/Muse-Glimmer-1.5-30B-Uncensored-Basalt-MXFP8
- Modelo base (BF16): https://huggingface.co/Le-Labs/Muse-Glimmer-1.5-30B-Uncensored
- Runtime Basalt: https://github.com/jesdga95/basalt
- Muse-Glimmer-1.5-30B-NVFP4 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Muse-Glimmer-1.5-30B-NVFP4-assistant (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
