# IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-Abliterated-GGUF

## Resumen

Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-Abliterated-GGUF es una cuantización GGUF de un modelo multimodal (pipeline `image-text-to-text`) derivado de Agnes-AI/Agnes-3.1-Flash, publicada por el usuario IsValorum dentro de su serie de cuantizaciones APEX. El repositorio agrupa variantes de precisión reducida generadas con `llama.cpp` e imatrix, con un mapa de tensores auditado que asigna precisión por capa (por ejemplo `Q6_K` en `output.weight` y `token_embd.weight`, `Q8_0` en las proyecciones de atención de determinadas capas) en lugar de aplicar un único tipo de cuantización homogéneo.

La etiqueta `abliterated` indica que el modelo base ha sido modificado para eliminar mecanismos de rechazo; el autor declara una "strength 2.75 — 0% refusals", una afirmación propia que no se acompaña de metodología ni de evaluación reproducible en la información disponible. El modelo base se describe en los tags como MoE con componentes adicionales (`ple`, `ngram`, `mtp`, `strata`), aunque no se publican el número de parámetros, el contexto ni los idiomas soportados.

Su relevancia es acotada: se trata de un artefacto de cuantización comunitario con 0 descargas y 0 likes en el momento de la consulta, orientado a ejecución local en `llama.cpp` y a su integración en V-Agent, la aplicación de escritorio del propio autor. Para evaluar el modelo subyacente conviene consultar el repositorio original Agnes-AI/Agnes-3.1-Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal, segun los tags de la model card (no se detalla la configuracion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion por tensores (Q6_K, Q8_0 en los tensores auditados), generada con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye componente `mmproj` para multimodal) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Agnes-AI/Agnes-3.1-Flash, que los metadatos describen como MoE (mixture of experts) con componentes adicionales identificados por los tags `ple`, `ngram`, `mtp` (posible decodificacion especulativa multi-token) y `strata`. No se proporcionan el numero de capas, dimensiones, ni el reparto de expertos.

Esta variante concreta no ha sido entrenada: es una cuantizacion del modelo base realizada por IsValorum con imatrix y ajuste de precision por grupo de tensores, auditada posteriormente sobre el GGUF fisico. El autor indica que el computo se ejecuta en clusters propios financiados de su bolsillo, sin detalles de dataset, tokens de entrenamiento, RLHF o DPO. Tampoco se documenta el procedimiento de abliteration (metodo, capas intervenidas o evaluacion) mas alla de la cifra declarada de strength 2.75 y 0% de rechazos.

## Capacidades

- Generacion de texto e inferencia multimodal de tipo `image-text-to-text` (entrada combinada de imagen y texto), segun el `pipeline_tag` y la presencia de `mmproj`.
- Capacidad de razonamiento y codigo: no detallada en la model card; depende del modelo base, del que no se publican evaluaciones.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ecosistema V-Agent del autor soporta flujos de agente con servidores MCP, pero la model card no acredita esas capacidades en el modelo.
- Multilingue: no disponible.
- Capacidades especiales declaradas: `mtp` (en la linea de decodificacion especulativa), `ngram`, `strata` y comportamiento abliterated (sin rechazos teoricos declarados).
- Ejecucion local via `llama.cpp` (CUDA, Vulkan y CPU) e integracion en V-Agent.

## Casos de uso

- Vision por computador en local sin salida a la nube: el checkpoint incluye `mmproj` y el `pipeline_tag` es `image-text-to-text`, por lo que puede procesar pares imagen-texto con `llama.cpp` en entornos de escritorio Windows, lo que resulta relevante cuando los datos no deben salir de la maquina.
- Prototipado de agentes de escritorio en V-Agent: el autor integra el modelo en su cliente con siete servidores MCP (ficheros, comandos, busqueda web DuckDuckGo, navegador autonomo, herramientas de escritorio, descargas y Hugging Face); el GGUF sirve como modelo local del flujo completo de agente.
- Analisis de documentos y capturas en un pipeline personal: uso de la rama multimodal para extraer texto de capturas o describir imagenes dentro de un flujo de gestion documental ejecutado con `llama.cpp`.
- Evaluacion de seguridad de cuantizaciones abliterated: escenarios de investigacion sobre robustez y alineacion en los que se necesita comparar un checkpoint abliterated frente al base MiniPlus publicado por el mismo autor.
- Automatizacion de informes tecnicos con interaccion por comandos: combinacion de herramientas de Shell y escritura de ficheros de los servidores MCP con el modelo local como generador, sin depender de API externas.
- Experimentacion investigadora en cuantizacion heterogenea: el mapa de tensores auditado (`tensor-map.tsv`) permite estudiar el impacto de preasignar `Q6_K`/`Q8_0` a ca... 
- Ejecucion en equipos sin GPU dedicada: las variantes del mismo autor (MicroPlus 11.78 GiB, PicoPlus 10.77 GiB) facilitan ejecutar un modelo multimodal en CPU o GPUs de consumo con baja VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay MMLU, HumanEval, GSM8K, MMMU ni evaluaciones de calidad frente al modelo base; la unica metrica aportada es la afirmacion del autor de "0% refusals" tras abliteration, sin metodologia ni arnes de evaluacion.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 110.7 GB, repartido entre varias cuantizaciones. Las cifras declaradas en la tabla familiar del autor son 17.08 GiB para MiniPlus, 13.74 GiB para NanoPlus, 11.78 GiB para MicroPlus y 10.77 GiB para PicoPlus, mas 78.0 GiB para el BF16 de origen. La cuantizacion a descargar no se identifica con precision en la informacion disponible.
- GPUs recomendadas: no se especifican modelos concretos. Por volumen de pesos, una RTX 4090 de 24 GB puede alojar MiniPlus; GPUs de 16 GB requieren MicroPlus o PicoPlus; A100/H100 permiten mas margen de contexto y paralelismo.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 y RTX 4080/4090 por 16-24 GB; con 12 GB solo las variantes de menor huella y KV cache reducido.
- Opciones de despliegue: `llama.cpp` (CUDA, Vulkan, CPU) dentro de V-Agent; el formato GGUF permite ademas vLLM, Ollama o TGI si soportan el tipo de MoE y el `mmproj` del modelo base. No hay datos de compatibilidad verificada con el resto de runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Huella (cuantizado) | Contexto | Licencia | Estado en HF |
|---|---|---|---|---|
| Agnes-3.1-Flash MiniPlus V3 Abliterated (este) | 17.08 GiB | no disponible | Apache 2.0 | 0 descargas, 0 likes |
| Agnes-3.1-Flash MiniPlus V3 (base, IsValorum) | 17.08 GiB | no disponible | Apache 2.0 | publicado |
| Agnes-3.1-Flash NanoPlus V3 Abliterated | 13.74 GiB | no disponible | Apache 2.0 | publicado |
| Agnes-3.1-Flash BF16 Abliterated | 78.0 GiB | no disponible | Apache 2.0 | publicado |
| Agnes-AI/Agnes-3.1-Flash (upstream) | 78.0 GiB (BF16) | no disponible | Apache 2.0 | publicado |

No hay datos de rendimiento que permitan comparar cualitativamente; la comparativa disponible se limita a huella en disco y licencia.

## Limitaciones y advertencias

- La abliteration elimina salvaguardas: el propio autor afirma 0% de rechazos, lo que implica que el modelo respondera a solicitudes que el base rechazaria. No debe exponerse sin filtros en produccion ni en servicios publicos.
- Sesgos: no evaluados ni documentados; el proceso de abliteration puede alterar el comportamiento mas alla de los rechazos.
- Riesgo de alucinacion: no se han medido tasas de alucinacion en texto ni en multimodalidad.
- Alcance del idioma y del contexto: los idiomas y la longitud de contexto no se declaran, por lo que no deben asumirse multiidioma ni ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse que el repo upstream y cualquier peso derivado mantengan la misma licencia y condiciones de atribucion.
- Calidad de la cuantizacion: sin evaluaciones contra el BF16 no se puede estimar la perdida de calidad, especialmente en un modelo MoE con precision heterogenea por capa.
- Madurez del artefacto: 0 descargas y 0 likes, publicado el mismo dia de la consulta; no hay evidencia de uso en comunidad ni validacion independiente.
- Multimodalidad y deployments: la presencia de `mmproj` no garantiza soporte funcional en todos los runtimes de `llama.cpp`, vLLM u Ollama; conviene verificar el cargador antes de disenar el pipeline.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base upstream: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- MiniPlus V3 base (no abliterated): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-GGUF
- NanoPlus V3 base: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-GGUF
- NanoPlus V3 abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- MicroPlus V3 base: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-GGUF
- MicroPlus V3 abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- PicoPlus V3 base: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-GGUF
- PicoPlus V3 abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- BF16 abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Flash-Abliterated-BF16-GGUF
- Mapa de tensores: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
- Cliente V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
