# IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF es una cuantizacion GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario IsValorum dentro de su serie APEX. Se trata de una variante "abliterated" (con las direcciones de rechazo suprimidas) y "uncensored", orientada a ejecucion local mediante llama.cpp y a flujos conversacionales de tipo image-text-to-text.

El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,85 mil millones) y una arquitectura de transformers con 52 bloques de atencion, segun el mapa de tensores auditado del GGUF. La variante MicroPlus ocupa 9,91 GiB en disco, lo que permite desplegarla en GPU de consumo con cuantizacion agresiva por tensores (Q4_K en embeddings y proyecciones de gate, Q8_0 en proyecciones de atencion y Q6_K en la capa de salida).

Su relevancia radica en que ofrece una via practica de ejecutar un modelo de ~28B multimodal en hardware modesto, con un esquema de cuantizacion por capas documentado y auditable, y con la posibilidad de integrarlo en el agente de escritorio V-Agent del mismo autor. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 52 bloques de atencion (segun mapa de tensores del GGUF); detalles completos del modelo base no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla por tensores: Q4_K, Q6_K, Q8_0 (variante MicroPlus, 9,91 GiB); la familia incluye tambien MiniPlus (13,66 GiB), NanoPlus (11,39 GiB) y PicoPlus (9,17 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 27,85B de parametros con al menos 52 bloques de atencion, segun el mapa de tensores auditado del GGUF. La cuantizacion MicroPlus aplica precision diferenciada por tipo de tensor: `token_embd.weight` y las proyecciones `attn_gate.weight` de los 52 bloques en Q4_K; `attn_k.weight` y `attn_output.weight` en Q8_0; y `output.weight` en Q6_K. Este esquema busca preservar la calidad de las proyecciones de atencion y de la capa de salida mientras reduce el peso de embeddings y gates.

La variante es "abliterated", es decir, se ha modificado el modelo para suprimir las direcciones de rechazo en el espacio de activaciones, lo que elimina total o parcialmente los mecanismos de negativa del modelo base. El autor tambien etiqueta el modelo con "atomic-chat-lora", lo que sugiere la aplicacion de un LoRA de chat, aunque no se proporcionan detalles sobre el dataset, el numero de tokens de entrenamiento ni si hubo RLHF o DPO. No hay informacion disponible sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Procesamiento de entradas de imagen y texto, segun el pipeline declarado `image-text-to-text`.
- Modo "uncensored": el proceso de abliteration reduce las negativas del modelo base, lo que amplia el rango de respuestas generadas.
- Integracion con llama.cpp mediante GGUF y con el agente de escritorio V-Agent del autor.
- Soporte de agentes y herramientas a traves de V-Agent, que integra siete servidores MCP (ficheros y documentos, comandos, busqueda web DuckDuckGo, navegador autonomo, herramientas de escritorio, descargas HTTP y Hugging Face). Esta capacidad corresponde al entorno de ejecucion, no se documenta como capacidad nativa del modelo.
- Capacidades multilingues: no disponible.
- Razonamiento, codigo, matematicas y tool calling nativo: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: el modelo puede ejecutarse con llama.cpp en GPU de consumo gracias a su huella de 9,91 GiB en la variante MicroPlus, lo que permite mantener conversaciones multi-turno sin depender de APIs externas.
- Agente de escritorio con herramientas: integrado en V-Agent, el modelo puede orquestar los siete servidores MCP del entorno (lectura de ficheros, ejecucion de comandos, busqueda web, navegador autonomo) para tareas de automatizacion en Windows 10/11.
- Procesamiento de documentos con imagen: al declarar el pipeline `image-text-to-text`, el modelo es adecuado para extraer y resumir informacion de capturas, diagramas o documentos escaneados en flujos locales.
- Generacion de contenido sin restricciones editoriales: la variante abliterated resulta util en escenarios de escritura creativa o investigacion donde las negativas del modelo base interfieren con el flujo de trabajo, siempre que se asuma la responsabilidad del contenido generado.
- Prototipado de pipelines de vision-lenguaje en local: investigadores que necesiten evaluar un modelo de ~28B multimodal sin coste de API pueden usar esta cuantizacion como banco de pruebas reproducible con verificacion SHA-256 de descargas.
- Despliegue en entornos con requisitos de privacidad: la inferencia local con llama.cpp y la ausencia de telemetria en V-Agent permiten usar el modelo en entornos donde los datos no pueden salir de la maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-12 GiB para la variante MicroPlus (9,91 GiB de pesos) con contexto moderado; la variante MiniPlus requiere unos 14-16 GiB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para MicroPlus con contexto amplio; GPUs de 12 GB como RTX 3060 12GB o RTX 4070 pueden ejecutar MicroPlus o PicoPlus con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores para las variantes PicoPlus (9,17 GiB) y MicroPlus (9,91 GiB).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (agente de escritorio con cuatro motores locales: llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B VAL-APEX MicroPlus Abliterated (este) | ~27,85B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B VAL-APEX MiniPlus Abliterated | ~27,85B | no disponible | Apache 2.0 | GGUF, 13,66 GiB |
| Muse-Glimmer-1.5-30B VAL-APEX PicoPlus Abliterated | ~27,85B | no disponible | Apache 2.0 | GGUF, 9,17 GiB |
| Muse-Glimmer-1.5-30B VAL-APEX MicroPlus (base, sin abliterar) | ~27,85B | no disponible | Apache 2.0 | GGUF, 9,91 GiB |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otros autores.

## Limitaciones y advertencias

- La abliteration suprime los mecanismos de rechazo del modelo base, lo que puede aumentar la probabilidad de respuestas inapropiadas o daninas; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de ~28B cuantizado a Q4_K/Q8_0, puede degradar su precision respecto al modelo base en tareas de razonamiento.
- La cuantizacion agresiva (Q4_K en embeddings y gates) puede introducir perdidas de calidad frente al modelo base en tareas sensibles.
- No se documentan sesgos conocidos ni idiomas soportados; la ausencia de datos multilingues impide garantizar un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de un tercero (meta-models/Muse-Glimmer-1.5-30B) y no se detallan las condiciones de su licencia original.
- El repositorio tiene 0 descargas y 1 like, y fue creado recientemente (19 de diciembre de 2026); no hay evidencia de validacion por parte de la comunidad.
- El modelo se distribuye unicamente en GGUF para llama.cpp; no hay pesos en safetensors ni soporte documentado para vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante MiniPlus base: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus base: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus base: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-GGUF
- Variante PicoPlus base: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF
- Variante PicoPlus abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Mapa de tensores completo: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
- V-Agent (agente de escritorio): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
