# FlagRelease/Qwen3.8-27B-BF16-iluvatar-FlagOS

## Resumen

Qwen3.8-27B es un modelo de lenguaje y visión (vision-language model) desarrollado por Alibaba, publicado bajo licencia Apache 2.0. Esta ficha concreta, FlagRelease/Qwen3.8-27B-BF16-iluvatar-FlagOS, no es el modelo original de Alibaba sino una adaptación del mismo realizada por la comunidad FlagOS (Zhongzhi) para ejecutarse sobre aceleradores Iluvatar CoreX (天数智芯) mediante su pila de software unificada. El repositorio contiene los pesos en BF16 (27.781.427.952 parámetros, unos 55,6 GB en safetensors) más los artefactos necesarios para el despliegue verificado en ese hardware.

La relevancia de esta release es de infraestructura más que de modelado: FlagOS ha completado la adaptación del modelo a 11 chips de IA distintos (T-Head, NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, Enflame y Sunrise), con soporte FP8 en NVIDIA y Moore Threads y BF16 en el resto. Además, se ha extendido la adaptación a plataformas ARM edge con una versión de baja precisión W4A8. Para un desarrollador, esto significa poder desplegar Qwen3.8-27B en hardware no-NVIDIA con una imagen de contenedor preconfigurada y scripts listos para usar.

El modelo cubre las capacidades propias de la familia Qwen3.8: generación de texto, razonamiento, código y comprensión de imágenes, con soporte de modo thinking (etiquetas think) desactivable mediante el parámetro `enable_thinking` del chat template. La información disponible no detalla la longitud de contexto ni la composición exacta del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, vision-language); tag `qwen3_5` en Hugging Face |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta release); FP8 disponible en adaptaciones NVIDIA y Moore Threads; W4A8 para plataformas ARM edge |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con `chat_template.jinja` incluido |

## Arquitectura y entrenamiento

La información disponible confirma que Qwen3.8-27B es un modelo vision-language de la familia Qwen3.8 de Alibaba, con arquitectura transformer y aproximadamente 27,8 mil millones de parámetros. El tag `qwen3_5` en Hugging Face sugiere una variante de la generación 3.5 de la familia, aunque la model card no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención, encoder visual ni si emplea atención lineal o híbrida).

Tampoco se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Lo que sí documenta esta release es el trabajo de adaptación de FlagOS: alineación de precisión y verificación de despliegue sobre Iluvatar CoreX, con validación de consistencia frente a la pila nativa de NVIDIA. La pila FlagOS incluye FlagGems (biblioteca de operadores en Triton), FlagTree (compilador unificado multi-chip), FlagCX (comunicación) y FlagScale (entrenamiento e inferencia distribuidos), y el despliegue se realiza con vLLM 0.20.0 más el plugin `vllm-plugin-fl`.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Comprensión de imágenes (modelo vision-language).
- Modo thinking con etiquetas think, activable o desactivable mediante `enable_thinking` en `chat_template_kwargs`.
- Generación de código y resolución de problemas matemáticos (capacidades propias de la familia Qwen3.8; no se detallan métricas específicas en la información disponible).
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita integraciones.
- Soporte de tool calling y comportamiento agéntico: no disponible en la documentación proporcionada.
- Capacidades de audio: no disponible.
- Multilingüismo limitado a chino e inglés según los metadatos del modelo.

## Casos de uso

- Despliegue en infraestructura Iluvatar CoreX: organizaciones con aceleradores de 天数智芯 pueden servir Qwen3.8-27B con la imagen Docker de FlagOS y el script vLLM incluido, sin portar manualmente el modelo. Es el caso de uso principal de esta release.
- Sustitución de GPUs NVIDIA en producción: al existir adaptaciones verificadas para 11 chips distintos, permite diversificar el hardware de inferencia manteniendo el mismo modelo y API compatible con OpenAI.
- Asistentes conversacionales en chino e inglés: el modelo cubre ambos idiomas de forma nativa y expone un endpoint `/v1/chat/completions` listo para integrarse en frontends como AnythingLLM, cuya guía de integración se incluye en la model card.
- Procesamiento de documentos con imágenes: al ser un modelo vision-language, puede emplearse para extraer y razonar sobre contenido visual (capturas, formularios, diagramas) en flujos documentales, aunque la información disponible no detalla la resolución de imagen soportada.
- Razonamiento con modo thinking para tareas analíticas: el parámetro `enable_thinking` permite activar la cadena de razonamiento extendida en escenarios que requieren mayor precisión (análisis, matemáticas) y desactivarla para respuestas de baja latencia.
- Evaluación y benchmarking interno: los scripts de despliegue con paralelismo tensorial configurable (TP=4 para rendimiento, TP=8 para evaluación con mayor concurrencia) permiten reproducir las pruebas de consistencia de FlagOS frente a la pila nativa.
- Prototipado en edge con ARM: la variante W4A8 extendida a plataformas ARM edge permite experimentar con el modelo en dispositivos de bajos recursos, aunque esta release concreta es BF16 para Iluvatar.

## Benchmarks y rendimiento

La model card incluye dos métricas de consistencia comparando la pila nativa NVIDIA con la adaptación FlagOS sobre Iluvatar:

| Metrica | Qwen3.8-27B-Nvidia-Origin | Qwen3.8-27B-Iluvatar-FlagOS |
|---|---|---|
| musr_murder_mysteries | 76,8 | 77,56 |
| GPQA_Diamond | 90,4 | 87,37 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar del modelo.

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan aproximadamente 55,6 GB; se recomienda al menos 64 GB de memoria agregada, y el script de referencia usa 8 aceleradores con paralelismo tensorial (TP=8) para evaluación y TP=4 para pruebas de rendimiento.
- GPU recomendadas: aceleradores Iluvatar CoreX (objetivo de esta release); el ecosistema FlagOS cubre además NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, T-Head, Tsingmicro, Enflame y Sunrise, con FP8 en NVIDIA y Moore Threads.
- GPU de consumo: no disponible; con 27,8 B de parámetros en BF16 no cabe en GPUs de consumo típicas (24 GB o menos) sin cuantización, y la información proporcionada no incluye variantes GGUF para esta release.
- Opciones de despliegue: vLLM 0.20.0 con plugin `vllm-plugin-fl` dentro de la imagen Docker de FlagOS; descarga de pesos vía ModelScope. No se documentan llama.cpp, Ollama ni TGI para esta release.
- Latencia y throughput: no disponibles; la model card solo indica que TP=4 se usa para medir rendimiento y TP=8 para evaluación con mayor concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B (Iluvatar-FlagOS, esta ficha) | 27,78 B | no disponible | Apache 2.0 | Hugging Face, contenedor FlagOS |
| Qwen3.8-27B (NVIDIA origin) | 27,78 B (mismo modelo) | no disponible | Apache 2.0 | Referencia de comparación en la model card |
| Otras adaptaciones FlagOS del mismo modelo (Ascend, Moore Threads, etc.) | 27,78 B | no disponible | Apache 2.0 | Mismo ecosistema FlagOS, distinto chip |

No se dispone en la información proporcionada de datos de modelos alternativos de otros fabricantes (parámetros, contexto o rendimiento) para establecer una comparativa entre familias.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés según los metadatos; el rendimiento en castellano no está garantizado ni documentado.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Alucinación: no se publican métricas de veracidad ni de tasa de alucinación; como todo LLM, requiere validación en producción.
- Contexto: la longitud de contexto no está especificada, lo que impide dimensionar aplicaciones con documentos largos sin pruebas previas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8 de Alibaba y de los componentes de la pila FlagOS por separado.
- Madurez: el repositorio tiene 43 descargas y 0 likes, con creación en agosto de 2026 y última actualización en noviembre de 2026; es una release de nicho para hardware específico.
- Dependencia de hardware: el despliegue verificado está atado a Iluvatar CoreX y a la imagen Docker concreta indicada; fuera de ese entorno, la validación de consistencia no está garantizada.
- El script de referencia usa `--trust-remote-code` y `--enforce-eager`, lo que implica ejecución de código del repositorio y desactivación de optimizaciones de grafos; conviene auditar antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-27B-BF16-iluvatar-FlagOS
- AnythingLLM: https://anythingllm.com/
- Triton (base de FlagGems): https://github.com/openai/triton
- Imagen Docker FlagOS: harbor.baai.ac.cn/flagrelease-public/flagrelease-qwen3.8-iluvatar-tree_none-gems_5.0.0-vllm_0.20.0-plugin_main-cx_none-python_3.12.11-torch_2.10.0_corex.4.5.0-pcp_ixml4.4.0-gpu_iluvatar001-arc_amd64-driver_4.5.0:202608141637
- Repositorios de FlagOS (FlagScale, FlagGems, FlagCX, FlagTree): no disponibles como enlaces en la información proporcionada.
