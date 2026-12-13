# ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF

## Resumen

Qwen3-4B-Instruct-2507-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen3-4B-Instruct-2507, publicada por el repositorio comunitario ggufvault. El modelo base lo desarrolla el equipo Qwen de Alibaba y es un transformer causal de 4.022 millones de parametros (4,02B) con una ventana de contexto maxima declarada de 262.144 tokens. Esta version concreta no es un modelo nuevo, sino un empaquetado optimizado para inferencia local con llama.cpp y derivados (Ollama, LM Studio, Jan, KoboldCpp).

La particularidad de este repositorio es el uso de cuantizacion ponderada por matriz de importancia (imatrix), que mejora la precision por bit en el rango inferior a 4,5 bits por peso (bpw). Ofrece tres variantes IQ: IQ4_NL (2,49 GB, ~4,50 bpw), IQ4_XS (2,38 GB, ~4,25 bpw) e IQ3_M (2,06 GB, ~3,66 bpw). El autor recomienda IQ4_XS como equilibrio entre calidad, velocidad y consumo de memoria.

Es relevante para desarrolladores que necesitan desplegar un modelo conversacional de ~4B en hardware de consumo, con licencia Apache 2.0 y sin dependencia de servicios en la nube. El formato ChatML y la compatibilidad con endpoints OpenAI facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (maximo declarado en la model card) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | no disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal denso de la familia Qwen3, con 4,02B de parametros y una ventana de contexto extendida hasta 262.144 tokens. La model card del repositorio cuantizado no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base original, que no se incluye en la informacion proporcionada.

La innovacion tecnica de este repositorio reside en el proceso de cuantizacion: se emplea una matriz de importancia (imatrix) para ponderar la perdida de precision durante la conversion a GGUF, de modo que las variantes IQ de 3 y 4 bits conservan mas calidad que los K-quants estaticos de tamano equivalente. Segun la model card, IQ4_NL supera a Q4_K_S con un tamano similar, e IQ3_M supera a Q3_K_M gracias a la calibracion por importancia. El prompt usa formato ChatML con etiquetas `im_start` e `im_end`.

## Capacidades

- Generacion de texto conversacional multi-turno en formato ChatML.
- Razonamiento y respuesta a instrucciones (variante Instruct del modelo base).
- Generacion de codigo y matematicas (heredado del modelo base Qwen3; no se aportan benchmarks especificos en la informacion disponible).
- Compatibilidad con endpoints OpenAI mediante `llama-server`, lo que habilita tool calling si el cliente lo implementa en la capa de aplicacion.
- Despliegue local en CPU, GPU (CUDA, Metal, Vulkan) y configuraciones hibridas con offload parcial.
- Capacidades multilingues: no detalladas en la model card de este repositorio.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con contexto largo (hasta 262.144 tokens declarados) en equipos de sobremesa con GPU de 4-8 GB, usando IQ4_XS (2,38 GB) y dejando margen para la cache KV.
- Generacion de codigo en entornos sin conexion: integrable en editores o CLIs mediante `llama-server` con API compatible OpenAI, adecuado para autocompletado y explicacion de fragmentos en maquinas de desarrollo con una RTX 3060 o superior.
- Prototipado rapido de agentes: al exponer una API compatible con OpenAI, se puede conectar a frameworks de agentes que implementen tool calling en el cliente, usando el modelo como motor de razonamiento de bajo coste.
- Procesamiento de documentos largos: con ventana de 262.144 tokens y cuantizacion IQ4_XS, es viable resumir o extraer informacion de contratos, informes o transcripciones extensas en hardware de consumo, aunque la cache KV crece con el contexto.
- Educacion y tutoria automatizada: despliegue en un portatil con Ollama (`ollama run hf.co/ggufvault/...:IQ4_XS`) para generar explicaciones y ejercicios sin enviar datos a terceros.
- Clasificacion y etiquetado de texto por lotes: ejecucion en CPU con IQ3_M (2,06 GB, ~2,7 GB de RAM) para tareas de extraccion de entidades o categorizacion en servidores sin GPU.
- Chatbot de atencion al cliente en entornos con requisitos de privacidad: al ejecutarse on-premise con licencia Apache 2.0, permite desplegar un asistente sin coste de API y sin salida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparaciones cualitativas entre cuantizaciones (por ejemplo, IQ4_NL supera a Q4_K_S e IQ3_M supera a Q3_K_M), sin cifras de MMLU, HumanEval, GSM8K ni otras metricas.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: IQ4_NL ~3,1 GB, IQ4_XS ~3,0 GB, IQ3_M ~2,7 GB (incluye margen para cache KV segun el autor).
- Regla practica del autor: elegir la cuantizacion cuyo tamano de fichero mas 1-2 GB de cache KV quepa en la VRAM de la GPU (offload total) o en VRAM + RAM del sistema (offload hibrido).
- GPU consumer compatibles: cualquier GPU con 4 GB o mas de VRAM puede ejecutar IQ4_XS con offload total; una RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) permiten contextos mas largos y mayor velocidad.
- GPU de datacenter (A100, H100): sobredimensionadas para 4B, utiles solo para servir muchas peticiones concurrentes o contextos muy largos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. Las variantes IQ son algo mas lentas en CPU pura que los K-quants, segun la model card, pero rinden mejor en cuBLAS (NVIDIA), rocBLAS (AMD) y Metal (Apple).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-i1-GGUF (este) | 4,02B | 262.144 | Apache 2.0 | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Cuantizacion imatrix, orientada a <4,5 bpw |
| Qwen3-4B-Instruct-2507-GGUF (K-quants) | 4,02B | 262.144 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base, cuantizacion estatica; mas rapido en CPU pura |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | 262.144 | Apache 2.0 | safetensors | Referencia de maxima calidad; requiere mas VRAM (fp16/bf16) |

No se dispone de datos de benchmarks para comparar el rendimiento numerico con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision; las variantes IQ3_M e IQ4_XS degradan mas la calidad que Q5_K_M o Q6_K, especialmente en tareas de razonamiento o codigo complejo.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; se recomienda consultar la model card del modelo base Qwen3-4B-Instruct-2507 antes de produccion.
- La lista de idiomas soportados no esta disponible en este repositorio; el rendimiento multilingue debe validarse empiricamente.
- El contexto maximo de 262.144 tokens es el declarado para el modelo base; en la practica, la cache KV crece con el contexto y puede exceder la VRAM disponible, obligando a reducir `-c` (por ejemplo, 16.384 o 32.768 tokens en GPUs consumer).
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda revisar la model card del modelo base antes de despliegues downstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni validacion externa de las cuantizaciones.
- Las variantes IQ son mas lentas en inferencia pura por CPU que los K-quants; en entornos sin GPU puede ser preferible Q4_K_M del repositorio hermano.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio hermano con K-quants estaticos: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Motor de cuantizacion llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de funcionalidades de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizaciones GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
