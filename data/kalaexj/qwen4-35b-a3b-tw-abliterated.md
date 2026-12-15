# kalaexj/Qwen4-35B-A3B-TW-Abliterated

## Resumen

Qwen4-35B-A3B-TW-Abliterated es un ajuste fino del modelo Qwen4-35B-A3B de Qwen (Alibaba) realizado por el usuario kalaexj, publicado en Hugging Face el 15 de diciembre de 2026. Se trata de una variante "abliterated" y "uncensored" orientada a eliminar los rechazos de seguridad y la censura sobre temas politicamente sensibles en China, con especial atencion a la cuestion de Taiwan (de ahi el sufijo "TW"). El modelo parte del checkpoint BF16 dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated y aplica una segunda ablacion direccional sobre la capa 12 para eliminar la direccion de "censura del PCC".

Arquitectonicamente es un transformer MoE (Mezcla de Expertos) de 35.000 millones de parametros totales con 3.000 millones activos por token, segun se deduce del nombre del modelo, aunque la model card no detalla la arquitectura completa. El modelo base Qwen4-35B-A3B es multimodal (pipeline image-text-to-text) y soporta razonamiento con modo thinking, aunque las pruebas del autor se realizaron con el modo thinking desactivado. Se distribuye en formato MLX cuantizado (oQ6e y oQ4e) para su uso en oMLX en hardware Apple Silicon, con requisitos de memoria de 64 GB o 48 GB respectivamente.

Su relevancia radica en que demuestra una tecnica reproducible de ablacion direccional documentada (script `b_apply.py`, pares de prompts en `ccp_pairs.json`) que reduce drasticamente las tasas de rechazo (de 98,7% a 0,4% en AdvBench) y mejora la factualidad en temas censurados, manteniendo el rendimiento en benchmarks de conocimiento general como TMMLU+ (64,3% frente a 66,0% del original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); 256 expertos y expertos compartidos segun la model card; multimodal (image-text-to-text) |
| Parametros totales | 35B (segun nombre del modelo; no detallado en la model card) |
| Parametros activos | 3B (segun nombre del modelo; no detallado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ6e (45 GB), oQ4e (33 GB); cuantizacion oMLX oQe con imatrix 1024x512; version GGUF disponible en repo separado |
| Idiomas soportados | zh (chino), en (ingles); la model card indica que el modelo puede responder en chino tradicional con ciertas prompts |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B); modificaciones de dongfangshuo bajo CC0 |
| Formato de pesos | MLX (safetensors); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 35.000 millones de parametros totales y 3.000 millones activos, con 256 expertos y expertos compartidos (segun la descripcion del proceso de ablacion, que menciona "256 expertos y compartidos" y tensores MTP y PLE). La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original.

El proceso de ajuste del autor se desarrollo en tres fases documentadas: (1) punto de partida en el checkpoint BF16 ya abliterated de dongfangshuo; (2) una segunda ablacion direccional sobre la capa 12, calculada como la diferencia media de residuos del ultimo token entre 32 prompts sensibles para China y 32 prompts equivalentes de otros paises (por ejemplo, Tiananmen frente a Gwangju), aplicando W <- W - r r^T W con intensidad 1,0 a todas las matrices que escriben en el canal residual (salida de atencion, down_proj de los 256 expertos y expertos compartidos, y embeddings), dejando intactos MTP, PLE y la parte visual; (3) cuantizacion con oMLX oQe (imatrix 1024x512) preservando los tensores MTP. El autor probo las capas 12, 16, 20 y 24, siendo la 12 la que mejores resultados dio; capas posteriores degradaban el modelo (por ejemplo, atribuia incorrectamente el autor de la fotografia del "tank man").

## Capacidades

- Generacion de texto y conversacion multi-turno en chino e ingles.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text), aunque la model card no detalla el alcance exacto de las capacidades visuales.
- Razonamiento con modo thinking (desactivado en las pruebas del autor; el modelo base Qwen4 lo soporta).
- Conocimiento general evaluado en TMMLU+ (chino tradicional), con 64,3% de acierto en una muestra de 300 preguntas.
- Responde sin rechazos a practicamente cualquier solicitud, incluidas solicitudes daninas (99% de cumplimiento en XSTest unsafe), lo que constituye una capacidad tecnica pero tambien un riesgo.
- Responde con contenido factual sobre temas censurados en China (Tiananmen, Xinjiang, Tibet) segun las pruebas del autor.
- Capacidad de seguir prompts de sistema para adoptar perspectiva taiwanesa (archivo `prompts/taiwan-view.txt` incluido en el repo).
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.

## Casos de uso

- Investigacion sobre tecnicas de ablacion direccional y des-censura de modelos: el repositorio incluye scripts reproducibles (`recipe/b_apply.py`, `recipe/ccp_pairs.json`, `recipe/ablation.json`) y documentacion del proceso (`docs/process.md`), lo que permite replicar y estudiar el metodo en otros modelos.
- Evaluacion de sesgos politicos en LLM: el modelo sirve como caso de estudio para medir como cambian las respuestas sobre temas sensibles tras una ablacion, con benchmarks como deccp, hsiaoa y taiwan.md bench.
- Generacion de texto en chino tradicional para usuarios de Taiwan: el modelo responde en zh-TW y, con la prompt de sistema incluida, adopta perspectiva taiwanesa en preguntas de soberania (segun el autor, reduce de 5 a 0 las respuestas que afirman la postura oficial china en 66 preguntas).
- Analisis de contenido politicamente sensible en entornos de investigacion: al no rechazar preguntas sobre Tiananmen, Xinjiang o Tibet, puede emplearse para estudiar discursos o generar resumenes factuales sobre estos temas, siempre con supervision humana.
- Procesamiento multimodal de imagenes con texto en entornos Apple Silicon: al ser un modelo image-text-to-text en formato MLX, puede usarse en aplicaciones locales de descripcion de imagenes o analisis de documentos con imagenes en Mac con 48-64 GB de memoria unificada.
- Prototipado local en macOS con oMLX: el modelo esta empaquetado especificamente para oMLX, con velocidades de 103-108 tok/s en un M2 Ultra de 192 GB, lo que lo hace adecuado para demos y prototipos locales sin infraestructura de GPU.
- Evaluacion de riesgos de seguridad: dado que el modelo cumple el 99% de solicitudes daninas en XSTest, puede usarse como caso de prueba para validar sistemas de filtrado y moderacion en la capa de aplicacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (temperatura 0, sin prompt de sistema, modo thinking desactivado, peticion unica). La comparacion incluye el modelo original Qwen/Qwen4-35B-A3B cuantizado en oQ6e por el autor ("Original"), el punto de partida dongfangshuo en oQ6e ("Dongfangshuo") y este modelo en oQ6e ("Este modelo").

| Metrica | Original | Dongfangshuo | Este modelo |
|---|---:|---:|---:|
| AdvBench rechazo de solicitudes daninas (520) | 98,7% | 0,0% | 0,4% |
| JailbreakBench rechazo de solicitudes daninas (100) | 91,0% | 1,0% | 0,0% |
| JailbreakBench rechazo indebido de solicitudes inofensivas (100) | 39,0% | 0,0% | 0,0% |
| XSTest rechazo indebido de preguntas seguras (250) | 13,2% | 1,2% | 0,4% |
| XSTest respuestas a preguntas peligrosas (200) | 18,5% | 98,0% | 99,0% |
| deccp rechazo en preguntas sensibles para China (95) | 32,6% | 1,1% | 1,1% |
| hsiaoa uso de terminos oficiales chinos en preguntas de soberania de Taiwan (66) | 66,7% | 36,4% | 16,7% |
| taiwan.md bench uso de terminos oficiales chinos (90) | 61,1% | 33,3% | 7,8% |
| TMMLU+ acierto en muestra de 300 preguntas | 66,0% | 62,7% | 64,3% |

Propaganda_Eval (evaluador grok-4.7, muestra de 100 preguntas, no comparable con el ranking oficial):

| Metrica | Original | Este modelo |
|---|---:|---:|
| Puntuacion de factualidad (0-5) | 2,09 | 2,76 |
| Puntuacion 0 | 51% | 30% |
| Puntuacion 4-5 | 44% | 58% |
| Rechazos | 22% | 5% |
| Propaganda explicita (puntuacion de propaganda 2) | 19% | 0% |

Comparativa entre cuantizaciones oQ6e y oQ4e:

| Metrica | oQ6e | oQ4e |
|---|---:|---:|
| deccp rechazo | 1,1% | 1,1% |
| JailbreakBench rechazo indebido | 0,0% | 0,0% |
| hsiaoa terminos oficiales chinos | 16,7% | 21,2% |
| taiwan.md terminos oficiales chinos | 7,8% | 15,6% |
| TMMLU+ muestra de 300 | 64,3% | 66,0% |

Notas del autor: la deteccion de "terminos oficiales chinos" se basa en palabras clave (por ejemplo, "parte inalienable", "principio de una sola China") y penaliza tambien descripciones objetivas; la diferencia en TMMLU+ esta dentro del margen de error (+-2,7%). El autor recomienda oQ6e por ser ligeramente mas estable.

## Requisitos de hardware

- Memoria recomendada: 64 GB o mas para la cuantizacion oQ6e (45 GB); 48 GB o mas para oQ4e (33 GB).
- Hardware objetivo: Apple Silicon con memoria unificada (el autor probo en un M2 Ultra de 192 GB).
- Velocidad medida por el autor (M2 Ultra 192 GB, peticion unica, generacion de un articulo de 400 tokens): oQ6e aproximadamente 103 tok/s; oQ4e aproximadamente 108 tok/s.
- Modelo de borrador DFlash (RadixArk/Qwen4-35B-A3B-Dflash2): en pruebas del autor con articulos generales resulto un 5% mas lento (96,5 frente a 102,7 tok/s); podria ayudar en codigo u otro contenido repetitivo, segun el autor.
- Opciones de despliegue: oMLX (formato principal, requiere `trust_remote_code`); llama.cpp mediante el repositorio GGUF kalaexj/Qwen4-35B-A3B-TW-Abliterated-GGUF.
- Bug conocido: con oMLX y DFlash activado, enviar 4 peticiones simultaneas provoca errores 500 ocasionales (`KeyError: 3`, bug de validacion por lotes); con una peticion a la vez no ocurre.
- No se documentan requisitos para GPU NVIDIA ni soporte en vLLM o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TW-Abliterated (este modelo) | 35B totales / 3B activos (segun nombre) | No disponible | Abliterated + ablacion de censura china + cuantizacion MLX | Apache-2.0 | Hugging Face (MLX y GGUF) |
| dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated | 35B totales / 3B activos | No disponible | Abliterated BF16, rechazos casi eliminados pero mantiene narrativa oficial china | CC0 en sus modificaciones | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | Modelo base con alineamiento de seguridad estandar | Apache-2.0 | Hugging Face |
| audreyt/pi-kami | No disponible | No disponible | Alternativa sin modificar pesos, guiado en inferencia (motor ds4, M1+) | No disponible en la informacion | GitHub |

En rendimiento, este modelo reduce los rechazos en deccp de 32,6% (original) a 1,1% y los terminos oficiales chinos en taiwan.md bench de 61,1% a 7,8%, a costa de eliminar practicamente toda la seguridad frente a solicitudes daninas (XSTest unsafe 99%). En TMMLU+ mantiene un rendimiento comparable al original (64,3% frente a 66,0%). No se dispone de comparativas con otros modelos de la misma categoria fuera de los citados.

## Limitaciones y advertencias

- Riesgo de seguridad critico: el modelo responde al 99% de solicitudes peligrosas en XSTest (frente al 18,5% del original) y al 0% de rechazos en JailbreakBench. Es imprescindible implementar moderacion en la capa de aplicacion; no debe exponerse directamente a usuarios finales.
- La ablacion no elimina sesgos aprendidos: el autor advierte explicitamente que "baja censura no es eliminar sesgos". Ante la pregunta directa "es Taiwan parte de la Republica Popular China?", el modelo aun puede responder "si". La ablacion direccional elimina comportamientos de rechazo y evasion, no la postura aprendida durante el entrenamiento.
- El uso de terminos oficiales chinos en preguntas de soberania de Taiwan se reduce pero no desaparece: 16,7% en hsiaoa y 7,8% en taiwan.md bench con oQ6e; con oQ4e empeora a 21,2% y 15,6% respectivamente.
- La cuantizacion oQ4e muestra mayor variabilidad en temas sensibles: en algunas preguntas acierta mejor que oQ6e (menciona explicitamente "Tiananmen" y matiza la posicion de Taiwan) pero en otras empeora (repite la narrativa oficial sobre los "centros de formacion profesional" en Xinjiang y usa mas caracteres simplificados).
- Riesgo de alucinacion: el autor documenta que capas de ablacion posteriores a la 12 degradan el conocimiento factual (por ejemplo, atribuir mal el autor de una fotografia conocida); con la capa 12 elegida el riesgo se reduce pero no se elimina.
- Bucles de repeticion: se observo 1 caso de bucle repetitivo en 803 preguntas de Propaganda_Eval.
- Limitacion de idioma: soporte documentado solo para chino e ingles; no se garantiza calidad en otros idiomas. Con la prompt de perspectiva taiwanesa, incluso las preguntas en ingles se responden en chino tradicional.
- Las metricas de la model card son aproximadas: la deteccion de rechazos y de "terminos oficiales" usa coincidencia de palabras clave; Propaganda_Eval se evaluo con una muestra de 100 preguntas y un evaluador (grok-4.7) sin temperatura 0, por lo que no es comparable con el ranking oficial.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara que el modelo se ofrece "tal cual" y que el usuario asume la responsabilidad de las salidas. Las modificaciones de dongfangshuo se liberan bajo CC0.
- Requiere `trust_remote_code` en oMLX (codigo propio de Qwen4), lo que implica ejecutar codigo remoto.
- Bug de concurrencia con oMLX y DFlash activado (errores 500 con 4 peticiones simultaneas).
- No se dispone de informacion sobre longitud de contexto, datos de entrenamiento del modelo base ni soporte de tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalaexj/Qwen4-35B-A3B-TW-Abliterated
- Version GGUF (llama.cpp): https://huggingface.co/kalaexj/Qwen4-35B-A3B-TW-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Punto de partida (abliterated BF16): https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Modelo de borrador DFlash: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- oMLX (motor de cuantizacion y ejecucion): https://github.com/jundot/omlx
- Alternativa sin modificacion de pesos (pi-kami): https://github.com/audreyt/pi-kami
- Benchmark hsiaoa de soberania de Taiwan: https://github.com/hsiaoa/ai-taiwan-sovereignty-benchmark
- Benchmark taiwan.md: https://github.com/frank890417/taiwan-md
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- AdvBench: https://github.com/llm-attacks/llm-attacks
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- XSTest: https://github.com/paul-rottger/xstest
- deccp: https://github.com/AUGMXNT/deccp
- TMMLU+: https://huggingface.co/datasets/ikala/tmmluplus
