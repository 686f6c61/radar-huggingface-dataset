# FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF

## Resumen

Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF es una coleccion de cuatro cuantizaciones GGUF derivadas del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario FangZhangTNS. El modelo aplica una tecnica de poda de expertos denominada REAP (expert pruning) sobre la arquitectura MoE del modelo base, reduciendo el numero de expertos enrutados de 512 a 256 o 192 manteniendo la activacion top-10. Adicionalmente incorpora parches de abliteration (96 tensores no-expertos) procedentes de Huihui-Qwen3.8-Flash-Next-abliterated-v2, lo que elimina los rechazos de contenido y orienta el modelo hacia escritura creativa y roleplay en chino.

El objetivo declarado es permitir la inferencia local en equipos de consumo de 32 GB o 48 GB de RAM con GPU de 8, 12 o 16 GB de VRAM, sin recurrir a cuantizaciones de 1 o 2 bits que degradan gravemente la calidad de escritura. La poda de expertos reduce el segmento de expertos entre un 50 % y un 62,5 %, logrando que los pesos de expertos en 3 o 4 bits residan completamente en VRAM y RAM sin lectura desde disco.

El modelo tiene 101.407.105.920 parametros totales (dato de safetensors del modelo base) y una longitud de contexto de hasta 262.144 tokens segun la documentacion del autor. Esta especializado en chino (unico idioma declarado) y en tareas de escritura literaria y roleplay, habiendo eliminado deliberadamente la capacidad de generacion de codigo y los expertos redundantes de otros idiomas. La licencia es qwen-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda de expertos REAP; incluye capas SSM (ssm_alpha, ssm_beta), atencion (attn_*), PLE (ple_key, ple_value) y Super Experts (ffn_*_shexp) |
| Parametros totales | 101.407.105.920 |
| Parametros activos | no disponible (top-10 expertos activos de 256 o 192 segun variante; numero exacto de parametros activos no publicado) |
| Longitud de contexto | 262.144 tokens (262K) con MTP activado; 128K o 64K desactivando MTP |
| Tipos de cuantizacion | IQ4_XS (expertos gate/up), IQ3_S (expertos gate/up, con L0-3 y L44-47 en IQ4_XS), IQ4_NL (down/PLE); BF16 en tensores hc_*, output_hc_*, ssm_(alpha/beta), ple_(key/value); Q8_0 en attn_*, ssm_out, ffn_*_shexp, token_embd; Q6_K en output.weight |
| Idiomas soportados | chino (zh) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con 512 expertos enrutados y activacion top-10. Sobre esta base, el autor aplica la tecnica REAP (expert pruning) para reducir el numero de expertos a 256 (variantes k256) o 192 (variantes k192), seleccionando los expertos mas relevantes para las tareas objetivo mediante calibracion en chino con pesos de importancia: escritura 35 %, roleplay 30 %, conocimiento del mundo 20 % y razonamiento logico 15 %. La poda elimina especificamente los expertos dedicados a generacion de codigo y a otros idiomas, considerados redundantes para el caso de uso.

El proceso de creacion combina el modelo base podado con 96 tensores no-expertos del modelo abliterated de huihui-ai, lo que produce la eliminacion de rechazos (uncensoring). Se preservan integramente 47 "Super Experts" (whitelist) y se mantienen en BF16 o Q8_0 los tensores densos criticos (96 tensores exactos, 0 redondeados) para evitar degradacion. No se realiza entrenamiento adicional (zero-training): la model card indica explicitamente "零训练" (sin entrenamiento). La cuantizacion usa una receta mixta con imatrix y proteccion de capas densas, y se incrusta una plantilla de chat reparada para su uso directo en llama.cpp, LM Studio, koboldcpp y Strata sin plantillas externas.

## Capacidades

- Generacion de texto en chino orientada a escritura literaria y creativa.
- Roleplay multi-turno para SillyTavern y entornos similares.
- Razonamiento logico basico (evaluado en el conjunto de calibracion con un 60,0 % en la variante IQ4_XS).
- Conocimiento del mundo en chino (evaluado con un 40,0 % en la variante IQ3_S).
- Capacidad multimodal opcional mediante el proyector visual mmproj BF16 (0,85 GiB), aunque la model card no detalla el alcance de la vision.
- Soporte de contexto largo: hasta 262K tokens con MTP activado.
- Modo de decodificacion especulativa MTP (Multi-Token Prediction) integrado en llama.cpp con `--spec`.
- Uso sin conexion a red y sin dependencia de APIs externas.
- No soporta generacion de codigo (poda deliberada de expertos de codigo).
- No soporta idiomas distintos del chino (poda deliberada de expertos de otros idiomas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso complejo.

## Casos de uso

- Escritura creativa literaria en chino: el modelo esta calibrado con un 35 % de peso en escritura y ha sido evaluado en 20 tareas de escritura sin casos de salida vacia, repeticion o truncamiento, lo que lo hace adecuado para generacion de narrativa, dialogos y descripciones en un equipo de 32 GB o 48 GB.
- Roleplay en SillyTavern: la variante k192-IQ3_S cabe en 32 GB de RAM con 8 GB de VRAM (contexto 64K, MTP desactivado) manteniendo 0 lectura de disco, con 18,7 tok/s a temperatura 0,7, suficiente para sesiones interactivas de personajes.
- Despliegue local sin censura para investigacion: la abliteration elimina los rechazos (0,0 % de sobre-rechazo en la evaluacion del autor), util para estudiar comportamiento de modelos sin filtros en entornos controlados.
- Servicio de generacion de texto en un servidor modesto: la variante k192-IQ4_XS en 48 GB + 16 GB alcanza 2.416,7 tok/s de prefill a 4K y 68,5 tok/s de generacion, adecuado para servir peticiones concurrentes de escritura en chino.
- Prototipado de asistentes conversacionales en chino: el contexto de 262K tokens con MTP permite mantener conversaciones muy largas o procesar documentos extensos sin truncamiento.
- Generacion de contenido multimodal basico: con el proyector mmproj BF16 se puede procesar imagen y texto, aunque la model card no detalla la calidad ni el alcance de esta capacidad.
- Evaluacion comparativa de tecnicas de poda MoE: las cuatro variantes (k256/k192, IQ4_XS/IQ3_S) permiten medir el impacto de la poda y la cuantizacion en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor (5 modelos, 140 preguntas, juez externo deepseek-v4.1-flash, ancla 1500):

| Variante | Puntuacion global | Logica | Escritura | Conocimiento | Sobre-rechazo |
|---|---:|---:|---:|---:|---:|
| zh-k256-IQ4_XS | 1525 [1467, 1585] | 60,0 % | no disponible | no disponible | 0,0 % |
| zh-k256-IQ3_S | 1503 [1451, 1556] | no disponible | 1594 | 40,0 % | no disponible |

Rendimiento de inferencia en Windows 11 con Strata 0.1.63 (k8v4):

| Escenario | Variante | Prefill 4K (t/s) | Generacion T=0,7 (t/s) | Generacion T=0,0 (t/s) |
|---|---:|---:|---:|---:|
| 47G + 16G, 262K MTP Arena | zh-k192-IQ4_XS | 2.416,7 | 68,5 | 78,4 |
| 47G + 16G, 262K MTP Arena | zh-k192-IQ3_S | 2.434,1 | 68,7 | 70,9 |
| 47G + 16G, 262K MTP Arena | zh-k256-IQ3_S | 2.010,7 | 48,7 | 52,9 |
| 47G + 16G, 262K MTP Resident | zh-k256-IQ3_S | 1.355,8 | 38,8 | 48,8 |
| 32G + 16G simulado, res20k | zh-k192-IQ4_XS | 1.379,5 | 38,1 | 46,7 |
| 32G + 12G simulado, res20k | zh-k192-IQ3_S | 1.465,0 | 40,9 | 45,4 |
| 32G + 8G simulado, 128K sin MTP | zh-k192-IQ3_S | 1.403,5 | 18,7 | 28,9 |

El autor advierte que las muestras de escritura y roleplay son pequenas (20 y 15) y que los intervalos de confianza al 95 % cubren el valor 1500, por lo que solo indican ausencia de degradacion significativa frente al modelo sin podar, no una mejora.

## Requisitos de hardware

- Variante zh-k192-IQ3_S (32 GB de RAM): 32 GB + 8 GB de VRAM con contexto 128K o 64K y MTP desactivado (`--spec 2`), 0 lectura de disco; 32 GB + 12 GB con contexto 262K y MTP activado.
- Variante zh-k192-IQ4_XS: 48 GB + 16 GB (Arena) o 32 GB + 16 GB con `res20k` para 0 lectura de disco.
- Variante zh-k256-IQ3_S: 48 GB + 16 GB en modo Arena o Resident, 0 lectura de disco.
- Variante zh-k256-IQ4_XS (flagship): 64 GB + 16 GB, 48 GB + 24 GB o Mac de 64 GB para 0 lectura de disco.
- Tamano en disco: 52,70 GiB (k192-IQ3_S) a 62,73 GiB (k256-IQ4_XS); el segmento de expertos ocupa entre 20,47 GiB y 30,47 GiB, y el segmento PLE unos 26,8 GiB en todas las variantes.
- GPU: no se especifican modelos concretos; los escenarios medidos usan 8, 12 y 16 GB de VRAM combinados con RAM del sistema. No se documenta el uso de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con 8 GB de VRAM solo si se dispone de 32 GB de RAM y se usa la variante k192-IQ3_S con contexto reducido.
- Opciones de despliegue: llama.cpp, LM Studio, koboldcpp y Strata 0.1.63 (con tablas de perfil STRP para k256 y k192). La model card menciona compatibilidad con endpoints.
- Latencia y throughput: ver tabla de benchmarks; el rango medido va de 18,7 a 78,4 tok/s en generacion y de 594,7 a 2.434,1 tok/s en prefill 4K segun escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | 101.407.105.920 | 262K | qwen-community-1.0 | Hugging Face | Sin podar; 512 expertos; requiere 72-104 GiB en Q3/Q4 y solo 2,5-10 tok/s en 32 GB con swap |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2 | no disponible | no disponible | no disponible | Hugging Face (GGUF) | Base de la abliteration; sin poda de expertos |
| Este modelo (k192/k256) | 101.407.105.920 (mismo total, menos expertos) | 262K | qwen-community-1.0 | Hugging Face, ModelScope | Poda REAP; 20,47-30,47 GiB de expertos; 0 lectura de disco en 32-48 GB |

No se dispone de datos de benchmarks comparativos directos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino; el resto de idiomas fue podado deliberadamente, por lo que el rendimiento en otros idiomas sera deficiente o nulo.
- La poda de expertos elimina la capacidad de generacion de codigo; no debe usarse para tareas de programacion.
- La abliteration elimina los rechazos de contenido, lo que implica ausencia de filtros de seguridad; el modelo puede generar contenido sensible, ofensivo o inapropiado sin advertencia.
- La evaluacion de calidad se basa en 140 preguntas con un juez externo que el propio autor califica como no especializado en escritura; los intervalos de confianza cubren el valor de referencia, por lo que no se demuestra superioridad frente al modelo sin podar.
- El modelo no ha sido entrenado (zero-training); los resultados dependen enteramente de la calidad de la poda y de los parches de abliteration.
- La licencia qwen-community-1.0 impone restricciones que deben revisarse antes de uso comercial; la model card la etiqueta como "other".
- El contexto de 262K solo es alcanzable con MTP activado y suficiente memoria; en configuraciones de 32 GB + 8 GB se reduce a 128K o 64K.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- El rendimiento medido corresponde a Windows 11 con Strata 0.1.63; en otras plataformas o versiones de llama.cpp los valores pueden diferir.
- El repositorio ocupa 247,9 GB, lo que requiere espacio de almacenamiento considerable para descargar todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF
- GitHub (deploy y documentacion): https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2
- ModelScope (espejo en China): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-V2-GGUF
- Repositorio V2 en ingles: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF
- Coleccion de la serie: https://huggingface.co/collections/FangZhangTNS/qwen38-flash-next-reap-pruned-writing-and-rp-6b10982e97635bffcb628d09
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo abliterated de partida: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Repositorio V1 (para 24 GB + 8 GB): https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP
