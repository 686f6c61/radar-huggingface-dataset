# maternion/Inkling-2-Mini-DFlash2-GGUF

## Resumen

Inkling-2-Mini-DFlash2-GGUF es un borrador de decodificación especulativa (draft model) empaquetado en formato GGUF para su uso con `llama-server` de llama.cpp. No es un modelo autónomo: carece de cabeza de vocabulario utilizable por sí mismo y solo funciona emparejado con el modelo objetivo Inkling-2-Mini. Lo publica el usuario maternion en Hugging Face, a partir de los pesos originales de `incoai/Inkling-2-Mini-DFlash2`, sin reentrenamiento ni ajuste fino.

El modelo implementa la arquitectura DFlash2, un esquema de borrador por difusión de bloques (block-diffusion) con 5 capas, tamaño de bloque 8 y atención con ventana deslizante de 2048. Su función es proponer tokens candidatos que el modelo objetivo valida en paralelo, acelerando la generación sin degradar la calidad del texto final. Con 494 millones de parámetros totales y un contexto declarado de 1.048.576 tokens, está pensado para despliegues en Apple Silicon y entornos con llama.cpp.

Su relevancia es doble: es el primer borrador DFlash2 para Inkling que funciona bajo llama.cpp, y requiere una compilación de master posterior al PR #33073 (fusionado el 26 de noviembre de 2026). Las builds antiguas abortan en el primer token por un desajuste entre el vocabulario rellenado del LM head del objetivo (201024) y el vocabulario real (200058).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (borrador por difusion de bloques, `general.architecture = dflash`) |
| Parametros totales | 494.491.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (`dflash.context_length`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El borrador emplea la arquitectura DFlash2 con 5 capas (`dflash.block_count = 5`), tamaño de bloque de 8 (`dflash.block_size`), dimensión de embedding y feed-forward de 2304 y 6912 respectivamente, y atención con ventana deslizante de 2048 en las cinco capas. Visita cuatro puntos del modelo objetivo (`dflash.target_layers = [5, 23, 41, 48]`, siendo el último la normalización final) y usa un mecanismo selector con rango 256 y top-k 16, además de convolución con kernel 2 y grupo 16. La base de RoPE es 10000 y el epsilon de layer norm RMS es 1e-6.

No hubo entrenamiento ni ajuste fino en este repositorio: los pesos proceden de `incoai/Inkling-2-Mini-DFlash2` y la conversión BF16 la realizó el usuario ufrik. Las cuantizaciones se generaron con presets de `llama-quantize` a partir del BF16 de referencia. El borrador incorpora dos elementos específicos de Inkling: la normalización RMS de embeddings del objetivo, almacenada como `token_embd_norm.weight` (2304 valores F32), y el soft-capping del selector aplicado tras la corrección de candidatos en lugar de sobre los logits finales. El vocabulario es el real del objetivo (200058 tokens), lo que evita la emisión de ids fuera de rango que provocan el aborto en builds antiguas.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa junto al objetivo Inkling-2-Mini; no genera texto de forma autónoma.
- Aceleración de inferencia mediante validación paralela de candidatos por el modelo objetivo.
- Soporte de contexto largo heredado del objetivo: hasta 1.048.576 tokens declarados en la arquitectura del borrador.
- Compatibilidad con el pipeline de visión del objetivo cuando se sirve con `--mmproj` (la visión la aporta el objetivo, no el borrador).
- Integración con `llama-server` mediante `--spec-type draft-dflash2` y `--spec-draft-n-max` configurable.
- Plantilla de chat heredada del objetivo (`tokenizer.ggml.pre = inkling2`, `model = gpt2`).
- Soporte de modo razonamiento a través de los flags del servidor (`--reasoning on`), heredado del objetivo.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: el borrador se sirve junto al objetivo en un M3 Ultra de 96 GB con KV cache cuantizada (`-ctk q8_0 -ctv q8_0`), permitiendo contexto de 368640 tokens con tres slots concurrentes.
- Servicio de chat de baja latencia: al proponer hasta 7 tokens por paso (`--spec-draft-n-max 7`), reduce el número de pasos de decodificación del objetivo en conversaciones multi-turno.
- Despliegue de asistentes con contexto largo: la ventana declarada de 1.048.576 tokens permite procesar documentos extensos manteniendo la aceleración especulativa.
- Pipelines de generación de código asistida: la decodificación especulativa acelera la salida de tokens predecibles (sintaxis, identificadores repetidos) sin cambiar la distribución final del objetivo.
- Inferencia multimodal con `--mmproj`: el borrador acompaña al objetivo y su proyector de visión en tareas de descripción de imágenes con latencia reducida.
- Entornos de investigación sobre decodificación especulativa: sirve como caso de referencia para medir tasas de aceptación de borradores DFlash2 frente a otros esquemas (EAGLE, Medusa) en llama.cpp.
- Despliegue con cuantización agresiva en hardware limitado: la variante Q4_K_M de 300 MB reduce el coste de memoria del borrador manteniendo el emparejamiento con el objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las cuantizaciones inferiores a BF16 no se han evaluado por separado en tasa de aceptación; Q8_0 es la más próxima a BF16 en calidad de borrador.

## Requisitos de hardware

- VRAM/RAM del borrador: 1001 MB (BF16), 538 MB (Q8_0), 418 MB (Q6_K), 357 MB (Q5_K_M), 300 MB (Q4_K_M). Se suma al espacio ocupado por el modelo objetivo.
- Configuración verificada: M3 Ultra con 96 GB de memoria unificada, sirviendo objetivo Q8_K_XL, proyector de visión y borrador BF16 con contexto de 368640 y 3 slots paralelos.
- GPU recomendadas: no disponible de forma específica; el despliegue verificado es Apple Silicon. Para CUDA se requiere una build de llama.cpp con soporte DFlash2 (master posterior al PR #33073).
- Cabe en GPU de consumo: sí para el borrador en todas sus cuantizaciones; el requisito real lo impone el modelo objetivo.
- Opciones de despliegue: `llama-server` de llama.cpp con `--spec-type draft-dflash2`; no es compatible con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponible; no se publican cifras de tasa de aceptación ni de speedup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DFlash2 (este, GGUF) | 494 M | 1.048.576 | Borrador especulativo DFlash2 para Inkling-2-Mini | Apache 2.0 | GGUF en HF |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | Borrador DFlash2 original (pesos de referencia) | no disponible | HF |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo objetivo completo | no disponible | HF |

No se dispone de datos de otros borradores especulativos comparables (EAGLE, Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: carece de cabeza de vocabulario utilizable y solo funciona emparejado con Inkling-2-Mini.
- Es específico de Inkling: incorpora la normalización RMS de embeddings y el soft-capping del selector del objetivo; apuntarlo a otros modelos produce cero aceptación o comportamiento incorrecto.
- Requiere llama.cpp master posterior al PR #33073; builds como b12588 y b12675 abortan en el primer token con `failed to add token 200899 at index 3`.
- Si el borrador carece de `token_embd_norm.weight`, el loader lo acepta pero el borrador parte de embeddings no normalizados y la tasa de aceptación cae a cero.
- Las cuantizaciones Q6_K, Q5_K_M y Q4_K_M no han sido evaluadas en tasa de aceptación; pueden degradar la calidad del borrado.
- Idiomas soportados: no disponible.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; en última instancia dependen del modelo objetivo, que es quien valida y emite los tokens.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y del borrador original de incoai.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/Inkling-2-Mini-DFlash2-GGUF
- Borrador original: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversion BF16 de referencia: https://huggingface.co/ufrik/Inkling-2-Mini-Dflash2-GGUF
- PR de soporte DFlash2 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33073
