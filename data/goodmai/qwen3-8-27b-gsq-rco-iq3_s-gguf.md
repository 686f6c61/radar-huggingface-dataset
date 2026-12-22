# goodmai/Qwen3.8-27B-GSQ-RCO-IQ3_S-GGUF

## Resumen

`goodmai/Qwen3.8-27B-GSQ-RCO-IQ3_S-GGUF` es una cuantizacion GGUF en formato IQ3_S del modelo base `Qwen/Qwen3.8-27B`, publicada por el usuario goodmai. El checkpoint ocupa 11,77 GB y esta pensado como material de evaluacion para los kernels Metal de cuantizacion nativa i-quant / GSQ-RCO del runtime Basalt (issue #408), orientado a Apple Silicon.

El modelo no es un entrenamiento nuevo: es una conversion de pesos del Qwen3.8-27B a 3 bits (IQ3_S) con matriz de importancia (imatrix) para reducir la perdida de calidad respecto a una cuantizacion uniforme. Los metadatos del Hub indican 26.895.998.464 parametros en los pesos completos del modelo base, lo que confirma que se trata de un modelo denso de aproximadamente 27.000 millones de parametros.

Su relevancia es practica: permite ejecutar un modelo de 27B en equipos Apple Silicon con memoria unificada moderada, a traves de Basalt (Swift 6.4 / MLX), que expone una API compatible con OpenAI (`/v1/*`), con Anthropic (`/v1/messages`) y con MCP. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 26.895.998.464 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (GGUF, 3 bits, generada con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (11,77 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.8-27B en los datos proporcionados: no se especifica si es un transformer denso, hibrido o MoE, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras.

La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion: el checkpoint se ha generado en formato IQ3_S (cuantizacion de 3 bits con calibracion mediante imatrix), lo que reduce el tamano a 11,77 GB frente a los pesos originales. El autor indica que este GGUF se usa para evaluar los kernels Metal de i-quant / GSQ-RCO en Basalt, un runtime nativo para Apple Silicon escrito en Swift 6.4 sobre MLX. El flujo de uso incluye una conversion posterior con `basalt models convert` hacia un formato nativo (`--out ./qwen38-gsq-native`), usando la plantilla `goodmai/Qwen3.8-27B-3bit-MLX-TextOnly`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecucion local en Apple Silicon mediante Basalt, sin dependencia de Python.
- Servidor local con API compatible con OpenAI (`/v1/*`) y con Anthropic (`/v1/messages`).
- Soporte de MCP (`basalt serve --mcp`) para integracion con agentes y herramientas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de kernels de cuantizacion en Apple Silicon: el checkpoint existe especificamente para medir el rendimiento y la calidad de los kernels Metal i-quant / GSQ-RCO de Basalt (issue #408), comparando la salida del GGUF IQ3_S con el modelo en mayor precision.
- Asistente conversacional local en macOS: con `basalt serve --model goodmai/Qwen3.8-27B-GSQ-RCO-IQ3_S-GGUF --rest` se levanta un servidor compatible con OpenAI que puede consumir cualquier cliente existente, sin salir del equipo ni enviar datos a la nube.
- Integracion con agentes mediante MCP: el flag `--mcp` permite exponer el modelo a clientes de Model Context Protocol, util para flujos de agentes locales que necesitan llamar a herramientas.
- Prototipado de aplicaciones con API Anthropic: al exponer `/v1/messages`, se pueden probar clientes escritos para la API de Anthropic contra un modelo local, util para desarrollo offline.
- Desarrollo de apps macOS nativas en Swift: al ejecutarse sobre Basalt (Swift 6.4 / MLX) sin Python, encaja en pipelines de aplicaciones de escritorio para macOS 27+ con inferencia embebida.
- Banco de pruebas de cuantizacion: comparar IQ3_S frente a otros niveles de cuantizacion del mismo modelo base para decidir el compromiso entre tamano (11,77 GB) y calidad en un hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF pesa 11,77 GB; en Apple Silicon se usa memoria unificada, por lo que se necesita al menos ese espacio mas el overhead del runtime y la cache KV (no cuantificada en los datos disponibles).
- GPU recomendadas: Apple Silicon (macOS 27+, Swift 6.4, MLX) segun la model card; no se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (el autor no especifica el minimo exacto).
- Opciones de despliegue: Basalt (runtime nativo, `basalt serve --rest` y `--mcp`), con conversion previa a formato nativo mediante `basalt models convert`. Al ser un GGUF estandar, otros runtimes GGUF podrian cargarlo, aunque la model card solo documenta Basalt.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa fiable con alternativas.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-GSQ-RCO-IQ3_S-GGUF | 26.895.998.464 (base) | no disponible | IQ3_S (GGUF, 11,77 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 26.895.998.464 | no disponible | pesos originales | Apache 2.0 (segun este repo) | Hugging Face |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion IQ3_S a 3 bits introduce perdida de calidad respecto a los pesos originales; no hay datos publicados de la degradacion medida.
- No se especifican los idiomas soportados; la model card esta redactada parcialmente en ruso e ingles, pero no confirma capacidades multilingues del modelo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en dominios concretos.
- La model card advierte de que cada repositorio de modelo tiene su propia licencia de pesos; en este caso se declara Apache 2.0, pero conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B antes de uso comercial.
- El checkpoint esta orientado a evaluacion de kernels en Apple Silicon; no se documenta su uso en produccion con otros backends.
- El repositorio tiene 0 likes y 1222 descargas, y fue creado el 2026-11-15: es un artefacto reciente y poco validado por la comunidad.
- No se indica la longitud de contexto efectiva tras la cuantizacion ni si se ha preservado la ventana completa del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-GSQ-RCO-IQ3_S-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio Basalt: https://github.com/goodmai/basalt
- Release Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Release Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/
- ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
