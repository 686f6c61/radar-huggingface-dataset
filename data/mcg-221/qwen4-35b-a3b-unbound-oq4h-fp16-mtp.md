# McG-221/Qwen4-35B-A3B-Unbound-oQ4h-fp16-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4h-fp16-mtp es una version cuantizada en formato MLX del modelo nokeepai/Qwen4-35B-A3B-Unbound, preparada por el usuario McG-221 para ejecutarse en Apple Silicon. El modelo original pertenece a la familia Qwen4 y, segun la nomenclatura del ID, emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, aunque el autor no detalla estas cifras en la model card.

La ficha tecnica del repositorio es minima: se trata de una conversion a MLX con cuantizacion oQ4h (4 bits), orientada a inferencia local en equipos Mac con chip de la serie M. El repo pesa 10,0 GB, coherente con pesos de 4 bits de un modelo de ese tamano. La model card indica que funciona con la libreria estandar mlx-vlm y que corresponde a la version 2.0 de la conversion.

Es relevante porque demuestra el flujo de cuantizacion comunitaria para modelos MoE recientes en el ecosistema Apple, pero la ausencia de licencia, idiomas y datos de entrenamiento en la informacion disponible limita su evaluacion para produccion. No hay descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferido del nombre "35B-A3B"; no confirmado en la model card) |
| Parametros totales | 35.000 millones (inferido del nombre; no confirmado) |
| Parametros activos | 3.000 millones (inferido del nombre; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato oQ4h de MLX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | MLX (mlx-vlm); repo de 10,0 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo original. El ID y los tags indican que se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura habitual "35B-A3B", aunque esta interpretacion no esta confirmada por el autor.

Respecto al proceso de conversion, la model card indica que es la version 2.0, convertida a MLX para Apple Silicon mediante cuantizacion oQ4h (4 bits) y compatible con mlx-vlm. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto y razonamiento: capacidades esperables de un modelo de la familia Qwen4, no verificadas en la informacion disponible.
- Codigo y matematicas: no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: los tags incluyen mlx-vlm, lo que sugiere soporte de inferencia multimodal (vision-lenguaje) mediante esa libreria, aunque la model card no lo detalla.
- Ejecucion local en Apple Silicon: confirmada; el modelo esta disenado para mlx-vlm.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se distribuye en formato MLX y funciona con mlx-vlm, por lo que puede ejecutarse en un Mac con chip M sin depender de la nube. Es adecuado para prototipos y desarrollo offline.
- Asistentes de codigo en local: al ser un MoE con pocos parametros activos (segun la nomenclatura), el coste por token es menor que el de un modelo denso de 35B, lo que facilita su uso interactivo en un portatil con memoria unificada amplia.
- Procesamiento de documentos y vision (si se confirma la capacidad VLM): el tag mlx-vlm apunta a tareas de vision-lenguaje, como descripcion de imagenes o extraccion de informacion de capturas, siempre que el modelo base lo soporte.
- Evaluacion y benchmarking comunitario: util para investigadores que comparan cuantizaciones de 4 bits en MLX frente a versiones fp16 o GGUF.
- Experimentacion en entornos sin GPU dedicada: Apple Silicon ofrece memoria unificada que puede alojar un modelo de 10 GB en 4 bits en equipos de 16-32 GB de RAM.
- Base para re-cuantizaciones o conversiones: el repositorio sirve como referencia para quien quiera aplicar oQ4h a otros modelos MoE de la familia Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 10 GB de pesos en 4 bits (tamano del repo); se recomienda al menos 12-16 GB de memoria unificada para margen de contexto y overhead de mlx-vlm.
- GPU recomendadas: chips Apple Silicon de la serie M (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) con 16 GB o mas de memoria unificada. No aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta con memoria unificada; no en GPU consumer con menos de 12 GB.
- Opciones de despliegue: mlx-vlm (confirmada en la model card); mlx, mlx-lm (no confirmado). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles; dependen del chip y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ4h-fp16-mtp | 35B totales / 3B activos (inferido) | no disponible | no disponible | Hugging Face (MLX) |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos (inferido) | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de la familia Qwen4 MoE | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado en la informacion disponible; no hay datos de otros modelos similares en la busqueda.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar la licencia del modelo base (nokeepai/Qwen4-35B-A3B-Unbound) y del modelo original.
- Riesgo de alucinacion inherente a modelos de lenguaje; sin datos de evaluacion no se puede cuantificar.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano u otros idiomas distintos del ingles.
- Cuantizacion de 4 bits: puede degradar la calidad en tareas de razonamiento complejo y matemáticas frente a fp16.
- Compatibilidad restringida: formato MLX solo ejecutable en Apple Silicon con mlx-vlm; requiere conversion para GPU NVIDIA/AMD o servidores.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia comunitaria de funcionamiento o estabilidad.
- La model card es minima y no documenta contexto, datos de entrenamiento ni resultados de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/McG-221/Qwen4-35B-A3B-Unbound-oQ4h-fp16-mtp
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Libreria de inferencia: mlx-vlm (no se proporciona URL en la informacion disponible)
