# bambocher/Qwen3.5-2B-oQ5e-mtp

## Resumen

Qwen3.5-2B-oQ5e-mtp es una cuantizacion mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado del Qwen3.5-2B original de Alibaba (serie Qwen) al que se le ha aplicado una cuantizacion de precision mixta mediante la herramienta oQ del proyecto oMLX (version 0.7.3). El resultado es un checkpoint de 2.274 millones de parametros logicos almacenado en 1.916 GiB, con un promedio efectivo de 7.236 bits por peso.

La particularidad de esta version es la combinacion de tres elementos: cuantizacion mixta por capas (5, 6 y 8 bits mas tensores en BF16), formato nativo para MLX (el framework de Apple para Apple Silicon) y la inclusion de una cabeza MTP (multi-token prediction) de 0.061B de parametros. Ademas, el checkpoint conserva el modulo de vision de 0.331B de parametros, lo que indica que el modelo base es multimodal.

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon, ya que permite ejecutar un modelo de 2B con vision y prediccion multi-token en hardware de consumo con un peso de solo 1.9 GiB. La licencia no esta declarada en la informacion disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), con cabeza MTP y modulo de vision; no se detalla mas |
| Parametros totales | 2.274.069.824 (2.274B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit group 64 (74,2%), 6-bit group 64 (8,0%), 8-bit group 64 (2,8%), BF16 (15,0%); promedio 7,236 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 4,1 GB |
| Almacenamiento del checkpoint | 1,916 GiB (2,057 GB) |
| Desglose por componente | LM: 1,882B / 1,341 GB; vision: 0,331B / 0,663 GB; cabeza MTP: 0,061B / 0,053 GB |
| Libreria | mlx |
| Version de cuantizacion | oMLX v0.7.3 (oQ) |
| Fecha de actualizacion | 2026-11-12 (re-cuantizado) |

## Arquitectura y entrenamiento

El checkpoint deriva del Qwen3.5-2B, un transformer de la familia Qwen3.5. La model card no aporta detalles sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esa informacion debe consultarse en la model card del modelo base. Lo que si documenta esta ficha es el proceso de cuantizacion: se aplico oQ de oMLX v0.7.3, una tecnica de precision mixta que asigna distintos anchos de bit segun la sensibilidad de cada tensor. El 74,2% de los pesos logicos quedan en 5 bits (grupo 64), un 8,0% en 6 bits, un 2,8% en 8 bits y un 15,0% se mantiene en BF16, presumiblemente por corresponder a capas o tensores criticos para la calidad.

La innovacion estructural mas destacable es la cabeza MTP (multi-token prediction) de 0,061B de parametros, que permite al modelo predecir varios tokens por paso y puede habilitar decodificacion especulativa o aceleracion de la generacion. El checkpoint tambien incluye el modulo de vision de 0,331B, lo que confirma que el modelo base es multimodal (texto e imagen). No se dispone de informacion sobre innovaciones de atencion (linear attention, SSM, etc.) en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5-2B.
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0,331B de parametros, por lo que el modelo base es multimodal.
- Prediccion multi-token (MTP): la cabeza dedicada permite generar varios tokens por paso, lo que puede acelerar la inferencia o habilitar decodificacion especulativa.
- Inferencia nativa en MLX sobre Apple Silicon, con soporte para cuantizacion mixta y group size 64.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: desarrolladores con Apple Silicon pueden cargar el checkpoint en MLX y probar un modelo de 2B multimodal con solo 1,9 GiB de almacenamiento, ideal para iterar rapido sin depender de la nube.
- Asistentes de escritorio con vision: al incluir modulo de vision, puede emplearse en aplicaciones que describan capturas de pantalla, imagenes o documentos escaneados directamente en el portatil.
- Generacion de texto de baja latencia en edge: la cabeza MTP y la cuantizacion a 5 bits reducen el coste por token, lo que encaja en aplicaciones interactivas con requisitos de respuesta rapida.
- Educacion y experimentacion: sirve como banco de pruebas para estudiar el efecto de la cuantizacion mixta (5/6/8 bits + BF16) sobre la calidad frente al modelo base en tareas de razonamiento y generacion.
- Aplicaciones de privacidad estricta: al ejecutarse localmente en MLX, los datos no salen del dispositivo, lo que resulta adecuado para prototipos con informacion sensible.
- Investigacion sobre decodificacion especulativa: la cabeza MTP permite experimentar con tecnicas de prediccion multi-token y medir su impacto en throughput sin necesidad de GPUs dedicadas.
- Filtrado y resumen de contenido en local: con 2B de parametros y contexto no especificado, puede usarse para tareas de clasificacion o resumen de textos cortos en flujos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta metricas de cuantizacion (bits por peso, distribucion por capas y tamano de almacenamiento), no resultados de evaluacion como MMLU, HumanEval o GSM8K. No se deben inferir cifras a partir del modelo base sin confirmacion.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el checkpoint ocupa 1,916 GiB en disco; en inferencia en MLX se necesita espacio adicional para activaciones y cache KV, por lo que se recomienda al menos 4-6 GB de memoria unificada disponible.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX. No es un checkpoint para CUDA sin conversion previa.
- GPU de consumo: cabe holgadamente en cualquier Mac con 8 GB o mas de memoria unificada; en GPUs NVIDIA requeriria conversion de formato (no soportado de forma nativa por MLX).
- Despliegue: MLX (libreria declarada). No se indica soporte para vLLM, llama.cpp, Ollama o TGI; al ser un checkpoint MLX con cuantizacion oQ, la ruta natural es el ecosistema oMLX.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ5e-mtp (este) | 2,274B | no disponible | Mixta 5/6/8 bits + BF16 (7,236 bits/peso) | no disponible | safetensors MLX |
| Qwen3.5-2B (base) | ~2B | no disponible | BF16 | no disponible | safetensors |
| Otros checkpoints MLX de 2B | no disponible | no disponible | variable | variable | MLX |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas; la comparativa se limita a parametros, formato y licencia. Se recomienda consultar la model card del Qwen3.5-2B original para contextualizar.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Qwen3.5-2B antes de desplegarlo en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real de esta version.
- Contexto no especificado: no hay datos sobre la ventana de contexto, lo que limita el diseno de aplicaciones con documentos largos.
- Riesgo de alucinacion: inherente a los modelos de 2B; la cuantizacion a 5 bits en el 74% de los pesos puede ampliar la degradacion en tareas de razonamiento complejo.
- Dependencia de MLX: el checkpoint esta pensado para Apple Silicon; no es portable directamente a CUDA sin conversion, lo que restringe su uso en servidores NVIDIA.
- Checkpoint re-cuantizado: el autor indica que se re-cuantizo el 2026-11-12 con oMLX v0.7.3; versiones anteriores pueden tener calidad distinta.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la cuantizacion mixta sobre la calidad frente al modelo base.
- Popularidad baja (55 descargas, 0 likes): no hay validacion comunitaria extensa del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ5e-mtp
- Repositorio de oMLX / oQ: https://github.com/jundot/omlx
- Modelo base Qwen3.5-2B: no disponible en la informacion proporcionada
- Paper o blog de la familia Qwen3.5: no disponible en la informacion proporcionada
