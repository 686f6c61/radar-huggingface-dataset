# IsValorum/Inkling-2-Mini-Unbound-APEX-I-NanoPlus-V2.1-GGUF

## Resumen

Inkling-2-Mini-Unbound-APEX-I-NanoPlus-V2.1-GGUF es una cuantizacion GGUF del modelo base nokeepai/Inkling-2-Mini-Unbound, publicada por IsValorum dentro de su serie APEX de cuantizaciones quirurgicas. El modelo base emplea la arquitectura propietaria `inkling2_loop`, con un total de 26.070.385.152 parametros (aproximadamente 26.000 millones) y una pipeline declarada de image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen-texto. La cuantizacion se ha realizado desde precision BF16 con una iMatrix dedicada y protecciones en F32 para tensores sensibles (58 tensores observados), dando como resultado un unico fichero de aproximadamente 10,23 GiB.

El interes de esta ficha reside en que se trata de un modelo afinado para eliminar restricciones de rechazo (tags uncensored y abliterated) y empaquetado para inferencia local con llama.cpp. La autoria de la cuantizacion es independiente del autor del modelo base, y el autor declara haber usado clusters de computo en la nube financiados de su propio bolsillo. El repositorio acumula 696 descargas y ningun like en el momento de la consulta, y fue creado y actualizado el mismo dia (28 de noviembre de 2026), lo que indica una publicacion reciente y con poca validacion comunitaria.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene contrastar la licencia del modelo base por si impone condiciones adicionales. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer con componentes recurrentes; MoE segun tags) |
| Parametros totales | 26.070.385.152 (aprox. 26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla quirurgica: Q4_K, Q6_K, Q8_0 y F32 por tensor (fichero de 10,23 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura declarada es `inkling2_loop`, que por el nombre y por los tensores auditados en el mapa de cuantizacion incorpora componentes recurrentes: se observan tensores `attn_k_conv`, `attn_post_conv`, `attn_q_clip`, `attn_rel`, `attn_rel_bias`, `attn_rel_clip` y `output_res_query`, ademas de 24 bloques de atencion (`blk.0` a `blk.23`). Estos tensores sugieren un esquema hibrido con convoluciones en las proyecciones de clave, mecanismos de clip en query y relacion, y una ruta residual de salida, mas propio de un diseno hibrido transformer-recurrente que de un transformer clasico. Los tags del repositorio incluyen `moe`, lo que apunta a una mezcla de expertos, aunque no se especifica el numero de expertos ni los parametros activos por token.

El entrenamiento del modelo base no esta documentado en la informacion disponible: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: se parte de BF16, se aplica una iMatrix (`nokeepai_Inkling-2-Mini-Unbound-imatrix.gguf`) y se protegen en F32 tensores criticos como `attn_k_conv`, `attn_post_conv`, `attn_q_clip`, `attn_rel_bias`, `attn_rel_clip` y `output_res_query`, mientras que las proyecciones principales (`attn_q`, `attn_k`, `attn_output`, `attn_rel`, `token_embd`) se cuantizan a Q4_K y `output.weight` a Q6_K. Esta asignacion por tensor busca preservar la estabilidad numerica de las rutas recurrentes y de las convoluciones, que son las mas sensibles a la cuantizacion agresiva.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` y la pipeline declarada.
- Entrada multimodal imagen-texto (`image-text-to-text`), aunque no se detalla la resolucion ni el preprocesado de imagen.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la model card, pero plausible dado el tamano y el uso previsto en agentes.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: el autor promociona su cliente V-Agent con siete servidores MCP, lo que sugiere que el modelo se ha probado en flujos de agente, aunque no se documenta formalmente.
- Capacidades multilingues: no disponibles.
- Modo "uncensored" / "abliterated": el modelo base ha sido modificado para reducir rechazos, segun los tags.
- Compatibilidad con endpoints: tag `endpoints_compatible`, orientado a despliegue como API.

## Casos de uso

- Asistente conversacional local sin telemetria: el modelo cabe en un fichero de 10,23 GiB y puede ejecutarse con llama.cpp en una GPU de consumo, lo que permite desplegar un chatbot privado en una estacion de trabajo sin enviar datos a la nube.
- Procesamiento de documentos con imagen y texto: la pipeline image-text-to-text permite extraer informacion de capturas, formularios escaneados o diagramas acompanados de instrucciones textuales, integrado en un flujo de V-Agent con el servidor MCP de ficheros y documentos.
- Agente de escritorio con herramientas: combinado con V-Agent y sus servidores MCP (comandos, busqueda web DuckDuckGo, navegador autonomo, descargas HTTP), el modelo puede orquestar tareas de varios pasos en Windows 10/11 con aprobaciones por accion.
- Generacion de codigo en local para entornos con requisitos de confidencialidad: al ejecutarse en llama.cpp sobre hardware propio, permite autocompletado y explicacion de codigo sin exponer el repositorio a servicios externos.
- Investigacion sobre alineacion y abliteration: al ser una variante uncensored, sirve para estudiar como cambia el comportamiento del modelo base tras la eliminacion de rechazos, comparando respuestas con la version original.
- Prototipado rapido de pipelines multimodales: el formato GGUF y el soporte de llama.cpp permiten iterar sobre prompts y flujos imagen-texto sin montar infraestructura de servido compleja.
- Despliegue en estaciones con GPU de 12-16 GB: el tamano del fichero permite cargar el modelo completo en VRAM en GPUs como RTX 4070 Ti o RTX 4080, habilitando inferencia de baja latencia para uso individual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 10,23 GiB; se recomienda al menos 12 GB de VRAM para cargar el modelo completo con contexto moderado, y 16 GB para contextos largos o KV cache amplia.
- GPU recomendadas: RTX 4080, RTX 4090, RTX 4070 Ti Super, A100 y H100 para despliegues multiusuario; tambien es viable en RTX 3060 de 12 GB con contexto reducido.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; en GPUs de 8 GB requeriria offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (cliente del autor con motores llama.cpp, Strata/PolyStrata y Strata Rust), y cualquier frontend compatible con GGUF como LM Studio.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-APEX-I-NanoPlus-V2.1 | 26,07 B | no disponible | GGUF (10,23 GiB) | Apache 2.0 | Variante uncensored, multimodal |
| Inkling-2-Mini-Unbound-APEX-I-MiniPlus-V2.1 | no disponible | no disponible | GGUF (12,09 GiB) | Apache 2.0 | Misma familia, mayor huella y presumiblemente mayor precision |
| nokeepai/Inkling-2-Mini-Unbound (base) | 26,07 B | no disponible | BF16 | no disponible | Modelo original sin cuantizar ni abliteration |
| Alternativas de ~25-30 B en GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo es una variante abliterated/uncensored: puede generar contenido que el modelo base rechazaria, lo que exige filtros y politicas de uso en produccion.
- No hay benchmarks publicados, por lo que el rendimiento real frente al modelo base o a alternativas no esta validado.
- La licencia Apache 2.0 se declara en el repositorio de cuantizacion, pero debe verificarse la licencia del modelo base nokeepai/Inkling-2-Mini-Unbound antes de uso comercial.
- El repositorio tiene 0 likes y 696 descargas, con fecha de creacion y actualizacion el mismo dia: la validacion comunitaria es practicamente nula.
- La cuantizacion mezcla Q4_K, Q6_K, Q8_0 y F32; aunque las rutas recurrentes estan protegidas, las proyecciones principales en Q4_K pueden degradar ligeramente la calidad frente a BF16.
- No se documentan idiomas soportados, longitud de contexto ni datos de entrenamiento, lo que dificulta evaluar sesgos y cobertura linguistica.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por la falta de evaluaciones publicadas.
- La arquitectura `inkling2_loop` con componentes recurrentes puede no estar soportada por todas las versiones de llama.cpp; conviene usar builds recientes.
- El autor promociona su propio cliente V-Agent; el uso de otras herramientas no esta validado por el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Inkling-2-Mini-Unbound-APEX-I-NanoPlus-V2.1-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Variante MiniPlus: https://huggingface.co/IsValorum/Inkling-2-Mini-Unbound-APEX-I-MiniPlus-V2.1-GGUF
- Mapa de tensores: https://huggingface.co/IsValorum/Inkling-2-Mini-Unbound-APEX-I-NanoPlus-V2.1-GGUF/blob/main/tensor-map.tsv
- V-Agent (cliente del autor): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
