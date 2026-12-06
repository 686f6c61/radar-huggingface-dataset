# Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.5bpw es una cuantizacion de precision mixta del modelo Qwen4-35B-A3B del equipo Qwen, publicada por Mia-AiLab. Se trata de una version comprimida a 3,50 bits por peso (bpw) en las proyecciones de expertos enrutados, disenada especificamente para que el modelo completo, incluyendo la torre de vision y el modulo MTP, quepa en una GPU de 24 GB de VRAM con margen para cache KV. El checkpoint original en BF16 necesitaria del orden de 60 GB de pesos en GPU; esta cuantizacion reduce los pesos residentes en GPU a 17,87 GB (16,64 GiB).

El modelo base es un transformer de tipo mezcla de expertos (MoE) con vision, etiquetado por el autor como `qwen4_moe` y con pipeline `image-text-to-text`, lo que implica capacidades multimodales de entrada imagen y texto. El checkpoint safetensors declara 29.924.951.571 parametros totales, aunque el nombre comercial del modelo base es 35B-A3B, lo que sugiere un modelo MoE con aproximadamente 3B de parametros activos por token. La cuantizacion emplea el formato EXL3 (codebook `mcg`, `out_scales=always`) del ecosistema exllamav3.

La relevancia de esta ficha es practica: demuestra que un modelo multimodal MoE de esta escala puede desplegarse en hardware de consumo de gama alta (RTX 4090 de 24 GB) con una degradacion medida frente a BF16 muy contenida (KL global de 0,01987 y top-1 del 95,97% sobre 128.266 tokens de evaluacion en 11 dominios). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (`qwen4_moe`), incluye atencion lineal (`linear_attn`), atencion completa (`self_attn`), indice QSA, expertos compartidos, hyper-connections y modulo MTP |
| Parametros totales | 29.924.951.571 (segun safetensors); nombre comercial del base: 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,50 bpw en expertos enrutados; 8 bpw en capas densas, `lm_head`, shared expert y hyper-connections; BF16 exacto en torre de vision, routers, norms y conv1d; MTP a 3,3,3 bpw enrutado + 8 bpw denso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 128.641 tensores en 14 shards, 59,85 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas MoE principales que contienen 30.720 proyecciones enrutadas, combinando atencion lineal y atencion completa, un indice QSA, expertos compartidos y hyper-connections. Incluye una torre de vision (campo `model.visual.*`) y un modulo de prediccion multi-token (MTP) para decodificacion especulativa. La cuantizacion EXL3 aplica una asignacion de bits guiada por sensibilidad: 30 capas a patron 3,3,4 y 10 capas a 4,4,4, sin ningun fallback a mayor precision, lo que indica que el esquema se ajusto capa por capa.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. La innovacion destacable de esta publicacion es el propio esquema de cuantizacion: mantiene en BF16 byte-exacto las partes sensibles (vision, routers, normas), usa 8 bpw "lossless" en capas densas y comprime agresivamente solo los expertos enrutados, que concentran el grueso de los parametros. Ademas, el autor desplaza a RAM de host dos componentes: `embed_tokens` (1,02 GB) y una tabla n-gram PLE de capa 1 (40,96 GB en 128 shards), lo que explica que el checkpoint en disco (59,85 GB) sea mucho mayor que los pesos residentes en GPU.

## Capacidades

- Generacion de texto conversacional multi-turno, con variantes evaluadas de chat corto y chat multi-turno.
- Razonamiento matematico (dominio `math` evaluado con top-1 del 96,42% frente a BF16).
- Generacion y edicion de codigo (dominios `code`, `code_edit` y `code_agentic`).
- Tool calling y function calling, incluyendo llamadas en paralelo (`tools_parallel`), multi-paso (`tools_multistep`) y deteccion de no llamada (`tools_nocall`).
- Razonamiento agentico multi-paso con herramientas.
- Capacidades multimodales de imagen y texto (pipeline `image-text-to-text`, torre de vision en BF16).
- Decodificacion especulativa mediante modulo MTP.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue local en estacion de trabajo con RTX 4090: los 16,64 GiB de pesos en GPU dejan margen para cache KV en 24 GB, permitiendo servir el modelo completo con vision en una sola tarjeta de consumo.
- Agentes con tool calling en produccion: el modelo mantiene top-1 del 98,35% en `tools` y 98,83% en `tools_parallel` frente a BF16, por lo que es adecuado para orquestacion de funciones donde un error de llamada es costoso.
- Asistentes de codigo integrados en IDE: el dominio `code` conserva top-1 del 94,87% y `code_edit` del 96,85%, con una mejora relativa de perplejidad del -4,92% en `code_agentic`, lo que lo hace viable para edicion y refactorizacion asistida.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede procesar capturas, documentos escaneados o fotos junto a la consulta del usuario en conversaciones multi-turno.
- Automatizacion de backoffice con documentos: la combinacion de vision en BF16 exacto y contexto conversacional permite extraer datos de imagenes y razonar sobre ellos sin degradacion en la torre visual.
- Prototipado e investigacion en hardware limitado: permite reproducir el comportamiento de un MoE multimodal de ~30B parametros en una sola GPU, util para evaluacion de tecnicas de cuantizacion o de agentes.
- Servicio de inferencia con decodificacion especulativa: el modulo MTP cuantizado a 3,3,3 bpw enrutado permite acelerar la generacion en el motor TensorFold.

## Benchmarks y rendimiento

Evaluacion held-out del autor frente a BF16 exacto sobre 128.266 tokens de asistente en 11 dominios:

| Dominio | KL asistente | Top-1 | PPL BF16 → EXL3 | Delta PPL |
|---|---|---|---|---|
| tools | 0,00862 | 98,35% | 1,3926 → 1,3853 | -0,53% |
| tools_parallel | 0,00940 | 98,83% | 1,3341 → 1,3397 | +0,43% |
| math | 0,01500 | 96,42% | 1,6826 → 1,6847 | +0,13% |
| chat | 0,01593 | 95,65% | 2,8810 → 2,8753 | -0,20% |
| chat_short | 0,01825 | 95,59% | 2,9523 → 2,9590 | +0,23% |
| chat_multi | 0,01951 | 95,35% | 2,7967 → 2,7929 | -0,14% |
| code | 0,02231 | 94,87% | 2,4327 → 2,4215 | -0,46% |
| tools_multistep | 0,02439 | 95,39% | 2,4300 → 2,4194 | -0,44% |
| tools_nocall | 0,02453 | 94,52% | 2,7948 → 2,7922 | -0,09% |
| code_edit | 0,03184 | 96,85% | 1,8587 → 1,8377 | -1,13% |
| code_agentic | 0,04524 | 95,59% | 2,4278 → 2,3083 | -4,92% |
| Overall | 0,01987 | 95,97% | 2,2999 → 2,2923 | -0,33% |

Comparativa interna de la serie EXL3 del mismo autor sobre el mismo conjunto:

| Variante | BPW enrutado | VRAM GPU | KL | Top-1 |
|---|---|---|---|---|
| EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79% |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66% |
| EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38% |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25% |
| EXL3-3.5bpw (esta) | 3,50 | 16,64 GiB | 0,01987 | 95,97% |
| EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base ni de esta cuantizacion.

## Requisitos de hardware

- VRAM para pesos en GPU: 16,64 GiB (17,87 GB) con esta cuantizacion; pensada para caber en 24 GB con margen de cache KV.
- RAM de host adicional: aproximadamente 42 GB para `embed_tokens` (1,02 GB) y la tabla n-gram PLE de capa 1 (40,96 GB), accesibles por memmap.
- Almacenamiento: 59,85 GB para el checkpoint completo en 14 shards.
- GPU recomendada: RTX 4090 (24 GB) o cualquier GPU con al menos 24 GB; tambien A100 40/80 GB o H100 para mayor throughput y cache KV.
- Cabe en GPU de consumo de 24 GB; no cabe en tarjetas de 16 GB sin recurrir a variantes de menor bpw (la serie ofrece 2,0 y 2,5 bpw con 10,46 y 12,37 GiB).
- Motor de despliegue: TensorFold (motor de serving citado por el autor); el formato EXL3 requiere el ecosistema exllamav3, por lo que no es directamente compatible con llama.cpp, Ollama o vLLM sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modulo MTP esta pensado para acelerar la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / BPW | VRAM GPU | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.5bpw | ~29,9B (safetensors) | no disponible | EXL3 3,50 bpw | 16,64 GiB | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-24GB | ~29,9B | no disponible | EXL3 4,00 bpw | 18,51 GiB | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-3.0bpw | ~29,9B | no disponible | EXL3 3,00 bpw | 14,71 GiB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | ~29,9B | no disponible | BF16 | ~60 GB | Apache 2.0 |

Las alternativas comparadas son variantes de cuantizacion del mismo modelo base publicadas por el mismo autor; no se dispone de datos de modelos de otros fabricantes con los que comparar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL global de 0,01987 y top-1 del 95,97% frente a BF16, con el peor caso en `code_agentic` (KL 0,04524, top-1 95,59%).
- El checkpoint completo requiere unos 42 GB de RAM de host ademas de la VRAM, lo que puede ser un cuello de botella en equipos con poca memoria del sistema.
- El formato EXL3 no es portable a motores como llama.cpp, Ollama o vLLM sin conversion; el despliegue esta atado al ecosistema exllamav3/TensorFold.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base; debe evaluarse en el dominio de produccion antes de desplegar.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo con garantias.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen4-35B-A3B por si hubiera condiciones adicionales de uso aceptable.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una publicacion reciente (creada el 2026-12-05) sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EXL3-2.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Variante EXL3-2.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Variante EXL3-16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Variante EXL3-3.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Variante EXL3-24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta de cuantizacion exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de serving TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab
