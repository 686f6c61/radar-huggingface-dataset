# goodmai/Qwen3.8-27B-GSQ-RCO-MLX

## Resumen

Qwen3.8-27B-GSQ-RCO-MLX es un checkpoint de generacion de texto publicado por el usuario goodmai en Hugging Face, distribuido en formato MLX y etiquetado como cuantizacion de 8 bits. El identificador sugiere que deriva de un modelo Qwen 3.8 de 27.000 millones de parametros, pero los metadatos del Hub registran 10.431.832.064 parametros de pesos completos y un repositorio de 10,4 GB, cifras coherentes con un modelo denso de aproximadamente 10.000 millones de parametros cuantizado a 8 bits, no con los 27B que indica el nombre. La model card no aclara esta discrepancia.

El modelo esta pensado para ejecutarse en Apple Silicon mediante MLX y la aplicacion Basalt (v0.11.0 y v0.23.0), que expone endpoints compatibles con OpenAI y Anthropic y soporte MCP. La model card apunta a un repositorio upstream, uqer1244/Qwen3.8-27B-GSQ-RCO-MLX, del que este seria una redistribucion o variante.

Su relevancia es limitada y de nicho: se trata de una publicacion con 141 descargas, 0 likes, sin licencia declarada, sin idiomas declarados y sin resultados de evaluacion. Es util unicamente como artefacto de inferencia local en macOS con Apple Silicon, no como referencia tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del tag qwen3_5 y del pipeline text-generation; no detallada en la model card) |
| Parametros totales | 10.431.832.064 (metadatos del Hub); el nombre del repo indica 27B, discrepancia no resuelta |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (tag del Hub); no se especifica el esquema exacto (GSQ-RCO segun el nombre) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en los metadatos del Hub; la model card remite a la licencia de cada repositorio de pesos |
| Formato de pesos | safetensors, libreria mlx; tamano del repo 10,4 GB |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna, el numero de capas, la dimension del modelo, el mecanismo de atencion ni la ventana de contexto efectiva. Los tags del Hub (qwen3_5) y el nombre del repositorio apuntan a una familia Qwen 3.x, pero la model card no confirma ni desmiente la base original, ni documenta el proceso de cuantizacion aplicado.

Tampoco se documentan datos de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. El sufijo GSQ-RCO del nombre sugiere un esquema de cuantizacion especifico del autor, pero no se describe en la model card. La unica informacion tecnica operativa es el comando de servicio `basalt serve --model goodmai/Qwen3.8-27B-GSQ-RCO-MLX --rest`, que levanta un servidor local compatible con las APIs de OpenAI y Anthropic y con MCP.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Inferencia local en Apple Silicon mediante MLX, sin dependencia de Python en el caso de Basalt.
- Exposicion de endpoints compatibles con OpenAI (`/v1/*`) y Anthropic (`/v1/messages`) a traves de Basalt.
- Soporte de MCP (Model Context Protocol) mediante `basalt serve --mcp`, lo que habilita integracion con herramientas y agentes que hablen ese protocolo.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling nativo o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el Hub no declara idiomas y la model card esta redactada en ruso e ingles.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede servirse con `basalt serve --rest` y consumirse desde clientes que hablen la API de OpenAI, sin salida de datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Integracion con agentes via MCP: al exponer `basalt serve --mcp`, el modelo puede conectarse a servidores MCP locales para tareas de automatizacion de escritorio o acceso a herramientas del sistema en Apple Silicon.
- Prototipado de aplicaciones de chat en Swift: al estar empaquetado para MLX y Basalt, encaja en proyectos nativos de macOS que necesiten un backend de generacion de texto embebido sin dependencias de Python.
- Evaluacion comparativa de esquemas de cuantizacion: el sufijo GSQ-RCO y la etiqueta 8-bit lo convierten en un artefacto candidato para medir el impacto de esa cuantizacion frente al modelo base, siempre que se localice el upstream.
- Servidor local compatible con Anthropic API: permite sustituir llamadas a la API de Anthropic por inferencia local en herramientas que ya usen el formato `/v1/messages`, util en pruebas de integracion sin coste de tokens.
- Experimentacion academica con modelos Qwen en hardware Apple: util como punto de partida para reproducir inferencia local en equipos con memoria unificada, dado el tamano de 10,4 GB del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 10,4 GB en pesos de 8 bits; en Apple Silicon se recomienda al menos 16 GB de memoria unificada para cargar el modelo con margen para el contexto y el runtime de MLX.
- GPU recomendadas: Apple Silicon exclusivamente (tags apple-silicon y mlx). No hay soporte documentado para CUDA, ROCm ni CPU generica.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o superior (M1/M2/M3/M4 en configuraciones con esa capacidad). No es ejecutable en GPUs NVIDIA de consumo con el stack documentado.
- Opciones de despliegue: Basalt v0.11.0 o v0.23.0 (`basalt serve --model ... --rest` o `--mcp`); tambien MLX directamente via la libreria `mlx` de Python. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion rigurosa. Como referencia estructural, el checkpoint comparte familia nominal con los modelos Qwen 3.x, pero no se dispone de sus especificaciones verificadas en esta ficha.

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre indica 27B pero los metadatos registran 10.431.832.064 parametros de pesos completos; conviene verificar el modelo real antes de usarlo en produccion.
- Licencia no declarada: los metadatos del Hub no incluyen licencia y la model card remite a la licencia del repositorio de pesos; el uso comercial queda sin garantia juridica hasta confirmarla con el autor.
- Sin idiomas declarados: no se puede asumir soporte multilingue ni calidad en castellano.
- Sin benchmarks ni evaluaciones: no hay evidencia publicada de calidad en razonamiento, codigo o matematicas.
- Riesgo de alucinacion: no cuantificado; al no haber evaluaciones ni documentacion de entrenamiento, no es posible acotar el comportamiento del modelo.
- Dependencia de plataforma: requiere Apple Silicon y MLX; no es portable a otros aceleradores con el stack documentado.
- Publicacion de bajo respaldo: 141 descargas y 0 likes, sin historial de mantenimiento ni discusion; el repositorio upstream citado (uqer1244/Qwen3.8-27B-GSQ-RCO-MLX) deberia verificarse antes de confiar en el artefacto.
- La model card contiene enlaces y comandos de terceros (Basalt, bas-alt.vercel.app); deben tratarse como referencia, no como instrucciones verificadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-GSQ-RCO-MLX
- Repositorio upstream citado: https://huggingface.co/uqer1244/Qwen3.8-27B-GSQ-RCO-MLX
- Lanzador Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-GSQ-RCO-MLX&role=chat
- Sitio de Basalt: https://bas-alt.vercel.app
- Indice de agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- Releases de Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Releases de Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Indice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
