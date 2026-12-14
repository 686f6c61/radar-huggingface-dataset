# jhlee0619/candor

## Resumen

CANDOR no es un modelo generativo completo, sino un conjunto de adaptadores LoRA (rango 32, alpha 64) para Stable Diffusion 3.5 Medium, desarrollados por Junhyeok Lee, Byung-Hoon Kim y Kyu Sung Choi (Seoul National University y EverEx). El trabajo se presenta en el articulo *CANDOR: Contrastive Self-Denoising Rewards for Label-Free Text-to-Image Post-Training* y propone una recompensa sin etiquetas para el ajuste por RL (Flow-GRPO) de modelos texto-a-imagen.

El problema que aborda es la dependencia de modelos de recompensa o anotaciones humanas en el post-entrenamiento de generadores de imagen. CANDOR define una recompensa contrastiva que mide cuanto ayuda el prompt a que el modelo denoised su propia muestra, comparando el error de denoising condicional frente al incondicional (rama de prompt vacio que ya existe en classifier-free guidance). La recompensa es el logaritmo del cociente entre ambos errores, lo que cancela factores de dificultad comunes a ambas ramas.

El resultado es relevante porque permite mejorar alineacion texto-imagen y renderizado de texto sin coste de anotacion ni reward model externo, y ademas se puede aplicar en cascada sobre adaptadores Flow-GRPO ya existentes. El repositorio incluye cuatro adaptadores: uno sobre SD3.5 Medium base y tres sobre adaptadores Flow-GRPO publicos (GenEval, texto/OCR y PickScore). La licencia derivada es la Stability AI Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64) sobre el transformer de Stable Diffusion 3.5 Medium (diffusion transformer / flow matching) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base SD3.5 Medium tiene aproximadamente 2.500 millones de parametros, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto en el sentido de LLM) |
| Tipos de cuantizacion | no disponible en la model card (al ser LoRA en safetensors, es compatible con los formatos del pipeline diffusers) |
| Idiomas soportados | no disponible (los prompts de texto dependen del codificador de texto del modelo base) |
| Licencia | stabilityai-ai-community (Stability AI Community License, `LICENSE.md`) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo base es Stable Diffusion 3.5 Medium, un diffusion transformer con formulacion de flow matching y un codificador de texto multiple. CANDOR no modifica la arquitectura: entrena adaptadores LoRA de rango 32 y alpha 64 sobre el transformer, que se fusionan con `merge_and_unload()` en el pipeline de diffusers. El entrenamiento emplea Flow-GRPO (optimizacion de politica con recompensas grupales) y sustituye la recompensa habitual por la recompensa contrastiva propuesta.

La innovacion central es la recompensa `D = log MSE(vacio) - log MSE(condicional)`, calculada sobre el mismo latente re-ruidoso y el mismo ruido, con sondas antiteticas. Al usar el cociente logaritmico, cualquier factor de dificultad que escale ambos errores se cancela, de modo que la recompensa es alta cuando el prompt explica la muestra y no cuando la imagen es simplemente facil de denoisear. El proceso no requiere etiquetas ni reward model, ya que reutiliza la rama de prompt vacio de classifier-free guidance. Los adaptadores se entrenan en cascada: `candor_sd35m` parte de SD3.5 Medium, y `candor_on_flowgrpo_geneval`, `candor_on_flowgrpo_text` y `candor_on_flowgrpo_pickscore` parten de los adaptadores publicos de `jieliu` (revisiones f821fec9, 1a0e6426 y 10c56697 respectivamente).

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural, heredando las capacidades del modelo base SD3.5 Medium.
- Mejora de alineacion texto-imagen (GenEval) y de renderizado de texto en imagen (OCR), segun los resultados reportados.
- Mejora de preferencia humana (PickScore, HPSv2.1, ImageReward, UnifiedReward) respecto al modelo base y a los adaptadores Flow-GRPO sin CANDOR.
- Composicion de adaptadores: se puede aplicar sobre un adaptador Flow-GRPO ya existente fusionandolo primero.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion para imagen, no un LLM.
- No se documentan capacidades multilingues explicitas; dependen del codificador de texto del modelo base.
- No se documenta vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes para marketing y contenido editorial: el adaptador mejora la fidelidad al prompt (GenEval 0.69 a 0.71) y la estetica (5.38 a 5.45), util para producir ilustraciones que respeten instrucciones complejas de composicion.
- Renderizado de texto en imagen (carteles, etiquetas, packaging): el salto en OCR de 0.63 a 0.70 lo hace adecuado para generar rotulos legibles sin post-procesado tipografico.
- Post-entrenamiento de bajo coste sobre modelos propios: al no requerir etiquetas ni reward model, se puede aplicar a un SD3.5 Medium ya afinado para mejorar alineacion sin anotar datos.
- Investigacion en RL para generacion de imagen: sirve como referencia reproducible de Flow-GRPO con recompensa contrastiva, con codigo en GitHub y paper en arXiv.
- Composicion sobre adaptadores existentes: fusionar `candor_on_flowgrpo_geneval` sobre el adaptador GenEval permite subir ImageReward de 1.12 a 1.28 manteniendo el resto de metricas.
- Prototipado rapido en local: al ser LoRA sobre SD3.5 Medium, se puede ejecutar en GPUs de consumo con el pipeline de diffusers y cuantizacion del modelo base.
- Generacion de variaciones controladas por prompt en entornos creativos: la recompensa contrastiva favorece que el prompt explique la muestra, lo que reduce deriva semantica en lotes grandes.

## Benchmarks y rendimiento

Resultados reportados por los autores a 512 x 512, 40 pasos y CFG 7.0. Mayor es mejor en todas las metricas.

| Modelo | GenEval | OCR | CLIPScore | Aesthetic |
|---|:---:|:---:|:---:|:---:|
| SD3.5 Medium | 0.69 | 0.63 | 0.284 | 5.38 |
| + CANDOR | 0.71 | 0.70 | 0.285 | 5.45 |
| Flow-GRPO (GenEval) | 0.94 | 0.71 | 0.294 | 5.33 |
| + CANDOR | 0.92 | 0.73 | 0.301 | 5.52 |
| Flow-GRPO (OCR) | 0.70 | 0.92 | 0.290 | 5.31 |
| + CANDOR | 0.74 | 0.92 | 0.293 | 5.24 |
| Flow-GRPO (PickScore) | 0.75 | 0.73 | 0.280 | 5.91 |
| + CANDOR | 0.74 | 0.76 | 0.281 | 5.97 |

| Modelo | PickScore | HPSv2.1 | ImageReward | UnifiedReward |
|---|:---:|:---:|:---:|:---:|
| SD3.5 Medium | 22.37 | 0.283 | 0.91 | 3.11 |
| + CANDOR | 22.56 | 0.297 | 1.09 | 3.20 |
| Flow-GRPO (GenEval) | 22.53 | 0.280 | 1.12 | 3.27 |
| + CANDOR | 22.73 | 0.305 | 1.28 | 3.20 |
| Flow-GRPO (OCR) | 22.45 | 0.284 | 0.99 | 3.16 |
| + CANDOR | 22.55 | 0.293 | 1.13 | 3.11 |
| Flow-GRPO (PickScore) | 23.47 | 0.321 | 1.31 | 3.41 |
| + CANDOR | 23.55 | 0.322 | 1.36 | 3.43 |

Ademas, la model card reporta concordancia de la recompensa con la correccion dentro de grupos del mismo prompt de 0.60 (GenEval) y 0.63 (OCR), y autoconfianza absoluta de 0.48 y 0.51 (azar 0.5). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica en la model card; depende del modelo base SD3.5 Medium. Los adaptadores LoRA ocupan 0.3 GB en el repositorio.
- GPU recomendadas: no especificadas por los autores. Por el tamano del modelo base, se requiere una GPU con memoria suficiente para SD3.5 Medium en bfloat16; una RTX 4090 o A100/H100 son opciones razonables, aunque el dato no esta confirmado en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende de la cuantizacion del modelo base.
- Opciones de despliegue: diffusers con `StableDiffusion3Pipeline` y PEFT (`PeftModel.from_pretrained` y `merge_and_unload()`). No se documentan otros backends (vLLM, llama.cpp, Ollama, TGI) para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GenEval | OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CANDOR (sobre SD3.5 Medium) | LoRA sobre SD3.5 Medium | no aplica | 0.71 | 0.70 | stabilityai-ai-community | Hugging Face |
| Flow-GRPO (GenEval) | LoRA sobre SD3.5 Medium | no aplica | 0.94 | 0.71 | no disponible | Hugging Face (`jieliu/SD3.5M-FlowGRPO-GenEval`) |
| Flow-GRPO (PickScore) | LoRA sobre SD3.5 Medium | no aplica | 0.75 | 0.73 | no disponible | Hugging Face (`jieliu/SD3.5M-FlowGRPO-PickScore`) |
| SD3.5 Medium (base) | no disponible | no aplica | 0.69 | 0.63 | stabilityai-ai-community | Hugging Face |

La comparativa se limita a los adaptadores y al modelo base evaluados en el paper, ya que no se proporcionan datos de otros modelos texto-a-imagen comparables.

## Limitaciones y advertencias

- Al ser adaptadores LoRA, no son un modelo autonomo: requieren cargar SD3.5 Medium y fusionar los pesos con PEFT.
- Los resultados se miden a 512 x 512, 40 pasos y CFG 7.0; el comportamiento fuera de esa configuracion no esta documentado.
- La mejora en GenEval sobre Flow-GRPO (GenEval) es negativa (0.94 a 0.92), lo que indica que CANDOR no domina en todas las metricas y puede degradar alguna respecto al adaptador de partida.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento de SD3.5 Medium; no se documentan analisis de sesgo propios.
- Riesgo de alucinacion visual (elementos no solicitados o incorrectos) inherente a los modelos de difusion; no se cuantifica en la model card.
- Restricciones de licencia: la Stability AI Community License puede limitar el uso comercial segun el tamano de la organizacion; es necesario revisar `LICENSE.md` y `NOTICE`.
- No hay informacion sobre idiomas soportados ni sobre rendimiento con prompts en castellano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- La model card esta truncada en la seccion de citacion; parte de la informacion bibliografica no esta completa.

## Enlaces

- Hugging Face: https://huggingface.co/jhlee0619/candor
- Paper (arXiv): https://arxiv.org/abs/2611.25457
- Project page: https://jhlee0619.github.io/candor/
- Codigo (GitHub): https://github.com/jhlee0619/candor
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Adaptador Flow-GRPO GenEval: https://huggingface.co/jieliu/SD3.5M-FlowGRPO-GenEval
- Adaptador Flow-GRPO Text (OCR): https://huggingface.co/jieliu/SD3.5M-FlowGRPO-Text
- Adaptador Flow-GRPO PickScore: https://huggingface.co/jieliu/SD3.5M-FlowGRPO-PickScore
