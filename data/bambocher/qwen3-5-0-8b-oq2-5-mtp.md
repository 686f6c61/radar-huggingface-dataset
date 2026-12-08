# bambocher/Qwen3.5-0.8B-oQ2.5-mtp

## Resumen

Qwen3.5-0.8B-oQ2.5-mtp es una cuantizacion mixta de precision del modelo Qwen3.5-0.8B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion a formato MLX del checkpoint original de Qwen, aplicando la herramienta oQ (oMLX v0.7.3) para reducir el peso del modelo a unos 0.5 GiB de almacenamiento manteniendo una media efectiva de 4.920 bits por peso. El modelo original pertenece a la familia Qwen3.5 de Alibaba, con arquitectura transformer y un total de 873.438.784 parametros segun los safetensors del repositorio.

La particularidad de esta version es la distribucion heterogenea de cuantizacion: la mayor parte de los pesos (48,189%) se almacenan en affine 3-bit con grupo 128, mientras que un 11,815% de los pesos se mantienen en BF16 sin cuantizar, lo que sugiere que el autor preservo en alta precision determinadas capas consideradas sensibles. Incluye ademas una cabeza MTP (multi-token prediction) de 0,020B parametros y un modulo de vision de 0,101B parametros, lo que indica que el modelo base es multimodal.

Es relevante para desarrolladores que trabajan en entornos Apple Silicon y necesitan ejecutar un modelo multimodal pequeno con MLX, ya que el formato safetensors cuantizado esta pensado para esa libreria. La ficha se limita a los datos disponibles en el repositorio; la model card original de Qwen3.5-0.8B no se ha proporcionado, por lo que muchos detalles tecnicos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con cabeza MTP y modulo de vision |
| Parametros totales | 873.438.784 (0,873B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit (grupo 64), 3-bit (grupo 128 y 64), 4-bit (grupo 64), 5-bit (grupo 64), 8-bit (grupo 64) y BF16; media efectiva 4,920 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

Desglose de almacenamiento por componente:

| Componente | Parametros logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 0,752B | 0,321 GB / 0,299 GiB |
| Vision | 0,101B | 0,201 GB / 0,187 GiB |
| Cabeza MTP | 0,020B | 0,015 GB / 0,014 GiB |
| Total | 0,873B | 0,537 GB / 0,500 GiB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de la familia Qwen3.5, con 873 millones de parametros totales distribuidos en un modelo de lenguaje de 0,752B, un codificador o modulo de vision de 0,101B y una cabeza de prediccion multi-token (MTP) de 0,020B. La presencia de la cabeza MTP es una innovacion orientada a decodificacion especulativa: permite predecir varios tokens por paso y acelerar la generacion en inferencia. El modulo de vision confirma que el modelo base es multimodal, capaz de procesar imagenes ademas de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o similar, ya que la model card proporcionada solo documenta el proceso de cuantizacion. La cuantizacion se realizo con oQ (oMLX v0.7.3) en modo mixto: el autor asigna precisiones distintas por tensor, manteniendo en BF16 un 11,815% de los pesos y comprimiendo el resto a 2, 3, 4, 5 u 8 bits segun la sensibilidad estimada de cada capa. Esta estrategia busca preservar la calidad en las capas criticas mientras reduce drasticamente el tamano del checkpoint.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-0.8B.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,101B parametros, por lo que el modelo base acepta entradas de imagen.
- Prediccion multi-token (MTP): la cabeza MTP habilita decodificacion especulativa para acelerar la generacion.
- Razonamiento y matematicas: capacidades propias de la familia Qwen3.5, aunque no se documentan resultados concretos en la informacion disponible.
- Generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX y 0,5 GiB de almacenamiento permite ejecutar el modelo en un Mac con memoria unificada, ideal para prototipado rapido sin GPU dedicada.
- Pruebas de cuantizacion mixta: util para investigadores que quieran evaluar el impacto de una distribucion heterogenea de bits (2 a 8 bits mas BF16) sobre la calidad del modelo base.
- Aplicaciones multimodales ligeras: al incluir modulo de vision, puede emplearse en tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos con recursos limitados.
- Generacion de texto asistida en local: para asistentes de escritura o resumen de documentos en dispositivos con poca memoria, gracias a su reducido tamano.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir la ganancia de throughput frente a la decodificacion autoregresiva estandar en MLX.
- Educacion y experimentacion: modelo pequeno y de bajo coste de almacenamiento para aprender a desplegar modelos cuantizados con oMLX y MLX.
- Prototipado de pipelines multimodales: punto de partida para validar arquitecturas que combinan texto e imagen antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,5 GiB de pesos en disco; en memoria, el modelo completo en BF16 ocuparia unos 1,7 GB, pero la version cuantizada ronda los 0,5-0,6 GB mas overhead de ejecucion.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (series M1, M2, M3, M4), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se documenta soporte para RTX 4090 u otras GPU NVIDIA en este formato.
- Opciones de despliegue: MLX y oMLX (herramienta de cuantizacion); no se indica soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato es MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ2.5-mtp (este) | 0,873B | no disponible | safetensors MLX cuantizado | no disponible | Hugging Face, 24 descargas |
| Qwen3.5-0.8B (original) | 0,8B aprox. | no disponible | safetensors | no disponible | Hugging Face (modelo base) |
| Otras cuantizaciones MLX de Qwen3.5-0.8B | 0,8B aprox. | no disponible | MLX | segun autor | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion mixta a 2-3 bits en la mayor parte de los pesos puede degradar la calidad respecto al modelo original en BF16; no se aportan metricas de perdida.
- El 11,815% de pesos en BF16 sugiere que el autor identifico capas sensibles, pero no se documenta el criterio ni el impacto real.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; hay que remitirse a la licencia del modelo base Qwen3.5-0.8B.
- No se listan idiomas soportados; el rendimiento multilingue es incierto.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es portable a GPU NVIDIA sin conversion.
- El modelo tiene solo 24 descargas y 0 likes, por lo que no hay validacion comunitaria significativa.
- La model card advierte de que se re-cuantizo el 2026-11-01 con oMLX v0.7.3; copias anteriores pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ2.5-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Qwen3.5-0.8B: no disponible en la informacion proporcionada
- Paper o blog de Qwen3.5: no disponible en la informacion proporcionada
