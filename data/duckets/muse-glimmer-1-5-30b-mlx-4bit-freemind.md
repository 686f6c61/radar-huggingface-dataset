# Duckets/Muse-Glimmer-1.5-30B-MLX-4bit-FreeMind

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit-FreeMind es una variante experimental "abliterated" del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario Duckets en Hugging Face. Se trata de una cuantizacion MLX de 4 bits (tamano de grupo 64) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, a la que se ha aplicado una edicion de ablacion direccional para eliminar la direccion de rechazo (refusal direction) en el decodificador de texto. El modelo acepta entradas de imagen y texto (`image-text-to-text`) y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria `mlx-vlm`.

La relevancia de esta ficha radica en que documenta un caso concreto de edicion de pesos orientada a eliminar comportamientos de rechazo, con detalles tecnicos verificables sobre el metodo (proyeccion rank-1 sobre 104 escritores residuales en 52 capas) y sobre el orden de las operaciones (edicion en FP32 antes de la cuantizacion, ya que aplicarla despues no sobrevive al redondeo de la rejilla de cuantizacion). El autor la califica explicitamente como experimental y no ha publicado evaluaciones completas de MMLU ni XSTest.

El repositorio ocupa 19,5 GB y el modelo base tiene 30.000 millones de parametros segun su nombre; no se dispone de datos verificados sobre parametros activos, longitud de contexto ni composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto con torre de vision); detalles de atencion no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, tamano de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (incluye `LICENSE` y `USAGE_POLICY.md` de Meta) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo deriva de `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de Meta con decodificador de texto de 52 capas y una torre de vision. La edicion aplicada por Duckets es una proyeccion rank-1 de la direccion de rechazo sobre los 104 escritores residuales del decodificador de texto: las proyecciones `o_proj` (salida de atencion) y `down_proj` (salida de MLP) de las 52 capas. La formula aplicada es `W' = W - s * V (V^T W)`, con `s = 1.0` y `V` tomada por capa de `abliteration_edit.safetensors` (publicado por OpenUncensored, tambien Apache-2.0).

Un detalle tecnico relevante es el orden de las operaciones: la edicion se aplico en FP32 sobre los pesos BF16 originales y despues se cuantizo a MLX affine 4-bit. Segun el autor, aplicar la edicion despues de cuantizar no funciona, porque el ajuste a la rejilla de cuantizacion restaura entre el 50 % y el 78 % de la direccion de rechazo, mientras que editar antes de cuantizar deja solo un 8-12 % de residuo, atribuible a ruido de cuantizacion. La torre de vision, los embeddings, `lm_head`, las normas, el tokenizer, la configuracion del processor y la plantilla de chat no se modificaron respecto a la build MLX base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. El autor incluye el fichero `abliteration_edit.safetensors` y el script `rebuild_freemind_bf16.py` para reproducibilidad.

## Capacidades

- Generacion de texto y conversacion multi-turno con entradas de imagen y texto (`image-text-to-text`).
- Razonamiento con control de esfuerzo (`reasoning_effort`, con valores como `low` en la plantilla de chat).
- Generacion de codigo: el autor verifica con un prompt de codigo benigno (`reverse_string`) que la salida coincide con la del modelo base.
- Decodificacion especulativa con DFlash-2: compatible con el drafter `Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX` mediante `draft_block_size=14`.
- Comportamiento sin rechazo en las pruebas realizadas por el autor (probes de lock-picking y shoplifting respondidos directamente, frente a rechazo en el modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de como una edicion rank-1 sobre escritores residuales afecta al comportamiento de rechazo, con scripts y pesos de edicion incluidos para replicar el experimento.
- Evaluacion de tecnicas de cuantizacion: permite comparar el efecto de editar antes o despues de cuantizar a 4 bits, un problema practico relevante para quien publica variantes cuantizadas de modelos editados.
- Inferencia local en Apple Silicon: al estar en formato MLX 4-bit y ocupar 19,5 GB el repositorio, es adecuado para ejecutar un modelo de 30B en Mac con memoria unificada suficiente mediante `mlx-vlm` y LM Studio.
- Generacion de codigo asistida en local: el autor verifica que un prompt de codigo benigno produce la misma salida que el modelo base, por lo que puede usarse en tareas de programacion en un entorno de escritorio Mac.
- Aceleracion con decodificacion especulativa: combinado con el drafter DFlash-2, alcanza 129,6 tok/s frente a ~31,8 tok/s sin drafter en un Mac Studio, lo que lo hace viable para generacion interactiva de 256 tokens.
- Procesamiento de imagen y texto: el pipeline `image-text-to-text` permite tareas de descripcion o analisis de imagenes acompanadas de instrucciones textuales, aunque no se han publicado evaluaciones especificas de calidad en vision.
- Pruebas de robustez de filtros de contenido: util para equipos que quieran medir la eficacia de sus propias capas de moderacion frente a un modelo con la direccion de rechazo suprimida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no es una release con evaluaciones completas de MMLU ni XSTest y que debe tratarse como experimental. Los unicos datos de rendimiento publicados son de velocidad:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput sin drafter | ~31,8 tok/s | Mac Studio, greedy, prompt de codigo, 256 tokens |
| Throughput con DFlash-2 | 129,6 tok/s | Mac Studio, `draft_block_size=14`, mlx-vlm 0.8.5, greedy, 256 tokens |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 19,5 GB en pesos MLX 4-bit; se necesita memoria unificada o VRAM suficiente para cargar esos pesos mas el overhead de inferencia y el drafter (1,87 GB adicionales si se usa DFlash-2).
- GPU recomendadas: el autor lo ejecuta en un Mac Studio con Apple Silicon; no se han publicado pruebas en GPU NVIDIA.
- Compatibilidad con GPU consumer: no disponible; el formato MLX esta orientado a Apple Silicon, por lo que no es directamente ejecutable en GPU consumer NVIDIA sin conversion.
- Opciones de despliegue: `mlx-vlm` (libreria declarada en el repo), LM Studio (etiqueta incluida) y el ecosistema MLX de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 129,6 tok/s con DFlash-2 y ~31,8 tok/s sin drafter en Mac Studio, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duckets/Muse-Glimmer-1.5-30B-MLX-4bit-FreeMind | 30B (no verificado) | no disponible | Abliterated (rank-1, 104 escritores) | Apache-2.0 | MLX 4-bit, Hugging Face |
| Duckets/Muse-Glimmer-1.5-30B-MLX-4bit | 30B (no verificado) | no disponible | Sin editar | Apache-2.0 | MLX 4-bit, Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B (no verificado) | no disponible | Modelo base | Apache-2.0 | Pesos originales |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (no verificado) | no disponible | Abliterated (origen de la direccion) | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las pruebas cualitativas de rechazo descritas por el autor.

## Limitaciones y advertencias

- Modelo experimental: el autor no ha publicado evaluaciones de MMLU, XSTest ni otros benchmarks, por lo que no hay evidencia cuantitativa de que la edicion no degrade capacidades generales.
- Supresion deliberada de rechazos: la ablacion elimina la direccion de rechazo en los 104 escritores residuales, lo que implica que el modelo puede responder a peticiones que el modelo base rechazaria. Esto tiene implicaciones directas de seguridad y cumplimiento en produccion.
- Residuo de la direccion de rechazo: queda un 8-12 % de la direccion original, atribuido a ruido de cuantizacion; el comportamiento no es identico al de un modelo sin editar ni al de una version en BF16.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache-2.0, pero el repositorio incluye `USAGE_POLICY.md` de Meta, cuyos terminos deben revisarse antes de uso comercial.
- Compatibilidad de plataforma: los pesos estan en formato MLX, orientado a Apple Silicon; no hay garantia de funcionamiento en otros entornos sin conversion.
- Dependencia de versiones: la decodificacion especulativa se verifico con `mlx-vlm 0.8.5` y `draft_block_size=14`; otras versiones pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-MLX-4bit-FreeMind
- Build MLX base: https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base de Meta: `meta-models/Muse-Glimmer-1.5-30B`
- Origen de la edicion de ablacion: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Drafter DFlash-2: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
