# 0xroyce/Inkling-2-Mini-Cyber-MTPLX-Speed-Head4

## Resumen

Inkling-2-Mini-Cyber-MTPLX-Speed-Head4 es una build optimizada para Apple Silicon del modelo ciberseguridad Inkling-2-Mini-Cyber, publicado por 0xroyce. Parte del fine-tune de sergiogmn sobre el modelo fundacional Inkling-2-Mini de Thinking Machines Lab (licencia Apache-2.0), y reempaqueta los pesos para el runtime MTPLX en macOS con decodificación especulativa multi-token (MTP). El objetivo es ofrecer inferencia local rápida en Macs con Apple Silicon sin renunciar a la torre de visión ni a las capacidades del modelo original.

La build mantiene las 144 matrices de atención (incluidas las 20 capas `wo_ud` del LoRA Cyber) a 8 bits, cuantiza `embed` y `unembed` a 4 bits con MSE (`group_size=64`) y preserva los expertos MoE nativos en `nvfp4` bit a bit. El resultado son 16,3 GB de pesos (15,2 GiB) con 27.081.810.480 parámetros totales según safetensors, y un rendimiento medido de 60,73 tok/s (pico 61,4) a 1,8K de contexto en un M3 Max de 36 GB.

Es relevante porque demuestra una ruta práctica para servir un modelo MoE con visión y especialización en ciberseguridad en hardware de consumo Apple, con API compatible OpenAI y Anthropic (Claude Code), y porque documenta con detalle el impacto de la cuantización sobre la fidelidad de un LoRA aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión y cabezas MTP (multi-token prediction); runtime MTPLX |
| Parametros totales | 27.081.810.480 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de servido) |
| Tipos de cuantizacion | Atención 8-bit, embed/unembed 4-bit MSE (gs=64), expertos MoE nativos nvfp4; familia con variantes 4-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (runtime MTPLX/MLX); existen variantes GGUF en el modelo base |
| Tamano de pesos | 16,3 GB (15,2 GiB) |
| Tamano del repo | 32,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE), cuyos expertos se conservan en el formato nativo `nvfp4` sin recuantizar, lo que preserva la fidelidad numérica del modelo original. La build incluye una torre de visión de 422 tensores en BF16, lo que habilita entrada image-text-to-text, y 54 tensores del drafter MTP (`mtp.safetensors`, bloque 8) que permiten decodificación especulativa multi-token con profundidad 3 en el runtime MTPLX.

Sobre el entrenamiento del modelo fundacional no se proporciona información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO). Lo que sí está documentado es el proceso de adaptación: el fine-tune Cyber de sergiogmn aplica un LoRA de rango 16 con `lora_alpha=32` y escala 1,55 (escala efectiva 3,10) que modifica únicamente las 20 matrices `layers.{4..23}.attn.wo_ud` / `self_attn.o_proj`. La innovación técnica de esta build es la política de cuantización selectiva: mantener esas 20 matrices a 8 bits es crítico porque una recuantización ingenua a 4 bits genera un ruido 5,0–8,6 veces mayor que la norma del delta del LoRA, haciendo caer la similitud coseno de 0,80–0,92 (8 bits) a 0,16–0,23 (4 bits). El `amp_ratio` medido se sitúa en 0,9967–0,9995.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 65.536 tokens.
- Entrada multimodal image-text-to-text mediante torre de visión BF16.
- Especialización en ciberseguridad por el fine-tune Cyber (análisis, asistencia técnica y tareas del dominio).
- Decodificación especulativa multi-token (MTP) con profundidad configurable, que acelera la generación.
- Servido con API compatible OpenAI (`/v1/chat/completions`, `/v1/responses`) y API compatible Anthropic para Claude Code.
- Soporte de tool calling y flujos de agente a través de los clientes compatibles (Claude Code, Codex CLI, OpenCode, Aider).
- Modo de razonamiento con bloques thinking (etiquetas think) visibles en la interfaz web integrada.
- Ejecución 100% local en Apple Silicon.

## Casos de uso

- Asistente de ciberseguridad local: el modelo puede analizar consultas técnicas del dominio Cyber sin enviar datos a la nube, gracias a su ejecución local en Mac y a la fidelidad del LoRA preservada a 8 bits en las capas objetivo.
- Revisión de código y configuraciones de seguridad: se integra en Claude Code o Aider apuntando a la API Anthropic local (`ANTHROPIC_BASE_URL=http://127.0.0.1:8000`) para revisar repositorios y proponer parches con tool calling.
- Análisis de capturas y diagramas: la torre de visión permite adjuntar imágenes (diagramas de red, capturas de pantalla de paneles) y consultar sobre ellas en la misma conversación.
- Documentación técnica con contexto largo: con 65.536 tokens de ventana puede procesar manuales, políticas o logs extensos y responder preguntas sobre ellos en una sola sesión.
- Automatización de triaje en pipelines de agentes: el soporte de API OpenAI y Anthropic permite conectarlo a orquestadores existentes para clasificar alertas o resumir informes de incidentes en local.
- Prototipado y evaluación de modelos en Mac: investigadores pueden medir latencia y throughput reales en M3 Max (60,73 tok/s a 1,8K) y comparar variantes de cuantización de la misma familia sin infraestructura GPU.
- Desarrollo offline en entornos restringidos: al no requerir conexión, encaja en estaciones de trabajo aisladas donde no se permite usar APIs externas.

## Benchmarks y rendimiento

Rendimiento medido en Apple M3 Max, 36 GB, modo de alta potencia y caché SSD desactivada:

| Repositorio | Formato y precisión | Tamano | Corto (44t) | Ctx 1.8K | Prefijo compartido | Ctx 7.1K | TTFT en frío 7.1K |
|---|---|---:|---:|---:|---:|---:|---:|
| Optimized-Speed | 8b attn/head + nvfp4 MoE + MTP | 17,2 GB | 56,41 t/s | 58,13 t/s | 54,59 t/s | 64,51 t/s (pico 68,4) | 14,41 s |
| Speed-Head4 (este modelo) | 8b attn + 4b MSE head/embed + nvfp4 MoE + MTP | 16,3 GB | 56,54 t/s | 60,73 t/s (pico 61,4) | 53,50 t/s | 60,02 t/s (pico 62,1) | 15,19 s |
| Bare-Speed | 4b MSE no-Cyber + 8b Cyber wo_ud + nvfp4 MoE + MTP | 16,1 GB | 51,77 t/s | 57,72 t/s | 59,95 t/s | 58,27 t/s (pico 61,8) | 13,82 s |
| MLX-4bit | MLX-4bit nativo + 8b Cyber wo_ud (sin MTP) | 15,6 GB | 32,07 t/s | 30,46 t/s | 30,30 t/s | 29,54 t/s | 15,39 s |
| Baseline LM Studio AP-Q3_K_XL GGUF | GGUF mixto 3-bit (llama.cpp 2.83.0) | 14,3 GB | 23,26 t/s | 21,95 t/s | 21,80 t/s | 20,59 t/s | 51,04 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 16,3 GB de pesos; el autor indica que la build está pensada para Macs de 32–36 GB o más, y existe una variante Bare-Speed para Macs de 24 GB.
- GPU: Apple Silicon (medido en M3 Max de 36 GB). No hay datos de rendimiento en GPU NVIDIA o AMD para esta build.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; no se documenta su uso en RTX 4090 u otras GPU discretas.
- Despliegue: runtime MTPLX (`uv tool install "mtplx>=2.13.3"`), con servidor integrado que expone UI web, API OpenAI y API Anthropic. La familia incluye una variante MLX-4bit para LM Studio.
- Latencia y throughput: 60,73 tok/s a 1,8K de contexto (pico 61,4) y 60,02 tok/s a 7,1K; TTFT en frío de 15,19 s a 7,1K. El modo de baja potencia de macOS reduce el rendimiento 1,55 veces (57,06 a 36,24 tok/s), por lo que conviene verificar `pmset -g`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-MTPLX-Speed-Head4 (este) | 27,08 B | 65.536 | 60,73 t/s a 1,8K (M3 Max) | Apache-2.0 | Hugging Face, runtime MTPLX |
| Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed | no disponible | 65.536 (configurable) | 58,13 t/s a 1,8K; 64,51 t/s a 7,1K | Apache-2.0 | Hugging Face, MTPLX |
| Inkling-2-Mini-Cyber-MLX-4bit | no disponible | no disponible | 30,46 t/s a 1,8K; sin MTP | Apache-2.0 | Hugging Face, LM Studio |
| Baseline GGUF AP-Q3_K_XL (llama.cpp) | no disponible | no disponible | 21,95 t/s a 1,8K; TTFT 51,04 s | Apache-2.0 (modelo base) | LM Studio |

No se dispone de datos de benchmarks de calidad que permitan comparar frente a modelos de otros autores.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad (benchmarks académicos) para esta build; el rendimiento documentado es exclusivamente de velocidad en Apple Silicon.
- El fine-tune Cyber puede inducir sesgos hacia terminología y enfoques del dominio de ciberseguridad, en detrimento de tareas generales.
- Riesgo de alucinación inherente a los modelos generativos; en un dominio sensible como ciberseguridad, las respuestas deben verificarse antes de usarse en producción.
- El rendimiento está medido únicamente en M3 Max con 36 GB; en Macs con menos memoria o modos de energía restringidos el throughput cae de forma significativa (hasta 1,55 veces en modo de baja potencia).
- La cuantización a 4 bits de `embed`/`unembed` y el uso de nvfp4 en los expertos pueden introducir degradaciones no medidas en las métricas de calidad.
- El ejemplo de servido fija 65.536 tokens de contexto, pero no se documenta el comportamiento a esa longitud máxima ni el coste de memoria asociado.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe más allá del inglés.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Thinking Machines Lab y del fine-tune de sergiogmn.
- La build depende del runtime MTPLX (versión mínima 2.13.3) y de macOS con Apple Silicon; no es portable a otras plataformas sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Speed-Head4
- Repositorio de optimización y benchmarks: https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation
- Modelo Cyber original (sergiogmn): https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Modelo fundacional (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Optimized-Speed: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed
- Variante Bare-Speed: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Bare-Speed
- Variante MLX-4bit: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MLX-4bit
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
