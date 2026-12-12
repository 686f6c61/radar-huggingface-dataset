# KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ8e-mtp

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ8e-mtp es una distribucion optimizada para Apple Silicon del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y lenguaje. Lo publica el usuario KeyAI-LLM combinando tres linajes: los pesos "abliterated" (sin rechazos) de AtomicChat, un parche de correccion multilingue basado en LoRA de LPFchan y una cuantizacion oQ8e guiada por imatrix. El resultado es un modelo multimodal de 35B parametros totales con unos 3B activos por token, pensado para ejecucion local en memoria unificada de chips Apple mediante MLX.

El problema que aborda es doble. Por un lado, elimina los guardrails de rechazo del modelo original (direccion "Atomic Chat 1.8"), de modo que no declina peticiones. Por otro, corrige la fuga de caracteres Hanzi y de scripts extranos que afecta a las generaciones en idiomas no chinos del Qwen4 original, un sesgo del tokenizador (55.328 tokens Hanzi frente a asignaciones mucho menores para otros alfabetos). El parche se integra directamente en `lm_head` y en las capas de salida del modulo MTP, sin sobrecoste en inferencia.

Es relevante para quien quiera desplegar un VLM MoE de gran tamano en un Mac con memoria unificada, con soporte nativo de decodificacion especulativa mediante Multi-Token Prediction (MTP) y con salida multilingue estabilizada en mas de 58 idiomas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + lenguaje), con cabezas MTP para decodificacion especulativa |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, guiada por imatrix); el ecosistema base incluye GGUF y oQ4e |
| Idiomas soportados | 58+ idiomas declarados en 7 regiones (europeo latino, cirilico y griego, este de Asia, sudeste asiatico, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria `mlx`); el modelo base se distribuye en GGUF |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el ancho de banda de memoria necesario en inferencia. Incorpora modulos de vision para entrada image-text-to-text y cabezas nativas de Multi-Token Prediction (MTP) que permiten decodificacion especulativa: el modelo predice varios tokens por paso y un verificador los valida, acelerando el throughput en pipelines MLX y oMLX.

Sobre esa base se aplican tres transformaciones. Primero, la ablacion de rechazos de AtomicChat (direccion 1.8), que elimina las respuestas de negativa manteniendo baja divergencia KL respecto a los pesos originales. Segundo, el parche multilingue de LPFchan v3.2, calculado mediante regresion Ridge en forma cerrada sobre las activaciones ocultas (sin descenso de gradiente) y fusionado en `output.weight` y en las capas de salida del MTP; corrige la fuga de Hanzi, las sustituciones de script y las apariciones de palabras en ingles en prosa latina. Tercero, la cuantizacion oQ8e guiada por imatrix, que preserva proyecciones de atencion, caracteristicas de vision y pesos del router. No se dispone de datos sobre el volumen o la composicion del dataset de entrenamiento original.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Comprension de imagenes (pipeline image-text-to-text) y respuesta sobre contenido visual.
- Generacion de codigo y soporte de tool calling / function calling (etiquetas agentic, code, tool-use).
- Razonamiento agentico multi-paso.
- Capacidades matematicas heredadas del modelo base.
- Multilingue amplio: 58+ idiomas en 7 regiones, con correccion de integridad de script (diacriticos latinos, cirilico, griego, hangul, kanji, hanzi tradicional).
- Modo sin rechazos (uncensored/abliterated): no declina peticiones.
- Decodificacion especulativa nativa via MTP en MLX/omlx.

## Casos de uso

- Asistente local en Mac: despliegue en un Mac Studio o MacBook Pro con memoria unificada usando MLX, aprovechando los ~3B parametros activos para mantener latencia baja sin GPU dedicada.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de capturas, diagramas o formularios gracias al pipeline image-text-to-text y a la ventana de contexto del modelo base.
- Generacion de codigo en pipelines de desarrollo: integracion como backend de autocompletado o refactorizacion con tool calling para invocar linters, tests o APIs internas.
- Agentes autonomos multi-paso: orquestacion de tareas que requieren planificacion, llamadas a herramientas y razonamiento encadenado, con MTP para reducir la latencia por token.
- Atencion al cliente multilingue: conversaciones en espanol, aleman, polaco, coreano o japones sin las fugas de caracteres Hanzi que presenta el modelo original, lo que evita respuestas corruptas en produccion.
- Traduccion y localizacion: generacion en 58+ idiomas con preservacion de diacriticos y terminologia tecnica, util para equipos que localizan contenido sin revisar manualmente cada salida.
- Investigacion sobre alineacion y seguridad: estudio del comportamiento de modelos abliterated en entornos controlados, midiendo la perdida de refusal frente a la base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita metricas internas del parche multilingue (por ejemplo, reduccion de fugas de Hanzi en coreano del 68,9% al 0,0%, en chino tradicional del 81,3% al 0,0% y en japones del 40,0% al 0,0%; reduccion de apariciones de ingles en prosa latina europea del 38,5% al 0,0%; y 0/20 a 0/50 de rechazos en OR-Bench y XSTest), pero no se aportan resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- VRAM/memoria estimada: al estar cuantizado en oQ8e (8 bits), los 35B parametros ocupan aproximadamente 35-40 GB de memoria, mas el overhead de contexto y del codificador de vision.
- Hardware objetivo: Apple Silicon con memoria unificada (serie M2/M3/M4 Max y Ultra); requiere al menos 48-64 GB de memoria unificada para operar con comodidad.
- GPU dedicadas: no es el objetivo principal de esta distribucion (formato MLX); para NVIDIA seria necesario recurrir a la version GGUF del modelo base.
- Cabe en consumer GPU: no en GPUs de 24 GB; si en configuraciones de memoria unificada alta en Mac.
- Despliegue: `mlx-vlm` y `omlx` son las vias soportadas; la version base GGUF puede servirse con llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la model card solo afirma "grandes aceleraciones" con MTP sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ8e-mtp | 35B | ~3B | no disponible | Si | Apache 2.0 | MLX (oQ8e) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B | ~3B | no disponible | Si | Apache 2.0 | GGUF |
| Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch | 35B | ~3B | no disponible | Si | Apache 2.0 | MLX (oQ4e) |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Si | Apache 2.0 | safetensors |

Las diferencias clave entre estas variantes son el grado de cuantizacion (oQ8e frente a oQ4e o GGUF), la presencia del parche multilingue y la eliminacion de rechazos. El modelo base conserva los guardrails y no incluye la correccion de scripts.

## Limitaciones y advertencias

- Modelo abliterated: no aplica rechazos, por lo que puede generar contenido danino, ofensivo o ilegal; no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin benchmarks publicados no hay evidencia cuantitativa de su fiabilidad.
- La correccion multilingue se valida con metricas internas del autor del parche; no hay evaluacion independiente.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla antes de disenar flujos con documentos largos.
- Formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que recurrir al modelo base en GGUF.
- La cuantizacion a 8 bits puede degradar ligeramente tareas sensibles (matematicas, codigo de precision) frente a los pesos completos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre las salidas sin filtro recae en el desplegador.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ8e-mtp
- Modelo base sin censura: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Parche MTP oQ4e: https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Investigacion y demo del parche multilingue: https://lost.plus/qwen4-lora?lang=en
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
