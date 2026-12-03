# mradermacher/Qwen3.8-27B-pi-adapted-bf16-i1-GGUF

## Resumen

`mradermacher/Qwen3.8-27B-pi-adapted-bf16-i1-GGUF` es una distribucion de cuantizaciones GGUF, generadas con imatrix, del modelo `prithivMLmods/Qwen3.8-27B-pi-adapted-bf16`. No se trata de un modelo entrenado desde cero por mradermacher, sino de un artefacto de conversion y compresion pensado para ejecutar el modelo base en entornos con recursos limitados mediante llama.cpp y derivados (Ollama, LM Studio, etc.). El modelo base, segun los metadatos disponibles, es un transformer de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) afinado sobre la familia Qwen3 y adaptado con tecnicas de RL (GRPO y async-GRPO) y LoRA para tareas de agentes.

La relevancia de esta publicacion es practica: ofrece un abanico de cuantizaciones que van desde los 11,3 GB (i1-Q2_K) hasta los 22,5 GB (i1-Q6_K), lo que permite desplegar un modelo de 27B en GPUs de consumo con VRAM suficiente. El repositorio incluye ademas el fichero imatrix empleado para generar las cuantizaciones, lo que facilita reproducir o crear variantes propias. La licencia declarada es Apache 2.0 y el autor del modelo base lo etiqueta como modelo de vision, aunque los ficheros mmproj residen en el repositorio estatico hermano.

La informacion publica es escasa en cuanto a arquitectura interna, contexto y datos de entrenamiento del modelo base; esta ficha refleja unicamente lo verificable en los metadatos y la model card del repositorio de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun el identificador del modelo base); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

El repositorio es una salida de cuantizacion, no un entrenamiento. El modelo base `prithivMLmods/Qwen3.8-27B-pi-adapted-bf16` se presenta como un transformer de aproximadamente 27,3B parametros derivado de la familia Qwen3, con adaptaciones orientadas a agentes: las etiquetas de la model card mencionan GRPO, async-GRPO, LoRA, `harness-adapter`, `openenv`, `harbor` y `pi`. Esto sugiere un ajuste fino con aprendizaje por refuerzo sobre entornos de agente y un adaptador LoRA fusionado en el checkpoint bf16. Los datasets citados son `harness-hub/scale800-harbor` y `harness-hub/termgrade-train-harbor`, ambos orientados a evaluacion y entrenamiento de agentes en entornos tipo harbor.

Las cuantizaciones de este repositorio se han generado con la herramienta de mradermacher en version 2, con cuantizacion de tensores de salida activada (`output_tensor_quantised: 1`) y usando un fichero imatrix derivado del propio modelo. Las variantes `i1-*` son cuantizaciones ponderadas por importancia (imatrix), que en tamanos equivalentes suelen superar a las cuantizaciones estaticas `Q*_K`. El autor indica que las cuantizaciones estaticas estan en el repositorio hermano `Qwen3.8-27B-pi-adapted-bf16-GGUF`, y que los ficheros `mmproj` (proyector multimodal) residen alli, no en este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta de idioma de la model card.
- Capacidades de agente: las etiquetas `agents`, `harbor`, `openenv`, `harness-adapter` y `pi` apuntan a un ajuste especifico para tareas de agente y uso de herramientas en entornos simulados.
- Entrenamiento con RL (GRPO y async-GRPO) y LoRA, lo que sugiere optimizacion para tareas con recompensa verificable.
- Soporte multimodal declarado por el autor de la cuantizacion ("This is a vision model"), con ficheros `mmproj` en el repositorio estatico; no se detalla que modalidades cubre.
- Compatibilidad con `text-generation-inference` (etiqueta presente) y con `transformers`.
- No se documentan explicitamente tool calling, function calling, modo thinking ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Despliegue local de un modelo de 27B en una unica GPU de consumo: con la cuantizacion i1-Q4_K_M (17,1 GB) cabe en GPUs de 24 GB como la RTX 4090 o la RTX 3090, permitiendo inferencia privada sin depender de la nube.
- Prototipado de agentes en entornos simulados: el ajuste con GRPO y las etiquetas `harbor`/`openenv` lo hacen adecuado para experimentar con bucles de agente y recompensas verificables antes de escalar a modelos mayores.
- Evaluacion de harness de agentes: dado que el modelo base se entreno sobre `harness-hub/scale800-harbor` y `termgrade-train-harbor`, sirve como referencia para comparar el rendimiento de distintos disenos de harness.
- Investigacion en RL para LLMs: al estar disponible en bf16 (modelo base) y en multiples cuantizaciones, permite reproducir experimentos de GRPO con requisitos de hardware moderados.
- Servicio de generacion de texto en ingles con latencia controlada: la cuantizacion i1-Q4_K_S (15,9 GB) ofrece un equilibrio razonable entre calidad y velocidad para APIs internas.
- Creacion de cuantizaciones propias: el repositorio incluye el fichero imatrix (0,1 GB), de modo que un equipo puede generar variantes con otros metodos o tamanos sin recalcular la matriz de importancia.
- Experimentacion multimodal limitada: si se descargan los ficheros `mmproj` del repositorio estatico, puede probarse el pipeline de vision declarado por el autor, aunque no hay documentacion detallada al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de inferencia segun cuantizacion (tamano del fichero, sin contar overhead de contexto ni KV cache):
  - i1-Q2_K: 11,3 GB
  - i1-IQ3_S: 12,9 GB
  - i1-Q3_K_M: 13,8 GB
  - i1-IQ4_XS: 15,6 GB
  - i1-Q4_K_S: 15,9 GB
  - i1-Q4_K_M: 17,1 GB
  - i1-Q5_K_M: 19,7 GB
  - i1-Q6_K: 22,5 GB
- GPU recomendadas: para las cuantizaciones Q4 y Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes; para Q6_K conviene una GPU de 24 GB con margen ajustado o una A6000 (48 GB). Para bf16 completo (modelo base) se necesitan del orden de 55 GB solo en pesos, por lo que se requiere A100 80 GB, H100 80 GB o multi-GPU.
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM usando cuantizaciones Q3 a Q5; las variantes Q2 e IQ3 pueden caber en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (etiqueta presente) y cualquier runtime compatible con GGUF. Para el modelo base en bf16, transformers y vLLM (si el modelo base lo soporta; no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-bf16 (este, via GGUF) | 27,3B | no disponible | Apache 2.0 | GGUF, safetensors (base) | Ajuste para agentes con GRPO; vision declarada |
| Qwen2.5-32B-Instruct | 32,5B | 131.072 tokens | Apache 2.0 | safetensors, GGUF | Alternativa consolidada de tamano similar con contexto largo documentado |
| Gemma 2 27B | 27B | 8.192 tokens | Gemma license | safetensors, GGUF | Mismo orden de parametros; licencia mas restrictiva |
| Mistral Small 3 (24B) | 24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Ligeramente menor, con contexto documentado |

Los datos de los modelos alternativos provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La model card del repositorio de cuantizaciones no documenta sesgos, alucinacion ni limitaciones del modelo base; se desconoce su comportamiento fuera de los entornos de agente para los que fue ajustado.
- El unico idioma declarado es el ingles (`en`); no hay evidencia de soporte multilingue.
- La longitud de contexto no esta disponible, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- El ajuste con GRPO sobre entornos `harbor`/`openenv` puede producir comportamiento sobreajustado a esos formatos de prompt y degradar el rendimiento en conversacion generica.
- El modelo se presenta como vision model, pero los ficheros `mmproj` estan en otro repositorio; un despliegue solo con este repositorio no tendra capacidad multimodal.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente la perplejidad; el propio autor recomienda IQ3_XXS o IQ3_XS frente a Q3_K_S.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base y de los datasets de entrenamiento antes de uso comercial, ya que los metadatos no detallan su procedencia completa.
- El repositorio ocupa 220,5 GB en total; descargar todas las cuantizaciones es innecesario y costoso en almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-pi-adapted-bf16-i1-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3.8-27B-pi-adapted-bf16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-27B-pi-adapted-bf16-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-pi-adapted-bf16-i1-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
