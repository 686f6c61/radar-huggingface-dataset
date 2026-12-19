# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp es una cuantizacion de 5 bits en formato MLX del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario CreeJee. Se trata de un derivado orientado a inferencia local en Apple Silicon, empaquetado con la libreria MLX y con la variante de cuantizacion `oQ5e-mtp` (5 bits con soporte MTP, multi-token prediction) y el backend MLX-Splash. El pipeline declarado es image-text-to-text, lo que indica capacidad multimodal de entrada imagen y texto.

El modelo hereda la arquitectura Qwen4 MoE del modelo base (etiqueta `qwen4_moe`), con un total de 35B parametros en el nombre y 3B activos segun la convencion A3B, aunque el autor no publica la ficha completa de parametros. La model card menciona ajustes adicionales de tipo "Heretic", "Cyber" y "Multilingual-Fix" sobre el modelo base, asi como tecnicas de congelacion de capas GDN y anclaje de normalizacion, sin detallar la metodologia.

Su relevancia es limitada pero concreta: es una de las pocas builds MLX de 5 bits con MTP y offload de n-gramas a SSD para un MoE de este tamano, lo que permite ejecutar un modelo de ~39 GiB en equipos con memoria unificada de 32-64 GB. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card esta incompleta (remite a un README unificado pendiente de publicacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), cuantizado en MLX |
| Parametros totales | 35B (segun nombre del modelo; no verificado por el autor) |
| Parametros activos | 3B (segun sufijo A3B; no verificado por el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (`oQ5e-mtp`, cuantizacion oQ con MTP) |
| Idiomas soportados | no disponible (el nombre sugiere soporte multilingue, sin lista publicada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 42.0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, segun las etiquetas del repositorio. El autor indica que la build aplica "Norm-Anchored Frozen-GDN Dual-Cyber v4", combinando componentes denominados Blackfrost Cyber-Frost-35B, rezraf v3 Fable-5/Dr. GRPO, OS-Software Heretic, Baguvics v1.0 y LPFchan v3.2. No se detalla que capas se congelan, que datos de entrenamiento o ajuste se usaron, ni el numero de tokens. La referencia a GRPO sugiere ajuste por refuerzo con Group Relative Policy Optimization, pero no se especifica el dataset ni la fase de entrenamiento.

La innovacion tecnica destacable es el empaquetado: cuantizacion de 5 bits con MTP (multi-token prediction) sobre MLX, con un backend "Splash" y soporte de offload de n-gramas a SSD, que reduce la huella en memoria de ~39.1 GiB a ~24.7 GiB. No se documenta la tasa de aceptacion del MTP ni el impacto en latencia.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: inferido por la naturaleza del modelo base, no documentado en la ficha.
- Soporte multilingue: sugerido por el sufijo "Multilingual-Fix", sin lista de idiomas publicada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Decodificacion especulativa via MTP (multi-token prediction), segun la etiqueta `mtp`.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX para ejecutarse en Macs con memoria unificada; con el offload de n-gramas a SSD (~24.7 GiB) puede caber en equipos de 32 GB, y sin offload (~39.1 GiB) requiere 48-64 GB.
- Asistente multimodal de escritorio: al declarar pipeline image-text-to-text, puede usarse para describir imagenes, responder preguntas sobre capturas o extraer texto de documentos en un flujo local sin conexion.
- Prototipado de agentes con tool calling: si el modelo base Qwen4 MoE soporta function calling (no confirmado en esta build), podria integrarse en pipelines de agentes; requiere validacion previa.
- Generacion de codigo asistida en local: un MoE de 35B con 3B activos ofrece un equilibrio entre calidad y velocidad para autocompletado y refactorizacion en entornos sin GPU dedicada.
- Traduccion y atencion al cliente multilingue: el sufijo "Multilingual-Fix" apunta a este uso, aunque sin lista de idiomas ni evaluacion publicada no es posible garantizar cobertura.
- Experimentacion en investigacion de cuantizacion: la build sirve como referencia para estudiar el impacto de oQ5e-mtp y del offload de n-gramas en calidad y latencia frente a cuantizaciones de 4 y 8 bits.
- Despliegue en entornos con restricciones de memoria: el modo con offload a SSD permite servir el modelo en hardware con VRAM/memoria unificada limitada, a costa de mayor latencia por acceso a disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones de calidad tras la cuantizacion o el ajuste.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~39.1 GiB en modo completo y ~24.7 GiB con offload de n-gramas a SSD, segun la model card.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (M-series) con memoria unificada.
- Cabe en GPU consumer: no aplica en el sentido habitual; en Apple Silicon requiere al menos 32 GB de memoria unificada con offload, y 48-64 GB sin offload.
- Opciones de despliegue: MLX (libreria declarada), backend MLX-Splash; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | MLX safetensors 5 bits | Build MLX con MTP y offload SSD |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | 35B / 3B (segun nombre) | no disponible | no disponible | no disponible | Origen de esta cuantizacion |
| Otras builds MLX de Qwen MoE | no disponible | no disponible | no disponible | MLX | No se dispone de datos concretos |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- La model card esta incompleta: remite a un README unificado pendiente de publicacion, por lo que faltan datos de entrenamiento, contexto, idiomas y evaluacion.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no ha sido verificado por el autor; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validacion por la comunidad.
- Los ajustes "Heretic", "Cyber" y "Multilingual-Fix" no documentan metodologia ni posibles sesgos introducidos.
- La cuantizacion de 5 bits puede degradar calidad frente al modelo base; no hay evaluacion publicada.
- El offload de n-gramas a SSD implica latencia adicional dependiente del almacenamiento.
- El pipeline image-text-to-text sugiere capacidad multimodal, pero no se detalla el codificador visual ni la resolucion soportada.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base ukisai/Swift-Qwen4-35B-A3B, no disponible en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
