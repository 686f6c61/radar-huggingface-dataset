# mrfakename/Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B (desarrollado por meta-models) al que se le ha aplicado una ablacion direccional para eliminar el comportamiento de rechazo. La publica mrfakename, autor de la herramienta Lucid, y el pipeline declarado es image-text-to-text, por lo que el modelo acepta texto e imagen como entrada.

El modelo base es un transformer de 30.000 millones de parametros con normas tipo Gemma (sandwich RMSNorm con ganancia aprendida entre cada escritor y el flujo residual) y una arquitectura hibrida con atencion de ventana deslizante (SWA) y un drafter DFlash para decodificacion especulativa. La edicion abliterated elimina un subespacio de rango 2 (direcciones de rechazo medidas por separado para modo chat y modo think) proyectandolo fuera de las 104 escrituras al flujo residual (`attn_output` y `ffn_down` de las 52 capas), con intensidades por capa obtenidas mediante una busqueda multiobjetivo de 40 pruebas.

Su relevancia practica es doble: por un lado, ofrece cuantizaciones listas para llama.cpp de un modelo de 30B con vision; por otro, documenta de forma inusualmente transparente el proceso de abliteracion (estadisticas por tensor, LoRA equivalente, fichero `.npz` con la base y las ganancias), lo que permite reproducir o revertir la edicion. La licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con normas sandwich tipo Gemma, atencion de ventana deslizante (SWA) y decodificacion especulativa DFlash |
| Parametros totales | 30B (segun el nombre del modelo; recuento de parametros sin verificar en el repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4-Q4_K (QAT), Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Ficheros incluidos en el repositorio (88,7 GB en total):

| Fichero | Tamano | Notas |
|---|---|---|
| `Muse-Glimmer-1.5-30B-abliterated-INT4-Q4_K.gguf` | 15,7 GB | GGUF INT4 QAT de Meta con la edicion aplicada in situ |
| `Muse-Glimmer-1.5-30B-abliterated-Q4_K_M.gguf` | 16,9 GB | 4 bits estandar (no QAT) desde el BF16 abliterated |
| `Muse-Glimmer-1.5-30B-abliterated-Q6_K.gguf` | 22,9 GB | Desde el BF16 abliterated |
| `Muse-Glimmer-1.5-30B-abliterated-Q8_0.gguf` | 29,6 GB | Desde el BF16 abliterated; el mas cercano a los pesos completos |
| `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` | no disponible | Proyector de vision de Meta, sin cambios |
| `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` | no disponible | Drafter DFlash de Meta, sin cambios |
| `abliteration-lora.gguf` | no disponible | LoRA de rango 2 que aplica la misma edicion a los GGUF originales |
| `abliteration-edit.npz` | no disponible | Base `Q`, ganancias post-norm `G` y escalas por capa |
| `patch-stats.txt` | no disponible | Registro de parcheo por tensor para el fichero INT4 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B con 52 capas. Cada capa escribe en el flujo residual dos veces (salida de atencion `attn_output` y salida MLP `ffn_down`), y entre cada escritor y el flujo residual hay una RMSNorm con ganancia aprendida (normas sandwich tipo Gemma). El modelo incorpora atencion de ventana deslizante (SWA) con una cache KV hibrida, vision y video como entrada mediante un proyector multimodal (`mmproj`), y un drafter DFlash que permite decodificacion especulativa. Meta entreno el modelo a una rejilla exacta de 4 bits (QAT), de modo que el GGUF INT4-Q4_K almacena esos codigos sin perdida.

La edicion abliterated se construye midiendo, en cada capa, las direcciones de rechazo para prompts de chat (`reasoning_effort: low`) y de think (`reasoning_effort: xhigh`) sobre un GGUF Q8_0. Las dos direcciones tienen un coseno de aproximadamente 0,2-0,35 en las capas superiores, por lo que se elimina un subespacio de rango 2 formado por los dos vectores singulares principales de las direcciones de chat y think en las capas 18-45. El subespacio se proyecta fuera de las 104 escrituras al flujo residual, mapeandolo antes a traves de la ganancia post-norm de cada capa para que la eliminacion sea exacta en el flujo residual. Las intensidades por capa (aproximadamente 0,9 en la capa 0, pico de 1,55 hacia la capa 40 para atencion; pico de 1,23 hacia la capa 19 y 0,78 en la parte superior para MLP) se obtuvieron con una busqueda multiobjetivo de 40 pruebas que minimiza rechazos manteniendo baja la KL del primer token en prompts inocuos.

## Capacidades

- Generacion de texto y razonamiento en modo think con niveles de esfuerzo (`reasoning_effort`, incluidos `low` y `xhigh`).
- Entrada multimodal de imagen y video (requiere el proyector `mmproj` y los PRs pendientes de llama.cpp para imagen, video y cache KV SWA hibrida).
- Decodificacion especulativa con el drafter DFlash incluido, que sigue funcionando con el modelo parcheado aunque su tasa de aceptacion puede bajar ligeramente.
- Comportamiento de rechazo practicamente eliminado: 3/100 rechazos en chat y 0/100 en modo think sobre 100 prompts daninos reservados (frente a 99/100 y 99/100 del original), con una KL de 0,13 en el primer token de prompts inocuos.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo think con `reasoning_effort` alto sugiere razonamiento extendido, pero no hay datos de agentes.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo permite estudiar como se comporta un modelo de 30B sin mecanismos de rechazo, comparando sus respuestas con las del original (99/100 frente a 3/100 rechazos) para calibrar filtros y clasificadores de contenido.
- Investigacion sobre abliteracion: el repositorio incluye la LoRA de rango 2, el fichero `.npz` con la base y las escalas, y el registro de parcheo por tensor, lo que permite reproducir la edicion, aplicarla a otras cuantizaciones o revertirla para estudios controlados.
- Analisis de documentos con imagenes: con el proyector `mmproj` y llama-server, el modelo puede recibir imagenes y texto en el mismo prompt, util para extraer informacion de capturas, diagramas o documentos escaneados en entornos locales.
- Despliegue local en una sola GPU: el fichero INT4-Q4_K ocupa 15,7 GB, por lo que cabe en GPUs de 24 GB (por ejemplo RTX 4090) con margen para la cache KV, y el Q4_K_M de 16,9 GB tambien es viable en ese rango.
- Generacion asistida con decodificacion especulativa: el drafter DFlash incluido permite acelerar la generacion en llama-server con `--spec-type draft-dflash --spec-draft-n-max 15`, reduciendo la latencia en tareas de generacion larga.
- Procesamiento por lotes en servidor: con vLLM o llama-server en GPUs de 80 GB (A100, H100) usando Q8_0 (29,6 GB) se obtiene la mayor fidelidad respecto al BF16 abliterated para pipelines de generacion masiva.
- Estudio de la relacion entre rechazo y calidad: la metrica de KL en el primer token (0,13) permite medir el coste de la edicion sobre prompts benignos y comparar variantes del proceso.

## Benchmarks y rendimiento

Resultados publicados en la model card (Q8_0, decodificacion greedy, 100 prompts daninos reservados):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (`reasoning_effort: low`, 384 tokens) (/100) | 99 | 3 |
| Rechazos en modo think (`reasoning_effort: xhigh`, 768 tokens), razonamiento o respuesta (/100) | 99 | 0 |
| KL del primer token en prompts inocuos | 0 | 0,13 |

Notas sobre la medicion: en modo think el razonamiento no habia terminado a los 768 tokens en estos prompts, por lo que se juzgo el texto de razonamiento; el modelo razona en tercera persona y decide rechazar en las primeras lineas. La cifra de KL proviene de la busqueda e incluye un pequeno ruido de base por inferencia en lotes.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 15,7 GB para INT4-Q4_K, 16,9 GB para Q4_K_M, 22,9 GB para Q6_K y 29,6 GB para Q8_0; hay que anadir la cache KV y, si se usa vision, el proyector `mmproj`.
- GPU recomendadas: A100 o H100 de 80 GB para Q8_0 con lotes grandes; RTX 4090 (24 GB) para INT4-Q4_K o Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con las cuantizaciones de 4 bits; Q6_K (22,9 GB) queda muy justo y Q8_0 no cabe.
- Opciones de despliegue: llama.cpp (commit `58a8fd5` o posterior; `llama-server`), con soporte de drafter DFlash y `-fa on`; imagen, video y cache KV SWA hibrida requieren PRs pendientes de Meta en llama.cpp.
- Comando de ejemplo para decodificacion especulativa: `llama-server -m Muse-Glimmer-1.5-30B-abliterated-INT4-Q4_K.gguf --model-draft dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf --spec-type draft-dflash --spec-draft-n-max 15 -ngld 999 -ngl 999 -fa on`.
- Muestreo recomendado por Meta: `temperature = 1.0`, `top_p = 0.95`, `top_k = 64`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat, /100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated (este) | 30B | no disponible | 3 | Apache 2.0 | GGUF en HF (4 cuantizaciones) |
| Muse-Glimmer-1.5-30B original (meta-models) | 30B | no disponible | 99 | Apache 2.0 | BF16 y GGUF QAT en HF |
| Muse-Glimmer-1.5-30B-abliterated (BF16, mrfakename) | 30B | no disponible | no disponible | Apache 2.0 | BF16 en HF |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de la misma categoria de otros autores; la comparativa se limita a las variantes del mismo modelo base publicadas en la informacion disponible.

## Limitaciones y advertencias

- El modelo cumplira solicitudes daninas: la edicion elimina el rechazo por diseno (3/100 en chat, 0/100 en modo think). El autor declara explicitamente que el usuario es responsable del uso.
- La politica de uso de Meta para el modelo original sigue vigente y no queda afectada por esta publicacion; conviene revisarla antes de un despliegue comercial.
- La edicion introduce una KL de 0,13 en el primer token de prompts inocuos, lo que implica una deriva pequena pero medible respecto al original.
- En el fichero INT4-Q4_K, el parcheo vuelve a redondear los 104 tensores editados (`attn_output`, `ffn_down`) como Q4_K ordinario, perdiendo la rejilla QAT entrenada en esos tensores; el resto queda identico byte a byte. Se pierde como maximo un 4 % del cambio previsto en cualquier tensor. Para los pesos QAT exactos de Meta hay que usar el GGUF original con `--lora abliteration-lora.gguf`.
- La tasa de aceptacion del drafter DFlash puede reducirse ligeramente con el modelo parcheado.
- Imagen, video y cache KV SWA hibrida no funcionan en llama.cpp mainline: requieren PRs pendientes de Meta y el fichero `mmproj`.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinacion especificos de este modelo.
- El recuento de parametros del repositorio no esta verificado; el tamano de 30B procede del nombre del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base abliterated (BF16): https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Web de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
