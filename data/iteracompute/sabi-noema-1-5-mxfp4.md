# IteraCompute/sabi-noema-1.5-MXFP4

## Resumen

sabi-noema-1.5-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo multimodal sabi-noema-1.5, desarrollada por IteraCompute sobre el checkpoint base sabicap/sabi-noema-1.5. El modelo original es un VLM (vision-language model) de 27B parametros orientado a tareas agenticas, generacion de codigo y uso de herramientas (tool-use), con arquitectura Qwen3_5ForConditionalGeneration y un total de 64 capas hibridas (48 Gated DeltaNet y 16 de atencion completa), mas un encoder de vision de 333 tensores.

La cuantizacion reduce el peso en safetensors de 50,96 GiB (BF16) a 17,68 GiB, una reduccion del 65,3%, lo que permite desplegar el modelo en una unica GPU de 24 GB (Blackwell, Marlin W4A16 o AMD ROCm). Se aplica cuantizacion MXFP4 a 400 proyecciones lineales 2D (12,04 GiB) mientras se preserva en BF16 nativo los modulos sensibles: las puertas de estado Gated DeltaNet, el encoder de vision completo, embeddings, lm_head y todas las normas.

Su relevancia actual radica en que acerca un VLM de 27B con capacidades agenticas a hardware de consumo profesional (una RTX 5090 o similar de 24 GB) manteniendo una fidelidad de cuantizacion de 18,956 dB de SQNR medio, con compatibilidad multiplataforma (NVIDIA Blackwell, Ampere/Hopper via Marlin y AMD ROCm).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (hibrida: 64 capas, 48 Gated DeltaNet + 16 Full-Attention) + encoder de vision (333 tensores) |
| Parametros totales | 27B (modelo base); parametros activos no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con busqueda MSE de 3 candidatos), BF16 nativo en modulos sensibles |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 4 shards, 1.584 tensores, 17,68 GiB) |
| Libreria / runtime | vLLM |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base sabi-noema-1.5 emplea una arquitectura hibrida de 64 capas que combina 48 capas Gated DeltaNet (un mecanismo de atencion lineal/recurrente con estado) con 16 capas de atencion completa, mas un encoder de vision integrado (333 tensores bajo model.visual.*). Se trata de un fine-tune agentico de codigo y tool-use sobre Qwen3.8-27B, con capacidades multimodales de entrada imagen-texto.

La cuantizacion MXFP4 de IteraCompute aplica busqueda MSE por microbloque de 32 pesos sobre tres candidatos de escala E8M0 (E_base-1, E_base, E_base+1) en las 400 proyecciones lineales 2D, logrando 18,956 dB de SQNR medio (minimo 18,25 dB, RMSE aproximado del 11,28%). Los subsistemas sensibles se mantienen en BF16/FP32 nativo: las 48 puertas de estado Gated DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias), los 333 tensores del encoder de vision, los embeddings de 248K, lm_head, QK-Norms y todas las RMSNorms. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto).
- Generacion de codigo y tareas de programacion (el modelo base esta etiquetado como agentic y coding).
- Tool calling y function calling, con soporte para flujos agenticos.
- Razonamiento multi-paso y uso de agentes.
- Inspeccion de interfaces de usuario y codigo multimodal (gracias al encoder de vision preservado en BF16).
- Capacidades multilingues (en, zh y multilingue).
- Compatibilidad con vLLM para servir el modelo en produccion.
- No se menciona modo thinking, audio ni otras modalidades adicionales en la informacion disponible.

## Casos de uso

- Asistente de codigo en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD o entornos de desarrollo para sugerir parches, explicar errores y ejecutar llamadas a herramientas, desplegandose en una sola GPU de 24 GB.
- Agente autonomo con uso de herramientas: su entrenamiento agentico y su soporte de multi-step reasoning permiten construir agentes que planifican y ejecutan tareas encadenando llamadas a funciones.
- Inspeccion de UI y codigo multimodal: el encoder de vision en BF16 permite analizar capturas de pantalla, diagramas o interfaces para generar codigo o diagnosticar problemas visuales.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con entradas de imagen y texto, aunque la longitud de contexto no esta documentada en la informacion disponible.
- Despliegue en hardware de consumo profesional: al ocupar 17,68 GiB, cabe en una RTX 5090 o similar de 24 GB, lo que facilita prototipado y entornos de desarrollo locales con vLLM.
- Servicio en infraestructura AMD ROCm: la compatibilidad con ROCm permite desplegar el modelo en GPUs AMD, ampliando las opciones de infraestructura frente a alternativas solo NVIDIA.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de MXFP4 frente a NVFP4 (18,956 dB vs 20,461 dB de SQNR) en tareas agenticas y multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son de fidelidad de cuantizacion: SQNR medio de 18,956 dB (minimo 18,25 dB) en las 400 proyecciones lineales, frente a 20,461 dB del build NVFP4 hermano.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,68 GiB de pesos en safetensors; el modelo esta disenado para caber en 1x 24 GB.
- GPU recomendadas: Blackwell (por ejemplo RTX 5090), Ampere/Hopper con Marlin W4A16, y AMD ROCm. El modelo base en BF16 requeria 1x 80 GB A100/H100 o 2x 32-48 GB.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como la RTX 5090 (el build NVFP4 hermano apunta a 24-32 GB RTX 5090/4090/L4).
- Opciones de despliegue: vLLM (libreria declarada), con soporte Marlin para W4A16 en Ampere/Hopper y ROCm para AMD.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| sabi-noema-1.5 (BF16) | 27B | no disponible | safetensors, 50,96 GiB | Apache-2.0 | Referencia sin cuantizar; requiere 1x 80 GB o 2x 32-48 GB |
| sabi-noema-1.5-MXFP4 (este) | 27B | no disponible | MXFP4 + BF16 selectivo, 17,68 GiB | Apache-2.0 | SQNR 18,956 dB; multiplataforma NVIDIA/AMD |
| sabi-noema-1.5-NVFP4 | 27B | no disponible | NVFP4, 18,39 GiB | Apache-2.0 | SQNR 20,461 dB; maxima fidelidad en Blackwell, group_size=16 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de fidelidad (RMSE aproximado del 11,28%, SQNR medio 18,956 dB); el build NVFP4 ofrece mayor fidelidad en Blackwell.
- No hay benchmarks publicados que validen el rendimiento del modelo cuantizado en tareas agenticas, de codigo o multimodales; se recomienda evaluar antes de usar en produccion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de casos de uso con contextos largos.
- Riesgo de alucinacion y sesgos: no se proporciona informacion especifica sobre sesgos conocidos ni tasas de alucinacion.
- El soporte de idiomas declarado es en, zh y multilingue; no se garantiza un rendimiento uniforme en castellano.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es un fine-tune de Qwen3.8-27B, por lo que conviene revisar las condiciones del modelo original.
- El despliegue requiere vLLM con soporte de compressed-tensors y kernels Marlin o ROCm; no se documentan opciones como llama.cpp u Ollama.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/sabi-noema-1.5-MXFP4
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Build hermano NVFP4: https://huggingface.co/IteraCompute/sabi-noema-1.5-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
