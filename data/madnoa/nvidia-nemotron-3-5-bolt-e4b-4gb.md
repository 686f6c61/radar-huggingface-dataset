# Madnoa/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-4GB es un modelo de lenguaje pequeno (SLM) desarrollado por NVIDIA como un ajuste posterior (post-training) sobre Gemma-4-E4B-it de Google. Se distribuye como una cuantizacion Q4_K_M en formato GGUF, pensada para inferencia en local con un consumo de memoria muy reducido (de ahi el sufijo "4GB" del nombre). El modelo conserva las capacidades conversacionales de la base Gemma y las especializa en uso de herramientas multi-turno, seguimiento de instrucciones y anclaje de la entrada, con un enfoque claro hacia asistentes de voz y de dispositivo, personas interactivas e interfaces embebidas.

La arquitectura subyacente es Gemma-4-E4B, con un total de 8B parametros y 4B efectivos (es decir, una arquitectura de tipo mezcla de expertos o de activacion dispersa, aunque la model card no detalla el mecanismo exacto). Soporta una longitud de contexto de hasta 64K tokens tanto de entrada como de salida, lo que lo hace apto para conversaciones largas y tareas de agente con historial extenso sin salir de un presupuesto de memoria ajustado.

Su relevancia actual reside en la combinacion de tres factores: licencia permisiva para uso comercial (OpenMDW-1.1), soporte de modo de razonamiento configurable mediante plantilla de chat (con presupuesto de "thinking" en tiempo de ejecucion) y un ecosistema de despliegue ya preparado para llama.cpp, incluyendo un drafter de decodificacion especulativa (DFlash) que reduce la latencia por token generado. Es, por tanto, una opcion orientada a baja latencia y bajo consumo de VRAM, no a maximizar puntuaciones en benchmarks de razonamiento de alta dificultad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4-E4B (transformer con 4B parametros efectivos sobre 8B totales) |
| Parametros totales | 7.518.069.290 (segun safetensors); la model card indica 8B totales / 4B efectivos |
| Parametros activos | 4B efectivos (segun model card; mecanismo de activacion no detallado) |
| Longitud de contexto | Hasta 64K tokens de entrada y hasta 64K tokens de salida |
| Tipos de cuantizacion | Q4_K_M (version distribuida en este repo); existe version BF16 en el repo base |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh (34 idiomas) |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial permitido) |
| Formato de pesos | GGUF (este repo); safetensors/BF16 en el repo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 |

## Arquitectura y entrenamiento

El modelo parte de Gemma-4-E4B-it, un transformer de Google con 8B parametros totales y 4B efectivos. NVIDIA realiza un post-training adicional sobre esta base, segun los datasets declarados `nvidia/nemotron-post-training-v3` y `nvidia/nemotron-pre-training-datasets`. La model card no especifica el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, mas alla de indicar que los datos de post-training tienen fecha de corte en mayo de 2026 y que el modelo se entreno entre diciembre de 2025 y mayo de 2026. Tampoco se detalla si se empleo RLHF, DPO u otra tecnica de alineacion concreta.

La innovacion tecnica mas destacable es el soporte nativo de decodificacion especulativa mediante un modelo drafter companero (DFlash), que se carga junto al modelo principal en llama.cpp con `--spec-type draft-dflash` y un maximo de 7 tokens de borrador por paso. Ademas, el modelo expone dos controles via plantilla de chat: `enable_thinking=True/False` para activar o desactivar el modo de razonamiento (con presupuesto de "thinking" ajustable en tiempo de ejecucion) y `conversational_mode=True/False` para alternar entre modo conversacional y modo mas orientado a tarea. El sampling recomendado es temperatura 1.0 y top_p 0.95 en ambos modos de razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 64K tokens.
- Uso de herramientas (tool calling / function calling) multi-turno, reforzado respecto a la base Gemma.
- Seguimiento de instrucciones y anclaje de la entrada (input grounding), orientado a respuestas fieles al contexto proporcionado.
- Modo de razonamiento configurable mediante plantilla de chat (`enable_thinking`) con presupuesto de razonamiento ajustable en tiempo de ejecucion; emplea etiquetas think internamente.
- Modo conversacional conmutable (`conversational_mode`) para alternar entre dialogo abierto y ejecucion de tareas.
- Capacidades multilingues en 34 idiomas, incluyendo espanol, ingles, arabe, chino, japones, coreano, hindi y la mayoria de lenguas europeas.
- Inferencia de baja latencia (bajo TTFT) gracias a su tamano reducido y al soporte de decodificacion especulativa con el drafter DFlash.
- No se declaran capacidades de vision, audio ni otras modalidades: la model card indica explicitamente entrada y salida solo de texto.

## Casos de uso

- Asistentes de voz locales: el modelo esta disenado para baja latencia de primer token (TTFT) y bajo consumo de memoria, lo que permite ejecutarlo en un dispositivo o mini-PC junto al pipeline de reconocimiento y sintesis de voz sin agotar la VRAM.
- Personas interactivas y agentes conversacionales: el modo conversacional conmutable y el contexto de 64K permiten mantener historiales largos de personaje o rol sin perder coherencia entre turnos.
- Interfaces embebidas y edge computing: al ocupar aproximadamente 4 GB en Q4_K_M, cabe en GPUs de consumo y en placas con memoria unificada, habilitando asistentes integrados en hardware dedicado.
- Agentes con uso de herramientas multi-turno: el post-training refuerza el tool calling, por lo que puede encadenar llamadas a APIs (calendario, busqueda, control de dispositivos) dentro de una misma conversacion.
- Atencion al cliente automatizada de baja latencia: con 64K de contexto puede gestionar conversaciones multi-turno con historial extenso y responder rapido, manteniendo margen de memoria para otros servicios en la misma GPU.
- Prototipado rapido de aplicaciones de razonamiento: el modo `enable_thinking` con presupuesto ajustable permite activar razonamiento paso a paso solo cuando la tarea lo requiere, ahorrando tokens y latencia en consultas simples.
- Despliegue en produccion con llama.cpp: el servidor compatible con la API de OpenAI (`/v1/chat/completions`) facilita integrarlo en pipelines existentes sin reescribir la capa de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en la cuantizacion Q4_K_M distribuida (el nombre del modelo hace referencia a ese presupuesto); el repo ocupa 7.2 GB, pero el peso del fichero GGUF Q4_K_M es el que determina el consumo en ejecucion.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para dejar margen al contexto KV; NVIDIA RTX 3060/4060 en adelante, y GPUs de datacenter (A100, H100) para despliegues con muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 8GB, RTX 4060, RTX 4070, etc.), especialmente con contexto moderado.
- Opciones de despliegue: llama.cpp (receta oficial en la model card, con imagen Docker `ghcr.io/ggml-org/llama.cpp:server-cuda13-b11459`); el repo declara compatibilidad con endpoints tipo OpenAI. No se documentan recetas para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras concretas. La model card enfatiza el bajo TTFT y el uso del drafter DFlash (hasta 7 tokens de borrador por paso) para acelerar la generacion, pero sin numeros publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-4GB | 8B totales / 4B efectivos | 64K entrada / 64K salida | OpenMDW-1.1 (comercial permitido) | GGUF Q4_K_M, llama.cpp | Post-training de Gemma-4-E4B-it; drafter DFlash para decodificacion especulativa |
| Gemma-4-E4B-it (base) | 8B totales / 4B efectivos | No disponible en la informacion | Licencia de Google (no detallada aqui) | safetensors / BF16 | Modelo base sobre el que se construye; sin el post-training especifico de NVIDIA para tool use |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 8B totales / 4B efectivos | 64K entrada / 64K salida | OpenMDW-1.1 | safetensors / BF16 | Misma familia en precision completa; requiere mas VRAM |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo SLM, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual o razonamiento complejo; el modo de razonamiento no elimina este riesgo.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al derivar de Gemma-4-E4B-it y de datasets de NVIDIA, puede heredar sesgos presentes en esos datos.
- Limitaciones de contexto: aunque soporta 64K tokens, el rendimiento en ventanas muy largas no esta validado con benchmarks publicados; el consumo de memoria del KV cache crece con el contexto y puede reducir el margen en GPUs pequenas.
- Cobertura idiomatica desigual: se declaran 34 idiomas, pero no se especifica la calidad relativa por idioma; el espanol esta incluido, aunque el grueso del entrenamiento probablemente sea en ingles.
- Restricciones de licencia: OpenMDW-1.1 permite uso comercial, pero conviene revisar los terminos completos del acuerdo (enlace en la model card) por si hay condiciones de atribucion o redistribucion.
- Madurez del despliegue: la receta de llama.cpp aparece como "pending" en la model card y el modelo se publico muy recientemente (diciembre de 2026), con cero descargas y cero likes en el momento de la consulta; la integracion con vLLM, TGI u Ollama no esta documentada.
- El modelo es solo texto: no admite vision ni audio, a pesar de estar orientado a asistentes de voz (la voz se gestiona en el pipeline externo).

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Madnoa/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Drafter DFlash para decodificacion especulativa: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash
- Modelo base original (Gemma-4-E4B-it): https://huggingface.co/google/gemma-4-E4B-it
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Informe tecnico (PDF): https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-Technical-Report.pdf
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW-1.1 en GitHub: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Paper referenciado (arXiv): https://arxiv.org/abs/2509.04292
