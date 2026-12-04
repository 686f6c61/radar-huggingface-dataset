# HyperFX/Qwen3.8-27B-Heretic-GGUF

## Resumen

HyperFX/Qwen3.8-27B-Heretic-GGUF es una cuantizacion en formato GGUF del modelo HyperFX/Qwen3.8-27B-Heretic, un modelo de lenguaje de aproximadamente 26.900 millones de parametros construido sobre la arquitectura de la familia Qwen3.5 y etiquetado por el autor como vision-language-model. El repositorio lo publica el usuario HyperFX y la conversion a GGUF se ha realizado con las herramientas de Unsloth, lo que permite ejecutar el modelo en llama.cpp y en toda la cadena de herramientas compatible (llama-cli, llama-mtmd-cli, servidores compatibles con endpoints).

El interes practico de esta publicacion es que ofrece pesos ya cuantizados (BF16 para el proyector multimodal y Q8_0 para el modelo principal) de un modelo de casi 27.000 millones de parametros bajo licencia Apache 2.0, lo que simplifica el despliegue en entornos locales y en infraestructura propia sin depender de APIs externas. El nombre "Heretic" sugiere una variante afinada o modificada respecto a un modelo base de la familia Qwen, aunque la model card no documenta el proceso de entrenamiento ni los datos utilizados.

La informacion disponible es limitada: la model card se reduce a instrucciones de uso y a la lista de ficheros, sin detallar contexto, idiomas, benchmarks ni composicion del dataset. Esta ficha recoge lo que consta en la informacion proporcionada y marca explicitamente como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag qwen3_5); vision-language-model segun el autor |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (proyector multimodal mmproj) y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-cpp) |

## Arquitectura y entrenamiento

El modelo base es HyperFX/Qwen3.8-27B-Heretic, del que esta publicacion es una conversion a GGUF realizada con Unsloth. El tag qwen3_5 indica que se apoya en la arquitectura de la familia Qwen3.5, y el tag vision-language-model apunta a que incorpora un proyector multimodal (fichero mmproj en BF16), lo que permitiria entrada de imagenes ademas de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento extendido) ni detalles sobre el proceso de "Heretic" que da nombre al modelo. La unica informacion tecnica verificable es el recuento de parametros (26.895.998.464) y la disponibilidad de dos ficheros GGUF: uno con el proyector multimodal en BF16 y otro con el modelo principal en Q8_0.

## Capacidades

- Generacion de texto conversacional, segun el tag conversational y el ejemplo de uso con llama-cli.
- Procesamiento multimodal (imagenes) si se usa el fichero mmproj con llama-mtmd-cli, de acuerdo con el tag vision-language-model.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servidores con API compatible con OpenAI.
- Ejecucion local mediante llama.cpp y llama-cpp, con soporte de plantillas de chat via la opcion --jinja.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no documentadas en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Despliegue local de un asistente conversacional: con 26,9 B de parametros en Q8_0 y licencia Apache 2.0, el modelo puede ejecutarse en servidores propios mediante llama.cpp y ofrecer una API compatible con endpoints para integrarse en aplicaciones internas.
- Procesamiento de documentos con imagenes: gracias al proyector multimodal (mmproj en BF16) y a llama-mtmd-cli, puede emplearse para extraer informacion de capturas, formularios escaneados o diagramas en flujos de digitalizacion.
- Prototipado rapido en investigación: la disponibilidad de GGUF y las herramientas de Unsloth permiten a investigadores evaluar un modelo de ~27 B en hardware propio sin necesidad de convertir pesos ni montar infraestructura compleja.
- Servicio de chat autohospedado para equipos: al ser Apache 2.0 y compatible con endpoints, encaja en despliegues on-premise donde la confidencialidad de los datos impide usar APIs de terceros.
- Base para experimentos de cuantizacion y evaluacion: el repositorio incluye Q8_0 y BF16, lo que permite comparar calidad y consumo de memoria entre precisiones en una misma familia de pesos.
- Integracion en pipelines de llama.cpp: la invocacion con --jinja y la compatibilidad con llama-cli facilitan su inclusion en scripts y herramientas de linea de comandos para tareas por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 27-28 GB solo para los pesos (26,9 B a ~8 bits), mas overhead de contexto y del proyector multimodal; en la practica se recomienda contar con 32 GB o mas de memoria.
- VRAM estimada para BF16 (mmproj): el proyector multimodal en BF16 ocupa una fraccion adicional; el modelo principal en BF16 completo no se ofrece en este repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q8_0 con contexto amplio; en GPUs de consumo (RTX 4090 con 24 GB) el Q8_0 no cabe completo y requeriria offloading a CPU o cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), llama-cpp y servidores compatibles con endpoints; Ollama o vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HyperFX/Qwen3.8-27B-Heretic-GGUF | 26,9 B | no disponible | Apache 2.0 | GGUF (BF16 mmproj, Q8_0) | Vision-language segun el autor; conversion con Unsloth |
| HyperFX/Qwen3.8-27B-Heretic | 26,9 B | no disponible | Apache 2.0 | safetensors (modelo base) | Version original sin cuantizar |
| Alternativas de la familia Qwen3.5 de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de otros autores; los unicos datos verificables son los del propio modelo y su version base.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, el proceso de alineamiento ni el significado del sufijo "Heretic", lo que dificulta evaluar sesgos y comportamiento en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Longitud de contexto no disponible, lo que impide planificar cargas con documentos largos.
- El Q8_0 ocupa en torno a 27-28 GB de VRAM, por lo que no cabe en GPUs de consumo de 24 GB sin offloading.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial.
- El repositorio tiene un volumen de descargas bajo (439) y ningun "like", por lo que la validacion comunitaria es escasa.
- Solo se ofrecen dos ficheros (BF16 mmproj y Q8_0); no hay cuantizaciones menores (Q4_K_M, Q5_K_M) para hardware mas limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HyperFX/Qwen3.8-27B-Heretic-GGUF
- Modelo base: https://huggingface.co/HyperFX/Qwen3.8-27B-Heretic
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
