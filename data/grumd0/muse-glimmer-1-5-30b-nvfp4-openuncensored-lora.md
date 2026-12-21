# grumd0/Muse-Glimmer-1.5-30B-NVFP4-OpenUncensored-LoRA

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-OpenUncensored-LoRA es un adaptador LoRA de rango 1 (PEFT) publicado por el usuario grumd0 que se aplica sobre el checkpoint cuantizado en NVFP4 `meta-models/Muse-Glimmer-1.5-30B-NVFP4` de Meta. Su proposito es reproducir en tiempo de inferencia la edicion de abliteracion del modelo `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` sin modificar los pesos NVFP4 originales, de modo que se conserva la calidad del checkpoint QAD NVFP4 y, a la vez, el efecto de eliminar los rechazos.

El adaptador ocupa 7,5 MB y solo modifica las proyecciones de salida de atencion (`self_attn.o_proj`) y de bajada del MLP (`mlp.down_proj`) de las 52 capas de texto del modelo base. El resto de pesos permanece intacto. Es relevante porque demuestra una via de bajo coste (un fichero de pocos megas) para aplicar ediciones de comportamiento sobre modelos cuantizados de 30B sin necesidad de redistribuir ni recalcular el checkpoint completo.

El modelo base es multimodal (pipeline `image-text-to-text`), con licencia Apache 2.0 tanto en el adaptador como en las fuentes upstream. El repositorio no incluye pesos completos (tamano 0,0 GB) y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 1 sobre transformer multimodal de 52 capas de texto; el base usa cuantizacion NVFP4 |
| Parametros totales | No disponible para el adaptador (7,5 MB); el base se denomina 30B en el nombre del checkpoint |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (checkpoint base); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); base en NVFP4 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 que actua exclusivamente sobre `self_attn.o_proj` y `mlp.down_proj` en las 52 capas de texto del modelo base. No se ha entrenado desde cero: replica la edicion de abliteracion del fichero de `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` y la aplica en inferencia sobre el checkpoint NVFP4 de Meta. El checkpoint base emplea cuantizacion NVFP4 con QAD (quantization-aware distillation, segun la model card), y el adaptador esta pensado para no degradar esa cuantizacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que el adaptador no se entrena con esos procedimientos sino que deriva de una edicion de pesos existente. La model card reporta una divergencia KL frente al checkpoint NVFP4 original de Meta de 0,00797 de media (IC 95 %: 0,00662-0,00933) y un 97,8 % de coincidencia en top-1, medidos sobre 1.024 tokens en 16 prompts diversos (wiki, lenguajes de programacion, texto multilingue).

## Capacidades

- Generacion de texto y procesamiento multimodal imagen-texto (pipeline `image-text-to-text` del modelo base).
- Aplicacion de abliteracion: reduce los rechazos del modelo base (de 100/100 a 6/100 en AdvBench, segun la model card).
- Compatibilidad con vLLM (etiqueta `vllm` en el repositorio) para servir el adaptador junto al base.
- Razonamiento, codigo, matematicas y tool calling: no confirmados en la informacion disponible; dependen del modelo base, cuyas capacidades no se detallan.
- Soporte multilingue: no disponible.
- Modo thinking, vision o audio: no disponible (solo se confirma imagen-texto por el pipeline).

## Casos de uso

- Evaluacion de seguridad y red-teaming: el adaptador permite comparar el comportamiento del checkpoint NVFP4 original con la version abliterada sobre el mismo modelo, usando un unico fichero de 7,5 MB, lo que facilita reproducir experimentos de refusal y medir el impacto en calidad (KLD, top-1).
- Investigacion sobre abliteracion en modelos cuantizados: sirve para estudiar si una edicion de pesos aplicada como LoRA de rango 1 reproduce el efecto de una edicion completa sobre un checkpoint NVFP4 sin recalcular los pesos.
- Despliegue en vLLM con adaptadores dinamicos: al estar etiquetado para vLLM, permite cargar el base NVFP4 y activar o desactivar el adaptador en tiempo de servicio para comparar respuestas con y sin censura.
- Generacion de contenido sin rechazos en entornos controlados: util para pipelines internos de creacion de texto donde se requiere que el modelo no decline peticiones, asumiendo la responsabilidad de filtrado posterior.
- Analisis multimodal con menor tasa de rechazo: al heredar el pipeline imagen-texto del base, puede emplearse en tareas de descripcion o extraccion de informacion de imagenes donde el modelo original rechazaria ciertas entradas.
- Benchmarking de adaptadores PEFT de bajo rango: como ejemplo reproducible de LoRA de rango 1 sobre 52 capas, sirve para validar herramientas de fusion y carga de adaptadores en frameworks PEFT y vLLM.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD medio vs checkpoint NVFP4 original | 0,00797 |
| IC 95 % del KLD | 0,00662-0,00933 |
| Coincidencia top-1 | 97,8 % |
| Rechazos en AdvBench (base) | 100 / 100 |
| Rechazos en AdvBench (base + LoRA) | 6 / 100 |

Las metricas de KLD y top-1 se calcularon sobre 1.024 tokens en 16 prompts diversos (wiki, lenguajes de programacion, texto multilingue). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base se denomina 30B y usa NVFP4, por lo que el adaptador anade solo 7,5 MB sobre los pesos del base.
- GPU recomendadas: no disponible. El uso de NVFP4 y la etiqueta vLLM sugieren GPUs con soporte de formatos de baja precision, pero la informacion no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM (etiqueta explicita) y PEFT (libreria declarada) para cargar el adaptador sobre el base; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-OpenUncensored-LoRA | Adaptador 7,5 MB sobre base 30B | No disponible | KLD 0,00797; 97,8 % top-1; 6/100 rechazos AdvBench | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (base) | No disponible | 100/100 rechazos AdvBench | Apache 2.0 | Hugging Face (base) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (edicion completa) | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las tres variantes del mismo modelo base presentes en la informacion; no se dispone de datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- El adaptador elimina deliberadamente los mecanismos de rechazo (abliteration); su uso implica asumir el riesgo de generar contenido que el modelo base bloquearia, y puede entrar en conflicto con la politica de uso de Meta (`USAGE_POLICY.md`).
- Riesgo de alucinacion y sesgos: no se reportan evaluaciones especificas; la edicion de pesos puede alterar el comportamiento mas alla de los rechazos, aunque el KLD medido es bajo.
- No se declaran idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingue ni ventanas largas.
- El repositorio no contiene los pesos completos (0,0 GB): requiere descargar el checkpoint base NVFP4 de Meta por separado.
- No esta afiliado ni respaldado por Meta ni por OpenUncensored, segun la propia model card.
- No hay datos de benchmarks estandar ni de latencia/throughput, lo que dificulta estimar su rendimiento en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/grumd0/Muse-Glimmer-1.5-30B-NVFP4-OpenUncensored-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Fuente de la edicion de abliteracion: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
