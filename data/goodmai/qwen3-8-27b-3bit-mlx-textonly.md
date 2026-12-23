# goodmai/Qwen3.8-27B-3bit-MLX-TextOnly

## Resumen

Qwen3.8-27B-3bit-MLX-TextOnly es una cuantizacion de 3 bits en formato MLX del modelo base Qwen/Qwen3.8-27B, publicada por el usuario goodmai a partir de una conversion previa de lukaskremla. El proceso elimina la torre de vision del modelo original y conserva unicamente las capacidades de texto a texto, lo que reduce el tamano del repositorio a 11,8 GB en safetensors. Esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm (version 0.31.2 usada en la conversion) y el runtime Basalt.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27.000 millones de parametros en equipos con memoria unificada de gama alta (Mac con Apple Silicon) gracias a la cuantizacion weight-only affine de 3 bits con group-size 64 y cuantizacion RTN (round-to-nearest). Al ser una cuantizacion derivada, hereda del modelo base las capacidades declaradas en sus etiquetas: conversacion, razonamiento, uso de herramientas, contexto largo y multilingue, aunque la model card no aporta detalles cuantitativos sobre arquitectura, ventana de contexto ni idiomas concretos.

El modelo se distribuye bajo licencia Apache 2.0 y su uso principal es la inferencia local de texto en macOS con chips de la serie M de Apple, sin dependencia de Python si se utiliza Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; etiqueta qwen3_5) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el nombre indica 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta long-context, sin cifra) |
| Tipos de cuantizacion | 3 bits, weight-only, affine, RTN, group-size 64 |
| Idiomas soportados | no disponible (etiqueta multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen/Qwen3.8-27B en la documentacion proporcionada: no se indica si es un transformer denso o MoE, ni el numero de capas, cabezas de atencion o dimensiones. La etiqueta `qwen3_5` sugiere que el modelo base pertenece a la familia Qwen 3.5, pero no se confirma en la model card.

Respecto al proceso de cuantizacion, la model card indica que la conversion a MLX se realizo con mlx-lm 0.31.2 desde Qwen/Qwen3.8-27B, aplicando cuantizacion weight-only de tipo affine con group-size 64 y 3 bits mediante redondeo al mas cercano (RTN). Se elimino la torre de vision del modelo original, conservando solo las capas de texto. No se mencionan datos de entrenamiento, tokens procesados, tecnicas de RLHF/DPO ni innovaciones como decodificacion especulativa; la model card menciona que las cabezas MTP (multi-token prediction) se distribuyen por separado en una coleccion del autor original.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational`.
- Razonamiento, segun la etiqueta `reasoning`.
- Uso de herramientas (tool calling / function calling), segun la etiqueta `tool-use`.
- Contexto largo, segun la etiqueta `long-context` (sin cifra concreta disponible).
- Capacidades multilingues, segun la etiqueta `multilingual` (sin lista de idiomas disponible).
- Capacidad de texto a texto unicamente: la torre de vision fue eliminada en esta cuantizacion.
- Compatible con servidores locales que exponen API OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP mediante Basalt.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno en un Mac con Apple Silicon usando mlx-lm o Basalt, aprovechando la cuantizacion de 3 bits para reducir el uso de memoria unificada a unos 11,8 GB de pesos.
- Automatizacion de agentes con tool calling: al soportar la etiqueta `tool-use` y exponer una API compatible con OpenAI y Anthropic en Basalt, puede integrarse en flujos de agentes que invocan funciones locales o remotas.
- Razonamiento en local sin conexion: adecuado para tareas de analisis y generacion de texto en entornos sin acceso a la nube, donde la privacidad y la ausencia de coste por token son prioritarias.
- Procesamiento de documentos largos: la etiqueta `long-context` sugiere utilidad en resumenes y preguntas sobre documentos extensos, aunque no se dispone de la longitud exacta de contexto.
- Generacion de codigo asistida en editor local: puede integrarse como backend de texto en herramientas de desarrollo que consuman una API OpenAI-compatible local.
- Servidor MCP para integracion con herramientas: Basalt permite exponer el modelo mediante MCP (`basalt serve --mcp`), lo que facilita conectarlo a clientes de agentes que hablan este protocolo.
- Evaluacion de cuantizaciones en investigacion: util para comparar el impacto de la cuantizacion de 3 bits frente al modelo base en tareas de texto, al haberse eliminado la vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el tamano del repositorio es de 11,8 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria unificada mas el overhead de ejecucion (KV cache y buffers de mlx-lm). No se dispone de una cifra oficial de VRAM.
- GPU recomendadas: Apple Silicon exclusivamente, ya que el formato es MLX. No es compatible directamente con GPUs NVIDIA o AMD sin reconversion.
- Equipos consumer: pensado para Mac con Apple Silicon de gama alta con memoria unificada suficiente (al menos 16 GB, preferiblemente 24 GB o mas para dejar margen a la KV cache y al sistema). No cabe en GPUs consumer NVIDIA en formato MLX.
- Opciones de despliegue: mlx-lm 0.31.2 o superior, y Basalt v0.11.0 o v0.23.0 (macOS 27+, Swift 6.4, sin Python). El comando de ejemplo es `basalt serve --model goodmai/Qwen3.8-27B-3bit-MLX-TextOnly --rest`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-3bit-MLX-TextOnly | no disponible (nombre indica 27B) | no disponible | 3 bits MLX, weight-only, affine, RTN, group-size 64 | Apache 2.0 | Hugging Face, formato MLX |
| lukaskremla/Qwen3.8-27B-3bit-MLX-TextOnly | no disponible | no disponible | 3 bits MLX | no disponible en la informacion | Hugging Face, formato MLX (fuente upstream) |
| lukaskremla/Qwen3.8-27B-3bit-MLX | no disponible | no disponible | 3 bits MLX con vision | no disponible en la informacion | Hugging Face, formato MLX |
| Qwen/Qwen3.8-27B | no disponible | no disponible | pesos originales | no disponible en la informacion | Hugging Face |

La comparativa se limita a las variantes de la misma familia citadas en la model card; no se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es una cuantizacion de 3 bits: la perdida de precision frente al modelo base puede degradar tareas de razonamiento, matematicas y generacion de codigo, aunque no se aportan mediciones.
- No dispone de vision: la torre de vision fue eliminada deliberadamente, por lo que no puede procesar imagenes.
- El recuento de parametros mostrado por Hugging Face puede ser incorrecto, segun advierte la propia model card (bug de visualizacion comun en cuantizaciones MLX).
- Exclusivo de Apple Silicon y del ecosistema MLX; no es portable a CUDA sin reconversion.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas concretos soportados ni longitud exacta de contexto.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos; conviene verificar la del modelo base Qwen/Qwen3.8-27B.
- El modelo se publica con 0 likes y 95 descargas en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.
- Las cabezas MTP se distribuyen por separado; no estan incluidas en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-3bit-MLX-TextOnly
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente upstream (text-only): https://huggingface.co/lukaskremla/Qwen3.8-27B-3bit-MLX-TextOnly
- Variante con vision: https://huggingface.co/lukaskremla/Qwen3.8-27B-3bit-MLX
- Coleccion de cuantizaciones MLX (vision, text-only y MTP): https://huggingface.co/collections/lukaskremla/qwen-38-27b-mlx-quants-vision-text-only-and-mtp
- Basalt v0.11.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/
