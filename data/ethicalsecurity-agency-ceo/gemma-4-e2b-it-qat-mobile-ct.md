# EthicalSecurity-Agency-ceo/gemma-4-E2B-it-qat-mobile-ct

## Resumen
Gemma 4 E2B IT QAT Mobile CT es una variante cuantizada del modelo multimodal Gemma 4 E2B en su version instruction-tuned y optimizada con Quantization-Aware Training (QAT), serializada en formato compressed-tensors (w4a16) para inferencia nativa con vLLM. El modelo esta desarrollado por Google DeepMind; este repositorio en concreto es una republicacion de un tercero (EthicalSecurity-Agency-ceo) del checkpoint `google/gemma-4-E2B-it-qat-mobile-transformers`.

El E2B es el modelo mas pequeno de la familia Gemma 4 (2,3B parametros efectivos y 5,1B contando embeddings), disenado para ejecucion en dispositivo (telefonos, portatiles y edge) con soporte multimodal de texto, imagen y audio, y una ventana de contexto de 128K tokens. El QAT permite mantener una calidad cercana a bfloat16 reduciendo drasticamente los requisitos de memoria.

Es relevante porque combina razonamiento configurable (modo thinking), function calling nativo, soporte de system prompt y multimodalidad completa en un tamano desplegable en hardware movil o consumer, lo que democratiza el acceso a inferencia multimodal de calidad en entornos sin GPU de datacenter.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion local con sliding window intercalada con atencion global; la ultima capa es global; capas globales con Keys y Values unificados y Proportional RoPE) |
| Parametros totales | 2,3B efectivos (5,1B incluyendo embeddings); 35 capas (familia E2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | QAT w4a16 en formato compressed-tensors; el pipeline QAT de Gemma 4 tambien cubre wNa8o8 (mobile), Q4_0 y checkpoints sin cuantizar |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion de la familia Gemma 4; la ficha del repo no detalla el subconjunto especifico |
| Licencia | Apache 2.0 (con license_link a los terminos de Gemma 4) |
| Formato de pesos | compressed-tensors (safetensors) con cuantizacion w4a16 |
| Ventana deslizante | 512 tokens (E2B) |
| Vocabulario | 262K tokens |
| Modalidades de entrada | Texto, imagen y audio |
| Modalidad de salida | Texto |
| Encoders auxiliares | Vision ~150M parametros; audio ~300M parametros |

## Arquitectura y entrenamiento
El modelo emplea un transformer hibrido que alterna capas de atencion con ventana deslizante local (512 tokens en E2B) y capas de atencion global, garantizando que la ultima capa sea siempre global. Esta combinacion busca el bajo coste de memoria de un modelo ligero sin renunciar a la comprension de contexto largo en tareas complejas. Las capas globales optimizan ademas el uso de memoria para contextos de 128K mediante Keys y Values unificados y Proportional RoPE (p-RoPE).

En cuanto a eficiencia de parametros, E2B aplica Per-Layer Embeddings (PLE): cada capa decodificadora dispone de una pequena tabla de embeddings propia por token, lo que explica que los parametros totales (5,1B con embeddings) superen ampliamente a los efectivos (2,3B), ya que estas tablas se usan para consultas rapidas en despliegue movil. El checkpoint concreto ha pasado por Quantization-Aware Training para mantener la calidad de bfloat16 con pesos cuantizados a 4 bits (activaciones a 16 bits, w4a16), serializados en compressed-tensors para inferencia optimizada en vLLM.

El preentrenamiento y postentrenamiento (incluidos SFT y posible RLHF/DPO) del modelo base corresponde a Google DeepMind y se documenta en el informe tecnico (arXiv:2607.02770); la model card proporcionada no detalla el numero de tokens de entrenamiento ni la composicion del dataset. Si se indica que todos los modelos de la familia incluyen modos de razonamiento configurables y que cuentan con soporte nativo para el rol system.

## Capacidades
- Generacion de texto, razonamiento con modos thinking configurables y codigo, con mejoras notables en benchmarks de programacion segun la documentacion de la familia.
- Entrada multimodal completa: texto, imagen (con soporte de aspect ratio y resolucion variable) y audio.
- Soporte nativo de function calling / tool calling.
- Soporte de workflows agenticos y razonamiento multi-paso para agentes autonomos.
- Multilingue: mas de 140 idiomas en la familia Gemma 4.
- Soporte nativo del rol `system` para conversaciones mas estructuradas y controlables.
- Contexto largo de 128K tokens apto para documentos extensos y conversaciones multi-turno largas.
- Optimizacion QAT w4a16 para inferencia con vLLM con requisitos de memoria reducidos.

## Casos de uso
- Atencion al cliente en dispositivo: el modelo gestiona conversaciones multi-turno con contexto de 128K tokens, permitiendo mantener el historial completo de un cliente y resolver consultas en telefono o portatil sin depender de la nube.
- Asistentes de accesibilidad con audio: al soportar entrada de audio y texto, puede transcribir y responder a comandos de voz en aplicaciones moviles, integrandose en asistentes personales on-device.
- Procesamiento de documentos con imagenes: extraccion y resumen de informacion de facturas, recibos o capturas mediante la entrada de imagen con soporte de resolucion variable y aspect ratio, util para apps de gestion de gastos.
- Agentes autonomos locales con tool calling: la combinacion de function calling nativo y soporte de rol system permite construir agentes que llaman a APIs (calendario, correo, busqueda local) en despliegues de escritorio o movil con privacidad total.
- Generacion de codigo asistida en IDE local: el modelo puede completar codigo y explicar fragmentos en una extension de editor ejecutandose sobre consumer GPU o incluso CPU con cuantizacion, evitando enviar codigo propietario a servicios externos.
- Clasificacion y enrutado multimodal: al combinar texto e imagen con razonamiento configurable, sirve para triage automatico de tickets con adjuntos graficos (por ejemplo, soporte tecnico con capturas de error) en pipelines ligeros.
- Inferencia optimizada en produccion con vLLM: el formato compressed-tensors w4a16 permite desplegar el modelo en servicios con memoria limitada manteniendo la calidad del QAT, adecuado para endpoints de baja latencia en edge servers.
- Educacion multilingue: con soporte de mas de 140 idiomas y contexto de 128K, puede actuar como tutor local que responde sobre material de estudio extenso en el idioma del estudiante.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card describe mejoras cualitativas en razonamiento, programacion y capacidades agenticas respecto a la generacion anterior, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otros). Se referencia el informe tecnico arXiv:2607.02770 como fuente de resultados detallados.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos cuantizados w4a16 ocupan aproximadamente 2,7 GB en disco (tamano del repo); la memoria real en ejecucion sera algo superior por activaciones, KV cache e encoders de vision (~150M) y audio (~300M). Para 128K de contexto conviene presupuestar varios GB adicionales de KV cache, cuya magnitud exacta no esta disponible.
- GPU recomendadas: por el perfil E2B, el modelo esta pensado para dispositivos edge y portatiles; es desplegable en GPUs consumer como RTX 3060/4060 en adelante, y en entornos de servidor funcionaria tambien en A10G, L4 o A100/H100 con amplio margen. No hay datos especificos de rendimiento por GPU en la informacion disponible.
- Cabe en consumer GPU: si, el E2B cuantizado a 4 bits cabe comodamente en GPUs consumer con 8 GB o mas de VRAM para contextos moderados; para 128K completos se requerira mas memoria.
- Opciones de despliegue: vLLM (inferencia nativa optimizada para compressed-tensors w4a16, segun la documentacion de la familia); el ecosistema Gemma 4 proporciona ademas GGUF Q4_0 (utilizable con llama.cpp y Ollama) y un formato mobile wNa8o8 para E2B/E4B, aunque esta ficha concreta solo incluye el checkpoint compressed-tensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B IT QAT Mobile CT (este repo) | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (republicacion de terceros) |
| Gemma 4 E2B IT QAT Mobile (wNa8o8, Google) | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face/Google (formato mobile) |
| Gemma 4 E4B IT QAT | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face/Google |
| Gemma 4 12B Unified QAT | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face/Google |

El resto de especificaciones comparativas (rendimiento en benchmarks, latencia, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion w4a16 del QAT reduce memoria pero puede introducir degradaciones menores frente al modelo en bfloat16; la model card afirma calidad similar, no identica.
- Como todos los LLM, existe riesgo de alucinacion; en tareas de precision (datos numericos, citas) conviene validacion externa.
- El checkpoint es una republicacion de un tercero (`EthicalSecurity-Agency-ceo`), con 0 descargas y 0 likes en el momento de la ficha; no procede de la organizacion oficial `google` y deberia verificarse su integridad antes de uso en produccion, comparando checksums con el origen.
- El campo de idiomas en el repo aparece como "no disponibles"; el soporte multilingue (>140 idiomas) proviene de la documentacion de la familia, no de esta ficha, y no se detalla el nivel de calidad por idioma.
- La licencia del repo figura como apache-2.0, pero la model card enlaza a los terminos especificos de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar esas condiciones antes de un uso comercial, ya que pueden imponer restricciones adicionales.
- El tamaño de contexto de 128K puede degradar la calidad en tareas de recuperacion dentro de documento; la ventana deslizante local de 512 tokens limita la atencion fina entre posiciones muy cercanas en capas locales.
- El modelo es denso y de tamano efectivo 2,3B; para tareas de razonamiento de maxima complejidad sera inferior a los modelos de la familia de 12B, 26B A4B y 31B.
- El despliegue optimizado via vLLM requiere soporte de compressed-tensors w4a16; en herramientas que no lo soporten sera necesario convertir o usar los GGUF Q4_0 de la familia.
- No se han publicado metricas de benchmark ni consumo de VRAM a 128K para este checkpoint concreto.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E2B-it-qat-mobile-ct
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Coleccion Gemma 4 QAT Mobile: https://huggingface.co/collections/google/gemma-4-qat-mobile
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de QAT para Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
