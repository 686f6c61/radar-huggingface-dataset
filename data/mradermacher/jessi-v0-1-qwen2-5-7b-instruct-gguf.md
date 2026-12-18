# mradermacher/jessi-v0.1-qwen2.5-7b-instruct-GGUF

## Resumen

jessi-v0.1-qwen2.5-7b-instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo neopolita/jessi-v0.1-qwen2.5-7b-instruct, un ajuste fino de Qwen2.5-7B-Instruct. Lo publica mradermacher, un conocido generador de cuantizaciones GGUF para llama.cpp, con el objetivo de facilitar la ejecucion local del modelo en hardware de consumo. El modelo original deriva de la familia Qwen2.5, un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) con licencia Apache 2.0.

La relevancia de esta publicacion es practica: ofrece 12 variantes de cuantizacion que van desde Q2_K (3,1 GB) hasta f16 (15,3 GB), permitiendo desplegar el modelo en GPUs de consumo, CPUs y equipos con poca memoria. El repo ocupa 68,1 GB en total y esta etiquetado para transformers y llama.cpp, con soporte conversational y compatibilidad con endpoints. La model card del cuantizador no aporta detalles sobre el ajuste fino original, la longitud de contexto efectiva ni los datos de entrenamiento, por lo que buena parte de las especificaciones del modelo base no estan confirmadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen2.5-7B-Instruct, un transformer denso de aproximadamente 7,6 mil millones de parametros. La model card de esta publicacion no documenta la arquitectura interna del ajuste fino, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto efectiva tras el ajuste, aunque el modelo original Qwen2.5-7B-Instruct soporta contextos largos (hasta 128K tokens en su configuracion estandar, dato no confirmado en esta ficha).

El trabajo de mradermacher consiste exclusivamente en la conversion y cuantizacion del modelo a GGUF mediante llama.cpp, con cuantizaciones estaticas (Q2_K a f16) y una version con cuantizacion ponderada/imatrix disponible en un repositorio separado (i1-GGUF). No hay innovaciones tecnicas adicionales documentadas en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat instructivo heredado de Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones en un unico turno o multi-turno (etiquetado como conversational).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen2.5-7B-Instruct, aunque no estan verificadas en esta publicacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base Qwen2.5 lo soporta, pero no se confirma en este ajuste fino).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub (language: en).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Ejecucion local en portatiles y equipos de escritorio: las cuantizaciones Q4_K_S (4,6 GB) y Q4_K_M (4,8 GB) permiten ejecutar el modelo en GPUs de consumo con 8 GB de VRAM o en CPU con 8-16 GB de RAM mediante llama.cpp u Ollama, ideal para prototipos y pruebas sin conexion.
- Asistente conversacional en ingles para entornos con requisitos de privacidad: al ejecutarse localmente, el modelo puede gestionar conversaciones multi-turno sin enviar datos a servicios externos, adecuado para entornos sanitarios, legales o industriales con datos sensibles.
- Integracion en aplicaciones de escritorio y moviles: el formato GGUF y las cuantizaciones de baja precision (Q2_K de 3,1 GB, Q3_K_S de 3,6 GB) permiten incrustar el modelo en aplicaciones nativas o en dispositivos con memoria limitada.
- Generacion de codigo en pipelines de desarrollo: aunque no se confirma tool calling en esta publicacion, el modelo base Qwen2.5-7B-Instruct es competente en generacion de codigo, por lo que puede usarse como asistente de autocompletado o revision en editores y scripts locales.
- Prototipado de agentes conversacionales: el modelo puede servir como base para experimentar con cadenas de razonamiento y llamadas a herramientas en entornos de investigacion, siempre que se valide el soporte real de function calling antes de produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion del mismo modelo, lo que permite medir el impacto de la precision en calidad, latencia y memoria para elegir el punto optimo en un despliegue concreto.
- Chatbot de atencion al cliente en ingles: para casos de uso con volumen moderado y requisitos de baja latencia, las cuantizaciones Q5_K_M (5,5 GB) o Q6_K (6,4 GB) ofrecen un equilibrio razonable entre calidad y recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q4_K_S ~4,6 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB. A estas cifras hay que sumar el overhead de contexto KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones Q4 a Q8; A100 o H100 solo si se necesita f16 o contextos muy largos.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas para Q4_K_M; en GPUs con 6 GB para Q3_K_M o IQ4_XS; en GPUs con 4 GB solo Q2_K o Q3_K_S con contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; tambien es posible cargar el modelo base en transformers con vLLM o TGI, pero no las cuantizaciones GGUF directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jessi-v0.1-qwen2.5-7b-instruct-GGUF | 7,6B | no disponible | Apache 2.0 | GGUF | Ajuste fino de Qwen2.5-7B-Instruct, solo ingles |
| Qwen2.5-7B-Instruct (GGUF de mradermacher) | 7,6B | 128K (segun Qwen) | Apache 2.0 | GGUF | Modelo original, multilingue, con tool calling documentado |
| Llama-3.1-8B-Instruct (GGUF) | 8B | 128K | Llama 3.1 Community | GGUF | Alternativa popular, licencia mas restrictiva |
| Mistral-7B-Instruct-v0.3 (GGUF) | 7,2B | 32K | Apache 2.0 | GGUF | Alternativa europea, multilingue |

La comparativa se basa en caracteristicas conocidas de los modelos base; no se dispone de datos de rendimiento especificos de jessi-v0.1 en benchmarks publicos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen2.5, hereda los sesgos del modelo base y de los datos de ajuste fino, que no se detallan.
- Riesgo de alucinacion: presente como en cualquier modelo de 7B; no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion de este ajuste fino.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo en ingles; el rendimiento en castellano no esta garantizado. La longitud de contexto efectiva tras el ajuste fino no esta confirmada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen2.5-7B-Instruct (tambien Apache 2.0) y los terminos del ajuste fino original.
- Caveats para produccion: el modelo tiene solo 56 descargas y 1 like en el Hub, lo que indica poca validacion comunitaria. No hay documentacion sobre el proceso de ajuste fino, datos de entrenamiento ni evaluaciones de calidad. Se recomienda validar el comportamiento en el caso de uso concreto antes de desplegarlo en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/jessi-v0.1-qwen2.5-7b-instruct-GGUF
- Modelo base: https://huggingface.co/neopolita/jessi-v0.1-qwen2.5-7b-instruct
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/jessi-v0.1-qwen2.5-7b-instruct-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#jessi-v0.1-qwen2.5-7b-instruct-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
