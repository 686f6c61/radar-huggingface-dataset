# EngineerEren/Bilge-9B-Turkish-MMLU-Sinav-LoRA

## Resumen

Bilge-9B-Turkish-MMLU-Sinav-LoRA es un ajuste fino mediante LoRA del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario EngineerEren y publicado en Hugging Face. El modelo base pertenece a la familia Qwen3, segun las etiquetas de la model card, y cuenta con aproximadamente 9.000 millones de parametros. El ajuste se ha orientado, por el nombre del repositorio, a tareas de evaluacion tipo MMLU en turco ("Turkish-MMLU-Sinav"), aunque la model card no documenta el dataset ni la metodologia de entrenamiento empleados.

El modelo se distribuye como un adaptador LoRA (pesos safetensors de 0,2 GB), no como un modelo completo, por lo que requiere cargar el modelo base BILGEM-AI/Bilge-9B-base para su uso. El entrenamiento se realizo con Unsloth, herramienta que acelera el ajuste fino de modelos transformer, y con la libreria TRL. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es limitada: el repositorio no incluye resultados de benchmarks, no detalla hiperparametros de entrenamiento ni composicion del dataset, y no proporciona ejemplos de uso. Se trata de un artefacto de investigacion o experimento personal, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun etiquetas) |
| Parametros totales | ~9.000 millones (heredados del modelo base Bilge-9B-base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador LoRA se publica en safetensors; el modelo base admitiria cuantizacion, pero no se documenta) |
| Idiomas soportados | en (segun metadatos); el nombre sugiere uso en turco, pero no se declara oficialmente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, ~0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre BILGEM-AI/Bilge-9B-base, un transformer decoder-only de la familia Qwen3 con unos 9.000 millones de parametros. El adaptador se entreno con Unsloth, que optimiza el entrenamiento mediante kernels personalizados y reduccion de memoria, y con la libreria TRL de Hugging Face. No se especifican el rango del LoRA, la tasa de aprendizaje, el numero de pasos, el numero de tokens de entrenamiento ni la composicion del dataset.

No hay informacion sobre si se aplico RLHF, DPO u otra fase de alineamiento posterior, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El nombre del repositorio sugiere un ajuste orientado a preguntas de examen tipo MMLU en turco, pero la model card no confirma ni detalla esta orientacion.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3.
- Razonamiento y respuesta a preguntas de opcion multiple, presumiblemente en turco segun el nombre del repositorio (no confirmado en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: los metadatos solo declaran ingles; el uso en turco es una inferencia del nombre, no una especificacion oficial.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion academica de modelos en turco: el adaptador puede emplearse para medir el rendimiento en preguntas tipo MMLU traducidas al turco, comparando con el modelo base sin ajustar.
- Investigacion sobre ajuste fino con LoRA: sirve como ejemplo reproducible de entrenamiento con Unsloth y TRL sobre un modelo Qwen3 de 9B.
- Experimentos de evaluacion de conocimiento: util para probar si un ajuste pequeno mejora la precision en dominios concretos de examen.
- Prototipado de asistentes de estudio: combinado con el modelo base, puede generar respuestas a preguntas de test en entornos de demostracion.
- Base para nuevos ajustes: al ser un adaptador LoRA, puede fusionarse o combinarse con otros adaptadores en experimentos de investigacion.
- Docencia y formacion: material de ejemplo para cursos sobre fine-tuning eficiente en memoria con Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en precision completa (fp16/bf16): aproximadamente 18-20 GB para 9.000 millones de parametros.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 10-12 GB.
- VRAM estimada con cuantizacion de 4 bits (GGUF/AWQ/GPTQ): aproximadamente 6-8 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits en tarjetas de 12-24 GB.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta declarada), vLLM, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-Turkish-MMLU-Sinav-LoRA | ~9B (adaptador LoRA) | no disponible | Apache 2.0 | Hugging Face |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | no disponible | Hugging Face |
| Qwen3-8B | ~8B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen3) | Hugging Face |

La comparativa con alternativas turcas especificas (por ejemplo, modelos de la familia Cosmos o Trendyol) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, los hiperparametros ni el proceso de evaluacion, lo que impide reproducir o validar el ajuste.
- Riesgo elevado de alucinacion: no se ha aplicado, segun la informacion disponible, una fase de alineamiento documentada sobre el adaptador.
- El idioma declarado en los metadatos es solo ingles, aunque el nombre del repositorio sugiere turco; esta discrepancia puede afectar al rendimiento real en turco.
- Al ser un adaptador LoRA, no es utilizable de forma autonoma: requiere el modelo base BILGEM-AI/Bilge-9B-base.
- No hay garantias de calidad para uso en produccion; el repositorio tiene cero descargas y cero likes en el momento de la consulta.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base antes de desplegar.
- No se documentan sesgos conocidos, pero al no haber informacion sobre los datos de entrenamiento no pueden descartarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EngineerEren/Bilge-9B-Turkish-MMLU-Sinav-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (libreria de Hugging Face): https://github.com/huggingface/trl
