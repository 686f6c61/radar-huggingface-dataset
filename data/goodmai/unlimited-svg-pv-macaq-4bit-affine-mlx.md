# goodmai/Unlimited-SVG-PV-MACaQ-4bit-Affine-MLX

## Resumen

Unlimited-SVG-PV-MACaQ-4bit-Affine-MLX es un checkpoint cuantizado en formato MLX del modelo base `baidu/Unlimited-SVG`, publicado por el usuario `goodmai` y orientado a la ejecucion en Apple Silicon mediante el runtime Basalt. La cuantizacion aplicada es PV-MACaQ con 4 bits para expertos y capas densas, `group_size=64` y `hadamard_block=64`, con un SQNR medio de 21,72 dB sobre 117 modulos cuantizados y un tamano total de checkpoint de 2,54 GB.

El modelo base pertenece a la familia DeepSeek VL v2 segun el campo `model_type` declarado, lo que lo situa como un modelo multimodal de vision y lenguaje de gran tamano en su version original; este repositorio contiene exclusivamente los pesos cuantizados listos para inferencia local en macOS con biblioteca MLX. La relevancia del artefacto es practica: permite ejecutar sin GPU dedicada un modelo del que no existen distribuciones oficiales cuantizadas para Apple Silicon.

No se dispone de informacion publicada sobre idiomas, licencia de este checkpoint, pipeline ni recuento verificado de parametros; todos estos campos se reflejan como no disponibles en la tabla siguiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo deepseek_vl_v2 (modelo base `baidu/Unlimited-SVG`) con decodificacion especulativa PV-MACaQ |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos y capas densas, `group_size=64`, `hadamard_block=64`; SQNR medio de 21,72 dB sobre 117 modulos |
| Idiomas soportados | no disponible |
| Licencia | no disponible para este checkpoint; el repositorio advierte que cada modelo lleva la licencia de sus pesos |
| Formato de pesos | MLX safetensors (formato nativo de Apple MLX), repositorio de 2,5 GB |
| Biblioteca | mlx |
| Lanzamiento del repo | 11 de diciembre de 2026 (actualizado el 22 de diciembre de 2026) |
| Descargas | 72 |
| Me gusta | 0 |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: es un checkpoint derivado de `baidu/Unlimited-SVG` mediante la tecnica PV-MACaQ, que combina decodificacion especulativa basada en prediccion de vocabularios parciales (partial vocabularies) con una cuantizacion de 4 bits aplicada a los expertos y a las capas densas. Los hiperparametros declarados son `group_size=64` y `hadamard_block=64`, con un SQNR medio de 21,72 dB medido sobre 117 modulos cuantizados. El tag `deepseek_vl_v2` indica que la arquitectura subyacente sigue el diseno de DeepSeek VL v2, un transformer multimodal con proyeccion de tokens visuales al espacio del modelo de lenguaje.

No se ha publicado informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La cuantizacion deja el checkpoint en 2,54 GB, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada mediante MLX. El runtime Basalt (Swift 6.4 sobre MLX) es el unico cliente documentado en la model card y ofrece servidores compatibles con el protocolo OpenAI, Anthropic y MCP.

## Capacidades

- Generacion de texto en formato de chat o completado; el repositorio expone `basalt serve` con endpoint REST y compatible con OpenAI `/v1/*`.
- Compatibilidad con API de Anthropic (`/v1/messages`), util para clientes que integran los SDK de Anthropic.
- Soporte de MCP (`basalt serve --mcp`) para conectarlo como servidor de herramientas a agentes.
- Multimodalidad heredada del modelo base DeepSeek VL v2, aunque la model card no documenta tareas visuales concretas ni demos.
- Cuantizacion especulativa PV-MACaQ integrada: la carga se hace con MLX y decodificacion acelerada en Apple Silicon.
- No se documentan capacidades especificas de tool calling nativo, modo razonamiento, audio o generacion de imagenes.

## Casos de uso

- Asistente local en portatiles Mac: el checkpoint de 2,54 GB cabe en Apple Silicon de gama media (16 GB unificados) y permite ejecutar un asistente conversacional sin conexion a internet mediante `basalt serve`.
- Servidor compatible con OpenAI en redes locales: al exponer `/v1/*`, puede actuar como backend de aplicaciones que usan el SDK de OpenAI sin modificar codigo cliente, cambiando `base_url` al host local.
- Integracion con clientes Anthropic: gracias a `/v1/messages`, herramientas construidas sobre el SDK de Anthropic pueden apuntar a este servidor, util para pruebas sin coste de API.
- Agente con herramientas via MCP: el modo `--mcp` permite conectar el modelo a servidores MCP para automatizar tareas de fichero, busqueda o ejecucion controlada en local.
- Evaluacion comparativa de cuantizacion: investigar el impacto de PV-MACaQ 4 bits con SQNR de 21,72 dB frente al modelo base en tareas de generacion y percepcion visual.
- Prototipado multimodal en investigacion: analizar comportamiento de la arquitectura DeepSeek VL v2 cuantizada en Apple Silicon como alternativa a servidores remotos.
- Entorno offline con requisitos de privacidad: al ejecutarse completamente local, sirve para procesar documentos y prompts que no pueden salir de la maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el SQNR medio de cuantizacion (21,72 dB) sobre 117 modulos PV-MACaQ, que mide fidelidad respecto a los pesos originales, no rendimiento en tareas.

## Requisitos de hardware

- Memoria unificada: el repositorio pesa 2,5 GB, por lo que en Apple Silicon la inferencia del checkpoint cabe con margen en maquinas de 16 GB unificados (M1/M2/M3/M4 base). Con 8 GB el margen es muy ajustado y no se recomienda.
- Apple Silicon recomendado: chips M2/M3 Pro y Max con 18-36 GB o mas; cuanto mayor sea el ancho de banda de memoria, mayor throughput en la decodificacion especulativa PV-MACaQ.
- GPU dedicadas (NVIDIA/AMD): no soportadas directamente, ya que los pesos estan en formato MLX y la model card apunta a Basalt sobre MLX.
- Opciones de despliegue: Basalt v0.23.0 (`basalt serve --model ... --rest`) con servidor REST compatible OpenAI/Anthropic, y modo MCP. No se documenta vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; dependen del chip Apple Silicon, de la version de MLX y del tamaño del prompt.
- Modelo base alternativo: si se necesita ejecutar en GPU no Apple, seria necesario convertir desde el checkpoint original `baidu/Unlimited-SVG`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Unlimited-SVG-PV-MACaQ-4bit-Affine-MLX (este) | no disponible | no disponible | MLX safetensors / Basalt | no disponible | Cuantizacion 4 bits, 2,54 GB, solo Apple Silicon |
| baidu/Unlimited-SVG (modelo base) | no disponible | no disponible | safetensors / transformers | no disponible | Pesos originales en precision completa, orientado a GPU |
| Checkpoints MLX de DeepSeek VL v2 | no disponible | no disponible | MLX | no disponible | No se documentan en la informacion disponible |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de informacion: el SQNR medio de 21,72 dB frente al modelo base indica degradacion de calidad respecto a los pesos originales, especialmente en tareas sensibles.
- No se ha publicado informacion sobre idiomas soportados; no asumir buen rendimiento en castellano o en idiomas distintos del ingles sin evaluacion propia.
- La licencia del checkpoint no esta indicada en la model card; la pagina advierte de que cada repositorio lleva la licencia de sus pesos. Hay que revisar la licencia del modelo base `baidu/Unlimited-SVG` antes de cualquier uso comercial.
- No existen benchmarks publicados con los que justificar calidad frente a alternativas; cualquier uso en produccion requiere evaluacion previa del autor.
- El contador de descargas (72) y "me gusta" (0) son reducidos, lo que limita el respaldo de la comunidad.
- Requiere Apple Silicon y MLX; no es portable a GPU convencional sin conversion.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks ni evaluaciones publicadas, no se puede acotar el comportamiento en generacion abierta.
- Los campos de parametros, contexto y pipeline no estan disponibles, lo que impide dimensionar el modelo a priori a partir de los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Unlimited-SVG-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Runtime Basalt (v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Indice de agentes (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- Indice ModelScope (`goodmai/Basalt`): https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/
