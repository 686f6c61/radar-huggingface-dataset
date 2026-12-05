# LinaTea/Qwen3.5-0.8B-Base-Native1M-GGUF

## Resumen

Qwen3.5-0.8B-Base-Native1M-GGUF es una conversion a formato GGUF del checkpoint LinaTea/Qwen3.5-0.8B-Base-Native1M, que a su vez deriva del modelo base Qwen/Qwen3.5-0.8B de Alibaba Qwen. Se trata de un modelo transformer de 752.393.024 parametros (aproximadamente 0,8 mil millones) con una ventana de contexto nativa de 1.048.576 tokens, pensado para tareas de modelado de lenguaje sobre secuencias extremadamente largas.

Lo relevante de este checkpoint es su contexto nativo de un millon de tokens sin escalado YaRN incorporado: utiliza RoPE con rope_theta = 1e7 y partial_rotary_factor = 0,25, lo que permite procesar documentos completos, bases de codigo o historiales extensos en una sola pasada. Al ser un modelo base sin post-entrenamiento, no incorpora alineacion conversacional ni soporte de tool calling.

El autor ha publicado dos cuantizaciones (F16 y Q4_0) y documenta recetas de despliegue en llama.cpp que permiten ejecutar incluso 1M de contexto en CPU o en GPUs de tan solo 4 GB manteniendo la cache KV en RAM del host. La licencia es Apache 2.0. Es un modelo text-only: la torre de vision del modelo original no esta incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), RoPE nativo con rope_theta = 1e7 y partial_rotary_factor = 0,25 |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings), sin YaRN |
| Tipos de cuantizacion | F16 y Q4_0 (5,2 BPW; activaciones Q8_0 en runtime) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16 ~1,5 GB; Q4_0 ~479 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3.5 con 752 millones de parametros. El checkpoint se distribuye como modelo base, es decir, sin fases de post-entrenamiento (sin SFT, RLHF ni DPO), tal como advierte la model card del autor. Esto implica que el modelo esta optimizado para continuacion de texto y modelado de lenguaje, no para seguir instrucciones ni para mantener dialogos alineados.

La innovacion tecnica principal es el contexto nativo de 1.048.576 tokens mediante RoPE con rope_theta = 1e7 y partial_rotary_factor = 0,25, sin escalado YaRN aplicado en los pesos. El autor no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de preentrenamiento del modelo original. La conversion a GGUF preserva los pesos en F16 como referencia y ofrece una version Q4_0 de aproximadamente 479 MB que emplea activaciones Q8_0 en la ruta de producto escalar cuantizado de llama.cpp.

## Capacidades

- Modelado de lenguaje y generacion de texto por continuacion (modelo base, sin alineacion conversacional).
- Procesamiento de contextos extremadamente largos: hasta 1.048.576 tokens en una sola pasada.
- Razonamiento sobre documentos extensos, dado que el contexto nativo permite incluir grandes volumenes de texto sin truncado.
- Capacidad multilingue: no documentada en la informacion disponible.
- Tool calling / function calling: no soportado segun la model card.
- Agentes y razonamiento multi-paso: no soportado de forma nativa (modelo base sin post-entrenamiento).
- Vision: no incluida; el checkpoint es text-only y omite la torre multimodal del modelo original.
- Modo thinking: no disponible.

## Casos de uso

- Analisis de documentacion tecnica extensa: el contexto de 1M tokens permite cargar manuales, especificaciones o RFCs completos y generar resumenes o extraer secciones mediante continuacion de texto.
- Procesamiento de bases de codigo: dado que el modelo base puede continuar texto sobre repositorios completos, resulta util para tareas de autocompletado offline o generacion de documentacion sobre ficheros de gran tamano.
- Investigacion sobre contextos largos: sirve como banco de pruebas ligero (menos de 1 GB en Q4_0) para estudiar degradacion de atencion, recuperacion de informacion en el contexto y comportamiento de RoPE a 1M de tokens.
- Despliegue en entornos con recursos limitados: la receta de llama.cpp con cache KV en RAM del host permite ejecutar 512K o 1M de contexto en una GPU de 4 GB, util para prototipos en hardware modesto.
- Generacion de texto en lote sobre corpus largos: al ser un modelo base pequeno, puede usarse para continuaciones masivas de texto en pipelines de preprocesamiento o aumento de datos.
- Experimentacion educativa: su tamano reducido y su licencia Apache 2.0 lo hacen adecuado para cursos o talleres sobre inferencia local con llama.cpp y cuantizacion GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_0 ocupa ~479 MB y el F16 ~1,5 GB; el consumo total depende de la cache KV, que crece linealmente con el contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar 262K tokens de contexto completamente en GPU segun la receta del autor; para 512K o 1M se recomienda mantener la cache KV en RAM del host (opcion -nkvo en llama.cpp).
- Cabe en GPU de consumo: si, por ejemplo RTX 3060, RTX 4060 o superiores con 4 GB o mas; tambien es viable en CPU pura.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con soporte de flash attention (-fa on) y cache KV cuantizada (-ctk q4_0 -ctv q4_0). No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del tamano de contexto y del uso de -nkvo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base-Native1M-GGUF (este) | 752 M | 1.048.576 | Apache 2.0 | GGUF (F16, Q4_0) | Modelo base, text-only, sin tool calling |
| Qwen/Qwen3.5-0.8B (modelo base original) | ~0,8 B | no disponible en la informacion | Apache 2.0 (segun este repo) | safetensors | Incluye torre de vision multimodal |
| LinaTea/Qwen3.5-0.8B-Base-Native1M | ~0,8 B | 1.048.576 | Apache 2.0 | safetensors | Checkpoint del que deriva esta conversion |

No se dispone de datos de benchmarks ni de comparaciones de rendimiento con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin post-entrenamiento: no sigue instrucciones de forma fiable ni mantiene conversaciones alineadas; requiere prompts de continuacion.
- Tool calling no soportado, segun la model card del autor.
- Text-only: la torre de vision del modelo original no esta incluida, por lo que no procesa imagenes.
- Idiomas soportados no documentados; el rendimiento fuera del ingles o chino es incierto.
- Riesgo de alucinacion y de degeneracion en generaciones largas, habitual en modelos base de este tamano.
- Contexto nativo de 1M tokens sin YaRN: la calidad de la atencion en las posiciones mas lejanas no esta validada con benchmarks publicos.
- La ejecucion a contextos muy largos con cache KV en RAM del host puede degradar notablemente el throughput.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/LinaTea/Qwen3.5-0.8B-Base-Native1M-GGUF
- Checkpoint de origen (safetensors): https://huggingface.co/LinaTea/Qwen3.5-0.8B-Base-Native1M
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp (repositorio de inferencia): https://github.com/ggml-org/llama.cpp
