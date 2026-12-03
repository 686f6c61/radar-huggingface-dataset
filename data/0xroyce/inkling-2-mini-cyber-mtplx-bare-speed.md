# 0xroyce/Inkling-2-Mini-Cyber-MTPLX-Bare-Speed

## Resumen

Inkling-2-Mini-Cyber-MTPLX-Bare-Speed es una build optimizada para Apple Silicon del modelo de ciberseguridad Inkling-2-Mini-Cyber, publicado por el usuario 0xroyce. Se trata de una cuantizacion mixta de precision que parte del fine-tune Cyber de sergiogmn, el cual a su vez se construye sobre el modelo fundacional thinkingmachines/Inkling-2-Mini. El objetivo de esta variante es reducir el consumo de memoria hasta aproximadamente 16,1 GB para que el modelo quepa en Macs de 24 GB de RAM, manteniendo intacta la calidad del fine-tune de ciberseguridad.

La innovacion principal es la "preservacion Cyber": las 20 matrices objetivo del LoRA de ciberseguridad (capas 4 a 23, proyeccion wo_ud de atencion) se mantienen a 8 bits, mientras que el resto de proyecciones, embeddings y cabezas se cuantizan a 4 bits con MSE. Ademas, conserva de forma nativa los 128 expertos MoE en nvfp4, los 422 tensores de vision en BF16 y los 54 tensores del drafter MTP (multi-token prediction), lo que permite decodificacion especulativa.

El modelo esta pensado para ejecucion local en macOS con el runtime MTPLX, expone API compatible con OpenAI y Anthropic (incluido soporte para Claude Code) y ofrece velocidades de decodificacion cercanas a 60 tokens por segundo en un M3 Max de 36 GB. Es relevante para desarrolladores que quieran un asistente de ciberseguridad multimodal y local, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision y cabezas MTP (multi-token prediction); runtime MTPLX sobre MLX |
| Parametros totales | 26.579.280.432 (~26,6 mil millones) |
| Parametros activos | no disponible (MoE con 128 expertos nativos nvfp4; numero de expertos activos por token no especificado) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de servido con `--context-window 65536`) |
| Tipos de cuantizacion | Mixta: 4-bit MSE (gs=64) en embed, unembed y 124 proyecciones de atencion no-Cyber; 8-bit (gs=64) en las 20 matrices Cyber wo_ud; MoE nativo en nvfp4; vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32,7 GB; build de 16,1 GB / 15,0 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con capacidad de vision (pipeline image-text-to-text) y una cabeza de prediccion multi-token (MTP) que actua como drafter para decodificacion especulativa. La build de 0xroyce no reentrena el modelo: aplica una cuantizacion post-entrenamiento mixta sobre el fine-tune Cyber de sergiogmn. En concreto, cuantiza a 4 bits con MSE (group size 64) los embeddings, la cabeza de salida y 124 proyecciones de atencion, mientras mantiene a 8 bits las 20 matrices `layers.{4..23}.attn.wo_ud` que modifica el adaptador LoRA Cyber (rango 16, alpha 32, escala efectiva 3,10).

La justificacion tecnica de mantener esas 20 matrices a 8 bits es solida: segun la model card, una recuantizacion ingenua a 4 bits introduce ruido de cuantizacion entre 5,0 y 8,6 veces mayor que la norma del delta de pesos del LoRA, lo que hace caer la similitud coseno del adaptador de 0,80-0,92 (8 bits) a 0,16-0,23 (4 bits). Esta build preserva ademas bit a bit los 128 expertos MoE nativos en nvfp4, los 422 tensores de vision en BF16 y los 54 tensores del drafter MTP. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo fundacional.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 65.536 tokens.
- Razonamiento con modo de pensamiento (bloques de thinking expuestos en la interfaz web integrada).
- Capacidades de vision: procesamiento de imagen y texto combinados (image-text-to-text).
- Especializacion en ciberseguridad gracias al fine-tune Cyber preservado a 8 bits.
- Decodificacion especulativa mediante MTP (multi-token prediction) para acelerar la generacion.
- Servidor local con API compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`) y API compatible con Anthropic, lo que habilita su uso con Claude Code.
- Soporte de tool calling y flujos de agente a traves de las APIs compatibles (la model card menciona `ENABLE_TOOL_SEARCH=true` para Claude Code).
- Ejecucion totalmente local en Apple Silicon, sin dependencia de servicios en la nube.

## Casos de uso

- Asistente de ciberseguridad local: analisis de alertas, triaje de incidentes y explicacion de tecnicas de ataque y defensa, aprovechando el fine-tune Cyber preservado a 8 bits para no degradar la especializacion.
- Revision de configuraciones y scripts: el modelo puede revisar ficheros de configuracion, playbooks o scripts de automatizacion y senalar riesgos, ejecutandose en local para no exponer material sensible a terceros.
- Integracion en Claude Code: mediante la API compatible con Anthropic (`ANTHROPIC_BASE_URL` apuntando al servidor local), se puede usar como backend de un agente de programacion en terminal.
- Analisis de capturas y diagramas: gracias a la capacidad de vision, puede interpretar imagenes de paneles, diagramas de red o capturas de pantalla y describir o razonar sobre ellas.
- Chat de soporte tecnico con contexto largo: los 65.536 tokens de ventana permiten mantener conversaciones multi-turno con documentacion extensa adjunta.
- Prototipado de agentes con tool calling: las APIs compatibles con OpenAI permiten conectar el modelo a pipelines de herramientas y orquestadores existentes sin adaptadores adicionales.
- Inferencia en portatil para investigacion: un Mac de 24 GB puede ejecutar el modelo de forma sostenida a velocidades cercanas a 52-60 tokens por segundo, util para experimentacion offline.

## Benchmarks y rendimiento

Los datos publicados corresponden a benchmarks de velocidad en Apple M3 Max (36 GB, modo de alta potencia, cache SSD desactivada), no a benchmarks de calidad tipo MMLU o HumanEval.

| Repositorio | Formato y precision | Tamano | Corto (44t) | Ctx 1.8K | Prefijo compartido | Ctx 7.1K | TTFT frio 7.1K |
|---|---|---:|---:|---:|---:|---:|---:|
| Optimized-Speed | 8b attn/head + nvfp4 MoE + MTP | 17,2 GB | 56,41 t/s | 58,13 t/s | 54,59 t/s | 64,51 t/s (pico 68,4) | 14,41 s |
| Speed-Head4 | 8b attn + 4b MSE head/embed + nvfp4 MoE + MTP | 16,3 GB | 56,54 t/s | 60,73 t/s (pico 61,4) | 53,50 t/s | 60,02 t/s (pico 62,1) | 15,19 s |
| Bare-Speed (este) | 4b MSE no-Cyber + 8b Cyber wo_ud + nvfp4 MoE + MTP | 16,1 GB | 51,77 t/s | 57,72 t/s | 59,95 t/s | 58,27 t/s (pico 61,8) | 13,82 s |
| MLX-4bit | MLX-4bit + 8b Cyber wo_ud (sin MTP) | 15,6 GB | 32,07 t/s | 30,46 t/s | 30,30 t/s | 29,54 t/s | 15,39 s |
| Baseline GGUF AP-Q3_K_XL | llama.cpp 3-bit mixto | 14,3 GB | 23,26 t/s | 21,95 t/s | 21,80 t/s | 20,59 t/s | 51,04 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM estimada: aproximadamente 16,1 GB de pesos (15,0 GiB), apto para Macs de 24 GB de memoria unificada.
- Plataforma: exclusivamente Apple Silicon (M1/M2/M3/M4); requiere macOS y Python 3.12 o superior.
- GPU recomendadas: Apple M3 Max (36 GB) es la referencia medida; en Macs de 24 GB se recomienda esta build Bare-Speed por su menor huella.
- No cabe en GPUs consumer de NVIDIA ni en hardware x86 convencional: depende del runtime MLX/MTPLX.
- Despliegue: `mtplx serve` con `--generation-mode mtp --depth 3 --context-window 65536 --profile sustained`; expone interfaz web, API OpenAI y API Anthropic.
- Rendimiento medido: 51,77 t/s en prompts cortos, 57,72 t/s con 1,8K de contexto, 59,95 t/s con prefijo compartido, 58,27 t/s con 7,1K de contexto y TTFT frio de 13,82 s para 7,1K tokens (513 tok/s de prefill).
- Aviso de rendimiento: el modo de baja energia de macOS reduce la velocidad 1,55 veces (de 57,06 a 36,24 t/s); conviene verificar `pmset -g` antes de medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-MTPLX-Bare-Speed (este) | ~26,6B (MoE) | 65.536 | safetensors MTPLX, 16,1 GB | Apache 2.0 | Cyber, vision, MTP, Mac 24 GB |
| Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed | ~26,6B (MoE) | 65.536 | MTPLX, 17,2 GB | Apache 2.0 | Maximo rendimiento en Mac 32-36 GB |
| Inkling-2-Mini-Cyber-MLX-4bit | ~26,6B (MoE) | no disponible | MLX-4bit, 15,6 GB | Apache 2.0 | Integracion con LM Studio, sin MTP |
| Baseline GGUF AP-Q3_K_XL (llama.cpp) | ~26,6B (MoE) | no disponible | GGUF 3-bit mixto, 14,3 GB | Apache 2.0 | Referencia de compatibilidad llama.cpp |

No se dispone de datos de calidad comparada con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado y cuantizado: no es un modelo original, sino una build de terceros sobre el fine-tune de sergiogmn; los posibles sesgos y alucinaciones del modelo fundacional se heredan.
- La especializacion Cyber puede inducir respuestas orientadas a seguridad ofensiva; conviene aplicar filtros y politicas de uso en produccion.
- Riesgo de alucinacion propio de los modelos de ~26B, agravado por la cuantizacion a 4 bits de la mayoria de proyecciones.
- Idiomas soportados no declarados en la model card; no hay garantia de calidad multilingue.
- Dependencia exclusiva de Apple Silicon y del runtime MTPLX (version >= 2.13.3); no es desplegable en NVIDIA ni en entornos x86 sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion a sergiogmn y a Thinking Machines Lab como autores del fine-tune y del modelo fundacional.
- El rendimiento medido depende del modo de energia de macOS y del estado de la cache SSD; las cifras no son extrapolables a otros equipos.
- El repo ocupa 32,7 GB aunque la build cargada sea de 16,1 GB; conviene planificar el espacio en disco.

## Enlaces

- Hugging Face: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Bare-Speed
- Repositorio de optimizacion y benchmarks: https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation
- Modelo Cyber original (sergiogmn): https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Modelo fundacional: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante base MTPLX: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed
- Variante Optimized-Speed de 0xroyce: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed
- Variante Speed-Head4 de 0xroyce: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Speed-Head4
- Variante MLX-4bit de 0xroyce: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MLX-4bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
