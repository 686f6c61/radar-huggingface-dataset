# IsValorum/Agnes-3.1-Pro-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

Agnes-3.1-Pro-VAL-APEX-NanoPlus-V3-GGUF es una cuantizacion GGUF del modelo multimodal Agnes-3.1-Pro, publicada por el usuario IsValorum dentro de su serie de cuantizaciones APEX. El modelo base, Agnes-AI/Agnes-3.1-Pro, es un modelo de arquitectura MoE con capacidad image-text-to-text, y esta variante NanoPlus ocupa 55,77 GiB en disco, lo que la situa como la segunda opcion mas pequena de la familia VAL-APEX (por detras de MicroPlus y PicoPlus).

El paquete incluye pesos cuantizados en formato GGUF para su uso con llama.cpp y un proyector multimodal (mmproj) para el procesamiento de imagenes. La cuantizacion emplea una combinacion de tecnicas (imatrix, precisiones mixtas por tensor como Q8_0, Q6_K y Q5_K) con el objetivo de preservar la calidad del modelo original reduciendo el espacio en disco y los requisitos de VRAM. El repositorio completo pesa 285,8 GB, lo que indica que contiene multiples variantes o archivos auxiliares ademas del GGUF principal.

Su relevancia radica en que permite ejecutar localmente un modelo multimodal de gran tamano en hardware de consumo o estaciones de trabajo con GPU de 48-64 GB de VRAM, algo que el modelo BF16 original (~321 GiB) no permite. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con componentes PLE y ngram; multimodal (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precisiones mixtas: Q8_0, Q6_K, Q5_K e imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Pro emplea una arquitectura MoE (Mixture of Experts) e incluye componentes identificados en los tags como PLE y ngram, ademas de soporte multimodal para entrada de imagen y texto (pipeline image-text-to-text). La cuantizacion NanoPlus combina precisiones por tensor: las proyecciones de atencion (attn_k) se mantienen en Q8_0, el tensor de salida (output.weight) en Q6_K y los embeddings de tokens (token_embd.weight) en Q5_K, segun el mapa de cuantizacion auditado incluido en la model card. El proceso se apoya en matrices de importancia (imatrix) para asignar bits de forma selectiva a los tensores mas sensibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas del modelo base como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes mediante el proyector mmproj incluido en el repositorio.
- Soporte de arquitectura MoE con componentes PLE y ngram.
- Ejecucion local con llama.cpp (CUDA, Vulkan y CPU) a traves de V-Agent.
- Integracion con el ecosistema de agentes V-Agent, que incluye siete servidores MCP para archivos, comandos, busqueda web, navegador autonomo y herramientas de escritorio.
- Capacidad de tool calling y flujos de agente multi-paso a traves de la aplicacion V-Agent (no se detalla si el modelo base lo soporta de forma nativa).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de documentos e imagenes en local: el modelo puede procesar capturas de pantalla, diagramas o figuras junto con texto gracias a su pipeline image-text-to-text y al proyector mmproj, sin enviar datos a servicios en la nube.
- Agente de escritorio autonomo: integrado en V-Agent, el modelo puede ejecutar flujos con acceso a archivos, comandos y navegador mediante los siete servidores MCP, apropiado para tareas de automatizacion en Windows.
- Asistente de programacion local: con los pesos GGUF ejecutables en llama.cpp y la verificacion de sintaxis y HTML de V-Agent, puede usarse en entornos sin conexion para revision de codigo y generacion de scripts.
- Procesamiento de imagenes medicas o industriales: la combinacion de vision y MoE permite clasificar y describir imagenes tecnicas en entornos con requisitos de privacidad, siempre que el hardware tenga VRAM suficiente (48-64 GB).
- Investigacion en modelos MoE cuantizados: el mapa de cuantizacion por tensor auditable permite analizar el impacto de precisiones mixtas (Q8_0 en atencion, Q6_K en salida) en modelos multimodales de gran escala.
- Despliegue en estaciones de trabajo con GPU de 64 GB: la variante NanoPlus de 55,77 GiB esta pensada para ejecutarse en tarjetas profesionales como A100 80GB o RTX A6000, ofreciendo inferencia local de un modelo que en BF16 (~321 GiB) requeriria multiples nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 55,77 GiB para los pesos principales en la variante NanoPlus; hay que sumar el proyector mmproj y el contexto de activacion.
- GPU recomendadas: A100 80GB, H100 80GB, RTX A6000 48GB (justa, puede requerir descarga parcial), multiples RTX 4090 24GB en configuracion tensor-parallel.
- No cabe en una GPU de consumo individual (24 GB); alternativas cuantizadas mas agresivas como MicroPlus (51,77 GiB) o PicoPlus (49,20 GiB) tampoco caben en 24 GB sin offloading.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent como frontend de escritorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agnes-3.1-Pro VAL-APEX NanoPlus-V3 (este) | 55,77 GiB | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Agnes-3.1-Pro VAL-APEX MiniPlus-V3 | 64,48 GiB | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Agnes-3.1-Pro VAL-APEX MicroPlus-V3 | 51,77 GiB | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Agnes-3.1-Pro VAL-APEX PicoPlus-V3 | 49,20 GiB | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Agnes-3.1-Pro BF16 (base original) | ~321,0 GiB | no disponible | Apache 2.0 | Hugging Face (BF16) |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- El riesgo de alucinacion no ha sido evaluado en la model card.
- La variante NanoPlus requiere al menos 56 GiB de VRAM para pesos, lo que la excluye de GPU de consumo y exige hardware profesional o multiples GPU.
- El repositorio completo pesa 285,8 GB, por lo que la descarga requiere almacenamiento significativo; se recomienda descargar solo los archivos GGUF compatibles.
- Existen variantes "Abliterated" en la familia; este repositorio no indica que el modelo base haya sido modificado en ese sentido, pero debe verificarse antes de su uso en produccion.
- Aunque la licencia es Apache 2.0, la cuantizacion ha sido realizada por un tercero (IsValorum) y no por el autor original; conviene revisar la model card del modelo base para condiciones adicionales.
- No hay datos de benchmarks ni de calidad de la cuantizacion frente al BF16 original.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Variante abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MiniPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MiniPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MicroPlus-V3-GGUF
- Variante PicoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-PicoPlus-V3-GGUF
- BF16 abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Pro-Abliterated-BF16-GGUF
- Repositorio V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
