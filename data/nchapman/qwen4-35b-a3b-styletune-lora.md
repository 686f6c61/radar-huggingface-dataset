# nchapman/Qwen4-35B-A3B-StyleTune-LoRA

## Resumen

Qwen4-35B-A3B-StyleTune-LoRA es un adaptador LoRA de estilo extraido del modelo Gryphe/Qwen4-35B-A3B-StyleTune respecto al base Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario nchapman y su proposito es aislar exclusivamente el delta de estilo aprendido en la capa `lm_head` (matriz de proyeccion de logits de dimension `[248320, 2048]`), de forma que pueda aplicarse sobre el modelo base original en BF16, en cuantizacion W4A16-HGPTQ o en GGUF sin necesidad de arrastrar el resto de pesos del fine-tuning original.

El adaptador resuelve un problema practico de composicion: permite combinar el tono de escritura creativa y roleplay del StyleTune original con otros adaptadores ortogonales, como una ablacion de rechazos (Heretic-LoRA), sin inflacion de rango, ya que ambos tocan proyecciones disjuntas. Esta pensado para entornos de generacion de texto con warp34, llama.cpp o transformers + peft.

El modelo base declarado es Qwen4-35B-A3B, un modelo de arquitectura MoE con 35B parametros totales y 3B activos segun la nomenclatura del autor. El adaptador en si contiene 128.188.416 parametros entrenables y el repositorio ocupa 2,8 GB, incluyendo las variantes de rango r256, r512 y r2048-exact. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `lm_head` de un transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 128.188.416 (adaptador LoRA); modelo base 35B segun nomenclatura |
| Parametros activos | no disponible (el base se denomina A3B, 3B activos por nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en safetensors y GGUF F16; el base admite BF16, W4A16-HGPTQ y GGUF (Q4_K_M citado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (F16) |

## Arquitectura y entrenamiento

El adaptador no es un modelo completo, sino una extraccion de bajo rango del delta de pesos de `lm_head` entre el StyleTune de Gryphe y el base Qwen4-35B-A3B: `ΔW = W_styletune − W_base`. En el entrenamiento original de Gryphe, las 40 capas del transformer (atencion, GDN, routers y los 256 expertos) permanecieron congeladas y solo se entreno `lm_head.weight`, con forma `[248320, 2048]`, sobre OpenUncensored/Qwen4-35B-A3B-Uncensored. Como el ajuste fue de parametros completos, `ΔW` es de rango completo, con una norma relativa de Frobenius del 4,49 % respecto a `W_base`.

Para hacerlo desplegable se ofrecen tres aproximaciones de rango decreciente: r256 (122,3 MB en F16 GGUF), r512 (244,5 MB, variante por defecto) y r2048-exact (978,0 MB, sin perdida). La calidad se mide por la divergencia KL de los logits del siguiente token frente a la variante exacta r2048 sobre el base cuantizado Q4_K_M: r256 cierra el 89,0 % de la brecha (KL 0,0476), r512 el 94,4 % (KL 0,0245) y r2048-exact el 100 % (KL 0,0000), frente a KL 0,4340 del base sin LoRA. La herramienta de extraccion es `warp34-quant-lab` (`scripts/extract_lm_head_lora.py`).

## Capacidades

- Modulacion de estilo de escritura creativa y roleplay heredada del StyleTune original, aplicada sobre la distribucion de logits del modelo base.
- Composicion con otros adaptadores ortogonales: al tocar solo `lm_head` (r512) puede combinarse con Heretic-LoRA (capas 9-39, r=2) sin inflacion de rango en warp34.
- Compatibilidad con el modelo base en BF16, W4A16-HGPTQ y GGUF, lo que permite desplegarlo sobre cuantizaciones ya existentes.
- Soporte de seleccion por peticion en warp34 mediante `"model": "styletune"` o `--active-lora styletune`.
- Soporte de mezcla de adaptadores por peticion con `--lora-blend` en warp34.
- No aporta por si mismo capacidades nuevas de razonamiento, codigo, vision o tool calling: estas dependen integramente del modelo base Qwen4-35B-A3B.

## Casos de uso

- Escritura creativa y narrativa: el adaptador aplica el tono del StyleTune original sobre el base, de modo que un pipeline de generacion de relatos puede cambiar de voz estilistica cargando o descargando el LoRA sin sustituir los pesos del modelo.
- Roleplay y personajes conversacionales: al modular solo la capa de logits, permite ajustar el registro y la voz del personaje manteniendo intactas las capacidades del base, lo que simplifica alternar entre varios estilos sobre una misma instancia servida.
- Composicion de estilo y ablacion de rechazos: combinado con Heretic-LoRA mediante `--lora-blend 'heretic-styletune=heretic:1.25,styletune:1.0'`, permite obtener una voz estilizada con reduccion de rechazos; el autor reporta 0/12 rechazos por palabra clave en modo no-thinking en una prueba de 10 puntos sobre Q4_K_M.
- Despliegue multi-tenant con estilos por peticion: en warp34 se pueden registrar varios LoRA y seleccionar el activo por peticion, lo que permite servir distintas voces de escritura desde una unica instancia del modelo base cuantizado.
- Experimentacion e investigacion sobre adaptadores: al estar aislado el delta de `lm_head` y publicarse en tres rangos con metricas KL, sirve como caso de estudio reproducible de extraccion de LoRA y del compromiso rango-calidad.
- Integracion en pipelines existentes de llama.cpp: el GGUF del adaptador se carga con `--lora` junto al base Q4_K_M, lo que permite anadir el estilo a despliegues ya montados sin reentrenar ni reconvertir el modelo completo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad del adaptador (KL de logits) y de velocidad de decodificacion, medidas sobre `ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M` con `llama-server` en GB10:

| Variante | Tamano (F16 GGUF) | KL vs. exacto r2048 | Decodificacion (tok/s) | Runtimes |
|---|---:|---:|---:|---|
| Base (sin LoRA) | — | 0,4340 | 56,9 | — |
| r256 | 122,3 MB | 0,0476 (89,0 % cerrado) | 55,2 | warp34, llama.cpp, peft |
| r512 (por defecto) | 244,5 MB | 0,0245 (94,4 % cerrado) | 53,4 | warp34, llama.cpp, peft |
| r2048-exact | 978,0 MB | 0,0000 (100 % sin perdida) | 46,4 | llama.cpp, peft |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador por si solo ocupa entre 122,3 MB (r256) y 978,0 MB (r2048-exact) en F16 GGUF; el requisito dominante es el del modelo base Qwen4-35B-A3B.
- VRAM estimada para el base: no disponible en la informacion proporcionada; depende de la cuantizacion (el autor cita Q4_K_M y W4A16-HGPTQ como formatos de despliegue).
- GPU recomendadas: no disponible. Las mediciones de velocidad se hicieron en GB10, sin detallar configuracion adicional.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: warp34 (`warp34 serve`), llama.cpp (`llama-server` con `--lora`) y transformers + peft (`PeftModel.from_pretrained`). El autor indica que r2048-exact supera `MAX_LORA_RANK_PAD = 512` de warp34 y esta pensado para llama.cpp o transformers + peft.
- Throughput medido: 53,4 tok/s con r512 y 46,4 tok/s con r2048-exact sobre Q4_K_M, frente a 56,9 tok/s del base sin LoRA. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-StyleTune-LoRA (este) | LoRA sobre `lm_head` | 128,2 M (adaptador) | no disponible | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Gryphe/Qwen4-35B-A3B-StyleTune | Fine-tuning completo con `lm_head` entrenado | 35B (base) | no disponible | Apache-2.0 | Hugging Face |
| nchapman/Qwen4-35B-A3B-Heretic-LoRA | LoRA de ablacion (capas 9-39, r=2) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales, 3B activos (nomenclatura) | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador solo modifica el estilo a traves de `lm_head`; no incorpora capacidades nuevas ni corrige sesgos o alucinaciones del modelo base, que se heredan integramente.
- Las variantes r256 y r512 son aproximaciones: conservan el 89,0 % y el 94,4 % de la fidelidad de logits respectivamente, por lo que puede haber diferencias sutiles de estilo frente al r2048-exact.
- r2048-exact no es compatible con warp34 por superar `MAX_LORA_RANK_PAD = 512`; requiere llama.cpp o transformers + peft.
- El entrenamiento original se hizo sobre OpenUncensored/Qwen4-35B-A3B-Uncensored y el adaptador esta pensado para combinarse con ablaciones de rechazos; conviene evaluar el comportamiento en dominios sensibles antes de produccion.
- Las metricas de rechazos reportadas (0/12 en modo no-thinking, 3/12 en classifier thinking, 0/3 harmless) provienen de una unica prueba de 10 puntos del autor y no constituyen una evaluacion exhaustiva.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni sesgos especificos del adaptador; estos dependen del base.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia y condiciones del modelo base y del StyleTune original.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nchapman/Qwen4-35B-A3B-StyleTune-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- StyleTune original: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Base del entrenamiento original: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Adaptador Heretic-LoRA: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
- Cuantizacion W4A16-HGPTQ: https://huggingface.co/nchapman/Qwen4-35B-A3B-W4A16-HGPTQ
- GGUF del base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio warp34: https://github.com/nchapman/warp34
- Herramienta de extraccion warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
