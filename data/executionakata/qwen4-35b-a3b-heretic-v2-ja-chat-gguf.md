# executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF es una cuantizacion GGUF publicada por el usuario executionakata sobre el modelo MoE Qwen4-35B-A3B (35B de parametros totales, 3B activos). El autor parte de la variante sin censura OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF y aplica una optimizacion de la capa `output.weight` orientada a forzar respuestas en japones y reducir las fugas de ingles, chino y caracteres de relleno en tareas de chat, rol y prosa creativa.

El ajuste se realiza sin entrenamiento: todas las capas Transformer y la matriz PLE del segundo shard permanecen identicas bit a bit al modelo base, y solo se modifica la matriz de salida mediante una combinacion de filas anuladas, filas atenuadas y filas protegidas. Esto elimina 53.492 filas de vocabulario y atenua otras 134.316, manteniendo intactos 60.512 tokens japoneses y de uso cotidiano.

Su relevancia es practica: ofrece una alternativa lista para llama.cpp, LM Studio u Ollama con licencia Apache-2.0, con tres cuantizaciones (UD-Q4_K_XL, UD-Q5_K_XL y UD-Q8_K_XL) que van de 36,24 GB a 62,29 GB, pensada para despliegues en japones donde las fugas idiomaticas del modelo base degradan la calidad percibida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) con matriz PLE (`per_layer_token_embd.weight`) en el segundo shard |
| Parametros totales | 56.376.690.560 en pesos completos (metadatos del Hub); el modelo se denomina comercialmente 35B-A3B |
| Parametros activos | 3B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (`output.weight` en `Q6_K`, PLE en `IQ4_NL`), `UD-Q5_K_XL` (`output.weight` en `Q8_0`, PLE en `Q5_1`), `UD-Q8_K_XL` (`output.weight` y PLE en `Q8_0`) |
| Idiomas soportados | japones (ja) e ingles (en); en la practica, orientado a salida monoideosmatica en japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, sharded en dos archivos por cuantizacion (tamano total: 36,24 GB / 43,20 GB / 62,29 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos con 56.376.690.560 parametros almacenados y 3B activos por token, distribuido en 40 capas Transformer (`blk.0` a `blk.39`) mas una matriz PLE (`per_layer_token_embd.weight`) ubicada en el segundo shard. La cuantizacion UD-Q4_K_XL usa `IQ4_NL` para el PLE, `Q6_K` para `output.weight` y cuantizaciones mixtas para el resto de tensores; las variantes UD-Q5_K_XL y UD-Q8_K_XL elevan la precision del PLE y de la matriz de salida.

No hay entrenamiento ni fine-tuning en esta version (etiquetada `v0.5.0 Track B`): todas las capas Transformer y la matriz PLE son 100% identicas bit a bit al modelo base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF. La unica alteracion es `output.weight`, modificada mediante el kit Qwen4-35B-A3B-ja-kit v0.5.0 con la opcion `--profile novel` (lista de permitidos invertida), una sonda especifica `probe_ja_v2_heretic.npz` y CVEC desactivado. La intervencion anula exactamente 53.492 filas (incluidos 252 prefijos UTF-8 estaticos), atenua condicionalmente 134.316 filas (ingles, simbolos de escape, acentos europeos y caracteres chinos del grupo A) y conserva 60.512 filas de japones, abreviaturas cotidianas y tokens especiales. El objetivo es eliminar las fugas de idioma y los caracteres de relleno que aparecen cuando el modelo intenta escapar del japones, manteniendo el muestreo recomendado en T=1.0.

## Capacidades

- Generacion de texto y conversacion multi-turno en japones con supresion activa de fugas a ingles, chino y simbolos de relleno.
- Escritura creativa y prosa larga (etiqueta `creative-writing`), con perfil orientado a novela y rol.
- Compatibilidad con etiquetas think para modo de razonamiento, segun la model card del autor.
- Soporte de `llama.cpp`, LM Studio, Ollama y formato nativo Strata para la capa de salida.
- Uso como base MoE con cuantizacion UD (Unsloth Dynamic) y tabla de imatrix.
- Compatibilidad con endpoints compatibles (etiqueta `endpoints_compatible`).
- Capacidad multimodal opcional: el `mmproj` de vision no va incluido y debe tomarse sin modificar del modelo base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF.
- No se documentan de forma especifica capacidades de codigo, matematicas o tool calling; la model card remite a la variante `executionakata/Qwen4-35B-A3B-ja-coding-GGUF` para uso de programacion y proposito general.

## Casos de uso

- Asistentes conversacionales en japones: el modelo aplica una matriz de salida filtrada que elimina 53.492 tokens y penaliza fugas a ingles y chino, de modo que un bot de atencion al cliente en japones mantiene la conversacion en el idioma esperado sin mezclar caracteres extranjeros.
- Escritura creativa y novela: la configuracion `--profile novel` reduce la perplexidad en `ja_novel` de 39,177 a 36,684 y las apariciones de ingles por cada 1.000 tokens de 3,18 a 0,58, lo que la hace adecuada para generacion de capitulos, dialogos y narracion en japones.
- Generacion de personajes y roleplay en japones: la combinacion de modelo sin censura y vocabulario forzado resulta util para juegos de rol por texto y simuladores de personaje donde se necesita tono consistente y registro coloquial.
- Despliegue local en GPU de consumo: la variante UD-Q4_K_XL ocupa 36,24 GB en dos shards y se ejecuta con llama.cpp; en la prueba de humo con llama-server y CUDA 13 (version 2.86.1) se cargó en 6,5 segundos y generó entre 12,2 y 13,0 tok/s.
- Servicios de escritura asistida en japones: con `top_k=20` y temperatura 1,0 se obtiene texto sin fugas linguisticas, adecuado para redaccion de articulos, guiones y correos en japones.
- Integracion con LM Studio y Ollama: los archivos GGUF por shards permiten cargar el modelo desde interfaces de escritorio y servidores locales para prototipado rapido sin depender de API externa.
- Evaluacion de entornos sin censura: el modelo hereda el comportamiento del base Heretic-v2 y sirve como referencia en investigacion sobre sesgo y filtrado de contenido, siempre asumiendo las advertencias legales y de seguridad asociadas.

## Benchmarks y rendimiento

Los datos publicados proceden de `quant_quality.py` sobre 5.994 posiciones con `UD-Q4_K_XL`, comparados con el modelo base Heretic-v2 sin modificar, con CVEC desactivado.

| Metrica | v0.5.0 Track B | Base Heretic-v2 |
|---|---|---|
| `code` Top-1 / KL / PPL | 98,30% / 0,00246 / 1,973 | Top-1 no disponible / KL no disponible / PPL 1,980 |
| `english` Top-1 / KL / PPL | 97,40% / 0,00180 / 5,482 | No disponible |
| `agent` Top-1 / KL | 99,30% / 0,00216 | No disponible |
| `ja_novel` PPL | 36,684 (-6,36%) | 39,177 |
| `ja_novel` ingles por 1k tokens (k=20) | 0,58 (-81,8%) | 3,18 |
| Top-64 palabras prohibidas (5.994 posiciones) | 0 | 1.361 |

Rendimiento medido con llama-server: carga en 6,5 segundos, generacion a 12,2-13,0 tok/s en UD-Q4_K_XL. En la combinacion de UD-Q4_K_XL con PLE Q8_0 sin modificar (21,76 GB) los resultados son: `ja_novel` PPL 36,754 (-6,27%), fugas de ingles 0,38 (-85,4%) y 0/5.994 palabras prohibidas. El autor indica que UD-Q5_K_XL y UD-Q8_K_XL superan la verificacion de diffs sobre 248.320 filas sin errores, pero no se han medido con generacion en GPU real.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 40 GB para UD-Q4_K_XL (36,24 GB de pesos), 48 GB para UD-Q5_K_XL (43,20 GB) y 70-80 GB para UD-Q8_K_XL (62,29 GB), considerando el contexto adicional.
- GPU recomendadas: A100/H100 de 80 GB para Q8_K_XL; A100 de 40 GB o GPU de 48 GB para Q5_K_XL; RTX 4090 (24 GB) solo con cuantizaciones menores no publicadas en este repositorio.
- Cabecera en consumer GPU: no cabe en una RTX 4090 de 24 GB con las tres cuantizaciones oficiales; requiere al menos dos GPU consumer o un apilamiento en sistema con 48-64 GB de VRAM o RAM para offload mixto.
- Ordenadores de despliegue: llama.cpp y llama-server (validado con CUDA 13, version 2.86.1), LM Studio, Ollama y formato Strata para la capa de salida.
- Latencia y throughput observados: 6,5 segundos de carga y 12,2-13,0 tok/s generando con UD-Q4_K_XL en llama-server.
- Configuracion de muestreo recomendada: temperatura 1,0, top_p 0,95, top_k 20, min_p 0,0 y repeat_penalty 1,0; con `reasoning_budget_tokens` de 1536 a 2048 en respuestas cortas y 4096 en textos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF | 56.376.690.560 totales / 3B activos | No disponible | PPL ja_novel 36,684; 0/5.994 palabras prohibidas | Apache-2.0 | GGUF en el Hub (5.173 descargas) |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF | Base, mismos parametros | No disponible | PPL ja_novel 39,177; 1.361 palabras prohibidas | No disponible en esta ficha | GGUF en el Hub |
| executionakata/Qwen4-35B-A3B-ja-coding-GGUF | Base, mismos parametros | No disponible | Orientado a programacion, sin datos en esta ficha | Apache-2.0 (segun autor) | GGUF en el Hub |
| Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF | Base, mismos parametros | No disponible | Version v0.6.0 con LoRA japones; sin datos en esta ficha | Apache-2.0 | GGUF UD, GSQ-RCO y Strata en el Hub |

## Limitaciones y advertencias

- Modelo sin censura: la model card proviene de una variante "Uncensored-Heretic" y puede generar contenido no filtrado; su uso en produccion exige politicas de moderacion y evaluacion legal segun el pais.
- El comportamiento del token de salida no garantiza coherencia gramatical completa: aunque se eliminan fugas a ingles y chino, la calidad en japones depende del modelo base y de la sonda aplicada.
- La medicion en GPU real solo se ha realizado con UD-Q4_K_XL; las variantes UD-Q5_K_XL y UD-Q8_K_XL solo tienen validacion de diff, no generacion medida.
- La tendencia de `Heretic-v2` a extender el bloque think en tareas largas o con restricciones estrictas de longitud exige configurar `reasoning_budget_tokens` y recomienda CVEC desactivado.
- Con temperaturas bajas (por ejemplo 0,6) en contextos de mas de 12K se documentan bucles de repeticion de simbolos; debe mantenerse T=1,0 y top_k=20 o min_p>=0,01.
- El mmproj de vision, si se necesita, debe descargarse sin modificar desde el modelo base, ya que no se incluye en este repositorio.
- El repositorio ocupa 141,7 GB en total y se divide en shards, lo que exige espacio en disco y descarga de ambos archivos por cuantizacion.
- Capacidades multiive en japones e ingles; no se documenta soporte fiable de otros idiomas ni de tool calling.
- Riesgo de alucinacion derivado del modelo base, sin evaluacion especifica de veracidad publicada en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- Modelo base sin censura: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Kit de herramientas y efectos: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Release v0.6.0: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit/releases/tag/v0.6.0
- Variante de programacion: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Variante v0.6.0 estandar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Variante v0.6.0 SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Variante GSQ-RCO: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante SC117 GSQ-RCO: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Variante SC117 Strata: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Variante CHiPS: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
