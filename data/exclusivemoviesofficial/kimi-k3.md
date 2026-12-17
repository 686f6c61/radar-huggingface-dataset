# ExclusiveMoviesOfficial/Kimi-K3

## Resumen

Kimi K3 es un modelo de lenguaje multimodal nativo publicado por Moonshot AI bajo la licencia Kimi K3. Segun la model card, se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104 000 millones de parametros activos por token, lo que lo convierte en el primer modelo abierto de clase 3T. El modelo se presenta como una version subida por el usuario `ExclusiveMoviesOfficial` en Hugging Face, con 432 descargas y 1 like en el momento de la consulta.

El modelo esta disenado para tareas de razonamiento de largo horizonte, programacion de gran alcance y trabajo de conocimiento agentico, con capacidades nativas de vision (texto, imagenes y video) y una ventana de contexto de 1 millon de tokens. Su arquitectura se basa en Kimi Delta Attention (KDA) y Attention Residuals (AttnRes), con un marco Stable LatentMoE que activa 16 de 896 expertos por token, lo que segun el autor supone una mejora de aproximadamente 2,5x en eficiencia de escalado respecto a Kimi K2.

La relevancia actual del modelo radica en su condicion de pesos abiertos de frontera: la model card indica que se liberan los pesos completos bajo la Kimi K3 License para investigacion, despliegue e innovacion. No obstante, el repositorio ocupa 1561,0 GB y los parametros no estan verificados, por lo que las cifras de tamano deben tomarse como declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Kimi Delta Attention (KDA) y Attention Residuals (AttnRes) |
| Parametros totales | 2,8T (declarado por el autor; no verificado) |
| Parametros activos | 104B (16 de 896 expertos por token) |
| Longitud de contexto | 1 000 000 tokens |
| Tipos de cuantizacion | 8-bit (tag `8-bit`); `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3-license (licencia propia, etiquetada como `other`) |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura declarados: 93 capas (1 capa densa), composicion de atencion 69 KDA + 24 Gated MLA, dimension oculta de atencion 7168, 96 cabezas de atencion, dimension Latent MoE 3584 y dimension oculta MoE por experto 3072.

## Arquitectura y entrenamiento

Kimi K3 emplea una arquitectura Mixture-of-Experts con 93 capas, de las cuales solo una es densa. La composicion de atencion combina 69 capas con Kimi Delta Attention (KDA) y 24 capas con Gated MLA (Multi-head Latent Attention), con una dimension oculta de atencion de 7168 y 96 cabezas. El bloque MoE utiliza un marco denominado Stable LatentMoE con 896 expertos, dimension latente de 3584 y dimension oculta por experto de 3072, activando 16 expertos por token. Segun la model card, esta configuracion aporta una mejora de aproximadamente 2,5x en eficiencia de escalado frente a Kimi K2.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se especifican innovaciones adicionales como decodificacion especulativa. La arquitectura multimodal nativa permite procesar texto, imagenes y video dentro del mismo modelo, y el pipeline declarado es `image-text-to-text`.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, orientado a tareas de ingenieria y trabajo de conocimiento.
- Programacion a gran escala: la model card menciona sesiones largas de ingenieria, navegacion de repositorios masivos y orquestacion de herramientas de terminal, incluyendo optimizacion de kernels de GPU, desarrollo de compiladores, desarrollo de videojuegos con vision en el bucle, CAD y diseno de chips.
- Trabajo de conocimiento agentico: investigacion profunda con visualizaciones interactivas, widgets y dashboards, diseno de movimiento y edicion de video.
- Multimodalidad nativa: comprension de texto, imagenes y video en el mismo modelo.
- Ventana de contexto de 1 millon de tokens, adecuada para documentos y repositorios extensos.
- Soporte de conversacion multi-turno (tag `conversational`).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada, aunque la model card describe orquestacion de herramientas de terminal.
- Capacidades multilingues: no disponible; no se listan idiomas soportados.

## Casos de uso

- Programacion de largo alcance en repositorios grandes: el modelo puede mantener sesiones de ingenieria prolongadas con contexto de 1 millon de tokens, lo que permite cargar repositorios completos y razonar sobre dependencias entre archivos en tareas de refactorizacion o depuracion.
- Orquestacion de agentes de terminal: la model card describe la capacidad de orquestar herramientas de terminal, por lo que encaja en pipelines agenticos que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Investigacion profunda con visualizaciones: su multimodalidad nativa y su contexto largo permiten generar informes con widgets, dashboards y graficos interactivos a partir de grandes volumenes de documentacion.
- Analisis de video y documentos extensos: al comprender video e imagenes dentro del mismo modelo, puede resumir grabaciones largas o extraer informacion de documentos escaneados junto con texto.
- Optimizacion de kernels de GPU y desarrollo de compiladores: la model card cita explicitamente estos escenarios, donde el razonamiento de largo horizonte y el contexto amplio son criticos para iterar sobre codigo de bajo nivel.
- Diseno asistido por ordenador (CAD) y diseno de chips: escenarios citados por el autor que combinan vision y razonamiento tecnico de largo alcance.
- Edicion de video y diseno de movimiento: la model card menciona estas capacidades como parte del trabajo de conocimiento agentico multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye el tag `eval-results`, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K u otras evaluaciones en la model card ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1561,0 GB y los parametros no estan verificados, por lo que no se puede inferir un requisito de VRAM fiable a partir de los datos proporcionados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; con 2,8T parametros declarados y un repositorio de 1561,0 GB, no es esperable que quepa en GPU de consumo, pero no hay datos verificados que lo confirmen.
- Opciones de despliegue: el modelo usa `transformers` con `custom_code` y `compressed-tensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3 | 2,8T (declarado, no verificado) | 104B | 1 000 000 tokens | kimi-k3-license | Pesos abiertos en Hugging Face |
| Kimi K2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona Kimi K2 como referencia de eficiencia de escalado (mejora de aproximadamente 2,5x), pero no se proporcionan especificaciones detalladas de K2 ni de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Los parametros declarados (2,8T totales, 104B activos) no estan verificados; el propio repositorio advierte que el recuento de parametros no es verificado.
- El repositorio ocupa 1561,0 GB, lo que implica requisitos de almacenamiento y despliegue muy elevados.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- La licencia es propia (`kimi-k3-license`, etiquetada como `other`); no se detallan en la informacion disponible las restricciones para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de un despliegue en produccion.
- No hay datos de benchmarks publicados en la informacion disponible, lo que impide validar las capacidades declaradas.
- No se detallan sesgos conocidos ni tasas de alucinacion.
- El modelo requiere `custom_code` y `compressed-tensors`, lo que puede limitar la compatibilidad con frameworks de inferencia estandar.
- El repositorio pertenece a un usuario (`ExclusiveMoviesOfficial`) distinto del autor original citado en la model card (Moonshot AI), por lo que conviene verificar la procedencia de los pesos antes de su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Kimi-K3
- Organizacion Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.com/blog/kimi-k3
- Informe tecnico completo: https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf
- Chat: https://www.kimi.com
- Pagina principal de Moonshot AI: https://www.moonshot.ai
- Twitter de Kimi: https://twitter.com/kimi_moonshot
- Discord de Kimi: https://discord.gg/TYU2fdJykW
- ModelScope de Moonshot AI: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
