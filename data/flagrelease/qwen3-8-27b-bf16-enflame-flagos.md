# FlagRelease/Qwen3.8-27B-BF16-enflame-FlagOS

## Resumen

Qwen3.8-27B-BF16-enflame-FlagOS es una distribución de pesos del modelo vision-lenguaje Qwen3.8-27B de Alibaba, publicada por la comunidad FlagRelease (Zhongzhi FlagOS) para su despliegue sobre aceleradores Enflame (燧原科技) mediante la pila de software FlagOS. No se trata de un modelo entrenado desde cero, sino de una adaptación multi-chip verificada: los pesos en BF16 se empaquetan junto con scripts de inferencia preconfigurados y una imagen de contenedor que integra vLLM 0.20.2, FlagGems y el plugin vllm-plugin-fl para ejecutar el modelo en hardware no NVIDIA.

El modelo base es de tipo vision-lenguaje, con 27.781.427.952 parámetros totales (aproximadamente 27,8 mil millones) y pesos en safetensors que ocupan 55,6 GB en el repositorio. La model card menciona que la adaptación cubre 11 tipos de chips (T-Head, NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, Enflame y Sunrise), con soporte FP8 en NVIDIA y Moore Threads y BF16 en el resto, además de una variante W4A8 para plataformas ARM edge.

Su relevancia es práctica: demuestra que un modelo Qwen de última generación puede ejecutarse en silicio alternativo con una degradación de precisión acotada y medida (GPQA Diamond 86,36 frente a 90,4 en la pila nativa NVIDIA). Para equipos que evalúan hardware no NVIDIA, esta ficha es un punto de partida reproducible con contenedor y comandos concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (tag `qwen3_5`; detalles internos no disponibles) |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (este repo); FP8 en pilas NVIDIA y Moore Threads; W4A8 en versión ARM edge |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5` y su naturaleza vision-lenguaje. Los scripts de despliegue incluidos en la model card revelan componentes operativos relevantes: la lista de operadores excluidos de FlagGems (`chunk_gated_delta_rule_fwd`, `fused_recurrent_gated_delta_rule_fwd`) indica la presencia de mecanismos de atención lineal o híbrida de tipo gated delta rule, típicos de las arquitecturas Qwen recientes que combinan atención completa con capas recurrentes lineales para reducir el coste de contexto largo. También aparece `_scaled_dot_product_flash_attention`, coherente con capas de atención estándar.

No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. Esta distribución tampoco aporta información sobre el entrenamiento: su valor añadido es la adaptación de kernels y la verificación de precisión sobre Enflame, no el entrenamiento del modelo. La innovación técnica destacable es la pila FlagOS (FlagScale, FlagGems, FlagCX, FlagTree), que permite ejecutar el mismo modelo sobre distintos aceleradores con un único stack de operadores en Triton.

## Capacidades

- Generación de texto y razonamiento multimodal: el modelo acepta imagen y texto (el script de servicio limita `--limit-mm-per-prompt '{"image":1,"video":0}'`, es decir, una imagen por prompt y vídeo desactivado en esta configuración).
- Comprensión de imagen: la naturaleza vision-lenguaje del modelo base permite tareas de descripción, extracción de información y respuesta a preguntas sobre imágenes.
- Razonamiento de nivel avanzado: los resultados en GPQA Diamond (86,36 en esta pila) y en MuSR murder mysteries (76,4) indican capacidad de razonamiento científico y de teoría de la mente.
- Multilingüe limitado a chino e inglés según los metadatos del repositorio.
- Servicio compatible con la API OpenAI (`/v1/chat/completions`), lo que habilita integración con clientes existentes.
- Soporte de parámetros de muestreo estándar: `temperature`, `top_p`, `top_k`, `presence_penalty`, `max_tokens`.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura Enflame: el caso principal. Equipos con aceleradores Enflame pueden levantar el servicio con el contenedor publicado y los comandos de `vllm serve` documentados, sin portar kernels manualmente.
- Evaluación comparativa de hardware: usar los resultados de GPQA Diamond y MuSR como referencia para medir la pérdida de precisión al migrar de la pila NVIDIA a Enflame en un modelo de 27,8B.
- Asistentes documentales con imagen: la entrada multimodal de una imagen por prompt permite tareas de extracción de datos de capturas, diagramas o documentos escaneados en flujos de back office.
- Razonamiento científico asistido: con GPQA Diamond por encima de 86, el modelo es adecuado para responder preguntas de dominio experto en biología, física y química dentro de herramientas internas de investigación.
- Integración en AnythingLLM: la model card documenta explícitamente la configuración con AnythingLLM, lo que permite montar un chat sobre corpus privados con el endpoint OpenAI-compatible en pocos pasos.
- Prototipado de agentes con contexto conversacional: el servidor vLLM soporta `--max-num-seqs 16` y `--max-num-batched-tokens 2048`, suficiente para cargas de chat concurrentes moderadas en un nodo de 4 aceleradores.
- Validación de pipelines CI/CD de modelos: usar el contenedor como entorno reproducible para verificar que una actualización de pesos o de versión de vLLM no rompe la inferencia en hardware no NVIDIA.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8-27B-Nvidia-Origin | Qwen3.8-27B-enflame-FlagOS |
|---|---|---|
| GPQA Diamond | 90,4 | 86,36 |
| MuSR murder mysteries | 76,8 | 76,4 |

Los únicos datos publicados en la información disponible son estos dos. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales. La diferencia de 4,04 puntos en GPQA Diamond cuantifica la degradación por la adaptación de kernels a Enflame; la caída de 0,4 puntos en MuSR es marginal.

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 suman 55,6 GB. Con overhead de KV cache y activaciones, el despliegue de referencia usa 4 aceleradores con `--tensor-parallel-size 4` y `--gpu-memory-utilization 0.88`.
- GPU/aceleradores recomendados: el despliegue validado es sobre Enflame (variable `TOPS_VISIBLE_DEVICES=4,5,6,7`). La model card menciona adaptación a NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, T-Head y Sunrise, pero no detalla configuraciones por chip.
- GPU de consumo: no disponible. Con 27,8B parámetros en BF16 no cabe en una GPU de consumo de 24 GB; requeriría cuantización adicional no incluida en este repositorio.
- Opciones de despliegue: vLLM 0.20.2 con plugin vllm-plugin-fl y FlagGems dentro de la imagen Docker publicada en `harbor.baai.ac.cn`. No se documenta soporte de llama.cpp, Ollama ni TGI en esta distribución.
- Entorno validado: Docker 28.2.2, Ubuntu 24.04.3 LTS, Python 3.12, PyTorch 2.11, Triton 3.6.0.
- Latencia y throughput: no disponibles. La configuración fija `--max-num-seqs 16` y `--max-num-batched-tokens 2048`, lo que sugiere un objetivo de baja concurrencia por nodo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-BF16-enflame-FlagOS | 27,8B | no disponible | Apache 2.0 | Hugging Face (38 descargas) | Adaptación a Enflame, GPQA 86,36 |
| Qwen3.8-27B (pila NVIDIA original) | 27,8B | no disponible | Apache 2.0 | Referenciado en la model card | GPQA 90,4, MuSR 76,8 |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

No se dispone de información sobre otros modelos de la misma categoría con la que construir una comparativa fiable de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Degradación de precisión medible: 4,04 puntos menos en GPQA Diamond respecto a la pila nativa. En tareas de razonamiento experto esto puede ser significativo.
- Cobertura de benchmarks muy reducida: solo dos métricas publicadas, ambas de razonamiento; no hay datos de código, matemáticas ni multimodalidad.
- Idiomas limitados a chino e inglés según los metadatos; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Configuración multimodal restringida: el script de servicio limita a una imagen por prompt y desactiva vídeo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y de la imagen Docker de FlagRelease por separado.
- Repositorio con muy poca tracción (38 descargas, 0 likes) y creado en agosto de 2026: no hay evidencia de mantenimiento continuado ni de comunidad que reporte incidencias.
- Dependencia fuerte de la imagen Docker concreta (`202608142003`): cambios de versión de vLLM, Triton o FlagGems pueden alterar el comportamiento.
- La lista `VLLM_FL_FLAGOS_BLACKLIST` excluye numerosos operadores de FlagGems, lo que implica que parte del cómputo cae en implementaciones alternativas; el rendimiento real puede variar entre versiones.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable a cualquier modelo generativo de este tamaño.
- Sesgos conocidos: no documentados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-27B-BF16-enflame-FlagOS
- FlagGems (librería de operadores en Triton): https://github.com/openai/triton (referenciado en la model card)
- AnythingLLM: https://anythingllm.com/
- Imagen Docker: `harbor.baai.ac.cn/flagrelease-public/qwen3.8-27b-enflame002-gems5.4.0-treenone-triton3.6.0-cxnone-plugin0.2.0-vllm0.20.2-cp312-pt211-x64-1.9.29:202608142003`
- Paper, blog o demo oficiales: no disponibles en la información proporcionada.
