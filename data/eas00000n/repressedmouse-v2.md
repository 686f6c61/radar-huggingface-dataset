# Eas00000n/RepressedMouse-v2

## Resumen

RepressedMouse-v2 (压抑鼠鼠 2.0) es un ajuste fino multimodal de tipo vision-language model (VLM) desarrollado por Eas0n sobre el modelo base `google/gemma-4-12B-it`. El modelo mantiene la arquitectura densa de 12B parametros del base y se especializa en conversacion image-text-to-text con una personalidad concreta de humor seco y pseudoa academico, con soporte nativo para chino e ingles. Su relevancia actual radica en que es un ejemplo reciente de fine-tuning con DPO on-policy sobre un VLM de nueva generacion, distribuyendo pesos en formatos GGUF (Q4_K_M, Q6_K, Q8_0, BF16) y safetensors bf16, lo que facilita su despliegue local con llama.cpp.

El autor documenta que el entrenamiento se realizo sobre 3.308 ejemplos SFT multimodal y 1.568 pares DPO on-policy, con congelacion total del encoder visual SigLIP y un presupuesto de 560 tokens de imagen por turno. El repositorio ocupa 77,8 GB y contiene tanto los safetensors bf16 (~23 GB de pesos) como la familia completa de GGUF, incluida una proyeccion visual separada `mmproj-RepressedMouse-v2-bf16.gguf` de 167 MB. La licencia es Apache 2.0, heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), gemma4_unified; encoder visual SigLIP congelado + proyector multimodal + language model |
| Parametros totales | no disponible (el tag de parametros no esta verificado; el nombre del base indica 12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 en configuracion de despliegue recomendada por `-c 16384`; entrenamiento con max_len=3072 |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, Q8_0, BF16; safetensors bf16 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M, Q6_K, Q8_0, BF16) |

## Arquitectura y entrenamiento

Se trata de un VLM denso derivado de `google/gemma-4-12B-it` (Gemma 4, arquitectura unificada multimodal con codificador visual SigLIP). El procedimiento de ajuste congela al 100% el encoder SigLIP y aplica LoRA en bf16 (r=64, alpha=128) unicamente sobre el language model (328 capas) y el proyector multimodal (`embedding_projection`), segun la model card. La primera etapa (SFT) usa lr=2,5e-5 durante 2 epocas con max_len=3072 y max_soft_tokens=560; la segunda etapa es DPO on-policy multimodal y multirronda. Se documentan 3.308 ejemplos SFT (1.356 imagenes unicas, 558 de ellos multirronda) y 1.568 pares DPO (267 multirronda), entrenados en una RTX PRO 6000 Blackwell de 96 GB en bf16.

Los principales cambios frente a v1.0 son la congelacion efectiva del encoder visual para preservar OCR y detalle, la alineacion del presupuesto de 560 tokens de imagen entre entrenamiento e inferencia (`--image-max-tokens 560`), la incorporacion de una persona por defecto sin System Prompt (43%+ de los SFT), y la reduccion de alucinaciones visuales (no inventar partes no visibles de la imagen en recortes o ilustraciones censuradas). El modelo usa etiquetas think del base, pero su despliegue recomendado las desactiva mediante `--reasoning-budget 0` o `enable_thinking=false`, operando en respuesta directa.

## Capacidades

- Generacion de texto conversacional en chino e ingles con persona persistente (humor seco y pseudoa academico) activada por defecto si no se proporciona System Prompt.
- Comprension image-text-to-text: descripcion de ilustraciones, capturas moviles, memes y contenido anime; OCR con preservacion de detalle gracias al encoder SigLIP congelado.
- Conversacion multirronda con cambios sucesivos de imagen, evitando mezclar informacion entre turnos.
- Reconocimiento y correccion de errores del usuario (acepta correcciones sobre nombres de personajes, genero o detalles visuales).
- Tres modos de persona configurables mediante System Prompt (frecuencia alta, media y baja) para alternar entre estilo y productividad.
- Rechazo de contenido sensible (menores, violencia explicita, ensalzamiento de violencia) y tratamiento humoristico de imagenes sexualmente sugerentes sin inventar ropa.
- No se ha documentado soporte explicito de tool calling o function calling, aunque al heredar de Gemma 4 IT podria ser compatible con chat templates con `--jinja`.

## Casos de uso

- Despliegue local en chat con imagenes: con `llama-server` y el `mmproj` BF16 se obtiene un asistente multimodal de 6,9–22,7 GB segun cuantizacion, util para analizar capturas de movil o memes en equipos de 12–24 GB de VRAM.
- Revision de contenido anime o ilustraciones: el modelo describe ropa, texto y detalles visibles sin completar lo que no aparece en el frame, lo que reduce falsos positivos en moderacion asistida.
- OCR en capturas de chat y pantallas moviles: los 560 tokens de imagen y el SigLIP congelado permiten transcribir mensajes y comentarios con fidelidad razonable.
- Bot de comunidad con personalidad fija: sin System Prompt el modelo mantiene una voz consistente, adecuado para integraciones en Discord o Telegram con contextos multironda.
- Generacion de descripciones humoristicas para datasets artisticos: util para etiquetar o describir bancos de imagenes con un estilo homogeneo sin inventos.
- Evaluacion comparativa de VLM ajustados: al ofrecer safetensors bf16 y GGUF completos, sirve como referencia de experimento LoRA + DPO sobre Gemma 4 en pipelines de investigacion.
- Asistente creativo para chino/ingles: redaccion de respuestas con tono seco y comentarios culturales para foros y redes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta cifras cualitativas de reduccion de alucinacion y tasa de rechazo, sin metricas cuantificadas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (datos del autor): Q4_K_M 6,9 GB de archivo y ~8,4 GB en uso, Q6_K 9,1 GB, Q8_0 12,1 GB, BF16 22,7 GB; safetensors bf16 ~23 GB de pesos.
- GPU recomendadas por version:
  - Q4_K_M: tarjetas de 12 GB (RTX 3060, RTX 4070, T4) o Mac con 16 GB de memoria unificada.
  - Q6_K: tarjetas de 16–24 GB (RTX 4080, RTX 4090, L4), throughput observado ~22 tok/s en L4, o Mac con 24 GB o mas.
  - Q8_0: 24 GB (RTX 3090, RTX 4090, L4) o Mac con 32 GB o mas.
  - BF16: 32–48 GB de VRAM o Mac con 48 GB o mas.
  - safetensors bf16: 24–32 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, RTX 3060/4070 con Q4_K_M, RTX 4080/4090 con Q6_K y Q8_0.
- Despliegue: llama.cpp/llama-server para GGUF (build con soporte Gemma 4 `gemma4uv`, con `--jinja`, `--reasoning-budget 0`, `--image-max-tokens 560` y `-ub 1024`); Transformers, vLLM, SGLang y MLX para los safetensors bf16.
- Parametros de muestreo recomendados: temperature 0,65, top_p 0,88, repeat_penalty 1,06. Latencia no disponible salvo el throughput de ~22 tok/s en L4 con Q6_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| RepressedMouse-v2 | no disponible (base 12B segun modelo de referencia) | 16.384 en despliegue recomendado | apache-2.0 | safetensors bf16, GGUF Q4_K_M/Q6_K/Q8_0/BF16 | Fine-tune con DPO sobre Gemma 4 12B IT |
| google/gemma-4-12B-it | 12B (inferido del nombre del base, no verificado en la fuente) | no disponible | apache-2.0 | safetensors | Base oficial; sin personalidad adaptada ni GGUF publicados en la informacion disponible |
| Eas00000n/RepressedMouse (v1.0) | no disponible | no disponible | apache-2.0 (heredada del repo) | no disponible | Version previa con encoder visual parcialmente entrenado por error; v2 lo corrige |

No se dispone de benchmarks comparativos publicados en la informacion proporcionada, por lo que la comparacion es estructural.

## Limitaciones y advertencias

- El ajuste se centra en dos idiomas (zh, en); el castellano no figura entre los idiomas soportados y puede degradarse en calidad.
- El modo de respuesta recomendado desactiva la cadena de razonamiento con etiquetas think; activar el modo thinking podria degradar el formato esperado de la persona.
- Riesgo de alucinacion visual persistente en imagenes ambiguas o muy recortadas, aunque el autor afirma haberlo reducido con datos DPO; no hay benchmarks publicados que lo cuantifiquen.
- La persona por defecto (humor pseudoa academico y contenido sugerente) no es adecuada para entornos profesionales o corporativos sin cambiar al modo bajo via System Prompt.
- Riesgo de contenido sensible: incluso con filtros declarados, el modelo esta especializado en conversaciones sobre imagenes anime con tematica sexualmente sugerente, lo que puede complicar el cumplimiento de politicas de uso.
- Licencia Apache 2.0 permite uso comercial, pero no se ha verificado que las imagenes de entrenamiento compartan la misma licencia; el autor declara solo la licencia del codigo y pesos.
- El repositorio esta recien creado (2027-01-02, 0 descargas y 0 likes), por lo que no hay validacion independiente ni revision de la comunidad.
- Requiere builds recientes de llama.cpp con soporte Gemma 4 y validacion concreta de `token_type[106] == 3`; builds antiguos produciran ceguera del modelo respecto a las imagenes.
- Tamanos de contexto muy largos (>16K) no han sido validados en la informacion proporcionada.
- Advertencia del autor sobre criptomonedas o tokens falsos asociados al nombre del proyecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eas00000n/RepressedMouse-v2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Version anterior: https://huggingface.co/Eas00000n/RepressedMouse
- Autor en X/Twitter: https://x.com/Remake___
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp/releases
