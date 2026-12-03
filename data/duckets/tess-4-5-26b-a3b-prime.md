# Duckets/Tess-4.5-26B-A3B-Prime

## Resumen

Tess-4.5-26B-A3B-Prime es un checkpoint fusionado (merge) del modelo multimodal Tess-4.5-26B-A3B, desarrollado originalmente por Migel Tissera (Continuity Research), al que se le ha incorporado el adaptador LoRA "Prime" de nokeepai, disenado para mitigar el problema de los bucles degenerados ("doom loops") en la generacion. El resultado es un modelo de arquitectura MoE (Mixture of Experts) con 26.388.646.440 parametros totales, de los cuales aproximadamente 3.000 millones estarian activos por token segun la nomenclatura A3B del nombre, y con capacidad de procesamiento image-text-to-text.

El modelo se distribuye como un unico safetensors ya cuantizado en formato mixto: capas de expertos en NVFP4 (capas 0-19), expertos en MXFP8 (capas 20-23) y atencion en BF16. Esta publicacion por parte del usuario Duckets tiene como objetivo preservar el resultado exacto del merge tal como lo escribio el script de fusion, de modo que terceros puedan convertirlo a MLX o GGUF, o inspeccionar el delta introducido por el LoRA. La version lista para ejecutar en MLX/Splash se publica en un repositorio separado.

La relevancia de esta ficha radica en que documenta una tecnica concreta de mitigacion de bucles degenerados mediante la fusion de un adaptador de bajo rango sobre un modelo base multimodal, con verificacion byte a byte del proceso de merge y con un estudio A/B que cuantifica la reduccion de tokens generados en tareas de depuracion multi-paso (hasta un 64 % menos de tokens a temperatura 0.6). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Inkling-2-Mini; pesos mixtos NVFP4/MXFP8/BF16 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), BF16 (atencion); 8-bit declarado en tags; convertible a MLX/GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (archivo unico `model-00001-of-00001.safetensors`, 19,6 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint `migtissera/Tess-4.5-26B-A3B` (commit `aa4682763e42c4efd0bf8209d8aa5986f731c691`), que a su vez deriva de la familia Inkling-2-Mini de Thinking Machines Lab. La arquitectura es un transformer con capas de mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. El checkpoint publicado conserva el layout del vendor original: expertos en NVFP4 para las capas 0-19, expertos en MXFP8 para las capas 20-23 y atencion en BF16.

El proceso de entrenamiento adicional consiste en la fusion del adaptador LoRA "Prime" (`lora-v3-fix`, rank 32, alpha 32, all-linear) procedente de `nokeepai/Inkling-2-Mini-Unbound`. La fusion se realizo con el script `merge_adapter.py` usando `--parts attn_experts --rounding stochastic --seed 0 --device cpu`. El informe de merge (`merged.merge_report.json`) certifica `MERGE_OK` con 240 tensores reescritos y verificados byte a byte, y 1.004 tensores intactos byte-identicos. La supervivencia del delta del LoRA tras la recuantizacion fue de 1.000 en atencion (BF16), 0.998 en expertos MXFP8 y 0.944 en expertos NVFP4, lo que confirma que el efecto del adaptador no es ruido de redondeo. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base ni sobre el dataset utilizado en el finetune.

Una decision tecnica destacable es la eliminacion de `mtp_config` del `config.json` y la no inclusion de `mtp.safetensors`: los pesos de Multi-Token Prediction no se trasladan a las builds MLX/Splash, que emparejan su propio draft DFlash2 para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de entrada multimodal image-text-to-text.
- Razonamiento matematico basico y multi-paso (verificado en pruebas A/B con operaciones como 17x23 y raiz de 169).
- Depuracion y correccion de codigo en escenarios multi-paso (caso de prueba de "multi-step debugging fix").
- Modo de pensamiento privado ("thinking") con limite recomendado de 4096 tokens.
- Mitigacion de bucles degenerados gracias al adaptador Prime (comportamiento "anti-overthinking").
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de audio.

## Casos de uso

- Depuracion de codigo en pipelines de desarrollo: el modelo reduce el numero de tokens de razonamiento en tareas de correccion multi-paso (hasta un 64 % menos a temperatura 0.6), lo que abarata la integracion en asistentes de CI/CD o revision de parches.
- Asistentes conversacionales en ingles: el modelo mantiene tono y "voz" estables tras el merge, segun el estudio A/B, lo que lo hace apto para chatbots de atencion al cliente en ese idioma.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, puede emplearse para generar descripciones, responder preguntas sobre capturas o extraer informacion de documentos escaneados.
- Razonamiento matematico asistido: util para tutoria o verificacion de calculos simples y multi-paso, con la salvedad de que el modo Prime anade algo mas de pensamiento en operaciones triviales.
- Despliegue en hardware Apple Silicon: la existencia de una build MLX/Splash lista para ejecutar permite usar el modelo en estaciones Mac para prototipado local.
- Investigacion sobre mitigacion de bucles degenerados: el repositorio preserva el merge y el informe de fidelidad, lo que permite reproducir el experimento y estudiar la supervivencia del delta del LoRA tras recuantizacion NVFP4/MXFP8.
- Generacion de codigo con control de verbosidad: el ajuste anti-overthinking resulta util en entornos donde el coste por token generado es critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente proporciona un estudio A/B de consumo de tokens frente al Tess original, con builds MLX 4-bit en la misma maquina, `top_p` 1.0 y todas las ejecuciones terminadas en `stop` con respuesta correcta:

| Prompt | Temp | Tess original (tokens) | Tess-Prime (tokens) | Variacion |
|---|---|---|---|---|
| Matemáticas (17x23, raiz de 169) | 0.6 | 123 | 154 | +25 % |
| Depuracion multi-paso | 0.6 | 880 | 321 | -64 % |
| Chat / identidad | 0.6 | 146 | 152 | +4 % |
| Matematicas | 1.0 | 141 | 185 | +31 % |
| Depuracion multi-paso | 1.0 | 696 | 536 | -23 % |
| Chat / identidad | 1.0 | 171 | 150 | -12 % |

La velocidad de decodificacion reportada es de aproximadamente 44-46 tokens por segundo en ambos modelos sobre la build MLX 4-bit.

## Requisitos de hardware

- El repositorio ocupa 19,6 GB en safetensors, con expertos ya cuantizados en NVFP4/MXFP8 y atencion en BF16; la VRAM necesaria para inferencia completa en ese formato rondaria los 20 GB, aunque no se proporciona una cifra oficial.
- Para builds MLX 4-bit (la version Splash) el requisito de memoria es sustancialmente menor, lo que permite ejecucion en Apple Silicon de gama alta; no se especifica el modelo de chip concreto.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar ejecucion en GPUs con 24 GB o mas (RTX 4090, A100 40 GB, H100), pero el autor no lo confirma.
- Opciones de despliegue documentadas: MLX/Splash (build lista en `Duckets/Tess-4.5-26B-A3B-Prime-Splash`); el autor menciona la posibilidad de convertir a GGUF. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: aproximadamente 44-46 tok/s en decodificacion sobre MLX 4-bit en la maquina del autor.
- Ajustes recomendados: temperatura 0.6, `top_p` 1.0, limite de pensamiento 4096. Evitar temperatura 0 por riesgo de bucles degenerados en versiones anteriores de Inkling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime | 26,4 B (MoE, ~3 B activos) | no disponible | safetensors NVFP4/MXFP8/BF16 | Apache-2.0 | Objeto de esta ficha; incorpora LoRA anti-bucle |
| Tess-4.5-26B-A3B (original) | 26,4 B (MoE) | no disponible | safetensors | Apache-2.0 | Base sin el adaptador Prime; genera mas tokens en depuracion multi-paso (880 frente a 321 a temp. 0.6) |
| Inkling-2-Mini (base de la familia) | no disponible | no disponible | no disponible | no disponible | Modelo original de Thinking Machines Lab del que deriva Tess |
| Inkling-2-Mini-Unbound (nokeepai) | no disponible | no disponible | no disponible | no disponible | Origen del LoRA `lora-v3-fix` (rank 32, all-linear) fusionado en este checkpoint |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria (por ejemplo, otros MoE multimodales de ~26 B) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta multilingue.
- El modelo puede entrar en bucles degenerados a temperatura 0 (comportamiento heredado de versiones previas de Inkling); el autor recomienda no usar decodificacion greedy.
- El adaptador Prime incrementa el consumo de tokens en tareas triviales (matematicas simples): +25 % a temp. 0.6 y +31 % a temp. 1.0 en el estudio A/B.
- La cuantizacion NVFP4 de las capas 0-19 reduce la supervivencia del delta del LoRA al 0.944, por debajo de la atencion BF16 (1.000); el efecto del adaptador es algo menor en esas capas.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico; no debe asumirse en produccion.
- No hay datos publicados de benchmarks estandar ni de longitud de contexto, lo que limita la evaluacion objetiva frente a alternativas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se trata de un finetune conversacional sin evaluaciones de fidelidad factual publicadas.
- Aunque la licencia es Apache-2.0, el modelo base y el adaptador tienen sus propias condiciones; conviene verificar la procedencia de `migtissera/Tess-4.5-26B-A3B` y `nokeepai/Inkling-2-Mini-Unbound` antes de uso comercial.
- El checkpoint omite los pesos MTP y modifica `config.json`; no es un espejo exacto del modelo base en ese aspecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Build MLX/Splash lista para ejecutar: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime-Splash
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Repositorio del adaptador Prime: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Documentacion del problema de doom-loop: archivo `DOOM-LOOP.md` incluido en el repositorio
- Informe de merge: archivo `merged.merge_report.json` incluido en el repositorio
