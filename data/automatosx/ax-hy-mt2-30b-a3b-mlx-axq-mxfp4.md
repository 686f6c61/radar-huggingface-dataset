# AutomatosX/AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP4

## Resumen

AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP4 es un checkpoint cuantizado en formato MLX del modelo Tencent Hy-MT2-30B-A3B, una arquitectura de mezcla de expertos (MoE) de 30.060 millones de parametros logicos. Lo publica AutomatosX, un proyecto centrado en la distribucion de pesos optimizados para Apple Silicon mediante su propio toolkit de cuantizacion AXQuant (AXQ). El modelo base pertenece a la familia `hy-v3` y esta pensado para generacion de texto y conversacion.

El paquete aplica una cuantizacion de precision mixta: el 98,31% de los parametros queda en 4 bits (formato MXFP4, con grupos de 32 y 64), mientras que un 1,69% (unos 507 millones de parametros) se mantiene en 8 bits y un residuo minimo en BF16. El resultado son 4,326 bits por peso (BPW) medidos y un tamano de safetensors de 16,26 GB, lo que reduce considerablemente el peso frente a los pesos BF16 originales y facilita su ejecucion en equipos con memoria unificada.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo MoE de 30B en hardware Apple Silicon con MLX-LM; por otro, el propio autor advierte que se trata de "evidencia de desarrollo, no un certificado de calidad", ya que no publica mediciones de retencion de calidad, contexto largo ni velocidad de kernels. La configuracion declara una longitud de contexto maxima de 262.144 tokens, aunque su viabilidad practica depende de la memoria unificada disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV3ForCausalLM, mezcla de expertos (MoE) |
| Parametros totales | 30.064.719.872 (30,06B logicos) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado; limite practico segun memoria unificada) |
| Tipos de cuantizacion | MXFP4, 8 bits y BF16 (precision mixta AXQuant); metodos: affine, bf16, mxfp4; tamanos de grupo 32 y 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); no incluye PyTorch ni GGUF |
| BPW medido (modelo principal) | 4,3260 |
| Precision base AXQuant | 8 bits |
| Tamano de safetensors | 16,26 GB |
| Descarga completa aproximada | 16,29 GB |
| Cuantizador | AXQuant 2.1.0 |
| Revision del modelo base | d3ead4dba61c09aac60a261a96ad1df3e705febb |
| MTP presente | False |
| Vision presente | False |
| Audio presente | False |
| Libreria | mlx (MLX-LM) |
| Runtime registrado | MLX 0.32.1, MLX-LM 0.31.3, AX Engine 7.6.3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia `hy-v3` (clase `HYV3ForCausalLM`), con 30,06B de parametros logicos totales. El checkpoint aqui descrito no reentrena el modelo: parte de los pesos BF16 del repositorio `tencent/Hy-MT2-30B-A3B` (revision `d3ead4dba61c09aac60a261a96ad1df3e705febb`) y aplica cuantizacion post-entrenamiento con AXQuant 2.1.0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

La innovacion tecnica del paquete es la politica de precision mixta de AXQuant: las capas de embedding, las normas y otros tensores sensibles ("protected tensors") se mantienen en mayor precision (8 bits o BF16), mientras que el grueso de los pesos de expertos y atencion se cuantiza a MXFP4. La asignacion de precision se basa en priors de arquitectura (`architecture_prior`), sin calibracion con datos. El proceso registro 18.433 de 18.433 conversiones de modulo correctas, sin fallbacks. No incluye tensores MTP ni torre de vision, y el alcance de optimizacion es la ruta de texto.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta abierta en lenguaje natural, sujeto a la calidad del modelo base Hy-MT2.
- Ejecucion nativa en Apple Silicon mediante MLX-LM, con pesos ya cuantizados para memoria unificada.
- Inferencia de texto/backbone estandar; MLX-LM puede ignorar metadatos de runtime de AXQuant y sidecars opcionales.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Vision, audio y modo thinking: no disponibles en este paquete (sin torre de vision, sin audio, sin MTP).

## Casos de uso

- Prototipado local en Mac: desarrolladores con un Mac de memoria unificada alta pueden descargar los 16,29 GB y ejecutar generacion de texto con `mlx_lm.generate` sin GPU dedicada, lo que facilita iterar sobre prompts y evaluar el comportamiento del modelo base antes de invertir en infraestructura.
- Evaluacion de cuantizacion: investigadores que comparan la familia AXQ (este pack MXFP4 frente al hermano MXFP8 y al pack CUDA NVFP4 W4A16) pueden medir retencion de calidad y velocidad, ya que el autor no publica esas metricas y deja el terreno abierto a validacion independiente.
- Generacion de texto asistida en aplicaciones de escritorio: integracion en herramientas macOS mediante MLX-LM para resumen, redaccion y reescritura, aprovechando que el checkpoint cabe en 16,26 GB y no requiere servidor remoto.
- Conversacion multi-turno con contexto amplio: la configuracion declara 262.144 tokens de contexto, util para procesar documentos largos o historiales extensos, siempre que la memoria unificada del equipo lo permita (el limite practico no esta validado).
- Base para ajuste fino o destilacion sobre Apple Silicon: al estar en safetensors MLX, sirve como punto de partida para experimentos de adaptacion (LoRA) en el ecosistema MLX, aunque la cuantizacion de 4 bits puede limitar la fidelidad del ajuste.
- Despliegue de referencia en pipelines de CI para MLX: equipos que mantienen herramientas basadas en MLX pueden fijar un commit de este repositorio para pruebas de regresion de inferencia de texto, dado que el autor advierte que el pack sera reconstruido en una nueva revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica evidencia de retencion de calidad frente a BF16 o baselines uniformes, ni de contexto largo, ni de velocidad de kernels o de MTP. No se deben interpretar las etiquetas del producto AXQ como una afirmacion de rendimiento.

## Requisitos de hardware

- VRAM/memoria estimada: los safetensors ocupan 16,26 GB; la descarga completa ronda 16,29 GB. Para inferencia hace falta memoria unificada suficiente para pesos mas cache KV, que crece con el contexto; con 262.144 tokens de contexto configurado el consumo puede ser muy elevado.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (serie M con 24 GB o mas como minimo practico; 32-64 GB o superior para contextos largos). No esta pensado para GPU NVIDIA ni AMD en este formato.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU consumer discretas por el formato MLX.
- Opciones de despliegue: MLX-LM (comando `mlx_lm.generate` documentado); AX Engine puede servir el checkpoint escribiendo antes un `model-manifest.json` que este repositorio no incluye. No hay pesos GGUF, por lo que llama.cpp u Ollama no son opciones directas con este paquete.
- Latencia y throughput: no medidos ni publicados. El autor no reclama ninguna velocidad de runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP4 (este) | 30,06B MoE | 262.144 (config) | safetensors MLX, 4,33 BPW | Apache 2.0 | Sin benchmarks publicados; evidencia de desarrollo |
| AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP8 | 30,06B MoE | 262.144 (config) | safetensors MLX, MXFP8 | Apache 2.0 | Misma politica AXQ en otro formato de bloque; normas y expert_bias en BF16 |
| AX-Hy-MT2-30B-A3B-CUDA-AXQ-NVFP4-W4A16 | 30,06B MoE | 262.144 (config) | safetensors CUDA, NVFP4 W4A16 | Apache 2.0 | Cuantizado desde el mismo BF16; activaciones en BF16; para NVIDIA |
| tencent/Hy-MT2-30B-A3B (base) | 30,06B MoE | no disponible | BF16 | no disponible | Modelo original sin cuantizar |

Los tres packs AXQ comparten modelo base, licencia y politica de precision mixta; la eleccion depende del hardware (MLX frente a CUDA) y del compromiso tamano/calidad (MXFP4 frente a MXFP8). No se dispone de datos de rendimiento comparado para ninguno de ellos.

## Limitaciones y advertencias

- El autor califica el paquete como "evidencia de desarrollo, no un certificado de calidad": no hay mediciones de retencion de calidad, contexto largo, velocidad de kernels ni MTP.
- La asignacion de precision se basa en priors de arquitectura, sin calibracion con datos; el comportamiento en dominios especificos no esta validado.
- Aviso de reconstruccion (2026-11-25): el pack sera reconstruido con un toolkit AXQuant mejorado y reemplazado como nueva revision; conviene fijar un commit en despliegues reproducibles.
- La ventana de 262.144 tokens es metadato de configuracion, no una capacidad validada; el limite practico depende de la memoria unificada y puede degradar la calidad en contextos muy largos.
- Sin torre de vision, sin audio y sin tensores MTP: no ofrece capacidades multimodales ni aceleracion MTP.
- MLX-LM puede ignorar metadatos de runtime de AXQuant y sidecars opcionales; la compatibilidad cubre inferencia de texto/backbone estandar.
- No incluye `model-manifest.json` para AX Engine; el autor no reclama velocidad de runtime nativo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse de forma independiente antes de produccion.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus condiciones deben verificarse en el repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT2-30B-A3B/tree/d3ead4dba61c09aac60a261a96ad1df3e705febb
- Hermano MXFP8: https://huggingface.co/AutomatosX/AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP8
- Hermano CUDA NVFP4 W4A16: https://huggingface.co/AutomatosX/AX-Hy-MT2-30B-A3B-CUDA-AXQ-NVFP4-W4A16
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
