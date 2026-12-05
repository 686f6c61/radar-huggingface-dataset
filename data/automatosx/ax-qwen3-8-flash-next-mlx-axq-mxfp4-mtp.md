# AutomatosX/AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP4-MTP

## Resumen

AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP4-MTP es un checkpoint cuantizado en formato MLX del modelo Qwen3.8-Flash-Next de Qwen, convertido por AutomatosX mediante su herramienta propietaria AXQuant (version 3.0.1). Se trata de una cuantizacion de precision mixta orientada a Apple Silicon que combina bloques MXFP4, MXFP8 y tensores protegidos en BF16, con un presupuesto medio medido de 5,51 bits por peso (BPW) en el camino principal y 5,66 BPW incluyendo la cabeza de prediccion multi-token (MTP).

El modelo base es un transformer de mezcla de expertos (MoE) de 177.390 millones de parametros logicos, con arquitectura `Qwen4ExpForConditionalGeneration`, capacidad de vision (image-text-to-text) y una ventana de contexto configurada de 262.144 tokens. La relevancia de este checkpoint radica en que reduce el peso en disco de los 461,9 GB del repositorio hasta 127,34 GB en safetensors, haciendo viable la ejecucion local de un modelo de esa escala en hardware Apple Silicon con memoria unificada.

Es importante subrayar que el propio autor lo etiqueta como paquete de desarrollo, no como release certificado de AXQuant: no publica evidencia de calidad frente a BF16 ni de velocidad de los kernels o del MTP. La ficha debe leerse, por tanto, como una evaluacion tecnica del artefacto de cuantizacion, no como una validacion de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen4ExpForConditionalGeneration`), camino de texto optimizado; torre de vision y cabeza MTP preservadas |
| Parametros totales | 177.392.830.611 (177,39B logicos) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens configurados (limite practico dependiente de memoria unificada) |
| Tipos de cuantizacion | MXFP4 (123,73B parametros, 68,74%), MXFP8 (52,57B, 29,20%), BF16 (3,70B, 2,05%); bloques de 32 pesos con escala E8M0 compartida |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | safetensors MLX (no contiene pesos PyTorch ni GGUF) |
| BPW medido (modelo principal) | 5,5076 |
| BPW medido (total, con MTP) | 5,6596 |
| Tamano de pesos safetensors | 127,34 GB |
| Descarga completa aproximada | 127,37 GB |
| Sidecar MTP | 31 tensores, 2,61B parametros, 5,21 GB, BF16 |
| Sidecar de vision | no incluido (pesos de vision en BF16 dentro de los shards principales) |
| Runtime principal | MLX-VLM; soporte nativo via AX Engine 8.1.0 |
| Version MLX registrada | 0.32.4 |
| Cuantizador | AXQuant 3.0.1 |
| Presencia de audio | no |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con atencion transformer estandar, segun la designacion `Qwen4ExpForConditionalGeneration` del autor. La cuantizacion AXQ aplica una politica de roles por tensor: el decodificador de lenguaje se distribuye entre MXFP4 y MXFP8, mientras que las normas, los tensores PLE pequenos, la torre de vision y la cabeza MTP se mantienen en BF16. La asignacion de precision se deriva de priors de arquitectura, sin calibracion con datos: el autor declara explicitamente `architecture_prior` como evidencia de planificacion y `none` en calibracion. Se registraron 708 conversiones de modulo, todas exitosas, sin fallbacks.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras fases de alineamiento. La innovacion diferencial del artefacto es doble: por un lado, el esquema de cuantizacion de precision mixta con granularidad de bloque 32 y escala compartida E8M0; por otro, la preservacion de la cabeza MTP en BF16, pensada para habilitar decodificacion especulativa multi-token en AX Engine. Sin embargo, el autor no publica mediciones de aceptacion ni de aceleracion del MTP, por lo que esa ventaja queda como capacidad declarada, no verificada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.8-Flash-Next.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision se conserva en BF16 dentro de los shards principales.
- Prediccion multi-token (MTP) con cabeza dedicada en BF16, orientada a decodificacion especulativa bajo AX Engine.
- Contexto largo de hasta 262.144 tokens a nivel de configuracion, sujeto a la memoria unificada disponible.
- Capacidades de codigo, matematicas y agentes: no disponibles en la informacion proporcionada para este checkpoint concreto; dependen del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado).
- Capacidades de audio: no soportadas (`Audio present: False`).
- Ejecucion nativa mediante manifiesto `model-manifest.json` incluido, con runtime AX Engine.

## Casos de uso

- Prototipado local de asistentes multimodales en Apple Silicon: el checkpoint permite cargar un modelo de 177B parametros logicos en un Mac con memoria unificada suficiente usando MLX-VLM, algo inviable con los pesos BF16 originales de 461,9 GB. Adecuado para equipos que desarrollan demos de vision-lenguaje sin acceso a clústeres de GPU.
- Evaluacion de tecnicas de cuantizacion de precision mixta: investigadores que estudian el impacto de mezclar MXFP4, MXFP8 y BF16 por rol de tensor pueden usar este artefacto como caso de estudio, comparandolo con el hermano MXFP8 del mismo autor para aislar el efecto del formato de bloque.
- Procesamiento de documentos largos con contexto extendido: la ventana configurada de 262.144 tokens permite ingerir manuales, expedientes o bases de codigo completas en una sola pasada, siempre que la memoria unificada del equipo lo permita; conviene validar la calidad en longitudes cercanas al limite antes de confiar en ella.
- Analisis de imagenes en flujos de trabajo de escritorio: con la torre de vision en BF16, el modelo puede describir, clasificar o extraer informacion de capturas, diagramas y fotografias desde una estacion de trabajo local, sin enviar datos a servicios externos.
- Servicio de inferencia local con AX Engine: el comando `ax-engine serve` expone el modelo en un puerto local, lo que permite integrarlo en herramientas internas, scripts de automatizacion o interfaces de chat de equipo en una red privada.
- Experimentacion con decodificacion especulativa MTP: desarrolladores que trabajan en optimizacion de inferencia pueden probar la cabeza MTP de 2,61B parametros en BF16 y medir por su cuenta la tasa de aceptacion, dado que el autor no la publica.
- Base para conversiones posteriores: al ser un artefacto MLX safetensors, sirve como punto de partida para re-cuantizaciones, pruebas de compatibilidad de kernels o validacion de pipelines de conversion en el ecosistema MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no emite ninguna afirmacion de retencion de calidad frente a BF16 o a lineas base uniformes, que la evidencia de kernels de AX Engine esta `unmeasured`, que la aceptacion y velocidad del MTP no se han medido y que la calidad de vision-lenguaje no se ha evaluado. La certificacion de release figura como no certificada, con las puertas formales M0-M8 de AXQuant sin cerrar.

## Requisitos de hardware

- VRAM/memoria unificada: el autor no declara una cifra minima; la carga depende del tamano del modelo, la longitud de contexto y el tamano de la cache KV. Como referencia, los pesos safetensors ocupan 127,34 GB, a los que hay que sumar la cache KV para contextos largos.
- GPU recomendadas: el artefacto esta disenado exclusivamente para Apple Silicon con MLX; no es compatible con CUDA. No aplican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido convencional; requiere un Mac con memoria unificada muy amplia. No se dispone de lista de equipos validados.
- Opciones de despliegue: MLX-VLM (`mlx_vlm.generate`) para inferencia por linea de comandos y AX Engine 8.1.0 (`ax-engine serve`) para servicio local con soporte de manifiesto nativo. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos GGUF ni PyTorch.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad y advierte que no reclama aceleraciones hasta que existan benchmarks sobre checkpoints identicos.
- Espacio en disco: al menos 127,37 GB libres para la descarga completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP4-MTP (este) | 177,39B (MoE) | 262.144 | MLX safetensors, 5,66 BPW | qwen-community-1.0 | Paquete de desarrollo, sin certificar; vision y MTP en BF16 |
| AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP8-MTP (hermano) | 177,39B (MoE) | 262.144 | MLX safetensors, formato de bloque MXFP8 | qwen-community-1.0 | Misma politica de roles a mayor precision; mayor tamano en disco |
| Qwen/Qwen3.8-Flash-Next (base) | 177,39B (MoE) | 262.144 | BF16 (PyTorch/safetensors) | qwen-community-1.0 | Referencia de calidad; 461,9 GB en el repo cuantizado, mucho mayor en BF16 |

No se dispone de datos de rendimiento comparado entre estas variantes, ya que el autor no publica benchmarks. La comparacion se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Paquete de desarrollo no certificado: las puertas formales M0-M8 de AXQuant no estan cerradas y el autor pide no interpretar la etiqueta AXQ como una afirmacion de benchmark.
- Sin evidencia de calidad: no se ha medido la retencion de calidad frente a BF16 ni frente a cuantizacion uniforme; la asignacion de precision se basa en priors de arquitectura, sin calibracion con datos.
- Sin evidencia de velocidad: los kernels de AX Engine estan `unmeasured` y no se reclama aceleracion del MTP pese a incluir la cabeza en BF16.
- Calidad de vision-lenguaje no evaluada: los tensores de vision se preservan en BF16, pero eso no garantiza que la salida multimodal sea correcta.
- Contexto largo no validado: los 262.144 tokens son metadatos de configuracion, no una capacidad verificada; la calidad en longitudes extremas puede degradarse.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado en este checkpoint; sin benchmarks no es posible acotarlo.
- Sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base Qwen3.8-Flash-Next.
- Idiomas: el campo de idiomas no esta poblado, por lo que no hay garantia documentada de cobertura multilingue en esta variante.
- Licencia restrictiva: `qwen-community-1.0` con `license: other`; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Exclusivo de Apple Silicon: no hay pesos GGUF ni PyTorch, lo que impide desplegarlo en infraestructura CUDA convencional.
- Requisitos de memoria muy elevados: 127,34 GB solo de pesos, mas cache KV; no se declara cifra minima de memoria unificada.
- Reproducibilidad: el autor recomienda fijar el commit del Hub en lugar de depender indefinidamente de `main`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP4-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/de4b8e4d43b917e7706784d8bb445c9af86a3540
- Hermano MXFP8: https://huggingface.co/AutomatosX/AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP8-MTP
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
- Repositorio AXQuant (conversion, certificados y herramientas de model card): https://github.com/defai-digital/axquant
