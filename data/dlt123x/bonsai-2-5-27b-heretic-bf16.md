# DLT123X/Bonsai-2.5-27B-Heretic-BF16

## Resumen

Bonsai-2.5-27B-Heretic-BF16 es una reconstruccion en safetensors BF16 del checkpoint ternario (1.58 bits) publicado por OS-Software bajo el nombre Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF. El autor de este repositorio, DLT123X, desempaqueta los pesos cuantizados del GGUF original y los convierte a BF16 aplicando cuatro parches de conversion derivados de los metadatos Hadamard del header GGUF, con el objetivo de ofrecer una base entrenable que permita fine-tuning con LoRA y entrenamiento de drafters especulativos (DFlash2).

El modelo emplea la arquitectura `qwen3_5_text` (`Qwen3_5ForCausalLM`), una variante hibrida que combina atencion clasica con capas GatedDeltaNet (state space model con compuertas), distribuida en 64 capas transformer. Cuenta con 26.895.998.464 parametros totales (aproximadamente 26,9 mil millones), lo que justifica la denominacion comercial de 27B. La variante "Heretic" indica que el modelo ha sido modificado para eliminar comportamientos de rechazo (uncensored), lo que condiciona su uso en produccion.

La relevancia de este checkpoint es practica: PrismML solo distribuye artefactos GGUF cuantizados (PTQ1_0, PQ2_0, Q2_0) y MLX de 2 bits, sin safetensors BF16 oficiales. Este repositorio cubre ese hueco y permite a desarrolladores e investigadores partir de pesos en coma flotante para tareas de recuperacion de calidad (healing) o especializacion. Es importante senalar que los pesos proceden de una dequantizacion, no de un entrenamiento nativo en BF16, por lo que arrastran las caracteristicas del checkpoint ternario de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: atencion + GatedDeltaNet (`qwen3_5_text` / `Qwen3_5ForCausalLM`), 64 capas |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); origen en GGUF ternario/1.58-bit (PTQ1_0, PQ2_0, Q2_0); soporta carga 4-bit NF4 via bitsandbytes |
| Idiomas soportados | no disponible (la model card menciona verificacion en vietnamita e ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (13 shards, BF16); modelo base en GGUF |
| Tamano del repo | 168,6 GB |
| Modelo base | OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF |
| Tipo de pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es una hibrida de 64 capas que intercala atencion con capas GatedDeltaNet, un mecanismo de espacio de estados con compuertas que permite recurrencia sobre secuencias largas con coste lineal. La conversion desde GGUF requirio corregir cuatro desajustes estructurales: la rotacion Hadamard inicial se aplico como H128 cuando la transformacion real es H1024 mas un vector de signo D (corregido mediante FWHT inversa `H8 ⊗ I128` y multiplicacion del vector D sobre 401 capas lineales y `embed_tokens`, recuperando ~32% de ceros exactos); los pesos RMSNorm venian con un offset de +1.0 que se sustrajo en los cinco grupos; `A_log` estaba almacenado como `-exp(A_log)` y se recupero con `A_log = log(-x)`; y el layout de cabezas V de GatedDeltaNet estaba en orden GGUF `(3, 16)` en lugar de HF `(16, 3)`, corregido con un gather `perm_2` sobre siete tensores del lado V (manteniendo `out_proj` sin cambios). Ademas se elimino la dimension sobrante de `conv1d.weight` y se descartaron 11 claves MTP sin uso.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original. La model card indica explicitamente que los pesos son dequantizados desde la release ternaria y no entrenados desde cero en BF16, por lo que las caracteristicas de cuantizacion del checkpoint fuente persisten hasta que se aplique un proceso de healing con LoRA. El pipeline previsto por el autor contempla cuatro etapas: verificacion del desempaquetado BF16 (completada), healing y especializacion con LoRA (razonamiento/codigo, vietnamita-ingles, preservando la ausencia de rechazo), entrenamiento de un drafter especulativo DFlash2 y evaluacion comparativa antes/despues.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat nativa.
- Razonamiento en modo thinking, activable o desactivable mediante el parametro `enable_thinking` de la plantilla.
- Generacion de codigo (verificado en Python segun la model card).
- Razonamiento matematico multi-paso.
- Razonamiento sobre secuencias largas mediante la recurrencia de GatedDeltaNet (verificado sobre 512 tokens continuos).
- Capacidad multilingue parcial: la verificacion documentada cubre vietnamita e ingles; el resto de idiomas no esta confirmado.
- Comportamiento uncensored ("Heretic"): el modelo ha sido modificado para reducir rechazos.
- No se documenta soporte de tool calling, function calling ni uso como agente; no disponible.
- No se documenta soporte de vision ni audio; no disponible.

## Casos de uso

- Base para fine-tuning con LoRA: al ser un checkpoint BF16 entrenable, permite aplicar adaptadores de bajo rango para especializar el modelo en dominios concretos (razonamiento, codigo o pares de idiomas vietnamita-ingles) sin partir del GGUF cuantizado.
- Recuperacion de calidad tras cuantizacion (healing): util para mitigar la perdida introducida por el origen ternario mediante un ajuste supervisado ligero antes de desplegar.
- Entrenamiento de drafters especulativos: el repo esta pensado como base para entrenar un modelo borrador DFlash2 que acelere la decodificacion especulativa del modelo principal.
- Investigacion sobre arquitecturas hibridas atencion + SSM: las 64 capas con GatedDeltaNet permiten estudiar el comportamiento de la recurrencia con compuertas en tareas de razonamiento de contexto largo.
- Evaluacion de tecnicas de conversion GGUF a HF: los cuatro parches documentados (Hadamard, RMSNorm, A_log, layout de cabezas V) sirven como referencia reproducible para otros modelos con metadatos `prism.hadamard.*`.
- Experimentacion en entornos con VRAM limitada: la carga en 4-bit NF4 (con doble cuantizacion) permite ejecutarlo en GPUs de 16-32 GB, segun indica la propia model card, para pruebas de generacion y validacion de plantillas de chat.
- Analisis de modelos sin censura en entornos controlados de investigacion sobre seguridad y alineacion.

## Benchmarks y rendimiento

Los unicos datos de verificacion publicados en la model card son los siguientes:

| Metrica | Resultado | Contexto |
|---|---|---|
| NLL de pasaje (BF16, transformers vanilla) | 1,5276 | Configuraciones mal permutadas puntuaron 6,7-13,2 |
| Probabilidad next-token ("The capital of France is" → " Paris") | 86,69% | Comprobacion cualitativa |
| Throughput en recurrencia larga (4-bit NF4, T4×2, greedy) | ~3,96 tok/s | Fallback de referencia en PyTorch, 512 tokens continuos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, IFEval) en la informacion disponible; el autor los situa en la etapa 3 de su hoja de ruta.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54 GB solo para pesos (26,9 B parametros × 2 bytes), mas overhead de activaciones y cache KV; requiere GPUs de 80 GB para inferencia comoda.
- VRAM estimada en 4-bit NF4: en torno a 14-16 GB para pesos, lo que encaja en GPUs de 16-32 GB (la model card cita explicitamente este rango y valida en Kaggle T4×2).
- GPUs recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) y RTX 3090 (24 GB) viables en 4-bit NF4; T4×2 validado en cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en cuantizacion 4-bit NF4 en tarjetas de 24 GB o superiores; en BF16 no cabe en GPU de consumo.
- Opciones de despliegue: `transformers` con `device_map="auto"` y bitsandbytes (NF4 con doble cuantizacion); el ecosistema GGUF del modelo base sugiere compatibilidad con llama.cpp/Ollama a partir del artefacto ternario original; vLLM y TGI no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: ~3,96 tok/s en el fallback de referencia PyTorch sobre T4×2 en 4-bit (dato de la model card, no representativo de kernels optimizados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Bonsai-2.5-27B-Heretic-BF16 (este) | ~26,9 B | no disponible | safetensors BF16, licencia no disponible | Reconstruccion dequantizada, uncensored, arquitectura hibrida |
| Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF (base) | ~26,9 B | no disponible | GGUF ternario/1.58-bit, licencia no disponible | Distribucion oficial de PrismML/OS-Software, solo cuantizado |
| Qwen3 32B (referencia de familia) | ~32 B | no disponible en esta ficha | safetensors, licencia Apache 2.0 | Misma familia arquitectonica (`qwen3_5_text`), denso, sin modificacion uncensored |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Pesos dequantizados desde un checkpoint ternario: la calidad puede ser inferior a la de un modelo entrenado nativamente en BF16 hasta que se aplique healing con LoRA.
- Modelo uncensored ("Heretic"): reduce los rechazos, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es adecuado para produccion orientada al publico sin filtros adicionales.
- Licencia no disponible: no se puede confirmar el uso comercial; verificar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados oficialmente; la verificacion documentada se limita a vietnamita e ingles.
- Longitud de contexto no especificada; no se puede garantizar el comportamiento mas alla de los 512 tokens verificados en recurrencia.
- Riesgo de alucinacion inherente a los modelos de ~27 B sin datos de alineacion publicados.
- Arquitectura hibrida poco comun (`qwen3_5_text` con GatedDeltaNet): el soporte en herramientas de inferencia (vLLM, TGI, llama.cpp) puede ser limitado o requerir versiones especificas.
- Repositorio con muy poca traccion (136 descargas, 0 likes) y creado recientemente; no hay validacion independiente de la conversion.
- El proceso de conversion depende de metadatos Hadamard especificos (`prism_hadamard_meta.pt`); errores en esos parches degradarian gravemente la calidad (NLL de 6,7-13,2 frente a 1,53 correcto).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DLT123X/Bonsai-2.5-27B-Heretic-BF16
- Modelo base (GGUF): https://huggingface.co/OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
