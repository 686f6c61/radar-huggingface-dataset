# AiLabsPython/Noxara-2.0

## Resumen

Noxara 2.0 (publicado como Noxara 2.0 Brain 20B) es un modelo de lenguaje multimodal desarrollado por AiLabsPython que combina una arquitectura de tipo Stage-Expert con un nucleo de transformer con etapas repetidas, orientado a generacion de codigo 3D y procedural, en particular escenas Three.js y HTML. El checkpoint almacena 20.042.891.264 parametros en BF16 (40,09 GB repartidos en 11 shards), pero solo activa 3.085.938.688 parametros por pasada forward gracias a un router que selecciona una de las siete etapas decoder disponibles.

La relevancia tecnica del modelo radica en su construccion: las siete etapas (seis de 36 capas y una de 40, 256 capas en total) se inicializaron bit a bit desde `Qwen/Qwen2.5-3B-Instruct`, de modo que la etapa 0 reproduce exactamente el modelo base (diferencia maxima absoluta de logits de 0,000000). Esto permite disponer de un presupuesto de 20B parametros para entrenamiento diferencial por etapas (por ejemplo, una etapa para codigo general, otra para geometria 3D, otra para descriptores de video o audio) manteniendo una huella de inferencia de unos 8 GB de RAM.

El modelo se distribuye bajo licencia Apache-2.0, heredada del modelo base, y su interes actual esta en explorar arquitecturas MoE-like basadas en profundidad en lugar de anchura, con un caso de uso demostrado en la generacion de parches de geometria para una escena 3D de un Lamborghini en Three.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stage-Expert sobre decoder transformer con etapas repetidas (7 etapas: `[36, 36, 36, 36, 36, 36, 40]` capas, 256 en total), atencion GQA y router por secuencia |
| Parametros totales | 20.042.891.264 (BF16, 40,09 GB en 11 shards) |
| Parametros activos | 3.085.938.688 por pasada forward (una etapa de 36 capas mas embeddings atados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

Detalles adicionales de arquitectura: atencion GQA con 16 cabezas Q y 2 cabezas KV, sesgos en `q/k/v_proj` para frecuencias RoPE, RoPE con `theta=1e6`, RMSNorm con `eps=1e-6`, FFN SwiGLU con `d_ff=11008`, RMSNorm final antes de `lm_head` y embeddings de 151.936 × 2048 atados con `lm_head`.

## Arquitectura y entrenamiento

Noxara 2.0 emplea un diseno de Stage-Expert: siete etapas decoder independientes que comparten presupuesto de parametros pero se activan de una en una mediante un router por secuencia. El router esta inicializado a cero, de forma que por defecto se selecciona `active_expert = 0`, lo que reproduce literalmente el modelo Qwen2.5-3B-Instruct preentrenado. La comprobacion de paridad reportada por el autor es `max_abs_logit_diff = 0.000000` frente a Qwen2.5-3B-Instruct en el experto 0, con 432/432 tensores de capa identicos bit a bit, verificada el 2026-12-31.

No se han publicado cifras de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO; el autor indica explicitamente que las etapas de 20B son copias inicializadas a partir de Qwen2.5-3B-Instruct y no un preentrenamiento independiente de 20B. El repositorio incluye herramientas de soporte (`noxara_20b_moe.py`) para exportar los shards, cargar una etapa activa y verificar la paridad, asi como variantes de nucleo repetido (`noxara_brain_3b_loop2`, `noxara_2_0`, `noxara_2_0_active20b`) y entrenadores en streaming de 6 modalidades con 300.000 elementos documentados en `noxara/README.md` y `noxara/MODEL_CARD.md`.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-3B-Instruct en la etapa 0.
- Generacion de codigo orientado a graficos 3D: Three.js, HTML y generacion procedural de escenas.
- Generacion multimodal en el sentido de etapas especializables por modalidad o repertorio (el autor propone etapas para codigo general, geometria 3D y descriptores de video o audio), siempre que se entrenen de forma diferencial.
- Seleccion de etapa por secuencia mediante `select_expert(n)` y carga perezosa de pesos para no cargar los 20B completos.
- Capacidad de fine-tuning por etapa manteniendo el presupuesto compartido de 20B parametros.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento con etiquetas think.

## Casos de uso

- Generacion de escenas Three.js y HTML procedurales: el modelo produce codigo de geometria, materiales y animacion para escenas 3D autocontenidas, como demuestra el parcheado de 4 geometrias del Lamborghini en el showcase oficial.
- Prototipado rapido de visualizaciones cientificas 3D: generacion de escenas de planetas, atmosferas y anillos (Tierra, Marte, Sol, Saturno) con texturas procedurales y shaders GLSL, reutilizable como plantilla en herramientas educativas.
- Fine-tuning multimodal por etapas: entrenar la etapa 1 con datos de geometria 3D y la etapa 2 con descriptores de audio o video, manteniendo un unico checkpoint de 20B y un coste de inferencia de 3,09B parametros activos.
- Despliegue en entornos con RAM limitada: la carga perezosa de una unica etapa permite servir el modelo en maquinas con unos 8 GB de RAM, util para demos y entornos de desarrollo sin GPU de gran memoria.
- Investigacion sobre arquitecturas MoE basadas en profundidad: el checkpoint sirve como banco de pruebas para estudiar routing por secuencia, inicializacion de expertos por copia de un modelo base y entrenamiento diferencial de etapas.
- Generacion de codigo grafico con muestreo restringido: el autor recomienda `--top-p 0.9 --repetition-penalty 1.06 --ascii-only` para generaciones largas de HTML y Three.js, un flujo aplicable a pipelines de generacion de demos web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la paridad numerica con Qwen2.5-3B-Instruct en la etapa 0 (`max_abs_logit_diff = 0.000000`, 432/432 tensores identicos bit a bit).

## Requisitos de hardware

- VRAM/RAM para inferencia: unos 8 GB de RAM con carga perezosa de una sola etapa (3,09B parametros activos); el checkpoint completo en BF16 ocupa 40,09 GB en disco (11 shards).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de etapa activa (3,09B parametros en BF16), una GPU con 8-12 GB de VRAM es suficiente para una etapa en precision completa, aunque el autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, en principio cualquier GPU con al menos 8 GB de VRAM para una etapa en BF16, segun el requisito de ~8 GB de RAM indicado por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y carga perezosa mediante `select_expert(n)`; el script `noxara_20b_moe.py` permite exportar shards, verificar paridad y generar texto. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Noxara 2.0 Brain 20B | 20,04B | 3,09B | no disponible | Apache-2.0 | 7 etapas Stage-Expert inicializadas desde Qwen2.5-3B-Instruct |
| Qwen2.5-3B-Instruct | 3,08B | 3,08B | no disponible en la informacion | Apache-2.0 | Modelo base del que derivan las etapas; paridad exacta en etapa 0 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se proporcionan comparativas en la informacion disponible |

## Limitaciones y advertencias

- Las etapas de 20B son copias inicializadas de Qwen2.5-3B-Instruct, no un preentrenamiento independiente de 20B: ampliar la profundidad sin entrenamiento adicional no aporta conocimiento mas alla del modelo base.
- Solo se activa una etapa por pasada forward, por lo que el computo activo sigue siendo de 3,09B parametros; aprovechar la capacidad completa exige entrenamiento multi-etapa.
- En generaciones largas de HTML y Three.js el autor recomienda muestreo restringido (`--top-p 0.9`, `--repetition-penalty 1.06`, `--ascii-only`) para mitigar repeticiones y deriva de formato.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero heredados del modelo base Qwen2.5-3B-Instruct.
- Longitud de contexto e idiomas soportados no estan declarados en la model card ni en los metadatos del Hub; los ejemplos de la model card usan prompts en indonesio y en ingles.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar `noxara_20b_moe.py` antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 2026-12-31, por lo que no existe validacion externa de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar las condiciones de Qwen2.5-3B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/AiLabsPython/Noxara-2.0
- Demo 3D (Space): https://huggingface.co/spaces/AiLabsPython/Noxara-3D-Showcase
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Documentacion adicional citada en la model card: `noxara/README.md` y `noxara/MODEL_CARD.md` dentro del repositorio.
