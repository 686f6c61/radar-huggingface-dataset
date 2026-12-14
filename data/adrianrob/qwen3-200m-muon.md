# adrianrob/qwen3-200m-muon

## Resumen

Qwen3-200M (Muon Polar Express) es un modelo de lenguaje de 232,4 millones de parametros desarrollado por el usuario adrianrob, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un checkpoint de preentrenamiento de la familia Qwen3 a escala reducida, entrenado desde cero con el optimizador Muon en su variante Polar Express sobre el corpus FineWeb-Edu 350BT, alcanzando 80 tokens por parametro (TPP). El objetivo del autor es comparar el rendimiento de Muon frente a AdamW en un regimen de entrenamiento controlado y reproducible.

El modelo emplea la arquitectura transformer densa de Qwen3 con una longitud de secuencia de entrenamiento de 512 tokens y un scheduler WSD (warmup-stable-decay) con una fraccion de decaimiento del 30%. El entrenamiento se realizo con el fork `evon-megatron` de Megatron-LM, con un batch total de 2048 y una tasa de aprendizaje de 0,005084.

Su relevancia es principalmente experimental: no es un modelo listo para produccion ni para conversacion, sino un artefacto de investigacion que documenta el efecto del optimizador Muon sobre una arquitectura Qwen3 pequena, con metricas comparativas frente a una variante entrenada con AdamW. El repositorio contiene pesos en formato safetensors junto con el estado del optimizador y el estado de entrenamiento en bruto de Megatron-LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 232.430.848 (232,4 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento; contexto nativo de Qwen3 no confirmado) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint bruto de Megatron-LM / llama-train), mas optimizer.pt y estados de entrenamiento |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer densa de Qwen3, reescalada a 232,4 millones de parametros. El entrenamiento se realizo con el framework `evon-megatron` (fork de Megatron-LM) usando el optimizador Muon en su variante Polar Express, con los siguientes hiperparametros: `total_batch_size=2048`, `lr=0.005084`, `momentum=0.9422` y `weight_decay=0.075`. La longitud de secuencia fue de 512 tokens y el scheduler de learning rate fue WSD con una fraccion de decaimiento del 30%.

El corpus de entrenamiento es FineWeb-Edu 350BT, un subconjunto filtrado por calidad educativa del dataset FineWeb, y el modelo se entreno durante 80 tokens por parametro, lo que equivale aproximadamente a 18.600 millones de tokens procesados. No se menciona en la informacion disponible ninguna fase de RLHF, DPO o ajuste supervisado; se trata, por tanto, de un checkpoint exclusivamente de preentrenamiento. El tokenizador incluido es el de `HuggingFaceTB/cosmo2-tokenizer`. La innovacion tecnica principal es el uso del optimizador Muon (Polar Express) como alternativa a AdamW, con el objetivo declarado de medir su impacto en la perdida de validacion y en tareas de razonamiento de pocos ejemplos.

## Capacidades

- Generacion de texto autoregresiva basica derivada del preentrenamiento, sin ajuste instructivo.
- Razonamiento de pocos ejemplos (two-shot) evaluado en el banco MARS-M de 8 tareas.
- Modelado de lenguaje y continuacion de texto sobre dominio educativo en ingles (FineWeb-Edu).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (el corpus de entrenamiento es predominantemente ingles).
- No dispone de modo thinking, vision ni audio.
- Tokenizador compatible con el ecosistema Qwen3/Cosmo2, lo que facilita su integracion en pipelines existentes.

## Casos de uso

- Investigacion sobre optimizadores: el modelo sirve como punto de comparacion controlado entre Muon (Polar Express) y AdamW a la misma escala, permitiendo reproducir el estudio de ablacion con los estados de entrenamiento incluidos en el repo.
- Experimentos de scaling laws a pequena escala: con 232 M de parametros y 80 TPP, es adecuado para validar hipotesis de eficiencia de datos antes de escalar a modelos mayores.
- Fine-tuning academico: su tamano reducido permite ajustarlo en una unica GPU consumer para tareas de clasificacion, analisis de sentimiento o extraccion de informacion sobre dominios especificos.
- Generacion de texto educativo: al haberse entrenado sobre FineWeb-Edu, puede emplearse como base para continuar el preentrenamiento en dominios academicos o divulgativos.
- Prototipado de pipelines de entrenamiento con Megatron-LM: el checkpoint bruto y los estados de RNG y optimizador facilitan reanudar o extender el entrenamiento y probar configuraciones de paralelismo.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo pequeno, es util para medir el impacto de la cuantizacion en la perplejidad antes de aplicarla a modelos de mayor tamano.
- Base para destilacion: puede actuar como alumno en experimentos de destilacion desde modelos Qwen3 mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Comparacion |
|---|---|---|
| Perdida de validacion FineWeb-Edu (T80) | 2,7133 | No disponible frente a AdamW |
| Precision macro two-shot MARS-M (8 tareas) | 48,41 % | +1,30 % vs 200M AdamW |
| Precision normalizada MARS-M (6 tareas) | 54,24 % | +1,39 % vs 200M AdamW |
| NLL medio de eleccion MARS-M (8 tareas) | 4,6850 | -0,0796 vs 200M AdamW |

Los datos publicados corresponden unicamente al checkpoint a 80 TPP y a la comparacion con una variante de 200 M entrenada con AdamW. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,93 GB solo para pesos; en bf16/fp16, unos 0,47 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,23 GB; en 4 bits, unos 0,12 GB (estimaciones teoricas, no verificadas con herramientas de cuantizacion).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de gama baja y en CPU.
- Despliegue: al ser un checkpoint bruto de Megatron-LM, requiere conversion previa a formato Hugging Face (por ejemplo, con herramientas de conversion de Megatron a transformers) antes de usar vLLM, TGI, llama.cpp u Ollama. El tokenizador ya esta en formato Hugging Face.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera una latencia muy baja en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-200M Muon (este) | 232,4 M | 512 (entrenamiento) | Preentrenamiento con Muon | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 0,6 B | 32.768 (nativo Qwen3) | Preentrenamiento + post-entrenamiento | Apache 2.0 | Hugging Face, ecosistema amplio |
| SmolLM2-135M | 135 M | 8.192 | Preentrenamiento + SFT/DPO | Apache 2.0 | Hugging Face, integrado en transformers |
| Pythia-160M | 160 M | 2.048 | Preentrenamiento reproducible | Apache 2.0 | Hugging Face, EleutherAI |

La comparacion con Qwen3-0.6B, SmolLM2-135M y Pythia-160M es orientativa: los tres primeros ofrecen contextos mayores y, en el caso de SmolLM2, ajuste instructivo, mientras que este checkpoint esta orientado exclusivamente a la investigacion sobre optimizadores. No se dispone de resultados de benchmarks comunes que permitan una comparacion directa de rendimiento.

## Limitaciones y advertencias

- Modelo exclusivamente de preentrenamiento: no sigue instrucciones ni mantiene conversaciones de forma fiable sin ajuste adicional.
- Contexto de entrenamiento muy corto (512 tokens), lo que limita tareas que requieran ventanas largas.
- Sesgos desconocidos: no se documenta ninguna evaluacion de sesgo o toxicidad; el corpus FineWeb-Edu puede arrastrar sesgos del filtrado por calidad.
- Riesgo elevado de alucinacion en generacion libre, propio de un modelo de 232 M sin alineamiento.
- Idiomas: el entrenamiento se realizo sobre un corpus predominantemente ingles; el rendimiento en castellano no esta evaluado y probablemente sea bajo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el checkpoint esta en formato bruto de Megatron-LM y requiere conversion para su uso con herramientas estandar.
- El repositorio incluye estados de entrenamiento y RNG que pueden contener informacion del proceso; conviene revisarlos antes de redistribuirlos.
- Sin descargas ni validacion por parte de la comunidad (0 descargas, 0 likes en el momento de la consulta), por lo que no hay evidencia externa de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrianrob/qwen3-200m-muon
- Framework de entrenamiento evon-megatron: https://github.com/team-approx-bayes/evon-megatron
- Tokenizador Cosmo2: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio Megatron-LM: https://github.com/NVIDIA/Megatron-LM
