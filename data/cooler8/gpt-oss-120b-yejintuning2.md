# cooler8/gpt-oss-120b-yejintuning2

## Resumen

`cooler8/gpt-oss-120b-yejintuning2` es un ajuste fino (fine-tune) del modelo `openai/gpt-oss-120b`, desarrollado por el usuario cooler8 (Yejin Inc.) y orientado a mejorar el razonamiento en coreano. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 116.829.156.672 parametros totales y aproximadamente 5.100 millones de parametros activos, distribuidos en 36 capas y 128 expertos MoE. Parte de un checkpoint nativo en formato MXFP4 de unos 60,77 GiB repartidos en 15 shards.

La relevancia de este fine-tune radica en su receta de adaptacion de precision exacta: el autor afirma haber fusionado el ajuste sin perdida en las 144 proyecciones de atencion en BF16, los 36 routers MoE en BF16 y los 4.608 sesgos de expertos MoE en FP32, manteniendo los 4.608 tensores de pesos de expertos MXFP4 byte a byte identicos al modelo base. Esto preserva el diseno nativo de 4 bits y la compatibilidad completa con vLLM sin deriva de recuantizacion.

El modelo esta pensado para la pista K-AI Large Model (> 30B) y declara un esfuerzo de razonamiento por defecto de `medium`, con soporte para `low` y `high`. Su licencia es Apache-2.0 y esta sujeto a la politica de uso de OpenAI para la familia gpt-oss. Es un modelo de texto conversacional con etiquetas think y formato Harmony, disponible en coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con formato Harmony |
| Parametros totales | 116.829.156.672 |
| Parametros activos | ~5.1B (aproximado, segun model card) |
| Longitud de contexto | no disponible (el ejemplo de uso fija `max_model_len=16384`) |
| Tipos de cuantizacion | MXFP4 nativo (expertos MoE), BF16 (atencion y routers), FP32 (sesgos de expertos) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (sujeta a la politica de uso de gpt-oss de OpenAI) |
| Formato de pesos | safetensors (8-bit, MXFP4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `openai/gpt-oss-120b`: un transformer MoE con 36 capas y 128 expertos, con aproximadamente 5.1B de parametros activos sobre 116.829B totales. El checkpoint nativo emplea cuantizacion MXFP4 en los pesos de los expertos (unos 60,77 GiB en 15 shards) y mantiene atencion y routers en BF16, con sesgos de expertos en FP32.

El entrenamiento consiste en un ajuste fino sobre trayectorias nativas on-policy del propio `gpt-oss-120b` en formato Harmony (canal `analysis` hacia `final`), sin usar checkpoints destilados de terceros. El autor describe una optimizacion de preferencia contrastiva con anclaje NLL (RPO) normalizada por longitud, que mantiene un margen positivo de log-probabilidad en la respuesta elegida sin inflar la longitud. La fusion se realiza en precision exacta (coseno = 1.0000) sobre proyecciones de atencion, routers y sesgos, dejando intactos los tensores MXFP4 de los expertos. Se aplica una descontaminacion estricta con 0 coincidencias en un indice de 13-gramas de 1.170.030 entradas sobre 14 benchmarks coreanos e ingleses.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con formato Harmony.
- Razonamiento multi-paso con etiquetas think y modos de esfuerzo `low`, `medium` y `high`.
- Razonamiento matematico y STEM: el modelo reporta mejoras en Hard-STEM-500 (+0.0240 frente al base en la evaluacion interna).
- Comprension lectora y conocimiento en coreano (KMMLU-Pro, CLIcK, Com2-Ko).
- Razonamiento multilingue limitado a coreano e ingles.
- Seguimiento de instrucciones estrictas (IFEval-Ko-342).
- Capacidad de completar el canal final de forma fiable (tasas de finalizacion reportadas de 0.994 a 1.000 en varios ejes).
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia conversacional en coreano: el modelo puede mantener dialogos multi-turno en coreano con formato Harmony y esfuerzo de razonamiento configurable, adecuado para agentes de atencion al cliente en ese idioma.
- Razonamiento STEM en coreano: resolucion de problemas de matematicas y ciencia con trazas de razonamiento (canal `analysis`) y respuesta final, util en plataformas educativas.
- Evaluacion de conocimiento coreano: tareas de comprension lectora y conocimiento especializado (KMMLU-Pro, CLIcK) para sistemas de consulta documental en coreano.
- Seguimiento de instrucciones en produccion: generacion de respuestas que cumplen restricciones de formato estrictas (IFEval-Ko), util para pipelines de extraccion estructurada.
- Razonamiento con esfuerzo controlado: el parametro `reasoning_effort` permite ajustar coste y latencia entre `low`, `medium` y `high` segun la tarea, por ejemplo `low` para clasificacion y `high` para problemas complejos.
- Despliegue en vLLM: al conservar los tensores MXFP4 intactos, el modelo puede servirse con vLLM sin recuantizacion, lo que facilita su integracion en infraestructuras existentes de `gpt-oss-120b`.
- Investigacion en ajuste fino eficiente: la receta de fusion en precision exacta sobre atencion, routers y sesgos sirve como referencia para adaptar modelos MoE cuantizados sin alterar los expertos.

## Benchmarks y rendimiento

Evaluacion interna completa (`eval8`, 8.209 items, canal final Harmony, `reasoning_effort="medium"`, `temperature=0.0`, `max_tokens=8192`):

| Eje de benchmark | yejintuning2 | gpt-oss-120b sin ajustar (@medium) | Delta vs base |
|---|---:|---:|---:|
| KMMLU-Pro (2.822) | 0.5982 | 0.6042 | -0.0060 |
| CLIcK (1.995) | 0.7238 | 0.7323 | -0.0085 |
| Ko-MuSR (750) | 0.7093 | 0.6920 | +0.0173 |
| Com2-Ko (500) | 0.7120 | 0.7140 | -0.0020 |
| KoBALT-700 (strict) | 0.4729 | 0.4557 | +0.0172 |
| IFEval-Ko-342 (prompt-strict) | 0.8626 | 0.8596 | +0.0030 |
| IFEval-Ko-342 (mean4) | 0.8909 | 0.8894 | +0.0015 |
| Hard-STEM-500 | 0.7460 | 0.7220 | +0.0240 |
| Multi-Marker-600 | 0.6917 | 0.6967 | -0.0050 |
| kai5 (Common-5) | 0.5607 | 0.5605 | +0.0002 |
| kai7_strict (7 ejes estricto) | 0.5895 | 0.5857 | +0.0038 |
| kai7_mean4 (7 ejes mean4) | 0.5936 | 0.5899 | +0.0037 |
| Final-channel completion (KoBALT / IFEval / 4-bench / Hard-STEM) | 0.994 / 1.000 / 1.000 / 0.998 | no disponible | no disponible |

Pantalla pareada controlada (1.770 items, misma porcion, `reasoning_effort="medium"`, `temperature=0.0`, `max_tokens=8192`):

| Eje | yejintuning2 | gpt-oss-120b | yejintuning1 (v1) | Delta vs base | Delta vs v1 |
|---|---:|---:|---:|---:|---:|
| KMMLU-Pro (353) | 0.6317 | 0.6232 | 0.5949 | +0.0085 | +0.0368 |
| CLIcK (399) | 0.6917 | 0.7093 | 0.6667 | -0.0176 | +0.0250 |
| Com2-Ko (250) | 0.7280 | 0.7040 | 0.7160 | +0.0240 | +0.0120 |
| Ko-MuSR (250) | 0.7560 | 0.7120 | 0.7320 | +0.0440 | +0.0240 |
| KoBALT-175 (strict) | 0.4400 | 0.4686 | 0.4400 | -0.0286 | +0.0000 |
| IFEval-Ko-342 (strict) | 0.8626 | 0.8567 | 0.8333 | +0.0059 | +0.0293 |
| IFEval-Ko-342 (mean4) | 0.8916 | 0.8851 | 0.8611 | +0.0065 | +0.0305 |
| screen_kai5 | 0.5751 | 0.5633 | 0.5555 | +0.0118 | +0.0196 |
| screen_kai7_strict | 0.5969 | 0.5917 | 0.5787 | +0.0052 | +0.0182 |
| screen_kai7_mean4 | 0.6010 | 0.5957 | 0.5827 | +0.0053 | +0.0183 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint nativo ocupa unos 60,77 GiB en MXFP4, por lo que se necesita al menos una GPU con 80 GB de memoria para cargar los pesos completos sin cuantizacion adicional.
- GPU recomendadas: H100 80 GB, A100 80 GB; el modelo no cabe en GPU de consumo como RTX 4090 (24 GB) sin tecnicas de offload o cuantizacion adicional no documentadas.
- Opciones de despliegue: vLLM es el motor documentado en la model card (ejemplo con `max_model_len=16384`, `gpu_memory_utilization=0.90`); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el ejemplo de uso emplea `max_tokens=8192` y temperatura 0.0.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning2 | 116.829.156.672 | ~5.1B | no disponible | Apache-2.0 | Hugging Face (0 descargas) |
| openai/gpt-oss-120b (base) | ~116.829B | ~5.1B | no disponible | Apache-2.0 | Hugging Face |
| cooler8/gpt-oss-120b-yejintuning1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |

La comparativa se limita al modelo base y a la version anterior del mismo autor, ya que no se proporcionan datos de otros modelos de la misma categoria. En la pantalla pareada, yejintuning2 supera a yejintuning1 en la mayoria de ejes (por ejemplo, +0.0368 en KMMLU-Pro y +0.0293 en IFEval-Ko strict), mientras que frente al base las diferencias son mixtas: mejoras en Ko-MuSR, Com2-Ko, Hard-STEM e IFEval-Ko, y ligeros descensos en KMMLU-Pro, CLIcK y Multi-Marker.

## Limitaciones y advertencias

- El ajuste esta orientado al coreano; el rendimiento en ingles y otros idiomas no se evalua en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion mas alla de la descontaminacion de benchmarks.
- Algunos ejes empeoran respecto al modelo base: KMMLU-Pro (-0.0060), CLIcK (-0.0085), Multi-Marker-600 (-0.0050) y KoBALT-700 en la pantalla pareada (-0.0286).
- La licencia Apache-2.0 permite uso comercial, pero el modelo esta sujeto a la politica de uso de gpt-oss de OpenAI; es necesario revisar ambas.
- El autor declara no estar afiliado ni respaldado por OpenAI.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-08), por lo que no hay validacion externa de la comunidad.
- No se documentan capacidades de tool calling, vision, audio ni contexto maximo oficial; el ejemplo de uso fija 16.384 tokens, lo que puede no reflejar el limite real.
- El despliegue requiere GPU de 80 GB; no se documentan opciones de cuantizacion adicionales ni soporte en motores distintos de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning2
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Version anterior: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning1 (referenciada en la model card; URL inferida)
