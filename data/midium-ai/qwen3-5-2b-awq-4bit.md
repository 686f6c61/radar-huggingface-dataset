# midium-ai/Qwen3.5-2B-AWQ-4bit

## Resumen

midium-ai/Qwen3.5-2B-AWQ-4bit es una cuantizacion mixta de 4/5 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-2B, desarrollada por Midium (midium.ai) para ejecutar tareas de descripcion de imagenes y documentos en dispositivo con bajo consumo de memoria. El modelo base es un vision-language de Qwen con 2B de parametros nominales segun su denominacion, aunque el recuento exacto de parametros no esta verificado en la informacion disponible.

El modelo resuelve el problema de desplegar un VLM de 2B en hardware Apple Silicon y entornos con VRAM o memoria unificada limitada, manteniendo el vision tower en BF16 sin cuantizar para preservar el detalle visual y aplicando cuantizacion selectiva al resto de la red. Su relevancia inmediata es practica: ocupa 1.8 GB en disco (1748 MB segun la receta de cuantizacion) y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

La ficha se publica con datos escasos: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no se declaran idiomas soportados y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) con atencion lineal y atencion estandar; cuantizacion MLX de precision mixta |
| Parametros totales | No disponible (denominacion 2B en el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AWQ de precision mixta: 4/5 bits, group_size=64; media efectiva de 6.529 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | Safetensors en formato MLX (libreria mlx-vlm) |
| Tamano en disco | 1748 MB (1.8 GB en el repositorio) |
| Pipeline | image-text-to-text |
| Libreria | mlx-vlm |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del modelo base Qwen/Qwen3.5-2B, un vision-language transformer que combina un vision tower con un backbone de lenguaje que incluye capas de atencion estandar (self_attn) y proyecciones de atencion lineal (linear_attn: in_proj_a, in_proj_b, out_proj). La receta de cuantizacion es de precision mixta: el vision tower se mantiene sin cuantizar en BF16 para preservar el detalle visual fino; las proyecciones sensibles del lenguaje (embed_tokens, self_attn.* y las proyecciones in_proj_a, in_proj_b y out_proj de linear_attn) se cuantizan a 5 bits afines con group_size=64; y el MLP junto con el resto de proyecciones de atencion lineal se cuantiza a 4 bits afines con group_size=64.

La calibracion se realizo mediante escalado AWQ multimodal sobre entradas reales de vision y texto, lo que ajusta los factores de escala a la distribucion de activaciones del modelo en tareas de imagen y documento. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base se entreno con RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto a partir de imagenes: el pipeline declarado es image-text-to-text.
- Descripcion de imagenes y documentos, objetivo explicito de la cuantizacion segun el autor.
- Conversacion multi-turno: el tag conversational esta presente en el repositorio.
- Vision-language en dispositivo: diseno orientado a memoria baja y velocidad en hardware local.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Audio u otras modalidades: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en dispositivo: el modelo procesa imagen y texto de entrada y genera descripciones; la cuantizacion AWQ de precision mixta con el vision tower en BF16 esta pensada para preservar detalle visual consumiendo 1.8 GB en disco.
- Digitalizacion y descripcion de documentos: el modelo puede recibir capturas o escaneos de documentos y generar resumenes o descripciones textuales, integrable en flujos locales sobre Apple Silicon mediante mlx-vlm.
- Asistente visual en aplicaciones macOS/iOS: el formato MLX y la libreria mlx-vlm permiten incrustar el modelo en apps de Apple con memoria unificada compartida entre CPU y GPU.
- Prototipado rapido de pipelines image-text-to-text: con 1.8 GB en disco y 0 descargas registradas, es un checkpoint util para pruebas ligeras de VLMs de 2B antes de escalar a modelos mayores.
- Clasificacion y etiquetado asistido de imagenes: el modelo puede generar texto condicionado a una imagen de entrada para preetiquetar conjuntos de datos en entornos con recursos limitados.
- Atencion conversacional con soporte visual: gracias al tag conversational, se puede usar en interfaces de chat donde el usuario adjunta imagenes o capturas y pregunta sobre ellas.
- Ejecucion offline en portatiles: al no requerir GPU de centro de datos, puede desplegarse en un Mac con memoria unificada, util en escenarios sin conexion o con requisitos de privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano en disco de los pesos: 1748 MB (1.8 GB en el repositorio), segun la receta de cuantizacion con 6.529 bits por peso efectivos.
- VRAM o memoria unificada estimada: no disponible de forma verificada; el autor indica que el modelo esta orientado a "low-memory on-device".
- GPU recomendadas: el formato MLX apunta a Apple Silicon (serie M); no se documentan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el formato MLX no es ejecutable directamente en CUDA sin conversion.
- Opciones de despliegue: mlx-vlm (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| midium-ai/Qwen3.5-2B-AWQ-4bit | No verificado (2B nominal) | No disponible | MLX AWQ 4/5 bits, 1.8 GB | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-2B (modelo base) | No verificado (2B nominal) | No disponible | BF16 safetensors (formato base no detallado) | Apache 2.0 | Hugging Face (modelo base referenciado) |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la informacion |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria; la unica comparacion documentada es frente a su modelo base Qwen/Qwen3.5-2B, del que hereda licencia Apache 2.0.

## Limitaciones y advertencias

- La cuantizacion AWQ de 4/5 bits introduce perdida de precision frente al modelo base BF16; el efecto sobre calidad no ha sido medido en benchmarks publicados.
- El vision tower se mantiene en BF16 sin cuantizar, pero el resto de la red usa 4 y 5 bits, lo que puede degradar tareas de razonamiento o generacion de texto largo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una limitacion generica de los VLMs de 2B.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue, incluido el castellano.
- Contexto maximo no disponible: no se puede planificar el uso con entradas largas sin consultar la ficha del modelo base.
- Formato MLX: el despliegue esta restringido a entornos Apple Silicon con mlx-vlm; no es directamente portable a CUDA.
- Uso comercial: permitido por licencia Apache 2.0, siempre que se conserve el aviso de licencia y atribucion correspondiente.
- Repositorio sin traccion (0 descargas, 0 likes) y creado el 2026-12-31: el soporte y mantenimiento por parte del autor no estan garantizados.
- El recuento de parametros no esta verificado; no debe inferirse el tamano exacto de pesos ni de VRAM a partir del identificador 2B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/midium-ai/Qwen3.5-2B-AWQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio del autor: https://midium.ai
