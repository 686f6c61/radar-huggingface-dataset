# LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors es una variante sin censura del modelo multimodal Qwen4-35B-A3B, publicada por el usuario LuffyTheFox sobre el fine-tune de HauhauCS. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros nominales y 3.000 millones activos por token, en precision completa BF16 y con capacidad de procesar imagen y texto (pipeline image-text-to-text). El autor aplica "Genesis", un algoritmo propio de reconstruccion de pesos que actua sobre los tensores del archivo safetensors sin reentrenar, corrigiendo bloques corruptos, desajustes de escala y saturacion de activaciones.

El modelo es relevante porque combina tres caracteristicas poco frecuentes en un mismo artefacto: multimodalidad (vision), arquitectura MoE con atencion lineal hibrida y un ajuste de alineacion orientado a roleplay y uso sin filtros. La publicacion incluye un registro detallado de las 13 correcciones aplicadas sobre tensores concretos (hiperconexiones de MLP y atencion, convoluciones de atencion lineal), con metricas de numero de condicion y norma de Frobenius antes y despues. La licencia es "other", bajo el nombre apache-2.0-with-hauhaucs-attribution, lo que exige atribucion a HauhauCS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal y atencion completa; soporta multimodalidad (vision) y MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (nombre comercial 35B-A3B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos). El autor indica que no publica cuantizaciones; el modelo base y sus derivados son compatibles con cuantizacion posterior |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | other (apache-2.0-with-hauhaucs-attribution) |
| Formato de pesos | safetensors (BF16) |
| Tamano del repositorio | 113,7 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un transformer con capas de mezcla de expertos y mecanismos de atencion lineal (se observan tensores `linear_attn.conv1` y bloques `mlp_hyper_connect` / `attn_hyper_connec` en el registro de reparacion). La nomenclatura A3B indica 3.000 millones de parametros activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. El pipeline image-text-to-text y las etiquetas "vision" y "mtp" confirman soporte multimodal y multi-token prediction, y el modelo base de HauhauCS es un fine-tune agresivo orientado a eliminar rechazos y restricciones de alineacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta publicada en la model card. La innovacion tecnica destacable es el algoritmo Genesis: una intervencion numerica sobre los bytes de los tensores que recalcula el numero de condicion, ajusta escalas (`alpha` en rango [0,01, 100]) y corrige bloques de ceros, con un presupuesto maximo de cambio del 1 % en la norma de Frobenius. El registro muestra 13 tensores reparados, todos de categoria C2, con saturacion sigmoide (`S_b->S_a`) y deriva de CDF de Wasserstein (`W1_b->W1_a`) reducidas tras la intervencion. El autor cita como referencia parcial el articulo arXiv:2605.29843.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y non-thinking, con niveles de `reasoning_effort` configurables: xhigh, high (por defecto), low y off.
- Comprension de imagenes y texto combinados (image-text-to-text), con soporte de vision.
- Generacion de codigo y tareas analiticas, con parametros de muestreo recomendados especificos para coding.
- Soporte de tool calling y function calling, segun la model card oficial de Qwen4-35B-A3B.
- Capacidades agenticas y razonamiento multi-paso (etiquetas agentic, mtp).
- Conversacion multi-turno y roleplay sin restricciones de contenido (uncensored).
- Multilingue: ingles, chino y otros idiomas.
- Multi-token prediction (MTP) para acelerar la decodificacion.
- Preservacion de thinking activada por defecto.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo ha sido ajustado especificamente para conversacion sin filtros (etiquetas rp, roleplay, uncensored), con ventana de contexto suficiente para mantener personajes y tramas en conversaciones largas. Es adecuado cuando se requiere creatividad sin rechazos.
- Atencion al cliente automatizada: la combinacion de multimodalidad (vision) y tool calling permite gestionar conversaciones multi-turno con imagenes adjuntas (capturas, documentos) e invocar APIs de backend para consultas de pedidos o incidencias.
- Generacion de codigo en produccion: el modo thinking con parametros `temperature=0.7, top_p=0.95, top_k=20` esta recomendado para tareas analiticas y de codigo; el soporte de tool calling permite integrarlo en pipelines de CI/CD para revision de cambios, generacion de tests o analisis de errores.
- Agentes autonomos multi-paso: las capacidades agenticas, MTP y el razonamiento con `reasoning_effort` configurable permiten construir agentes que planifican, invocan herramientas y verifican resultados con menor coste por token gracias a los 3.000 millones de parametros activos.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios y combinarla con texto para resumenes o extraccion estructurada.
- Investigacion sobre alineacion y seguridad: al ser una variante sin censura y con un registro detallado de intervenciones sobre pesos, es un objeto de estudio util para analizar como los ajustes numericos afectan a la adherencia a instrucciones del system prompt.
- Asistente multilingue: soporte de ingles, chino y otros idiomas para traduccion, resumen y atencion en mercados internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos; solo presenta el registro de reparacion de tensores con metricas internas (numero de condicion, norma de Frobenius, saturacion sigmoide y deriva de Wasserstein) que no son comparables con benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, por lo que se necesitan al menos 120-140 GB de VRAM para cargar el modelo completo sin cuantizar, mas espacio para KV cache y activaciones.
- GPU recomendadas para BF16: configuraciones multi-GPU como 2x H100 80 GB, 2x A100 80 GB o 4x A100 40 GB. Una sola H100 80 GB no es suficiente en BF16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16. Requiere cuantizacion (no publicada por el autor) para reducir a 4-8 bits y acercarse a 20-40 GB.
- Opciones de despliegue: vLLM (etiqueta vllm en la model card), transformers, y teoricamente llama.cpp/Ollama si se generan cuantizaciones GGUF a partir del safetensors.
- Latencia y throughput: no disponibles. El uso de MoE con 3.000 millones de parametros activos y MTP deberia reducir el coste por token frente a un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Genesis-BF16 | 56,8B totales / 3B activos | no disponible | Si (vision) | other (apache-2.0-with-hauhaucs-attribution) | Hugging Face, 49 descargas |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B-A3B (nominal) | no disponible | Si (hereda de Qwen4) | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B-A3B (nominal) | no disponible | Si | no disponible | Hugging Face (modelo oficial) |

La comparativa se limita a la familia Qwen4-35B-A3B porque no se dispone de datos de benchmarks ni de especificaciones completas de alternativas de otros fabricantes en la informacion proporcionada. La diferencia clave frente al modelo oficial es la eliminacion de restricciones de alineacion y la reparacion de tensores Genesis; frente al fine-tune de HauhauCS, anade la intervencion numerica sobre 13 tensores y el registro detallado.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo "uncensored" ajustado para eliminar rechazos, puede generar contenido inapropiado, ofensivo o inseguro sin filtros; no es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; el ajuste agresivo y la reparacion numerica de pesos pueden afectar a la calibracion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte multilingue se declara para en, zh y multilingue, sin garantias para otros idiomas.
- Restricciones de licencia: licencia "other" bajo apache-2.0-with-hauhaucs-attribution; el uso comercial exige atribucion a HauhauCS y cumplimiento de los terminos del modelo base. No es una licencia Apache 2.0 estandar.
- Caveats para produccion: el modelo pesa 113,7 GB en BF16 y no hay cuantizaciones oficiales, lo que dificulta el despliegue en infraestructura estandar. El algoritmo Genesis no ha sido validado de forma independiente ni con benchmarks publicos; su eficacia se basa en las metricas internas del autor. El numero de descargas (49) y likes (2) es muy bajo, por lo que no hay evidencia comunitaria de estabilidad en produccion.
- El registro de reparacion muestra cambios en tensores de hiperconexion y atencion lineal; cualquier efecto sobre capacidades especificas (vision, tool calling) no esta medido.

## Enlaces

- Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Registro de reparacion Genesis: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors/raw/main/GENESIS-Qwen4-35B-A3B-Uncensored.log
- Articulo de referencia: https://arxiv.org/pdf/2605.29843
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Perfil del autor: https://huggingface.co/LuffyTheFox
