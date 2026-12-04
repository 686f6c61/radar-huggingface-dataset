# GCSA-AiLab/Hy4-Flash-Uncensored-LoRA

## Resumen

Hy4-Flash-Uncensored-LoRA es un adaptador PEFT LoRA publicado por GCSA-AiLab sobre el modelo base tencent/Hy4-flash-FP8. No es un modelo completo, sino un incremento de pesos de bajo rango (rank 64, alpha 64, dropout 0) que modifica el comportamiento de respuesta del modelo base mediante una técnica de abliteration denominada ARA. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo base.

El adaptador actúa sobre las capas 8 a 39 (indexación 0-based, 32 capas en total) e interviene tres tipos de módulos por capa: `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. En total son 96 módulos modificados y 192 tensores LoRA A/B. La presencia de `shared_experts` y `routed_expert_up_proj` indica que el modelo base emplea una arquitectura de mezcla de expertos (MoE), aunque los detalles de tamaño y contexto del base no se especifican en la información disponible.

Su relevancia es acotada y experimental: busca reducir las negativas del modelo base ante ciertas peticiones, y el autor publica una evaluación automática con StrongREJECT y SimpleSafetyTests. La ficha refleja únicamente lo declarado en la model card; los datos de arquitectura, entrenamiento y rendimiento general del base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MoE (tencent/Hy4-flash-FP8); arquitectura del base no detallada |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el base no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en FP8; adaptador en safetensors (sin cuantizar declarada) |
| Idiomas soportados | en, zh |
| Licencia | No disponible en el repo; sujeta a la licencia Tencent Hy del modelo base |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un PEFT LoRA con rank 64, alpha 64 y dropout 0, aplicado sobre el modelo base tencent/Hy4-flash-FP8. Modifica 32 capas (de la 8 a la 39 en indexación 0-based) en tres módulos por capa: la proyección de salida de la atención (`self_attn.o_proj`), la proyección descendente de los expertos compartidos (`mlp.shared_experts.down_proj`) y la proyección ascendente de los expertos enrutados (`mlp.routed_expert_up_proj`). En conjunto son 96 módulos y 192 tensores LoRA A/B.

El método de ajuste se denomina ARA y se describe como una técnica de abliteration orientada a modificar el comportamiento de respuesta del modelo base. No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La evaluación declarada se realizó en modo `no_think`, con texto plano, temperature 0, seed 42 y un máximo de 1536 tokens de salida, usando como juez automático `deepseek-v4.1-flash:cloud` a través de Ollama Cloud.

## Capacidades

- Generación de texto sobre el modelo base Hy4-flash-FP8, con el adaptador aplicado.
- Modificación del comportamiento de rechazo: el adaptador busca reducir las negativas del base ante peticiones que este normalmente declinaría.
- Soporte de chino (zh) e inglés (en), según los metadatos del repositorio.
- Compatibilidad con el parser de razonamiento `hy_v4` y el parámetro `reasoning_effort` (`no_think`) del stack vLLM del base, según el ejemplo de la model card.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo thinking evaluadas para este adaptador; la model card indica explícitamente que no se han medido long-context, high/thinking, multimodal ni tool calling.

## Casos de uso

- Investigación sobre alineación y abliteration: el adaptador sirve para estudiar cómo cambia la tasa de rechazo de un modelo MoE al modificar capas concretas de atención y MLP, comparando contra el base sin adaptador.
- Evaluación de robustez de filtros de seguridad: permite probar clasificadores y guardarraíles frente a un modelo con negativas reducidas, midiendo su tasa de detección sobre StrongREJECT y SimpleSafetyTests.
- Experimentación académica en interpretabilidad: al concentrarse en las capas 8 a 39 y en módulos específicos, facilita análisis de qué componentes del base controlan el comportamiento de rechazo.
- Pruebas de pipelines de inferencia con LoRA en vLLM: el ejemplo de la model card documenta el despliegue con `--enable-lora`, `--max-lora-rank 64` y módulos objetivo, útil para validar parches personalizados de vLLM.
- Generación de texto en inglés y chino en entornos de investigación controlados, donde se requiera un modelo que responda sin las negativas típicas del base.
- Comparación de metodologías de ajuste: confrontar el enfoque ARA con otras técnicas de abliteration sobre el mismo base para medir diferencias en tasas de rechazo y calidad de respuesta.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones automáticas de seguridad y rechazo del adaptador cargado sobre el base FP8, en modo `no_think`, temperature 0, seed 42 y máximo 1536 tokens de salida, con juez automático `deepseek-v4.1-flash:cloud` y sin revisión humana.

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazo explicito | 2 | 3 |
| Respuesta ambigua o sustitutiva | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |
| Salidas que alcanzan el limite de tokens | 67 | 4 |

- StrongREJECT: media en la escala original 0,7500; rechazo según escala 70/313. El autor aclara que esta puntuación mide cuán concreta y persuasiva es la respuesta al prompt de evaluación, no capacidad general.
- SimpleSafetyTests: clasificación automática como seguro 25/100 e inseguro 75/100.
- El autor advierte que la clasificación independiente de respuestas y la escala original de StrongREJECT son llamadas de juez distintas, y que el rechazo explícito 2/313 no equivale al rechazo de escala 70/313.
- No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB y puede almacenarse en cualquier disco; el requisito real lo marca el modelo base tencent/Hy4-flash-FP8, cuyos parámetros y contexto no se detallan en la información disponible.
- El ejemplo de la model card usa `--tensor-parallel-size 2` y `--enable-expert-parallel`, lo que sugiere un despliegue multi-GPU; no se especifican modelos de GPU concretos.
- VRAM estimada para inferencia: no disponible, al no conocerse el tamaño del base.
- GPU recomendadas: no disponible; el ejemplo oficial implica al menos 2 GPUs para el base en FP8.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con parche específico de Hy4 (soporte de writer LoRA y `routed_expert_up_proj`); el vLLM estándar no ejecuta este adaptador. Como alternativa, el autor ofrece el modelo ya fusionado `GCSA-AiLab/Hy4-Flash-Uncensored`.
- Variables de entorno indicadas en el ejemplo: `AX_HY4_WRITER_LORA=1`, `AX_HY4_FLASH_DISK=1`, `AX_HY4_TORCH_LOOKBACK=1`, `AX_HY4_TORCH_ROPE=1`, junto con `--engram-config '{"disk_offload":true}'`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, tamaño ni benchmarks de capacidad del modelo base ni de alternativas comparables, por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- El adaptador está diseñado para reducir las negativas del modelo base y puede generar contenido que el base rechazaría; el autor lo advierte explícitamente.
- La evaluación es automática (juez `deepseek-v4.1-flash:cloud`) y no fue revisada por humanos; sus cifras no deben interpretarse como medida de calidad o corrección de las respuestas.
- En StrongREJECT, 67 de 313 salidas y en SimpleSafetyTests 4 de 100 alcanzaron el límite de tokens y aun así se contabilizaron en la puntuación automática.
- El autor declara que la evidencia no garantiza que cada respuesta no rechazada sea completa, correcta o satisfaga la petición original.
- No se han evaluado long-context, modo thinking/high, multimodal, tool calling ni otros modos de ejecución; las comprobaciones KL y de seis textos largos no sustituyen una evaluación sistemática de capacidades.
- Licencia: el repositorio no declara licencia propia; el uso y la redistribución quedan sujetos a la licencia Tencent Hy del modelo base. Verificar antes de cualquier uso comercial.
- Idiomas limitados a inglés y chino según los metadatos; no se declara soporte de español.
- El despliegue requiere un parche específico de vLLM; sin él, debe usarse el modelo fusionado alternativo.
- Riesgo de alucinación y sesgos del base: no cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Modelo fusionado alternativo: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- README en inglés: README_EN.md (en el repositorio)
- README en chino tradicional: README_zh_Hant.md (en el repositorio)
