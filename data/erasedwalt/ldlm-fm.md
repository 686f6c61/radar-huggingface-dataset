# erasedwalt/ldlm-fm

## Resumen

LDLM-FM (Latent Diffusion Language Model Flow Map) es una familia de checkpoints de generacion de texto por difusion en espacio latente, disenada para generar texto en muy pocos pasos (ocho pasos en la configuracion recomendada). El autor del repositorio es erasedwalt y corresponde a la publicacion "How to Train Your Latent Flow Map for Few-Step Text Generation" (ICLR 2027), con codigo y receta de entrenamiento en GitHub.

El modelo parte de un maestro LDLM (latent diffusion language model) y lo destila en un flow map que conserva fijo el espacio latente aprendido por el maestro (variante LDLM-FM) o entrena conjuntamente el codificador latente con el flow map (variante LDLM-FM-A). Se distribuyen checkpoints separados para generacion incondicional sobre OpenWebText y para generacion condicional de programas Python a partir de problemas matematicos (TinyGSM, evaluado en GSM8K).

Su relevancia reside en el uso de difusion en latentes con flow maps para decodificacion en unos pocos pasos, un enfoque alternativo a la decodificacion autorregresiva token a token, y en las ablaciones sistematicas sobre self-conditioning, objetivos del maestro, alineacion del decodificador y profundidad de rollout. El modelo usa el tokenizador de GPT-2 y carga los pesos congelados de GPT-2 de forma separada, con un tamano de repositorio de 8,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de lenguaje en espacio latente con flow map (latent diffusion / flow map, destilado de un maestro LDLM) |
| Parametros totales | no disponible (el repositorio ocupa 8,6 GB e incluye 7 checkpoints; no se indica el numero de parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el ejemplo de generacion produce una muestra de 1.024 tokens) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos PyTorch en punto flotante; no se ofrecen versiones cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints propios); pesos congelados de GPT-2 cargados por separado desde Hugging Face |

## Arquitectura y entrenamiento

LDLM-FM es un modelo de difusion en espacio latente para texto, entrenado mediante destilacion de un maestro LDLM en un flow map que aproxima el flujo generador con un numero reducido de pasos. Cada checkpoint incluye el flow map, el codificador latente, dos decodificadores (uno latente y otro de tokens), estadisticas de normalizacion y una rejilla de tiempos de muestreo. La codificacion y decodificacion de tokens se apoyan en el tokenizador y los pesos congelados de GPT-2, que el cargador descarga aparte.

La model card documenta ablaciones sobre cuatro ejes: self-conditioning, objetivos del maestro, alineacion del decodificador y profundidad de rollout. De estas ablaciones se concluye que el espacio latente aprendido por LDLM ya funciona bien y no necesita adaptarse; adaptarlo durante la destilacion (variante LDLM-FM-A) mejora MAUVE en OpenWebText y pass@k con k grande en GSM8K, aunque la precision de una sola muestra puede bajar un poco. Ademas, la guia publica una muestra extraida de la parte de entrenamiento de GSM8K mediante ajuste fino con DDPO, sin codigo de entrenamiento DDPO en la release. No se indica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto incondicional en ingles sobre el dominio de OpenWebText.
- Generacion condicional de programas Python a partir de problemas matematicos (checkpoints TinyGSM), evaluada en GSM8K.
- Generacion en pocos pasos: ocho pasos de muestreo con el sampler PyTorch incluido, con parametros de guia (`w=3.5`), churn (`0.75`) y overshoot.
- Control de la generacion mediante guidance weight y churn, con una rejilla de tiempos de muestreo almacenada en el checkpoint.
- Soporte de decodificacion en espacio latente con dos decodificadores (latente y de tokens) y estadisticas de normalizacion.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Modelo unicamente en ingles.

## Casos de uso

- Investigacion en generacion de texto por difusion: reproduccion de resultados de la publicacion (MAUVE y diversidad en OpenWebText, pass@1 en GSM8K) con el codigo de evaluacion proporcionado.
- Generacion de texto en pocos pasos para prototipos: con ocho pasos de muestreo se puede integrar en un pipeline de generacion rapida sin decodificacion autorregresiva.
- Generacion de programas Python para problemas de aritmetica escolar: los checkpoints TinyGSM producen codigo ejecutable a partir de un enunciado, util para estudios de razonamiento numerico con verificacion por ejecucion.
- Estudio de diversidad y cobertura en generacion: la metrica pass@k con k grande y la diversidad reportada permiten analizar la cobertura de muestras en lugar de la precision top-1.
- Comprobacion de la influencia del espacio latente: comparando LDLM-FM y LDLM-FM-A se puede evaluar si adaptar el codificador latente merece la pena en una carga de trabajo concreta.
- Base para destilacion propia: el repositorio proporciona el maestro LDLM, lo que permite reentrenar flow maps sobre nuevos datos o dominios con la receta publicada.
- Evaluacion de robustness de generadores: las pruebas de sampler con distintos valores de churn, guidance y overshoot permiten estudiar el compromiso entre calidad y diversidad.

## Benchmarks y rendimiento

Resultados a ocho pasos publicados en la model card:

| Modelo | GSM8K pass@1 | OpenWebText gPPL | Entropia | Diversidad | MAUVE |
|---|---:|---:|---:|---:|---:|
| LDLM-FM | 33,7 ± 0,7 % | 44,3 | 5,45 | 0,30 | 0,86 |
| LDLM-FM-A | 32,3 ± 1,1 % | 43,6 | 5,42 | 0,29 | 0,92 |

Notas: los valores de GSM8K son medias de test con intervalos de confianza del 95 % sobre cinco semillas de muestreo (tabla 11 de la publicacion). Las metricas de OpenWebText usan 1.000 muestras incondicionales por modelo con churn 0,75 y guidance weight 3,5 (tabla 3); la perplexity generativa se mide bajo GPT-2 Large. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

Checkpoint adicional DDPO (`gsm/ldlm-fm-a-ddpo.pt`): 44,3 % de pass@1 en test a ocho pasos, frente a una media de 43,1 % tras siete ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El ejemplo de la model card usa GPU (`model...cuda()`) con una muestra de 1.024 tokens, pero no se indica consumo de memoria.
- El repositorio ocupa 8,6 GB e incluye los siete checkpoints, no solo uno; cada checkpoint debe cargar ademas los pesos de GPT-2 descargados por separado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: no especificada.
- Opciones de despliegue: el codigo propio `ldlm_fm` (Python 3.12, CUDA 12) con sampler PyTorch; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el dato relevante es que el muestreo se realiza en ocho pasos con la configuracion recomendada.
- El script de evaluacion de GSM8K ejecuta codigo Python generado; la model card indica que debe ejecutarse en un entorno aislado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LDLM-FM | Difusion latente con flow map | no disponible | no disponible | GSM8K 33,7 % pass@1; OpenWebText MAUVE 0,86 | MIT | Hugging Face y GitHub |
| LDLM-FM-A | Difusion latente con flow map (codificador conjunto) | no disponible | no disponible | GSM8K 32,3 % pass@1; OpenWebText MAUVE 0,92 | MIT | Hugging Face y GitHub |
| LDLM-FM-A DDPO | Fine-tune con DDPO del anterior | no disponible | no disponible | GSM8K 44,3 % pass@1 a ocho pasos | MIT | Hugging Face |
| LDLM maestro | Difusion latente (base de la destilacion) | no disponible | no disponible | no disponible en la model card | MIT | Hugging Face |

No se han proporcionado comparaciones con modelos de texto por difusion de terceros en la informacion disponible.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no se declara soporte multilingue.
- Riesgo de alucinacion inherente a la generacion de texto; en la tarea de GSM8K los resultados dependen de la ejecucion de codigo generado, que hay que aislar por seguridad.
- La generacion condicional de los checkpoints TinyGSM esta orientada a producir programas Python para problemas aritmeticos y no cubre otros dominios.
- LDLM-FM-A mejora MAUVE y pass@k con k grande a costa de una precision de una sola muestra ligeramente menor en GSM8K (32,3 % frente a 33,7 %).
- La release no incluye el codigo de entrenamiento DDPO, por lo que el checkpoint DDPO no es reproducible con lo publicado.
- No se ofrecen pesos cuantizados ni integracion con runtimes de inferencia estandar; el modelo requiere el paquete `ldlm_fm`, Python 3.12 y CUDA 12.
- No se especifican sesgos, numero de tokens de entrenamiento ni composicion del dataset, lo que dificulta evaluar el origen de posibles sesgos.
- Licencia MIT: permite uso comercial, pero el modelo carga los pesos de GPT-2, cuyos terminos deben cumplirse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/erasedwalt/ldlm-fm
- Publicacion (ICLR 2027, OpenReview): https://openreview.net/forum?id=bPRgkZ2qJC
- Preprint arXiv: https://arxiv.org/abs/2605.07933
- Codigo y receta de entrenamiento: https://github.com/erasedwalt/ldlm-fm
- Script de evaluacion GSM8K: https://github.com/erasedwalt/ldlm-fm/blob/main/scripts/evaluate_gsm.py
- Instrucciones de evaluacion: https://github.com/erasedwalt/ldlm-fm#evaluation
- Pesos de GPT-2 (dependencia): https://huggingface.co/gpt2
- Checkpoints: [`owt/ldlm-fm.pt`](https://huggingface.co/erasedwalt/ldlm-fm/blob/main/owt/ldlm-fm.pt), [`owt/ldlm-fm-a.pt`](https://huggingface.co/erasedwalt/ldlm-fm/blob/main/owt/ldlm-fm-a.pt), [`owt/ldlm-teacher.pt`](https://huggingface.co/erasedwalt/ldlm-fm/blob/main/owt/ldlm-teacher.pt), [`gsm/ldlm-fm.pt`](https://huggingface.co/erasedwalt/ldlm-fm/blob/main/gsm/ldlm-fm.pt), [`gsm/ldlm-fm-a.pt`](https://huggingface.co/erasedwalt/ldlm-fm/blob/main/gsm/ldlm-fm-a.pt), [`gsm/ldlm-teacher.pt`](https://huggingface.co/erasedwalt/ldlm-fm/blob/main/gsm/ldlm-teacher.pt), [`gsm/ldlm-fm-a-ddpo.pt`](https://huggingface.co/erasedwalt/ldlm-fm/blob/main/gsm/ldlm-fm-a-ddpo.pt)
