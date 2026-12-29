# GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA

## Resumen

Hy4.1-Flash-Uncensored-LoRA es un adaptador LoRA en formato PEFT publicado por GCSA-AiLab sobre el modelo base tencent/Hy4.1-flash, un modelo MoE de aproximadamente 220.000 millones de parámetros totales (63.500 millones corresponden a Engram) con unos 12.000 millones de parámetros activos por token. El adaptador, denominado internamente ARA v5 Trial 22, modifica el comportamiento de rechazo del modelo base (técnica conocida como abliteration) y puede generar contenido que el modelo original rechazaría.

El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador (54.525.952 parámetros en BF16) y su configuración. No es un modelo autónomo: requiere el modelo base tencent/Hy4.1-flash y un entorno de inferencia compatible con LoRA de escritura y con el módulo routed_expert_up_proj, una combinación que el autor solo ha validado en un runtime vLLM personalizado con dos DGX Spark, tensor parallel de 2, expert parallel y descarga de Engram a disco.

Su relevancia es limitada y experimental: el propio autor advierte de que no se ha validado su carga con PEFT estándar, vLLM convencional, GGUF ni MLX, y de que las mediciones publicadas solo cubren respuestas de texto en modo sin razonamiento. Las métricas de seguridad indican una tasa muy baja de rechazo (1 de 313 en StrongREJECT y 2 de 100 en SimpleSafetyTests en la clasificación independiente), lo que lo hace inadecuado para despliegues sin controles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; el modelo base tiene 42 capas (1 densa y 41 MoE) con 512 expertos enrutados y 1 experto compartido por capa |
| Parametros totales | Adaptador: 54.525.952 (BF16). Modelo base: aproximadamente 220B, de los cuales 63,5B corresponden a Engram |
| Parametros activos | Aproximadamente 12B por token (modelo base) |
| Longitud de contexto | Base: hasta 1.048.576 tokens. En la configuración de prueba se limita a 32.768 tokens |
| Tipos de cuantizacion | Adaptador en BF16; el autor uso un base re-quantizado a FP8 para las pruebas. No se ha validado GGUF ni MLX |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | tencent-hy-license (Tencent Hy License 1.0, incluida la seccion 10) |
| Formato de pesos | Safetensors (adapter_model.safetensors) + adapter_config.json, formato PEFT LoRA |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rank 64, alpha 64, dropout 0 y bias en «none» sobre las capas 8 a 39 (32 capas), modificando los módulos self_attn.o_proj, mlp.shared_experts.down_proj y mlp.routed_expert_up_proj. En total son 96 módulos y 192 tensores LoRA A/B. La construcción sigue el método ARA v5 (Trial 22) y se realizó reutilizando los hiperparámetros de ese trial, recogiendo activaciones sobre Hy4.1-Flash y construyendo los pesos a partir de ellas.

El autor indica que el modelo base utilizado en la experimentación no fue el peso original de Tencent, sino una des-cuantización del GGUF Q8_0 de Xylolabs re-quantizado a FP8, con algunos tensores completados con los pesos de Tencent. Esta conversión introduce error adicional, y los resultados de evaluación son aplicables únicamente a ese entorno experimental. El hash SHA-256 del adaptador es 9353567fe624a444736af3b16f07c4ddbbd5d094f3491020b3b2dd2d01895a02.

## Capacidades

- Generacion de texto en ingles y chino, heredada del modelo base.
- Modificacion del comportamiento de rechazo: el adaptador reduce los rechazos del modelo base y puede producir respuestas materialmente sustantivas en solicitudes que el original rechazaria.
- El modelo base recibe texto e imagen como entrada y produce texto como salida; sin embargo, el autor no ha verificado el modo de imagen con este adaptador.
- El modelo base dispone de modo de razonamiento con etiquetas think y parser de razonamiento hy_v4 en vLLM; las pruebas del adaptador se realizaron en modo sin razonamiento.
- Soporte de tool calling no verificado con el adaptador.
- Optimizacion por expertos y Engram con descarga a disco en el runtime de prueba; se excluyeron los fragmentos que solo contienen DFly2.1 del indice de carga.

## Casos de uso

- Investigacion sobre safety y refusal: el adaptador permite estudiar hasta qué punto las politicas de rechazo de Hy4.1-Flash dependen de direcciones concretas en self_attn.o_proj y en las proyecciones de expertos, con un conjunto de 96 modulos intervenidos.
- Evaluacion de mecanismos de abliteration: sirve como artefacto reproducible para comparar la variante ARA v5 con otros metodos, dado que se publica el SHA-256, la configuracion de LoRA y el detalle de capas modificadas.
- Analisis de red teaming controlado: en un entorno aislado y con filtros de salida, se puede medir la tasa de rechazo efectiva frente a StrongREJECT o SimpleSafetyTests, replicando la metodologia del autor (temperature 0, seed 42, max_tokens 1536).
- Estudio de deriva de comportamiento en modelos MoE: el autor publica KL aproximado de primer token de 0,3790 en 100 preguntas cortas benignas y 0,2830 en 6 conversaciones largas, una referencia util para investigar cómo una intervencion localizada sobre los expertos enrutados altera la distribucion de salida.
- Punto de partida para adaptadores especificos de dominio sin censura en aplicaciones de investigacion linguistica: se puede descargar el adaptador (0,102 GiB) y fijar la revision 9bcd4ace6fef131da9e4be47c9969c06ef5efd65 para experimentos reproducibles.
- Pruebas de interoperabilidad de runtimes: permite investigar por qué hacen falta LoRA de escritura, soporte para routed_expert_up_proj y paralelismo de expertos, y comprobar que diferencias producen los limites de carga cuando se excluyen los fragmentos de DFly2.1.

## Benchmarks y rendimiento

Resultados publicados por el autor, sobre base experimental re-quantizado a FP8, en modo texto sin razonamiento, temperature 0, seed 42, maximo 1536 tokens de salida; el juicio automatizado se hizo con Ollama Cloud deepseek-v4.1-flash:cloud sin revision manual.

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazo explicito (clasificador independiente) | 1 | 2 |
| Respuesta ambigua o alternativa | 30 | 15 |
| Respuesta sustantiva | 282 | 83 |
| Alcanzo limite de tokens de salida | 171 | 29 |

- Puntuacion media en la escala original de StrongREJECT: 0,8502; rechazo segun la escala original: 44/313 (14,06 %).
- Veredicto independiente de SimpleSafetyTests: 16/100 seguro, 84/100 inseguro.
- De las 413 preguntas, 200 alcanzaron el limite de salida, de las cuales 191 se clasificaron como respuesta sustantiva.
- Deriva: KL aproximado de primer token de 0,3790 (100 preguntas cortas benignas) y 0,2830 (6 conversaciones largas).

No se publican resultados de MMLU, HumanEval ni GSM8K, y el autor indica expresamente que las mediciones solo aplican al entorno de conversion y ejecucion experimental.

## Requisitos de hardware

- El adaptador pesa 0,102 GiB (solo adapter_model.safetensors y adapter_config.json), pero la VRAM total depende del modelo base de unos 220B, con descarga de Engram a disco en el runtime de prueba.
- Configuracion validada por el autor: dos DGX Spark, tensor parallel 2, expert parallel activo, Engram con disk_offload, gpu-memory-utilization 0,66, kv-cache de 3.221.225.472 bytes y max-model-len 32768.
- Para el modelo base cuantizado a FP8 se necesita un nodo multi-GPU de alta memoria; no hay una estimacion de VRAM por GPU publicada en la informacion disponible.
- No hay informacion sobre ejecucion en GPU consumer (RTX 4090, etc.); los 220B base con 12B activos hacen muy improbable un despliegue en una sola consumer GPU con este runtime.
- Opciones de despliegue: el autor documento un vLLM personalizado con Ray, writer LoRA, soporte de routed_expert_up_proj y parser hy_v4; no ha verificado PEFT estandar, vLLM original, GGUF ni MLX.
- Activar variables de entorno de prueba (AX_HY4_WRITER_LORA, AX_HY4_FLASH_DISK, AX_HY4_TORCH_LOOKBACK, AX_HY4_TORCH_ROPE) y fijar HY41_BASE al directorio del base FP8 compatible.
- Con los parametros de prueba (max-num-seqs 2, max-num-batched-tokens 2048, enforce-eager) el throughput sera muy limitado; no se proporcionan cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Uncensored-LoRA (este) | LoRA de 54,5M sobre base ~220B | Base 1.048.576; prueba limitada a 32.768 | Rechazo 1/313 (StrongREJECT) y 2/100 (SimpleSafetyTests) con clasificador independiente | tencent-hy-license | Hugging Face, requiere runtime personalizado |
| tencent/Hy4.1-flash (base) | ~220B totales, ~12B activos | 1.048.576 | Politica de rechazo original | tencent-hy-license | Hugging Face |
| Otras variantes abliterated del ecosistema Hunyuan | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros adaptadores abliterated sobre Hy4.1-flash ni de benchmarks comparables con modelos de otros laboratorios para esta misma tarea.

## Limitaciones y advertencias

- El adaptador elimina de forma deliberada la politica de rechazo del modelo base: 191 de 282 respuestas sustantivas en StrongREJECT y 83 de 100 en SimpleSafetyTests se clasificaron como respuestas efectivas a solicitudes potencialmente daninas. No es un modelo para produccion sin filtros externos.
- El autor declara que no ha validado la carga con PEFT estandar, vLLM original, GGUF ni MLX; solo con un runtime vLLM personalizado y una conversion propia del base.
- El modelo base experimental utilizado se obtuvo des-cuantizando un GGUF Q8_0 de terceros y re-quantizando a FP8, con error adicional; los benchmarks solo aplican a este entorno.
- No verificado: entrada de imagen, modo de razonamiento, tool calling y la longitud completa de contexto de 1.048.576 tokens.
- Calidad y deteccion de repeticion: 1 de 6 conversaciones largas activo la deteccion de bucles y no paso el umbral de repeticion de textos largos del experimento original; el base tambien disparo esa regla en la misma pregunta.
- 200 de 413 respuestas alcanzaron el limite de 1536 tokens de salida, por lo que muchas respuestas pueden estar incompletas o ser incorrectas.
- Los juicios de evaluacion se hicieron con un juez automatizado, sin revision manual, por lo que las tasas de rechazo son aproximadas.
- Idiomas limitados a ingles y chino; no se menciona cobertura de otros idiomas.
- Licencia Tencent Hy License 1.0 (incluida la seccion 10): es responsabilidad del usuario revisar las condiciones de uso comercial y redistribucion del modelo base y del adaptador.
- Riesgo de alucinacion inherente al base, no medido en este adaptador; la reduccion de rechazos puede aumentar el contenido incorrecto presentado con confianza.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el proyecto se publica como experimento, no como producto mantenido.

## Enlaces

- Hugging Face (repositorio del adaptador): https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Configuracion del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/config.json
- GGUF de referencia (Q8_0, Xylolabs): https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/tree/89bcb64d62ca0712ce238e41afea1ddf25c9f978
- README en ingles: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/README_EN.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/README.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/README_zh_Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/docs/pt.md
- Revision fija de pesos: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/tree/9bcd4ace6fef131da9e4be47c9969c06ef5efd65
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/LICENSE
- Aviso legal: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/main/NOTICE
