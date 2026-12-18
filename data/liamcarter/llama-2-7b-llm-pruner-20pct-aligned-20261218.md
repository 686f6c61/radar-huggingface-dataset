# LiamCarter/Llama-2-7B-LLM-Pruner-20pct-aligned-20261218

## Resumen

Llama-2-7B-LLM-Pruner-20pct-aligned-20261218 es un checkpoint derivado de meta-llama/Llama-2-7b-hf al que se ha aplicado una poda estructurada del 20 % con el metodo LLM-Pruner (variante "original baseline"). El autor del repositorio es LiamCarter y el modelo conserva 5.390.708.736 parametros tras la poda, lo que supone una reduccion del 20,0004 % respecto al modelo original de 6.738.415.616 parametros.

El interes de este checkpoint es que permite evaluar el impacto de la poda estructurada en un transformer decoder-only de 7B sin necesidad de reproducir el pipeline de LLM-Pruner. El repo pesa 10,8 GB y se distribuye como checkpoint estructurado por capas en safetensors (tensores BF16), no como pesos listos para cargar con `from_pretrained` de la libreria estandar de Transformers.

Se trata de un artefacto experimental de investigacion: no hay pipeline declarado, no hay idiomas declarados, no tiene descargas ni likes y no se publican resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), con dimensiones de atencion y FFN reducidas por poda estructurada |
| Parametros totales | 5.390.708.736 (tras poda del 20,0004 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 usa 4096 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint exportado en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (checkpoint estructurado por capas, `pruned_state_dict.safetensors`) |
| Metodo de poda | LLM-Pruner, variante original baseline, objetivo 20 % |
| Ajuste nativo | `native_ratio=0.25909` |
| Fecha de guardado de pesos | 2026-12-17T14:48:02+08:00 |
| Fecha de evaluacion CS5 | 2026-12-17T19:42:29+08:00 |

## Arquitectura y entrenamiento

El modelo parte de Llama-2-7b-hf, un transformer decoder-only con atencion causal y RoPE. Sobre esa base se aplica LLM-Pruner, un metodo de poda estructurada que elimina canales o neuronas completas en las proyecciones de atencion y en las capas feed-forward, de modo que las dimensiones internas de cada capa quedan reducidas de forma no uniforme. El checkpoint resultante requiere reconstruir cada capa usando las dimensiones de atencion y los anchos de FFN declarados en `meta.json` antes de cargar `pruned_state_dict.safetensors`.

El state dict incluye 32 buffers `rotary_emb.inv_freq` y debe cargarse con la implementacion de Llama de LLM-Pruner con buffers rotatorios persistentes para una carga estricta. Los tensores se exportaron en BF16 y se verificaron byte a byte. No se indica en la informacion disponible si hubo un proceso de recuperacion o fine-tuning posterior a la poda que justifique el sufijo "aligned" del nombre del repositorio; tampoco se detallan volumenes de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama 2.
- Razonamiento y respuesta a instrucciones en la medida en que el checkpoint base las conserve tras la poda; no hay evaluacion publicada que lo confirme.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, sin datos de evaluacion disponibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base Llama 2 esta orientado principalmente a ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre poda estructurada: el checkpoint sirve como punto de comparacion reproducible frente a Llama-2-7b-hf para medir la perdida de calidad por cada punto porcentual de poda, usando los metadatos de `provenance.json` y `SHA256SUMS`.
- Evaluacion de metodos de recuperacion tras poda: permite entrenar adaptadores LoRA o hacer fine-tuning sobre la arquitectura podada y comparar si se recupera el rendimiento del modelo denso original.
- Despliegue con restricciones de memoria: con unos 5,39B parametros, el modelo ocupa menos VRAM que el 7B original (aproximadamente 10,8 GB en BF16 y en torno a 3-4 GB en cuantizacion de 4 bits), lo que facilita su ejecucion en GPU de consumo.
- Estudio de eficiencia de inferencia: permite medir latencia y throughput frente al modelo base para cuantificar la ganancia real de una poda del 20 % en atencion y FFN.
- Generacion de texto en ingles en entornos de prototipado: uso como modelo de chat o completado en pruebas internas donde el ahorro de recursos importa mas que la calidad maxima.
- Benchmarking de pipelines de cuantizacion: al ser un checkpoint estandar de safetensors, puede convertirse a GGUF o cuantizarse con GPTQ/AWQ para comparar el impacto combinado de poda y cuantizacion.
- Docencia y experimentacion: ejemplo practico de flujo completo de LLM-Pruner, desde la reconstruccion de capas hasta la carga estricta con buffers rotatorios persistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion CS5 (sentido comun) guardada el 2026-12-17T19:42:29+08:00, pero no se incluyen las puntuaciones en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 10,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 3-4 GB para pesos, apto para GPU de consumo de 8 GB o mas.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado; RTX 3090/4080 (16-24 GB) o RTX 4060 Ti (16 GB) para cuantizacion.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en tarjetas de 8 GB o mas, y en BF16 en tarjetas de 16 GB o mas.
- Opciones de despliegue: no es un checkpoint estandar de Transformers, por lo que vLLM, TGI, Ollama o llama.cpp no lo cargaran directamente sin reconstruir primero las capas podadas y exportar a un formato compatible (por ejemplo, convertir a GGUF tras reconstruir el modelo). La carga requiere la implementacion de Llama de LLM-Pruner con buffers rotatorios persistentes.
- Latencia y throughput estimados: no disponibles. Se espera una mejora proporcional a la reduccion de parametros (20 %) frente al modelo base, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-2-7B-LLM-Pruner-20pct-aligned-20261218 | 5,39B (podado 20 %) | no disponible (base 4096) | sin benchmarks publicados | llama2 | Hugging Face, checkpoint no estandar |
| meta-llama/Llama-2-7b-hf | 6,74B | 4096 | benchmarks publicados por Meta | llama2 | Hugging Face, formato Transformers |
| Llama-2-7b-chat-hf | 6,74B | 4096 | benchmarks publicados por Meta | llama2 | Hugging Face, formato Transformers |
| Modelos podados de la familia LLM-Pruner (p. ej. variantes 20-50 %) | variable | 4096 | resultados en el paper de LLM-Pruner | llama2 | repositorios de investigacion |

La ventaja principal frente a Llama-2-7b-hf es el menor numero de parametros y de memoria; la desventaja es la ausencia de evaluacion publicada y la necesidad de un flujo de carga no estandar.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede afirmar que el modelo conserve la calidad del base tras la poda del 20 %.
- La carga no es directa con `AutoModelForCausalLM.from_pretrained`; hay que reconstruir las dimensiones de cada capa desde `meta.json` y usar la implementacion de LLM-Pruner con buffers rotatorios persistentes.
- El sufijo "aligned" del nombre no esta explicado en la model card; no se documenta ningun proceso de alineamiento o fine-tuning posterior.
- Idiomas no declarados; el modelo base Llama 2 esta orientado principalmente a ingles, con soporte limitado de otros idiomas.
- Riesgo de alucinacion heredado del modelo base, potencialmente incrementado por la poda.
- Sesgos conocidos del modelo base Llama 2; no se documenta ninguna mitigacion especifica.
- Licencia llama2: el uso comercial esta sujeto a la Llama 2 Community License, con umbral de 700 millones de usuarios mensuales y requisitos de atribucion; hay que revisar `LICENSE.txt`, `Notice` y `USE_POLICY.md` del repositorio.
- Repositorio sin descargas ni likes y con fecha de creacion en 2026: se trata de un artefacto experimental sin validacion comunitaria.
- La fecha del nombre del repositorio identifica el lote de evaluacion, no una version del modelo; el timestamp de pesos usa UTC+08:00.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiamCarter/Llama-2-7B-LLM-Pruner-20pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Metadatos del checkpoint: ./provenance.json (en el repositorio)
- Checksums: ./SHA256SUMS (en el repositorio)
- Licencia: ./LICENSE.txt (en el repositorio)
- Aviso legal: ./Notice (en el repositorio)
- Politica de uso aceptable: ./USE_POLICY.md (en el repositorio)
- Paper de LLM-Pruner: no disponible en la informacion proporcionada
