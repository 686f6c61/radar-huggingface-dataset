# jakeatx/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jakeatx. Se trata de una version optimizada especificamente para tarjetas graficas de la serie RTX 30 (arquitectura Ampere) con 12 GB de VRAM, como la RTX 3060 12 GB, la RTX 3080 12 GB o la RTX 3080 Ti 12 GB. El modelo base es un transformer con arquitectura MoE (mixture of experts) de 35.896.231.808 parametros totales, con expertos enrutados y una tabla de embeddings N-gram por capa que el autor separa en un fichero externo.

La cuantizacion emplea formatos propios de llamAmpere (AI6.5NL, AmpInt+, SJ-KVaRN) que no cargan en llama.cpp estandar, lo que la hace dependiente de un runtime alternativo. El objetivo declarado es permitir ejecutar un modelo de 35.9B parametros con 262.144 tokens de contexto en una GPU de 12 GB, manteniendo los expertos enrutados en RAM del sistema y usando una cache automatica de expertos en VRAM.

Es relevante ahora porque demuestra una via practica para inferencia de modelos MoE grandes en hardware de consumo, a costa de un ecosistema de herramientas restringido y de una tabla de embeddings externa de hasta 21,76 GB que debe descargarse aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con expertos enrutados, shared experts y tabla de embeddings N-gram por capa |
| Parametros totales | 35.896.231.808 (35.9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) con el fichero de 12 GB; hasta 1M en tarjetas de 24 GB segun la model card |
| Tipos de cuantizacion | 3.5 bpw en el fichero principal; capas sensibles en AI6.5NL y AmpInt+ 5-bit; expertos MoE en AmpInt+ 3-bit; embeddings e hyper-connections en Q8_0; norms y gates en BF16; tabla N-gram externa en q8_0, q5_1 o iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. La model card de la cuantizacion indica que contiene 120 tensores de expertos MoE enrutados, expertos compartidos (shared experts), una cabeza de salida y una tabla de embeddings N-gram por capa de aproximadamente 20B de parametros en total. Esta tabla se distribuye como fichero separado (`qwen4_ple_q8_0.gguf`, `qwen4_ple_q5_1.gguf` o `qwen4_ple_iq4_nl.gguf`) y se comparte entre niveles de cuantizacion. El modelo incorpora ademas una cabeza MTP (multi-token prediction) integrada en la capa `blk.40.*`, actualizada en diciembre a la version Dec 7 de Qwen, que permite decodificacion especulativa sin fichero drafter separado.

La cuantizacion ATX aplica 6.5 bits (AI6.5NL) a atencion sensible, expertos compartidos y cabeza de salida, 5 bits (AmpInt+) a las capas correspondientes, 3 bits con ponderacion Hessiana (AmpInt+) a los 120 tensores de expertos enrutados y Q8_0 a embeddings e hyper-connections. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card menciona que la cabeza MTP usa una distribucion de muestreo ligeramente distinta al muestreo exacto (mode-biased drafting).

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (la model card recomienda temperature=1.0, top_p=0.95, top_k=20 para este modo).
- Procesamiento de imagen y video: el pipeline declarado es image-text-to-text y se ofrece un fichero `mmproj-Qwen4-35B-A3B-BF16.gguf` opcional para vision.
- Codigo y tareas agenticas: la evaluacion de calidad reportada incluye conjuntos de coding, agentic y RAG.
- Decodificacion especulativa mediante cabeza MTP integrada (modo de borrador integrado, sin fichero drafter adicional).
- Contexto largo de hasta 262.144 tokens en 12 GB de VRAM, con cache KV de 4 bits SJ-KVaRN.
- API compatible con OpenAI a traves de `llama-server` en `http://127.0.0.1:8080`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos en local: con 262.144 tokens de contexto, el modelo puede procesar contratos, informes o bases de codigo extensas en una sola pasada sobre una RTX 3060 12 GB, manteniendo los expertos en RAM y la cache KV en VRAM.
- Asistente de codigo en estacion de trabajo: la evaluacion de calidad incluye 16.200 tokens de coding, y el modelo puede integrarse en editores o pipelines locales mediante la API compatible con OpenAI de `llama-server`.
- Procesamiento de imagen y texto en local: con el fichero `mmproj` opcional, el modelo puede describir imagenes, extraer informacion de capturas o responder preguntas sobre documentos escaneados sin enviar datos a la nube.
- RAG sobre corpus privados: la evaluacion reportada incluye 16.200 tokens de RAG; el contexto de 256K permite insertar muchos fragmentos recuperados en una sola consulta, util para busqueda documental en entornos con requisitos de privacidad.
- Flujos agenticos de varios pasos: la model card evalua tareas agenticas y el modelo soporta contexto largo, lo que permite mantener historiales de acciones y observaciones extensos en un bucle de agente local.
- Prototipado e investigacion en hardware de consumo: investigadores sin acceso a A100/H100 pueden experimentar con un MoE de 35.9B en una GPU de 12 GB, a costa de instalar llamAmpere y gestionar la tabla N-gram externa.
- Despliegue en Windows o Linux de escritorio: el runtime ofrece binarios para ambos sistemas y el modelo cabe en tarjetas de 12 GB con escritorio activo (reservando aproximadamente 1 GB para el entorno grafico).

## Benchmarks y rendimiento

La model card incluye una tabla de divergencia KL frente a la referencia BF16, medida sobre 9 ejecuciones y 48.600 tokens puntuados (16.200 de coding, 16.200 agenticos y 16.200 de RAG), usando cache KV SJ-KVaRN de 4 bits en ambos lados. La tabla aparece truncada en la informacion proporcionada, por lo que solo se dispone de los datos de la tabla N-gram externa:

| Tabla N-gram | Tamano | Impacto de calidad frente a BF16 |
|---|---|---|
| q8_0 (por defecto) | 21,76 GB (20,27 GiB) | Coincide con BF16 hasta 2 cifras significativas en todos los niveles (dentro de 0,0003 KLD) |
| q5_1 (equilibrada) | 15,36 GB (14,31 GiB) | Ahorra unos 6,4 GB de disco; dentro de aproximadamente el 1 % (0,0002 KLD) de la tabla BF16 |
| iq4_nl (compacta) | 11,52 GB (10,73 GiB) | Ahorra unos 10,2 GB de disco; +0,0004 a +0,0008 KLD frente a la tabla BF16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: disenado para un limite de 11.264 MiB en tarjetas de 12 GB con escritorio activo (aproximadamente 1 GB reservado). Los pesos no-expertos ocupan unos 1,9 GiB, la cache KV de 256K en 4 bits SJ-KVaRN unos 1,3 GiB, y quedan aproximadamente 6,7 GB para la cache de expertos en VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 3080 12 GB y RTX 3080 Ti 12 GB (Ampere). En tarjetas de 24 GB la model card indica soporte de contexto completo en GPU hasta 1M.
- RAM del sistema: al menos el tamano del fichero del modelo (15,51 GB) libre, ademas del sistema operativo; los expertos enrutados residen en RAM.
- Almacenamiento: la tabla N-gram se transmite bajo demanda desde SSD NVMe por defecto; conviene disponer de al menos 11,52 GB adicionales para la version compacta o 21,76 GB para la de 8 bits.
- Consumer GPU: si, en las tarjetas Ampere de 12 GB citadas. No es compatible con llama.cpp estandar; requiere llamAmpere v0.8.1 o superior (v0.8.2.2+ recomendada para la cabeza MTP de Dec 7).
- Opciones de despliegue: `llama-server` de llamAmpere en Linux y Windows, con flags `--cpu-moe`, `--moe-cache auto`, `-fa on`, `-ctk sjkvarn4`, `-ctv sjkvarn4` y `--ple` para la tabla N-gram.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-12GB-3.5bpw | 35,9B totales | 262.144 (256K) | Apache 2.0 | GGUF para llamAmpere | Cuantizacion especifica para Ampere 12 GB; requiere runtime propio y tabla N-gram externa |
| Qwen4-35B-A3B (base) | 35,9B totales | no disponible | Apache 2.0 | safetensors (formato original) | Requiere hardware de mayor capacidad; sin cuantizacion de 3,5 bpw |
| Alternativas GGUF de llama.cpp para 12 GB | no disponible | no disponible | no disponible | GGUF estandar | No se dispone de datos concretos de modelos comparables en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con otras cuantizaciones o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime: los ficheros usan formatos de cuantizacion propios de llamAmpere y no cargan en llama.cpp estandar; es necesario instalar llamAmpere v0.8.1 o superior.
- Tabla N-gram externa obligatoria: sin el fichero `qwen4_ple_*` de 11,52 a 21,76 GB el modelo no funciona correctamente; hay que descargarlo aparte y pasarlo con `--ple`.
- Requisito de RAM: los expertos enrutados viven en RAM del sistema, por lo que se necesita al menos 15,51 GB libres ademas del sistema operativo; en maquinas con poca RAM el rendimiento se degrada.
- Calidad de cuantizacion: los expertos MoE estan en 3 bits con ponderacion Hessiana, lo que introduce divergencia frente a BF16 (cuantificada en KLD en la model card, aunque la tabla esta truncada en la informacion disponible).
- Muestreo de la cabeza MTP: el borrador integrado usa una distribucion de muestreo ligeramente distinta al muestreo exacto (mode-biased drafting), lo que puede afectar a la reproducibilidad.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada; se aplican los riesgos habituales de un modelo generativo de 35,9B.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime llamAmpere por separado.
- Ajuste de contexto: si el escritorio ocupa VRAM adicional, `--fit on` reduce automaticamente el contexto o hay que especificar uno menor (por ejemplo, `-c 131072`); en tarjetas sin pantalla conectada hay unos 500 MB mas de margen.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de ficheros complementarios (tabla N-gram y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
