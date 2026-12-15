# drongoglenn/qwen3-4b-q4_k_m-gguf

## Resumen

`drongoglenn/qwen3-4b-q4_k_m-gguf` es una cuantización a 4 bits en formato GGUF del modelo Qwen3-4B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. El repositorio no entrena ni modifica el modelo: redistribuye el archivo exacto que Ollama sirve como `qwen3:4b`, sin cambios, empaquetado para su uso con llama.cpp y otras herramientas compatibles con GGUF.

Qwen3-4B es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4,02 mil millones) con licencia Apache 2.0, orientado a generación de texto, razonamiento y conversación. Esta versión Q4_K_M reduce el peso a unos 2,5 GB, lo que permite ejecutar el modelo en GPU de consumo y en CPU con memoria RAM moderada.

Su relevancia práctica es de infraestructura más que de investigación: ofrece un artefacto reproducible (con hash SHA-256 documentado) para desplegar Qwen3-4B en local con llama.cpp, Ollama o servidores compatibles con la API de OpenAI. El autor mantiene esta copia concreta porque sus mediciones se realizaron con ella, y señala que el Q4_K_M oficial de Qwen difiere ligeramente (224 bytes más pequeño).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (4 bits, metodo k-quants de llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `qwen3-4b-q4_k_m.gguf`, 2.497.280.480 bytes) |

Datos adicionales del repositorio: tamano del repo 2,5 GB, SHA-256 del archivo `3e4cb14174460404e7a233e531675303b2fbf7749c02f91864fe311ab6344e4f`, pipeline `text-generation`, tags `gguf`, `qwen3`, `llama.cpp`, `q4_k_m`, `endpoints_compatible`, `conversational`.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B, un transformer denso de la familia Qwen3. Esta ficha describe una cuantizacion, no un entrenamiento nuevo: no se ha realizado ningun ajuste fino ni cambio en los pesos mas alla de la cuantizacion a 4 bits con el esquema Q4_K_M de llama.cpp, que aplica cuantizacion de bloque con escalas y minimos por grupo para preservar la calidad relativa a Q4_0.

La model card del repositorio no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) del modelo base. Tampoco documenta innovaciones tecnicas especificas de la arquitectura. Para esos detalles debe consultarse la model card oficial de Qwen/Qwen3-4B, referenciada en el README.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`, `endpoints_compatible`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-4B.
- El modelo base Qwen3 incorpora modo de razonamiento con etiquetas think; la model card de esta cuantizacion no detalla como se activa o desactiva en llama.cpp.
- Compatibilidad con llama.cpp y, por extension, con Ollama (el archivo es identico al que sirve `qwen3:4b`).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (los idiomas no estan listados en el repositorio).

## Casos de uso

- Despliegue local en estacion de trabajo: cargar el GGUF con llama.cpp u Ollama para tener un asistente conversacional de ~4 B en una sola GPU de consumo o en CPU, sin depender de APIs externas.
- Prototipado de aplicaciones con API compatible con OpenAI: el tag `endpoints_compatible` permite apuntar clientes existentes a un servidor local (por ejemplo `llama-server`) y validar prompts y flujos antes de migrar a un modelo mayor.
- Reproducibilidad de mediciones: al estar documentado el SHA-256 y ser el archivo exacto de Ollama `qwen3:4b`, sirve para replicar benchmarks de latencia, throughput o calidad con un artefacto fijo.
- Generacion de texto y resumenes en entornos con recursos limitados: con 2,5 GB de pesos, el modelo cabe en portatiles con 8-16 GB de RAM y puede ejecutarse en CPU con cuantizacion Q4_K_M.
- Educacion y experimentacion: permite estudiar el efecto de la cuantizacion Q4_K_M comparando este archivo con el Q4_K_M oficial de Qwen (224 bytes de diferencia) o con cuantizaciones de mayor precision.
- Integracion en pipelines de texto por lotes: generacion de borradores, clasificacion o extraccion de informacion en procesos offline donde no se requiere un modelo de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el tamano del archivo, el SHA-256 y la procedencia del GGUF; no incluye metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M, segun el tamano de la ventana de contexto y el overhead de la cache KV. El archivo de pesos ocupa 2.497.280.480 bytes.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el modelo cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares. En GPU de gama alta el modelo queda limitado por memoria de ancho de banda, no por capacidad.
- GPU de consumo: si, cabe en practicamente cualquier GPU consumer con 4 GB o mas; tambien puede ejecutarse en CPU con 8 GB de RAM o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (el archivo es el mismo que `qwen3:4b`), y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| drongoglenn/qwen3-4b-q4_k_m-gguf | 4,02 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Copia exacta del archivo de Ollama `qwen3:4b` |
| Qwen/Qwen3-4B-GGUF | 4,02 B | no disponible | GGUF (Q4_K_M oficial) | Apache 2.0 | Q4_K_M oficial de Qwen, 224 bytes mas pequeno |
| Qwen/Qwen3-4B | 4,02 B | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar, para vLLM/TGI o cuantizacion propia |

La comparativa se limita a variantes del mismo modelo base, porque la informacion disponible no incluye datos de rendimiento ni de contexto que permitan comparar con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Es una cuantizacion a 4 bits: introduce perdida de precision respecto al modelo en BF16/FP16, con posible degradacion en tareas sensibles a precision numerica.
- No hay resultados de benchmarks publicados para esta cuantizacion concreta; el rendimiento real debe validarse en el caso de uso previsto.
- Riesgo de alucinacion inherente a un modelo de ~4 B; no se documentan mitigaciones en el repositorio.
- No se especifican idiomas soportados ni longitud de contexto en la informacion del repositorio; deben consultarse en la model card de Qwen/Qwen3-4B.
- Licencia Apache 2.0: permite uso comercial y redistribucion con atribucion y aviso de licencia; el repositorio incluye el archivo LICENSE.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay comunidad ni soporte asociado.
- La diferencia de 224 bytes respecto al Q4_K_M oficial de Qwen sugiere metadatos o empaquetado distinto; conviene verificar el hash si se requiere trazabilidad exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/drongoglenn/qwen3-4b-q4_k_m-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama (libreria qwen3): https://ollama.com/library/qwen3
