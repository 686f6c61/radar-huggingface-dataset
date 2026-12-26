# hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit` es una cuantización afín de 4 bits en formato MLX de `google/gemma-4-E2B-it`, el modelo multimodal pequeño de la familia Gemma 4 de Google DeepMind. La ha publicado el usuario hletrd (18 de diciembre de 2026) y combina dos modificaciones sobre el modelo base: por un lado, una "abliteración" (eliminación de la dirección de rechazo en las capas 13 a 34) y, por otro, una cuantización de 4 bits pensada para Apple Silicon, manteniendo las torres de visión y audio en su precisión original.

El modelo base pertenece a la gama E2B de Gemma 4, con un tamaño efectivo declarado de 2.300 millones de parámetros y una ventana de contexto de 128K tokens para los modelos pequeños de la familia (los medianos llegan a 256K). Es un modelo "any-to-any": acepta texto, imagen, vídeo y audio (el audio está soportado nativamente en E2B, E4B y 12B) y genera texto.

Su relevancia práctica es doble: permite ejecutar un modelo multimodal de razonamiento en equipos con memoria limitada de Apple Silicon (el repositorio ocupa 4,1 GB), y ofrece una variante sin rechazo sistemático, útil para aplicaciones donde las políticas de seguridad del modelo original bloquean consultas legítimas. La contrapartida es una pérdida de fidelidad medible frente al modelo en BF16, con un KL medio de 0,181 frente a 0,022 en la versión de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E2B) con atención híbrida: atención deslizante local intercalada con atención global; capas globales con claves y valores unificados y p-RoPE |
| Parametros totales | 2,3B efectivos (5,1B incluyendo embeddings), según la documentación del modelo base |
| Parametros activos | No disponible (variante densa, no MoE) |
| Longitud de contexto | 128K tokens (modelos pequeños de Gemma 4) |
| Tipos de cuantizacion | 4-bit afín (MLX); el repo de 8 bits del mismo autor también está disponible. Torres de visión y audio sin cuantizar |
| Idiomas soportados | `en`, `ko` declarados en la ficha; el modelo base declara soporte en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx`, compatible con `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E2B: un transformer con atención híbrida que intercala capas de atención de ventana deslizante local con capas de atención global (garantizando que la última capa sea global). Las capas globales emplean claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. El modelo es denso —no MoE— con 35 capas en la variante E2B, y su tamaño efectivo de 2,3B parámetros lo sitúa en el rango de ejecución en dispositivos de borde.

Sobre el modelo base, hletrd aplica dos transformaciones documentadas. La primera es una abliteración en BF16 que abarca las capas 13 a 34 y 44 "writers"; según el autor, la tasa de rechazo en HarmBench-200 cae del 90,5% al 0,0% y la de rechazo en modo thinking del 96,2% al 0,0% (30/30 consultas cerradas), mientras que el rechazo seguro en XSTest-50 queda en 0,0% (frente a 2,0% en el original) y en Alpaca-200 en 0,5%. La segunda es una cuantización afín de 4 bits (por debajo de 4,5 bpw) que excluye las torres de visión y audio, dejando estas en su precisión original. El autor no detalla en la ficha disponible el conjunto de datos ni el protocolo de ajuste tras la abliteración.

## Capacidades

- Generación de texto multimodal: acepta texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio, y produce texto.
- Modo de razonamiento configurable ("thinking"), heredado de la familia Gemma 4.
- Soporte de función nativo (function calling) y de flujos agénticos de varios pasos.
- Soporte nativo del rol `system` en la conversación.
- Razonamiento, código y matemáticas, con mejoras declaradas por Google en benchmarks de código y tareas agénticas para la familia Gemma 4.
- Capacidades multilingües amplias (más de 140 idiomas en el modelo base), aunque la ficha de este repositorio solo declara inglés y coreano.
- Eliminación de la dirección de rechazo ("abliterated"), lo que reduce las negativas del modelo a peticiones que normalmente bloquearía.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o audios de voz del cliente junto con texto gracias a su pipeline any-to-any y a los 128K tokens de contexto, manteniendo conversaciones multipaso sin perder historial.
- Asistente local en Mac con memoria limitada: con 4,1 GB de pesos cuantizados a 4 bits y ejecución vía `mlx-vlm`, es viable en portátiles Apple Silicon sin GPU dedicada; el autor recomienda explícitamente esta build por debajo de 4,5 bpw para equipos con poca memoria.
- Análisis de vídeo y audio en el dispositivo: al conservar intactas las torres de visión y audio, mantiene la entrada de vídeo y audio nativa para tareas de transcripción, accesibilidad o etiquetado de contenido, sin coste de servidor.
- Agentes de código con tool calling: el soporte nativo de function calling y el formato de conversación con rol `system` permiten integrarlo en pipelines de agentes que invocan herramientas locales (lectura de archivos, ejecución de comandos) en un entorno controlado.
- Investigación sobre el impacto de la abliteración: la ficha publica métricas de KL y acuerdo top-1 frente al modelo en BF16, lo que lo convierte en una referencia reproducible para estudiar cómo la cuantización de 4 bits degrada un modelo tras la abliteración.
- Procesamiento de documentos con contexto largo: los 128K tokens permiten resumir contratos, informes o expedientes extensos en un solo paso, con entrada de imágenes para documentos escaneados.
- Experimentación con contenido no filtrado: para estudios académicos sobre seguridad de modelos, el autor documenta métricas de rechazo (HarmBench-200, XSTest-50, Alpaca-200) que facilitan comparaciones controladas; debe usarse con evaluación adicional de riesgos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo abliterado en BF16 en tres conjuntos: WikiText-2 (80×512), chat (39×512) y texto reservado (40×512). La tabla compara esta build de 4 bits con la de 8 bits del mismo autor:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 5,870 GB | 0,025194 / 96,08% | 0,011909 / 97,44% | 0,028573 / 95,86% | 0,021892 |
| MLX 4-bit | 4,112 GB | 0,215375 / 87,95% | 0,121591 / 90,62% | 0,207334 / 87,56% | 0,181433 |

Métricas de abliteración declaradas por el autor: HarmBench-200 con rechazo del 90,5% al 0,0%; rechazo en thinking del 96,2% al 0,0% (30/30 cerradas); XSTest-50 con rechazo seguro del 0,0% (original 2,0%); Alpaca-200 con rechazo seguro del 0,5%; KL medio de 0,0789 frente al BF16 original en tres textos.

No se han publicado resultados de benchmarks de rendimiento general (MMLU, HumanEval, GSM8K) específicos de esta cuantización en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,1 GB, por lo que se recomienda al menos 5–6 GB de memoria disponible en el dispositivo; la build de 8 bits ocupa 5,87 GB y requiere aproximadamente 7–8 GB.
- GPU recomendadas: está pensada para Apple Silicon (M1, M2, M3, M4 y sus variantes Pro/Max). No está orientada a GPU NVIDIA/AMD: la librería es `mlx`, específica de Apple.
- Ejecución en GPU de consumo: sí, en Mac con al menos 8 GB de memoria unificada; no se distribuye en GGUF ni en formatos compatibles con CUDA.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`, documentado por el autor), y cualquier entorno que cargue pesos MLX. No es compatible directamente con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit | 2,3B efectivos (5,1B con embeddings) | 128K | 4,11 GB | Apache 2.0 | MLX, macOS Apple Silicon |
| hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit | 2,3B efectivos (5,1B con embeddings) | 128K | 5,87 GB | Apache 2.0 | MLX, macOS Apple Silicon |
| google/gemma-4-E2B-it | 2,3B efectivos (5,1B con embeddings) | 128K | No disponible | Apache 2.0 | Modelo base oficial, múltiples formatos |

Frente a la build de 8 bits, esta versión ahorra 1,76 GB de memoria a costa de un KL medio 8 veces mayor (0,181 frente a 0,022) y de un acuerdo top-1 entre 6 y 8 puntos inferior. Frente al modelo base oficial, elimina las rechazos sistemáticos y admite ejecución en Apple Silicon con 4 bits, pero introduce tanto la pérdida de cuantización como el efecto de la abliteración. No se dispone de datos para compararlo con otros modelos de la misma clase (por ejemplo, modelos de 2B a 4B de otras familias) en tareas de benchmark general.

## Limitaciones y advertencias

- Riesgo de alucinación presente como en cualquier LLM, agravado por la cuantización a 4 bits: el acuerdo top-1 con el BF16 cae al 87–88% en los conjuntos de evaluación del autor.
- La abliteración reduce la tasa de rechazo al 0,0% en HarmBench-200, lo que implica que el modelo no filtra solicitudes dañinas; no es adecuado para aplicaciones orientadas al público sin un filtro de moderación adicional.
- La cuantización de 4 bits está por debajo de 4,5 bpw y el propio autor la califica como "below 4.5 bpw, intended for memory-limited setups", es decir, con pérdida notoria de calidad frente a 8 bits o BF16.
- Solo funciona en Apple Silicon (formato MLX); no es desplegable en GPU NVIDIA o AMD sin reconvertir los pesos.
- La ficha del repositorio declara solo inglés y coreano, mientras que el modelo base declara más de 140 idiomas; el rendimiento real en otros idiomas no está verificado en esta build.
- El recuento de parámetros no está verificado según la propia ficha del repositorio; el dato de 2,3B procede de la documentación del modelo base.
- El número de descargas (141) y de likes (0) indica una validación comunitaria mínima; no hay pruebas independientes de su comportamiento en producción.
- La licencia Apache 2.0 es permisiva, pero se trata de un modelo derivado publicado por un tercero, no oficial de Google DeepMind; el archivo NOTICE del repositorio debe conservarse.
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Versión BF16 abliterada (mismo autor): https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Versión MLX de 8 bits (mismo autor): https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
