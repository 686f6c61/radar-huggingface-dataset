# cke-2026/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es una familia de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un transformer disperso de tipo mixture-of-experts con 35B parametros totales y 3B activos por token. La publica el usuario cke-2026 aplicando dos metodos desarrollados en el DASLab del Institute of Science and Technology Austria: GSQ (Gumbel-Softmax Quantization) para la cuantizacion escalar de bajo bit y RCO (Riemannian Constrained Optimization) para asignar un tipo de cuantizacion distinto a cada tensor bajo un presupuesto de tamano global.

El modelo base combina 40 capas con dos tipos de atencion: 30 capas de atencion lineal Gated DeltaNet y 10 capas de Qwen Sparse Attention, en un patron repetido de tres capas lineales seguidas de una dispersa. Cada capa contiene 256 expertos enrutados (8 activos por token) mas un experto compartido, y la ventana de contexto alcanza 1M de tokens. Ademas incorpora un embedding n-gram de 20B parametros que se distribuye como fichero aparte.

La relevancia de esta publicacion es practica: ofrece el modelo en cuatro tamanos que caben en GPU de consumo (desde 11,88 GB en VRAM para IQ2_S hasta 15,11 GB para IQ3_S), manteniendo el formato GGUF estandar y por tanto compatibilidad con llama.cpp. Los pesos se miden sobre 34,53B parametros (excluyendo el embedding de tokens y la tabla n-gram), con precisiones medias de 2,75 a 3,50 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated DeltaNet (30 capas) y Qwen Sparse Attention (10 capas) |
| Parametros totales | 35B (34,5B sobre los que se mide el bit-width; 20,48B reportados en safetensors del modelo base) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados mas 1 experto compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); asignacion por tensor via RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos ficheros por build; tabla n-gram en fichero separado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso con 40 capas que alternan atencion lineal Gated DeltaNet y Qwen Sparse Attention en un patron 3:1. Cada capa tiene 256 expertos enrutados con 8 activos por token, mas un experto compartido siempre activo. Los expertos enrutados concentran 32,2B de los 34,5B pesos sobre los que se calcula el bit-width, por lo que dominan el presupuesto de tamano. El contexto es de 1M tokens. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta publicacion no esta en el modelo base sino en la cuantizacion. GSQ aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits manteniendo un formato escalar desplegable en GGUF. RCO asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits que permite optimizar directamente sobre la perdida de tarea con la restriccion de presupuesto exacta. La busqueda asigna el tipo por capa (no por experto, que GGUF no puede expresar), de forma separada para las proyecciones gate, up y down. El embedding de tokens se mantiene en BF16 en todas las builds y la tabla n-gram se distribuye aparte, en BF16 o Q8_0.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento extendido segun la model card del modelo base (etiquetas think).
- Capacidades multimodales de imagen a texto: el pipeline declarado es image-text-to-text.
- Generacion de codigo y resolucion de problemas matematicos, evaluados en los benchmarks publicados (AIME25, GPQA-Diamond, LiveCodeBench v6).
- Procesamiento de contexto muy largo: hasta 1M tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso.
- Capacidades multilingues: no se detallan idiomas concretos en la informacion disponible.
- Tabla n-gram de 20B parametros que actua como memoria de recuperacion externa leida desde SSD, sin consumir VRAM.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir varios ficheros de codigo simultaneamente y responder preguntas transversales sobre la arquitectura del proyecto, algo inviable en modelos con ventanas de 32K o 128K.
- Asistente de codigo en local: la build IQ2_S ocupa 11,88 GB en GPU, por lo que cabe en una RTX 4090 de 24 GB junto con margen para el contexto, permitiendo autocompletado y refactorizacion sin enviar codigo a la nube.
- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener historiales de conversacion muy largos y consultar bases de conocimiento completas en el mismo contexto, con tool calling para consultar sistemas internos.
- Procesamiento de documentacion tecnica y legal: ingesta de manuales o contratos extensos con preguntas de detalle, aprovechando el contexto largo y el modo de razonamiento para extraer conclusiones verificables.
- Pipelines de agentes con herramientas: el soporte de function calling y razonamiento multi-paso permite construir agentes que encadenen busquedas, ejecucion de codigo y consultas a APIs en entornos de desarrollo.
- Despliegue en hardware de consumo: las builds IQ3_XXS e IQ3_S ofrecen calidad cercana a IQ3_S con 14-15 GB de VRAM, viables en GPUs de 16-24 GB para prototipado e investigacion sin infraestructura de datacenter.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar GSQ-RCO frente a cuantizaciones uniformes sobre el mismo modelo base usando los cuatro tamanos publicados y los benchmarks reportados.

## Benchmarks y rendimiento

La model card publica una grafica comparativa del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, pero no incluye los valores numericos en la informacion disponible. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con `-ngl 99` en llama.cpp): 11,88 GB (IQ2_S), 12,96 GB (Q2_K_XL), 14,03 GB (IQ3_XXS), 15,11 GB (IQ3_S).
- El embedding de tokens (1,02 GB) se mantiene en memoria del sistema, no en VRAM.
- La tabla n-gram (40,96 GB en BF16 o 21,76 GB en Q8_0) se lee desde SSD y no consume VRAM; requiere almacenamiento rapido.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para las builds IQ3_XXS e IQ3_S; A100 40/80 GB y H100 para despliegues con contexto largo y mayor paralelismo.
- Cabe en GPU de consumo: si, todas las builds caben en GPUs de 16 GB o mas, con la salvedad del espacio para el KV cache del contexto de 1M tokens.
- Opciones de despliegue: llama.cpp (soporte nativo del layout Qwen4 y de la tabla n-gram); no se confirma compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO (esta ficha) | 35B | 3B | 1M | Apache 2.0 | GGUF (2,75-3,50 bpw) |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | safetensors BF16 |
| Cuantizaciones uniformes del mismo base | 35B | 3B | 1M | Apache 2.0 | GGUF (tipo unico por tensor) |

La comparativa con modelos de otros laboratorios no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el tamano (13-17 GB frente a decenas de GB en BF16) y frente a cuantizaciones uniformes, la asignacion por tensor que concentra precision en los tensores mas sensibles.

## Limitaciones y advertencias

- La cuantizacion a 2,75-3,50 bits por peso introduce degradacion respecto al modelo base; la propia model card indica que IQ3_XXS iguala a IQ3_S "dentro del ruido", lo que sugiere variabilidad en las evaluaciones.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Los benchmarks publicados son una grafica sin valores numericos accesibles en la informacion disponible; no se pueden verificar las cifras.
- El contexto de 1M tokens requiere KV cache proporcional; en GPUs de consumo el contexto efectivo sera mucho menor que el maximo.
- La tabla n-gram exige 21,76-40,96 GB de almacenamiento y lectura desde SSD, lo que anade latencia y dependencia de disco rapido.
- No se detallan sesgos conocidos ni limitaciones por idioma en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la calidad de la cuantizacion recae en el publicador no oficial (cke-2026), no en el equipo de Qwen.
- El pipeline declarado es image-text-to-text, pero no se detalla en la informacion disponible el soporte multimodal efectivo tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cke-2026/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
