# ggufvault/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por OpenBMB, con 15.002 millones de parametros totales y una ventana de contexto de 524.288 tokens. Esta ficha cubre la version cuantizada en formato GGUF publicada por ggufvault, pensada para despliegue local con llama.cpp, Ollama, LM Studio y Jan, entre otros runtimes compatibles.

El modelo resuelve el problema de ejecutar un LLM de gran contexto en hardware de consumo o en el borde (edge), combinando una arquitectura dispersa con cuantizacion estatica K-Quant. La ficha incluye un unico archivo Q8_0 de 15,97 GB, lo que permite mantener una calidad practicamente indistinguible de BF16 a cambio de un requisito de memoria de aproximadamente 19,5 GB.

Es relevante ahora porque combina tres factores poco habituales en modelos abiertos: contexto largo (512K tokens), soporte nativo de tool calling mediante plantilla ChatML con bloque de herramientas, y licencia Apache 2.0 sin restricciones de uso comercial. Los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (`minicpm5_moe`), transformer con mixture of experts |
| Parametros totales | 15.002.556.640 (15,00 B) |
| Parametros activos | no disponible (A2.5B sugiere ~2,5 B activos, no confirmado en la informacion) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0 (incluido en este repo); Q6_K, Q5_K_M y Q4_K_M mencionados como metodos de conversion; IQ4_NL, IQ4_XS, IQ3_M, IQ2_M en el repo hermano i1-GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica K-Quant con imatrix) |

## Arquitectura y entrenamiento

El modelo base es openbmb/MiniCPM5-15B-A2.5B, un transformer con capas de mezcla de expertos (MoE) identificado en los metadatos como `MiniCPM5MoEForCausalLM`. La nomenclatura A2.5B indica un numero reducido de parametros activos por token frente a los 15 B totales, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo. La ventana de contexto alcanza los 524.288 tokens, lo que lo situa en la categoria de modelos de contexto largo.

El entrenamiento se apoya en un conjunto de datasets publicos de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605, lo que sugiere una mezcla de datos web filtrados, matematicas, codigo e instrucciones supervisadas. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion porcentual del dataset ni si se aplicaron fases de RLHF o DPO.

La version aqui descrita es una cuantizacion estatica K-Quant realizada con llama.cpp e imatrix, con Q8_0 como unica variante publicada en este repositorio. La cuantizacion Q8_0 preserva la precision casi intacta respecto a BF16 y es la opcion recomendada por el autor para maxima calidad en formato GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y respuesta a instrucciones en ingles y chino.
- Soporte nativo de tool calling / function calling mediante bloque `<tools>` en el system prompt y salida estructurada `<tool_call>`.
- Capacidad de contexto largo: hasta 524.288 tokens, adecuada para documentos extensos y conversaciones prolongadas.
- Orientado a despliegue on-device y edge AI segun los tags del repositorio.
- Compatible con endpoints OpenAI a traves de llama-server (`--jinja` para tool calling nativo).
- No se declaran capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 524.288 tokens, manteniendo coherencia en sesiones largas sin truncar el contexto.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o codigo fuente que superan los 100.000 tokens, aprovechando el contexto largo en una sola pasada.
- Agentes con tool calling: integracion en pipelines de agentes que necesitan invocar funciones externas (APIs, bases de datos, calculadoras) mediante el formato `<tool_call>` soportado de forma nativa.
- Asistente de programacion local: generacion y revision de codigo en entornos sin conexion, desplegado con Ollama o LM Studio sobre una GPU de consumo con 24 GB de VRAM.
- Procesamiento de codigo en CI/CD: uso como servidor OpenAI-compatible con llama-server para tareas de revision automatica, generacion de tests o documentacion en pipelines internos.
- Despliegue en el borde: aplicaciones de escritorio o dispositivos con recursos limitados que requieren un LLM local con licencia permisiva y sin dependencia de la nube.
- Investigacion en NLP multilingue (ingles-chino): experimentacion con modelos MoE de contexto largo en entornos academicos con hardware moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para Q8_0: aproximadamente 19,5 GB (archivo de 15,97 GB mas margen de 1-2 GB para cache KV).
- GPU recomendadas: tarjetas con 24 GB o mas de VRAM (RTX 3090, RTX 4090, A10G, L4, A100, H100). Con 24 GB cabe el Q8_0 completo con contexto moderado.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 (24 GB). En GPUs de 16 GB seria necesario recurrir a cuantizaciones menores del repo i1-GGUF o a offload hibrido a RAM del sistema.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante endpoint OpenAI-compatible. El autor menciona llama-swap para gestion multi-modelo.
- Configuracion recomendada por el autor: `-ngl 99` para offload completo a GPU y `-c 16384` o `-c 32768` segun memoria disponible; Flash Attention recomendado cuando este soportado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este) | 15,00 B (MoE, ~2,5 B activos) | 524.288 | Apache 2.0 | GGUF Q8_0 | Tool calling nativo, en/zh |
| Modelos MoE abiertos de ~15 B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |
| Alternativas densas de ~7-8 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos concretos de la misma categoria. Se recomienda consultar la model card del modelo base openbmb/MiniCPM5-15B-A2.5B para datos de rendimiento comparado.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion: como todo LLM generativo, puede producir informacion falsa con apariencia de veracidad, especialmente en contextos largos donde la atencion se diluye.
- Sesgos: no se documentan en la informacion disponible los sesgos conocidos del modelo base; los datasets web filtrados pueden introducir sesgos culturales y linguisticos.
- Contexto largo: aunque la ventana es de 524.288 tokens, el rendimiento efectivo en contextos muy largos puede degradarse; no se aportan datos de benchmarks de contexto largo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base y de los datasets subyacentes.
- Cuantizacion: Q8_0 introduce una perdida minima pero no nula respecto a BF16; para tareas de alta precision puede ser preferible el modelo base en BF16.
- Tool calling: requiere `--jinja` en llama-server para funcionar de forma nativa; sin esa flag el parseo de `<tool_call>` debe gestionarse manualmente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: la cuantizacion es reciente y no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q8_0 directo: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF/resolve/main/MiniCPM5-15B-A2.5B-Q8_0.gguf
