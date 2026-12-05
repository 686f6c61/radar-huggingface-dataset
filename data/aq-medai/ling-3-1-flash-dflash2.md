# AQ-MedAI/Ling-3.1-flash-DFlash2

## Resumen

Ling-3.1-flash-DFlash2 es un modelo borrador (draft model) entrenado por AQ-MedAI para acelerar la inferencia del modelo objetivo Ling-3.1-Flash mediante decodificación especulativa. No es un modelo conversacional autónomo: su función es proponer tokens candidatos que el modelo grande verifica en paralelo, reduciendo la latencia por token generado sin alterar la distribución de salida cuando el esquema de verificación es correcto.

El modelo se publica bajo licencia MIT, con pesos en formato safetensors y un total de 1.172.260.096 parámetros (aproximadamente 1,17 mil millones), lo que lo sitúa en un rango manejable para ejecutarse junto al modelo objetivo en la misma GPU o en una GPU auxiliar. El repositorio ocupa 2,3 GB. La model card lo describe como un draft basado en la familia Qwen3 (etiqueta `qwen3` en Hugging Face) con código personalizado (`custom_code`), integrado en SGLang 0.5.22 mediante el algoritmo especulativo DSPARK.

Su relevancia es operativa: la decodificación especulativa es una de las técnicas más eficaces para reducir la latencia en despliegues de producción de modelos grandes, y este draft está ajustado específicamente a Ling-3.1-Flash. La model card reporta que las configuraciones de 5 y 7 tokens de borrador superan a las líneas base AR y MTP en todas las combinaciones de benchmark y concurrencia evaluadas, con decodificación greedy (T = 0) y concurrencia 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en la familia Qwen3 (etiqueta `qwen3`), con código personalizado; actúa como draft para decodificación especulativa |
| Parametros totales | 1.172.260.096 (aprox. 1,17 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,3 GB |
| Modelo objetivo | Ling-3.1-Flash |
| Algoritmo especulativo | DSPARK (SGLang) |
| Bloques de borrador evaluados | 6 (5 tokens de draft) y 8 (7 tokens de draft) |

## Arquitectura y entrenamiento

El modelo es un draft de decodificación especulativa construido sobre una arquitectura Transformer de la familia Qwen3, según la etiqueta del repositorio, con código personalizado que implementa la lógica de bloques de borrador de DFlash2. En DFlash2 el bloque de borrador incluye un token ancla, de modo que un tamaño de bloque 6 corresponde a 5 tokens de borrador y un tamaño de bloque 8 corresponde a 7 tokens de borrador, tal como se especifica en la configuración de evaluación de la model card.

El entrenamiento es propio ("self-trained") y está orientado a imitar el comportamiento de Ling-3.1-Flash en la propuesta de tokens. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. La evaluación se realiza con decodificación greedy (T = 0), concurrencia 32 y seis benchmarks: GSM8K, MATH500, MBPP, HumanEval, MT-Bench y C-Eval, midiendo la longitud media aceptada (τ). La innovación principal es la integración con el algoritmo DSPARK de SGLang, que gestiona la verificación de bloques de borrador contra el modelo objetivo.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Ling-3.1-Flash; no está pensado para uso directo como modelo generativo.
- Aceleración de inferencia en cargas de razonamiento matemático (GSM8K, MATH500), generación de código (MBPP, HumanEval), diálogo (MT-Bench) y conocimiento (C-Eval), según los benchmarks evaluados.
- Soporte de dos configuraciones de bloque: 6 (5 tokens de borrador) y 8 (7 tokens de borrador).
- Integración nativa con SGLang 0.5.22 mediante `--speculative-algorithm DSPARK`.
- Compatibilidad con despliegue tensor-parallel y expert-parallel (`--tp 8`, `--ep 8`) en el ejemplo de la model card.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento propio; estas dependen del modelo objetivo Ling-3.1-Flash.

## Casos de uso

- Reducción de latencia en serving de Ling-3.1-Flash: desplegar el draft junto al modelo objetivo en SGLang con DSPARK permite generar varios tokens por paso de verificación, lo que disminuye el tiempo por token en producción sin cambiar la salida verificada.
- Razonamiento matemático en producción: la model card evalúa GSM8K y MATH500, por lo que el draft está ajustado para cargas donde las respuestas requieren cadenas de razonamiento largas y la latencia por token es crítica.
- Generación de código asistida: con MBPP y HumanEval en el conjunto de evaluación, es adecuado para autocompletado y generación de código en IDE o pipelines de CI/CD donde se requiere baja latencia interactiva.
- Chatbots de atención al cliente: MT-Bench forma parte de la evaluación, de modo que el draft puede acelerar conversaciones multi-turno servidas con Ling-3.1-Flash en un endpoint de chat.
- Evaluación de conocimiento en dominios chinos: C-Eval está incluido en los benchmarks, lo que indica ajuste para cargas de conocimiento en ese idioma (aunque el modelo no declara idiomas soportados).
- Despliegue con alta concurrencia: la evaluación se realizó con concurrencia 32, un escenario representativo de servicios con múltiples usuarios simultáneos donde el throughput agregado importa más que la latencia individual.
- Experimentación en investigación sobre decodificación especulativa: sirve como referencia para comparar DSPARK frente a líneas base AR y MTP en un modelo objetivo concreto.

## Benchmarks y rendimiento

La model card reporta que las configuraciones de 5 y 7 tokens de borrador superan a las líneas base AR y MTP en todas las combinaciones de benchmark y concurrencia evaluadas, pero los resultados numéricos se presentan únicamente como imágenes incrustadas y no como tablas de texto, por lo que no es posible extraer cifras concretas de longitud media aceptada (τ).

| Benchmark | Metrica | Resultado numerico |
|---|---|---|
| GSM8K | Longitud media aceptada (τ) | no disponible (solo figura) |
| MATH500 | Longitud media aceptada (τ) | no disponible (solo figura) |
| MBPP | Longitud media aceptada (τ) | no disponible (solo figura) |
| HumanEval | Longitud media aceptada (τ) | no disponible (solo figura) |
| MT-Bench | Longitud media aceptada (τ) | no disponible (solo figura) |
| C-Eval | Longitud media aceptada (τ) | no disponible (solo figura) |

Configuración de evaluación declarada: modelo objetivo Ling-3.1-Flash, temperatura T = 0 (greedy), concurrencia 32, bloques de 6 y 8.

## Requisitos de hardware

- VRAM estimada para el draft: con 1,17 mil millones de parámetros en safetensors de precisión completa (BF16/FP16), el peso ocupa aproximadamente 2,3 GB; en FP8 o cuantización de 8 bits bajaría a unos 1,2 GB, y en 4 bits a unos 0,6 GB (estimación, no confirmada por el autor).
- La VRAM total del despliegue debe sumar la del modelo objetivo Ling-3.1-Flash, cuyas dimensiones no se detallan en la información disponible.
- GPU recomendadas: el ejemplo de la model card usa `--tp 8` y `--ep 8`, lo que implica un despliegue multi-GPU (por ejemplo, 8×A100/H100) para el conjunto objetivo más draft.
- GPU de consumo: el draft por sí solo cabría en GPUs consumer con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), pero el modelo objetivo determina el requisito real.
- Opciones de despliegue: SGLang 0.5.22 con `--speculative-algorithm DSPARK` y `--speculative-draft-model-path`; requiere CUDA 12.0+ y PyTorch 2.0+. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo se indica que ambas configuraciones de borrador superan a AR y MTP en longitud media aceptada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.1-flash-DFlash2 | 1,17 B | no disponible | Draft especulativo para Ling-3.1-Flash (DSPARK) | MIT | Hugging Face |
| Draft MTP de Ling-3.1-Flash | no disponible | no disponible | Draft multi-token prediction (linea base) | no disponible | no disponible |
| Decodificacion autorregresiva (AR) | no aplica | no disponible | Linea base sin especulacion | no aplica | no aplica |

No se dispone de información sobre otros drafts públicos comparables con parámetros, contexto y rendimiento verificables; la comparación cuantitativa frente a AR y MTP se limita a la afirmación cualitativa de la model card.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: usarlo sin el modelo objetivo Ling-3.1-Flash y sin el algoritmo DSPARK no produce resultados válidos.
- Los resultados de benchmarks solo se publican como imágenes; no hay cifras verificables en texto.
- No se documentan sesgos, composición del dataset de entrenamiento ni riesgos de alucinación específicos; al heredar el comportamiento del modelo objetivo, los sesgos de este se trasladan a la salida final.
- No se declaran idiomas soportados; la presencia de C-Eval sugiere cobertura de chino, pero no está confirmado.
- No se documenta longitud de contexto ni tipos de cuantización soportados.
- El despliegue depende de una versión concreta de SGLang (0.5.22) y de `--trust-remote-code`, lo que implica ejecutar código personalizado del repositorio.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía ni soporte del autor.
- El repositorio tiene un volumen de descargas muy bajo (162) y un solo like, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AQ-MedAI/Ling-3.1-flash-DFlash2
- Imagen de resultados 1: https://cdn-uploads.huggingface.co/production/uploads/65f1a316dee08f47d51aafa6/nWhNTJ8YKMRDAQgs308lV.png
- Imagen de resultados 2: https://cdn-uploads.huggingface.co/production/uploads/65f1a316dee08f47d51aafa6/HLBPfmkaLBZxIv2aZsLAZ.png
