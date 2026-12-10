# FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF

## Resumen

Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF es una coleccion de cuantizaciones GGUF derivadas de Qwen/Qwen3.8-Flash-Next, un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado originalmente por Alibaba Qwen. Esta version, publicada por el usuario FangZhangTNS, aplica una tecnica de poda de expertos sin entrenamiento adicional (REAP, con "super-expertos" seleccionados) sobre la variante abliterated de huihui-ai, y elimina deliberadamente los expertos especializados en codigo y en idiomas distintos del ingles para concentrar la capacidad en escritura creativa y roleplay en ingles.

El modelo conserva los 101.407.105.920 parametros totales del modelo base (unos 101,4 mil millones), pero reduce el numero de expertos enrutados de 512 a 256 o 192 segun el tier, manteniendo el top-10 de expertos activos por token. El objetivo declarado es permitir inferencia local con cuantizaciones de 3 y 4 bits sin desbordamiento a disco en equipos de consumo con 32-48 GB de RAM, un escenario en el que el modelo sin podar requiere 64 GB o mas y rinde a 2,5-10 tok/s por intercambio de expertos desde SSD.

La relevancia actual del modelo es doble: por un lado demuestra que la poda de expertos por dominios (REAP) puede mantener paridad estadistica con el modelo completo en tareas de escritura y roleplay, y por otro ofrece una ruta practica para ejecutar un MoE de 101B en hardware de consumo. La licencia es qwen-community-1.0, con implicaciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen3.8-Flash-Next, con capas densas protegidas en BF16 y expertos enrutados podados por REAP |
| Parametros totales | 101.407.105.920 (101,4 mil millones) |
| Parametros activos | top-10 expertos enrutados por token (sin cambio respecto al modelo base de 512 expertos) |
| Longitud de contexto | hasta 262K tokens con MTP en el tier en-k192-IQ3_S; 128K/64K sin MTP en configuraciones de 32G+8G; contexto nativo no especificado de forma explicita |
| Tipos de cuantizacion | IQ4_XS, IQ3_S (expertos), Q8_0 (attention, ssm_out, ffn_shexp, token_embd), Q6_K (output.weight), BF16 (capas densas hc_*, output_hc_*, ssm_alpha/beta, ple_key/value), IQ4_NL (down/PLE) |
| Idiomas soportados | en (solo ingles; los expertos no ingleses fueron podados) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision opcional mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un transformer MoE con 512 expertos enrutados y top-10 activos. Sobre esa base, el autor aplica REAP (expert pruning) sin entrenamiento adicional: selecciona un subconjunto de expertos "super-expertos" y elimina el resto, reduciendo el numero de expertos enrutados a 256 (tiers k256) o 192 (tiers k192), es decir, una reduccion del 50% al 62,5%. La seleccion se calibra exclusivamente con corpus en ingles con una mezcla declarada de Writing 35%, RP 30%, Knowledge 20% y Logic 15%. Se preservan integramente las capas densas en BF16/Q8_0 (96 tensores exactos, 0 redondeados) y se incluyen 35 super-expertos en ingles en lista blanca.

Sobre la base podada se aplica el parche abliterated de huihui-ai (96 tensores no-expertos), que elimina la direccion de rechazo del modelo. El resultado se empaqueta en GGUF con una plantilla de chat fija embebida en los metadatos (se elimina la etiqueta de generacion), de modo que no hace falta pasar un fichero de plantilla a llama.cpp, LM Studio, koboldcpp o Strata. No se documenta en la informacion disponible un proceso de RLHF o DPO adicional sobre esta variante; el autor describe el pipeline como "zero-training" en lo que respecta a la poda.

## Capacidades

- Generacion de texto en ingles orientada a escritura creativa y roleplay, con calibracion especifica para estos dominios.
- Razonamiento y conocimiento general en ingles, con rendimiento declarado de Knowledge 16,7% y Logic 88,0% en el tier en-k256-IQ4_XS.
- Roleplay multi-turno con plantilla de chat embebida, pensado para SillyTavern, LM Studio, koboldcpp y llama.cpp.
- Capacidad multimodal opcional mediante el proyector de vision mmproj-Qwen3.8-Flash-Next-BF16.gguf (0,85 GiB).
- Modo "abliterated": se elimina el comportamiento de rechazo, lo que produce una tasa declarada de 0,0% de sobre-rechazo en las pruebas del autor.
- Soporte de contexto largo: hasta 262K tokens con MTP en el tier en-k192-IQ3_S, y 128K/64K sin MTP en configuraciones de 32G+8G.
- Perfiles de residencia de expertos (STRP) para el runtime Strata, que permiten fijar que expertos residen en VRAM y cuales en RAM.
- No soporta de forma fiable generacion de codigo: los expertos de codigo fueron podados deliberadamente.
- No soporta idiomas distintos del ingles de forma fiable: los expertos no ingleses fueron podados.

## Casos de uso

- Roleplay local en SillyTavern: el modelo esta calibrado para RP en ingles (peso del 30% en la mezcla de calibracion) y su plantilla de chat embebida evita configuracion adicional; con el tier en-k192-IQ3_S cabe en 32G+12G con contexto de 262K y MTP.
- Escritura creativa asistida: el tier en-k256-IQ3_S obtiene Writing 1560 en la evaluacion ciega del autor, por lo que es adecuado para generar ficcion, dialogos y narrativa larga en ingles con contexto extendido.
- Generacion de personajes y dialogos para videojuegos: la ventana de contexto de hasta 262K permite mantener fichas de personaje, trasfondo e historial de interacciones en un unico prompt sin truncar.
- Prototipado de asistentes conversacionales sin censura: la variante abliterated reduce los rechazos, util para investigar comportamiento conversacional en dominios sensibles siempre que se respeten los limites legales y eticos.
- Inferencia local en estaciones de trabajo de consumo: con 32-48 GB de RAM y una GPU de 8-16 GB, los tiers k192 y k256 permiten 0 lecturas de ficheros de expertos y velocidades de 48,7-78,4 tok/s en decodificacion, adecuadas para uso interactivo.
- Evaluacion de tecnicas de poda de expertos: el modelo sirve como referencia reproducible para estudiar el impacto de REAP en calidad, con tiers comparables (k192 vs k256) y perfiles STRP incluidos.
- Despliegue multimodal ligero: con el proyector mmproj en BF16 (0,85 GiB) se puede anadir comprension de imagenes sobre la misma base de texto, util para tareas de descripcion de imagenes en ingles.

## Benchmarks y rendimiento

Los datos de la model card provienen de una evaluacion ciega del propio autor (140 preguntas, juez deepseek-v4.1-flash) y deben interpretarse con cautela. La comparacion se hace contra el modelo sin podar de la misma linea (base_huihui512_iq4xs = 1500).

| Modelo / tier | Puntuacion global | IC 95% | Writing | EQ-Bench | RP | Knowledge | Logic | Sobre-rechazo |
|---|---|---|---|---|---|---|---|---|
| base_huihui512_iq4xs (sin podar) | 1500 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| en-k256-IQ3_S | 1508 | [1446, 1566] | 1560 | 76,7 | 8,95 | no disponible | no disponible | 0,0% |
| en-k256-IQ4_XS | 1492 | [1440, 1541] | no disponible | no disponible | no disponible | 16,7% | 88,0% | no disponible |

El autor indica que ambos tiers k256 solapan con el intervalo de confianza del modelo sin podar, lo que sugiere paridad estadistica y no superioridad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier y del perfil STRP; el segmento de expertos ocupa entre 20,47 GiB (k192-IQ3_S) y 30,47 GiB (k256-IQ4_XS), y el segmento PLE entre 26,82 y 26,84 GiB.
- Tamanos de fichero: 62,73 GiB (k256-IQ4_XS), 59,55 GiB (k256-IQ3_S), 55,08 GiB (k192-IQ4_XS), 52,70 GiB (k192-IQ3_S).
- Tiers de hardware declarados para 0 desbordamiento: 64G+16G o 48G+24G para k256-IQ4_XS; 48G+16G para k256-IQ3_S; 48G+16G o 32G+16G para k192-IQ4_XS; 32G+12G (262K+MTP) o 32G+8G (128K/64K sin MTP) para k192-IQ3_S.
- GPU recomendadas: no se especifican modelos concretos; el autor cita configuraciones de 8-24 GB de VRAM combinadas con 32-64 GB de RAM del sistema.
- Cabe en GPU de consumo: si, con 8-16 GB de VRAM y suficiente RAM del sistema; no esta pensado para equipos con solo 24 GB de RAM.
- Opciones de despliegue: llama.cpp, LM Studio, koboldcpp, Strata (runtime del autor, con perfiles STRP) y endpoints compatibles.
- Rendimiento declarado (Windows 11 + Strata 0.1.63, k8v4): 48,7-78,4 tok/s en decodificacion, 2.011-2.434 tok/s en prefill de 4K, con 0 lecturas de ficheros de expertos en los tiers compatibles.
- El modelo sin podar equivalente requiere 64 GB o mas de RAM para operar sin desbordamiento, o rinde a 2,5-10 tok/s con intercambio desde SSD en portatiles de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2 (este) | 101,4B totales, 256 o 192 expertos enrutados | hasta 262K con MTP | qwen-community-1.0 | GGUF en Hugging Face | Podado por dominio, solo ingles, abliterated |
| Qwen/Qwen3.8-Flash-Next (base) | 101,4B totales, 512 expertos enrutados | no disponible | qwen-community-1.0 | safetensors y GGUF | Modelo completo, requiere 64 GB+ de RAM para 0 desbordamiento |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2 | 101,4B totales, 512 expertos enrutados | no disponible | no disponible | GGUF | Variante abliterated sin poda; sirve de base a este modelo |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles: los expertos no ingleses fueron podados deliberadamente, por lo que el rendimiento en otros idiomas no esta garantizado.
- No es adecuado para generacion de codigo: los expertos de codigo fueron eliminados en la poda.
- No esta pensado para equipos con 24 GB de RAM; el autor lo indica explicitamente.
- La variante abliterated elimina el comportamiento de rechazo, lo que puede producir contenido inapropiado o danino sin filtros; requiere supervision humana en produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; el Knowledge declarado es del 16,7% en el tier k256-IQ4_XS, un valor bajo que sugiere cautela en tareas de conocimiento.
- Los benchmarks proceden de una evaluacion ciega del propio autor con muestras pequenas (20 preguntas de Writing y 15 de RP) y un juez automatico, por lo que los intervalos de confianza indican paridad, no superioridad.
- Licencia qwen-community-1.0: conviene revisar las restricciones de uso comercial antes de desplegar el modelo en productos.
- La plantilla de chat embebida elimina la etiqueta de generacion; si se necesita ese comportamiento hay que aportar una plantilla propia.
- El modelo depende de la tecnica de poda REAP y de la calibracion del autor; no hay garantia de que el comportamiento se mantenga fuera de los dominios de escritura y roleplay.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF
- Repositorio GitHub y guia de despliegue: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2
- Espejo en ModelScope: https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-EN-Writing-RP-V2-GGUF
- Version en chino (ZH): https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF
- Coleccion completa de la serie: https://huggingface.co/collections/FangZhangTNS/qwen38-flash-next-reap-pruned-writing-and-rp-6b10982e97635bffcb628d09
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
