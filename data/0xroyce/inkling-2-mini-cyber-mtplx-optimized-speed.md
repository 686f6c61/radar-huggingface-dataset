# 0xroyce/Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed

## Resumen

Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed es una build optimizada para Apple Silicon del modelo ciberseguridad Inkling-2-Mini-Cyber, publicado por el usuario 0xroyce sobre el trabajo original de sergiogmn y el modelo base thinkingmachines/Inkling-2-Mini. Se distribuye como un repositorio de 17,2 GB en formato safetensors para la librería mtplx, con pesos en 8 bits para atención y cabeza de salida, embeddings en BF16 y el MoE nativo nvfp4 de 128 expertos intacto.

El modelo resuelve el problema de ejecutar un LLM multimodal (texto e imagen) especializado en ciberseguridad de forma local en macOS con Apple Silicon, incorporando decodificación especulativa mediante multi-token prediction (MTP) con un drafter Markov de bloque 8. Su relevancia radica en la aceleración reportada: 56,4-68,4 tok/s (2,43x-3,13x frente a GGUF en LM Studio), prefill en frío 3,54x más rápido y TTFT con prefijo compartido 10,4x más rápido en un M3 Max de 36 GB.

La arquitectura es un transformer MoE con torre de visión de 422 tensores en BF16, y el pipeline declarado es image-text-to-text. La longitud de contexto configurable en los ejemplos de despliegue es de 8192 a 16384 tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (128 expertos) con torre de visión y drafter MTP (multi-token prediction) |
| Parametros totales | no disponible (el recuento del repo no está verificado y no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192-16384 tokens (configurable en los ejemplos de despliegue) |
| Tipos de cuantizacion | 8-bit (atención y cabeza de salida, gs=64 en LoRA), BF16 (embeddings y torre de visión), nvfp4 nativo (MoE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mtplx / MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de 128 expertos en formato nvfp4 nativo de Thinking Machines, acompañado de una torre de visión de 422 tensores en BF16. Sobre el modelo base Inkling-2-Mini se aplicó un adaptador LoRA de rango 16 de 6,6 MiB (procedente de sergiogmn) especializado en ciberseguridad, integrado en `layers.4..23.attn.wo_ud` a 8 bits con `gs=64` y un `amp_ratio` de 0,9967-0,9995.

La innovación principal es la decodificación especulativa mediante multi-token prediction: el repositorio conserva los 54 tensores del drafter Markov de bloque 8 (`mtp.safetensors`), lo que permite generar varios tokens por paso y reduce la latencia. La build mantiene los pesos bit-idénticos al modelo nvfp4 original ("zero-quality-loss") mientras optimiza el rendimiento en Apple Silicon. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking) activable o desactivable.
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre de visión.
- Especialización en ciberseguridad por el LoRA Cyber integrado.
- Razonamiento matemático (los ejemplos de la model card incluyen una pregunta sobre la hipótesis de Riemann).
- Generación y análisis de código, con casos de seguimiento sobre archivos.
- Decodificación especulativa con multi-token prediction para reducir latencia.
- Servidor compatible con API OpenAI (`/v1/chat/completions`, `/v1/responses`) y API Anthropic para Claude Code.
- Interfaz web integrada con bloques de razonamiento y soporte de visión.

## Casos de uso

- Asistente de ciberseguridad local: el LoRA Cyber permite analizar configuraciones, código y consultas de seguridad sin enviar datos a la nube, ejecutándose íntegramente en un Mac con Apple Silicon.
- Análisis de imágenes en local: la torre de visión permite describir o extraer información de capturas, diagramas o documentos escaneados dentro del flujo conversacional.
- Revisión de código con seguimiento de archivos: los tiempos medidos muestran que tres preguntas de seguimiento sobre un mismo archivo bajan de 22,29 s a 0,74 s (Cyber-Tiel) y de 57,56 s a 2,82 s (Inkling) colocando el archivo antes de la pregunta para reutilizar el prefijo.
- Integración con Claude Code: el servidor expone la API Anthropic, por lo que puede actuar como backend local para herramientas de programación agéntica.
- Chat privado con razonamiento: la interfaz web permite alternar entre "Hide thinking" y "Auto", útil para consultas rápidas (3,86 s frente a 5,88 s en el ejemplo de matemáticas) o para respuestas con razonamiento completo.
- Despliegue de API local para prototipos: el endpoint OpenAI permite conectar aplicaciones existentes a un modelo multimodal sin coste de inferencia en la nube.
- Investigación en decodificación especulativa: el repositorio conserva los tensores MTP y publica benchmarks de latencia, sirviendo como referencia reproducible en M3 Max.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de latencia y throughput en un M3 Max de 36 GB:

| Metrica | Valor reportado |
|---|---|
| Throughput de generación | 56,4-68,4 tok/s (2,43x-3,13x frente a GGUF en LM Studio) |
| Prefill en frío (7K) | 3,54x más rápido que GGUF en LM Studio |
| TTFT con prefijo compartido | 10,4x más rápido que GGUF en LM Studio |
| Respuesta matemática completa (Cyber-Tiel) | 7,97 s a 2,73 s |
| Respuesta matemática completa (Inkling) | 5,88 s a 3,86 s |
| Tres seguimientos sobre archivo (Cyber-Tiel) | 22,29 s a 0,74 s |
| Tres seguimientos sobre archivo (Inkling) | 57,56 s a 2,82 s |

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 17,2 GB (16,0 GiB); el autor recomienda un Mac con M3 o superior y 32 GB de memoria o más, y unos 25 GB de almacenamiento libre para el modelo y sus herramientas.
- GPU recomendadas: Apple Silicon M3 Max de 36 GB es la plataforma de referencia de las mediciones; no hay datos para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en Apple Silicon con 32 GB o más de memoria unificada; no disponible para GPUs de consumo NVIDIA.
- Opciones de despliegue: servidor MTPLX (`mtplx serve`) con interfaz web y APIs OpenAI/Anthropic; el proyecto MacChat (`serve.sh`) para arranque guiado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 56,4-68,4 tok/s en M3 Max de 36 GB; tiempos de respuesta completos de 2,73-3,86 s en preguntas matemáticas con respuestas rápidas activadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed | no disponible | 8192-16384 | 56,4-68,4 tok/s en M3 Max | Apache 2.0 | HF (mtplx/safetensors) |
| sergiogmn/Inkling-2-Mini-Cyber-GGUF | no disponible | no disponible | Referencia base; 2,43x-3,13x más lento según el autor | no disponible | HF (GGUF) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | HF |
| Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed | no disponible | no disponible | no disponible | no disponible | HF (mtplx) |

La comparativa se limita a los modelos de la misma familia Inkling-2-Mini citados como base; no se dispone de datos de parámetros, contexto ni benchmarks de los alternativos.

## Limitaciones y advertencias

- Las respuestas rápidas ("quick replies") pueden omitir detalles; el autor advierte de que hay que verificar las respuestas importantes.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse de los 17,2 GB de pesos.
- Los datos de rendimiento proceden de un único entorno (M3 Max de 36 GB) y el propio autor indica que los tiempos pueden variar.
- Solo está optimizado para Apple Silicon y macOS mediante la librería mtplx; no hay soporte documentado para otras plataformas.
- No se dispone de información sobre idiomas soportados, sesgos ni tasa de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base thinkingmachines/Inkling-2-Mini y del LoRA Cyber de sergiogmn, por lo que conviene verificarlas antes de un despliegue en producción.
- El modelo está especializado en ciberseguridad mediante un LoRA de rango 16; su comportamiento fuera de ese dominio puede diferir del modelo base.
- El uso de modo de razonamiento oculto o desactivado puede degradar la calidad en tareas complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed
- Repositorio del proyecto: https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation
- Modelo Cyber original (GGUF): https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build MTPLX previa: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Guía de instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
- Ejemplo de resultados (hipótesis de Riemann): https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation/blob/main/results/26_riemann_hypothesis.md
- Gráfico de tiempos de respuesta: https://raw.githubusercontent.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation/main/docs/answer-times.png
