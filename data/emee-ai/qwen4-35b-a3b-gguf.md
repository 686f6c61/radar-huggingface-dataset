# emee-ai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba), presentado como parte de la serie abierta Qwen4. Se trata de un modelo Mixture of Experts (MoE) de 35.000 millones de parametros totales con solo 3.000 millones activos por token, al que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones adicionales para decodificacion especulativa multi-token (MTP). La arquitectura hibrida combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que le permite ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache muy reducida.

El modelo esta disenado especificamente para cargas de trabajo agenticas de largo horizonte: tareas que requieren multiples pasos, uso sostenido de herramientas y coherencia a lo largo de conversaciones e interacciones muy extensas. Incorpora tambien mejoras en eficiencia de tokens, con modos de razonamiento mas concisos y niveles de esfuerzo mejor separados, lo que reduce el coste total por tarea completada.

La ficha que nos ocupa, `emee-ai/Qwen4-35B-A3B-GGUF`, es una cuantizacion GGUF del modelo base `Qwen/Qwen4-35B-A3B`, generada con la metodologia Unsloth Dynamic v3.1. Esta pensada para inferencia local y autoalojada mediante llama.cpp o la aplicacion Unsloth Desktop. El repositorio tiene un tamano de 734,9 GB, coherente con un modelo multimodal de gran tamano cuantizado en multiples niveles. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 35B (LM) + 20B (embeddings n-gram) + 2B (MTP); 56.376.690.560 parametros reportados en safetensors del modelo base |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); niveles disponibles no detallados en la informacion proporcionada; se menciona un modo de 3 bits que cabe en 18 GB de RAM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B se organiza en 40 capas con una dimension oculta de 2048 y un layout de 10 bloques compuestos por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, cada una acompanada de su correspondiente capa MoE. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA (4 cabezas de query y 1 cabeza de clave compartida) con presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. Incorpora ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El modelo incluye una innovacion destacable: embeddings n-gram de 10 millones de entradas (bigramas y trigramas) inyectados en la capa 2, que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador. Tambien incorpora una capa MTP entrenada con multiples pasos para decodificacion especulativa, lo que acelera la inferencia. El contexto nativo de 1.048.576 tokens se sostiene gracias a la combinacion de atencion lineal y dispersa, que reduce drasticamente la huella de cache. El modelo se entrena en dos fases (pre-entrenamiento y post-entrenamiento); no se detalla en la informacion disponible el volumen de tokens, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. El modelo base es multimodal (image-text-to-text), con un codificador de vision integrado.

## Capacidades

- Generacion de texto y razonamiento con modos de "thinking" y niveles de esfuerzo configurables (etiquetas think), con mayor concision y separacion clara entre niveles.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), gracias al codificador de vision.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas multi-paso y uso de herramientas a lo largo de interacciones extensas.
- Codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento matematico y resolucion de problemas (no se aportan benchmarks especificos en la informacion disponible).
- Soporte de tool calling / function calling (implicito en su orientacion agentica; no se detalla explicitamente en la model card).
- Ventana de contexto nativa de 1.048.576 tokens para documentos y conversaciones muy largas.
- Decodificacion especulativa MTP integrada en cada cuantizacion para acelerar la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes agenticos de productividad: el modelo puede mantener tareas de conocimiento de largo recorrido (investigacion, redaccion, analisis) a lo largo de muchas interacciones gracias a su contexto de 1M de tokens y a su entrenamiento orientado a horizonte largo.
- Analisis de repositorios y documentos extensos: con 1.048.576 tokens de contexto puede ingerir bases de codigo o corpus documentales completos sin fragmentacion, manteniendo coherencia entre secciones.
- Desarrollo frontend y creativo: la model card destaca mejoras en codigo para entregables visuales (frontend, 3D, videojuegos), lo que lo hace adecuado para generar y refactorizar interfaces o scripts de herramientas de diseno.
- Atencion al cliente automatizada multi-turno: la ventana de contexto larga y la eficiencia de cache permiten gestionar historiales de conversacion muy extensos con coste reducido por turno.
- Despliegue local y autoalojado: la cuantizacion GGUF con offload del Engram a SSD permite ejecutar una variante de 3 bits en 18 GB de RAM, habilitando inferencia en estaciones de trabajo sin GPU de gama alta.
- Procesamiento de imagenes y texto combinados: al ser image-text-to-text, sirve para tareas de descripcion, extraccion de informacion de capturas o documentos escaneados y respuesta sobre imagenes.
- Pipelines de agentes con herramientas: su orientacion a tool calling y razonamiento multi-paso encaja en orquestadores que encadenan busquedas, ejecucion de codigo y APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de Qwen4-35B-A3B "se estan finalizando" y se actualizaran en esa seccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo GGUF ocupa 734,9 GB en total (suma de todas las cuantizaciones). La model card menciona que una cuantizacion de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload del Engram a SSD.
- GPU recomendadas: no especificadas en la informacion disponible. Por el perfil MoE (3B activos) y la ventana de 1M de tokens, se beneficiaria de GPUs con memoria amplia (A100, H100) para contexto completo; no confirmado por el autor.
- Cabe en GPU de consumo: la variante de 3 bits con offload a SSD se plantea para equipos con 18 GB de RAM, lo que sugiere viabilidad en configuraciones consumer, aunque no se detalla que GPU concreta.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explicitamente); el formato GGUF es compatible con otras herramientas del ecosistema, aunque no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles. La model card menciona que MTP acelera la inferencia, pero sin cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos verificables de parametros, contexto o rendimiento. El unico pariente mencionado es Qwen4-Max, el modelo insignia de la misma familia, descrito como ultra-disperso y orientado a aplicaciones agenticas de largo horizonte, pero sin especificaciones detalladas para una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; como modelo de lenguaje entrenado con datos web, es previsible que herede sesgos, pero no se documentan.
- Riesgo de alucinacion: no cuantificado; al ser un modelo generativo, persiste el riesgo habitual, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 1M de tokens, el rendimiento efectivo en contextos extremos no esta documentado; los idiomas soportados no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B` y de la cuantizacion concreta.
- Caveats para produccion: los benchmarks no estan publicados, por lo que la evaluacion de calidad debe hacerse empiricamente. El tamano del repo (734,9 GB) y la dependencia de offload a SSD para configuraciones de baja memoria implican requisitos de almacenamiento y latencia considerables. La cuantizacion GGUF puede degradar ligeramente la precision respecto al modelo en safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emee-ai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4-35B-A3B (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs dinamicos v3.1 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guia de MTP (decodificacion especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicacion Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
