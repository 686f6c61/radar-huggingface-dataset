# KokoAdvice/Qwen4-35B-A3B-Unbound-v2.0-NVFP4-PLE-BF16-Basalt

## Resumen
Se trata de la ficha del modelo `KokoAdvice/Qwen4-35B-A3B-Unbound-v2.0-NVFP4-PLE-BF16-Basalt`, un checkpoint de la familia Qwen4 en configuracion Mixture of Experts (MoE) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, segun el propio identificador del modelo. Está publicado por el usuario KokoAdvice como variante "Unbound" del modelo base `nokeepai/Qwen4-35B-A3B-Unbound`, modificado hacia la categoria "abliterated / uncensored" (eliminacion de rechazos de seguridad mediante intervencion en direcciones de activacion) y cuantizado a NVFP4 en ciertos tensores con manteniendo ciertas capas en BF16.

La relevancia de esta variante es de tipo practico y no academico: combina una arquitectura MoE eficiente (3B activos por token) con un formato de cuantizacion de 4 bits por bloque diseñado para hardware NVIDIA Blackwell (NVFP4), lo que reduce el peso efectivo de los pesos y por tanto la VRAM necesaria para servir el modelo. El tag `mtp` sugiere decodificacion multi-token prediction y `dflash2` hace referencia a un esquema de atencion/decodificacion rapida, aunque los detalles concretos no estan documentados en la informacion disponible.

Debemos señalar que este checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion muy reciente (creada y actualizada el 24 de diciembre de 2026) sin verificacion de la comunidad. La ficha se basa unicamente en los metadatos de Hugging Face; no hay model card con detalles de entrenamiento, datossets, evaluaciones o instrucciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de la familia Qwen4, con atencion transfor mer; posible decodificacion especulativa via MTP (multi-token prediction) segun tags |
| Parametros totales | 35.000 millones (de la denominacion `35B`) |
| Parametros activos | 3.000 millones (de la denominacion `A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits con escala en bloque, orientado a NVIDIA Blackwell) y BF16 para tensores seleccionados; PLE (posiblemente embeddings por capa) en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en Hugging Face (tag `license:apache-2.0` en los metadatos, sin datos adicionales en la model card) |
| Formato de pesos | pesos en safetensors/sharding segun campo `library: basalt`; no confirmado de forma explicita |

## Arquitectura y entrenamiento
El modelo es una variante MoE de Qwen4 con una relacion de activacion aproximada 1:11,7 (35.000 M totales frente a 3.000 M activos por token). Esta configuracion permite, en teoria, ejecutar calculo equivalente a un modelo de ~3B por token con la capacidad de representacion de uno de 35B. Los tags `mtp` y `dflash2` apuntan a tecnicas de aceleracion de decodificacion mediante prediccion multi-token, aunque no se especifica su arquitectura interna ni el numero de capas de prediccion.

El linaje del checkpoint es una finetune de `nokeepai/Qwen4-35B-A3B-Unbound`, a su vez una version "Unbound" del Qwen4 base. La cadena de modificaciones incluye abliteration (eliminacion de la direccion que produce rechazos en la capa de atencion), y el sufijo `NVFP4-PLE-BF16-Basalt` indica que el checkpoint se serializa en precision mixta: NVFP4 para la mayor parte de los pesos y BF16 para capas seleccionadas (PLE, probablemente "per-layer elements" o embeddings). El tag `basalt` corresponde a la libreria de carga (`library: basalt`) reportada en los metadatos, no a una arquitectura propia.

No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset, etapas de RLHF/DPO o procesos de evaluacion. La autoria corresponde a KokoAdvice, no al equipo oficial de Qwen.

## Capacidades
- Generacion de texto en modalidad image-text-to-text (entrada multimodal con imagen y texto, salida textual), segun el campo `pipeline` de Hugging Face.
- Razonamiento multi-turno y respuestas en cadena, derivado de la arquitectura MoE tipo Qwen4.
- Capacidad de codigo y matematicas asumible por la familia base, aunque no verificada en esta variante sin datos de benchmarks.
- Soporte de tool calling y function calling: no disponible para esta variante concreta (no hay model card que lo confirme).
- Capacidad multilingue: no disponible (la familia Qwen4 suele cubrir multiples idiomas, pero no se documenta en este checkpoint).
- Modo de razonamiento con etiquetas think: el tag `unbound` sugiere que se preserva el modo de razonamiento de la familia Qwen4, pero no hay confirmacion en los metadatos.
- Comportamiento "uncensored / abliterated": el checkpoint esta modificado para reducir rechazos en contenido sensible, segun los tags `uncensored`, `abliterated` y `heretic`.

## Casos de uso
- Investigacion de alineacion y seguridad: sirve como caso de estudio de tecnicas de abliteration sobre un modelo MoE de 35B, comparando su comportamiento respecto al modelo base Qwen4 oficial en tareas de rechazo y utilidad.
- Inferencia multimodal en local: la modalidad image-text-to-text permite describir imagenes, extraer texto de documentos escaneados o responder preguntas sobre capturas; al tratarse de un MoE de 3B activos, el coste de decodificacion por token es inferior al de un modelo denso de 35B.
- Despliegue con cuantizacion NVFP4 en hardware NVIDIA Blackwell: el formato NVFP4 con escalas en bloque reduce el peso de los pesos en memoria y puede aprovechar los aceleradores de tensor de 4 bits de GPU Blackwell, indicado para laboratorios con acceso a esa generacion de hardware.
- Evaluacion comparativa de checkpoints "Unbound": util para benchmatking interno frente a `nokeepai/Qwen4-35B-A3B-Unbound` y a Qwen4-35B-A3B oficial, midiendo impacto de la cuantizacion NVFP4 en calidad de generacion.
- Experimentos de decodificacion especulativa: los tags `mtp` y `dflash2` sugieren soporte de prediccion multi-token, lo que permite medir ganancias de throughput en pipelines de generacion larga (resumen de documentos, generacion de codigo) con vLLM o SGLang si el motor lo soporta.
- Prototipado de copilotos visuales: integracion en aplicaciones de asistencia sobre imagenes o diagramas tecnicos (por ejemplo, extraccion de datos de esquemas de arquitectura o planos) donde el coste por token es critico.
- Generacion de codigo en pipelines internos: la combinacion de MoE 3B activos y cuantizacion de 4 bits permite servir el modelo en una unica GPU de 80 GB (ver seccion de hardware), lo que facilita acceso a un assistente de programacion sin exposicion de datos a terceros.
- Aprendizaje y formacion: util como ejemplo didactico de como se construye un checkpoint cuantizado en NVFP4 con precision mixta BF16 para tensores sensibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de MMLU, HumanEval, GSM8K, MMMU ni de evaluaciones de calidad tras la cuantizacion NVFP4 o la abliteration. Tampoco se dispone de curvas de perplejidad ni de latencia medida.

## Requisitos de hardware
- VRAM estimada para inferencia en NVFP4: aproximadamente 17-19 GB para los pesos del modelo a 4 bits (35B * 0,5 B/param * 1,1 overhead de escalas) mas memoria para KV cache y activaciones, lo que situa el consumo total en torno a 24-32 GB segun contexto. Esta estimacion es nuestra, no esta en la informacion proporcionada.
- VRAM estimada en BF16: aproximadamente 70 GB solo para pesos, por lo que no cabe en GPU consumer; requeriria A100 80GB, H100 80GB o H200.
- GPU recomendadas: NVIDIA Blackwell (B100/B200/RTX 50) para aprovechar las instrucciones nativas NVFP4; en generaciones anteriores (Hopper/Ada) el soporte NVFP4 puede emularse o no estar disponible, por lo que no se recomienda su uso sin verificacion.
- GPU consumer: la denominacion "35B" y el formato NVFP4 podrian permitir ejecucion en RTX 5090 (32 GB) con contexto reducido, aunque no hay confirmacion del autor; RTX 4090 (24 GB) seria muy justa o inviable segun el contexto y el overhead de activaciones.
- Opciones de despliegue: no disponible. Los motores habituales (vLLM, llama.cpp, Ollama, TGI) no estan mencionados en la informacion proporcionada; el campo `library: basalt` sugiere un cargador especifico del autor o de la comunidad, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KokoAdvice/Qwen4-35B-A3B-Unbound-v2.0-NVFP4-PLE-BF16-Basalt | 35B / 3B (MoE) | no disponible | NVFP4 + BF16 | apache-2.0 (tag) / no disponible en model card | Hugging Face, 0 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B / 3B (MoE) | no disponible | no disponible | no disponible | Hugging Face (modelo base citado en los tags) |
| Qwen4-35B-A3B (oficial) | 35B / 3B (MoE) | no disponible | BF16 | no disponible en la informacion | esperado en Hugging Face (no verificado) |

La comparativa se limita a las variantes derivadas del mismo modelo base; no se dispone de datos comparativos de calidad, contexto ni licencia para otros modelos de la misma categoria (Hermes, Mixtral, DeepSeek-MoE) porque no aparecen en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration (tags `abliterated`, `heretic`, `uncensored`) elimina deliberadamente barreras de seguridad; el modelo puede generar contenido sensible, dañino o ilegal con mayor probabilidad. Para uso en produccion queda recomendada una capa de moderacion adicional externa, pero no la detalla el autor.
- Riesgo de alucinacion: no hay evaluaciones publicadas ni control de calidad del autor sobre esta variante; no es posible estimar el nivel de alucinacion tras la cuantizacion NVFP4.
- La cuantizacion de 4 bits en precision mixta puede degradar tareas sensibles a precision (razonamiento matemático, generacion de codigo de bajo nivel), aunque no hay datos que cuantifiquen el daño.
- Modelo con 0 descargas y 0 likes en el momento de la publicacion; sin model card, sin documentacion de uso y sin verificacion de la comunidad. No se recomienda en produccion sin evaluacion interna.
- Idioma y contexto: no disponibles; no se puede confirmar el soporte de castellano ni la ventana maxima.
- Licencia: el tag de Hugging Face indica `apache-2.0`, lo que permitiria uso comercial; no obstante, la licencia del modelo base `nokeepai/Qwen4-35B-A3B-Unbound` no esta documentada en la informacion disponible, por lo que deben verificarse las condiciones aguas arriba antes de uso comercial.
- El formato NVFP4 depende de hardware NVIDIA Blackwell; en GPUs anteriores (Hopper, Ada) el soporte nativo puede no existir, lo que limita su portabilidad.
- El campo `library: basalt` indica dependencia de un loader no estandar; comprobar la compatibilidad con el stack (transformers, vLLM, llama.cpp) antes de integrarlo.
- Los tags `mtp` y `dflash2` no tienen documentacion asociada en la informacion disponible; su comportamiento real y beneficios de rendimiento no estan verificados.

## Enlaces
- Hugging Face: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Unbound-v2.0-NVFP4-PLE-BF16-Basalt
- Modelo base citado: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios, demos ni otras paginas web asociadas.
