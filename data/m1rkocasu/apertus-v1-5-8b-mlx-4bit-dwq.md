# m1rkocasu/Apertus-v1.5-8B-MLX-4bit-DWQ

## Resumen

Apertus v1.5 8B MLX 4-bit DWQ es una conversion cuantizada de la variante multimodal completa de Apertus 1.5 8B, el modelo abierto multilingue de la Swiss AI Initiative (EPFL, ETH Zurich y CSCS), publicada por el usuario comunitario m1rkocasu. El modelo base combina un decodificador de lenguaje con torres de vision y audio, de modo que puede responder a peticiones que combinan texto, imagenes y clips de audio. Esta build traslada esa arquitectura al formato MLX de Apple para ejecucion local en Apple silicon.

La conversion aplica una cuantizacion de 4 bits con DWQ (dynamic weight quantization) al decodificador y mantiene las torres de vision y audio en float32; el repositorio ocupa 10,6 GB y la model card declara un peso de 5,39 GiB para los archivos del modelo. La pipeline declarada es `image-text-to-text` y el formato de pesos es safetensors, gestionado a traves de la libreria `mlx`. El modelo base declara 8.837.630.960 parametros (dato no verificado por la plataforma), por lo que se trata de un modelo denso de aproximadamente 8,8 mil millones de parametros.

El interes actual de esta ficha no esta en el modelo original, sino en que permite ejecutar un modelo multimodal de 8,8 B con licencia Apache 2.0 en un Mac, con razonamiento deliberativo activado por defecto y tool calling nativo del host. Es una build comunitaria independiente que figura en la guia oficial de MLX de Apertus; la propia model card advierte de que requiere un paso de instalacion (`install.py`) para registrar la arquitectura `apertus1p5` dentro de `mlx-vlm`, y que LM Studio aun no carga esta arquitectura multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje `apertus1p5` + torre de vision + torre de audio) |
| Parametros totales | 8.837.630.960 (segun cabecera de la model card; no verificado por Hugging Face) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor recomendado en la configuracion de ejemplo de oMLX; no se especifica si es el maximo nativo) |
| Tipos de cuantizacion | 4 bits DWQ en el decodificador; torres de vision y audio en float32 |
| Idiomas soportados | no disponibles (el modelo base se etiqueta como multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx`, ~5,39 GiB; repositorio de 10,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de aproximadamente 8,8 mil millones de parametros con un decodificador de lenguaje al que se acoplan dos torres, una de vision y otra de audio. La arquitectura se identifica en el codigo de `mlx-vlm` como `apertus1p5` y reutiliza el decodificador Apertus implementado en `mlx-lm`. En esta conversion, solo el decodificador se cuantiza a 4 bits mediante DWQ; las torres de vision y audio se conservan en float32, lo que explica que el paquete completo pese 5,39 GiB frente a los 4,53 GB de la build solo-texto del mismo autor. La cuantizacion DWQ es un esquema de cuantizacion de pesos de 4 bits orientado a preservar la calidad en decodificadores pequenos y medianos, aunque la model card no detalla la configuracion exacta de grupos ni de escalas empleada.

La model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset, ni si el modelo base se entreno con RLHF, DPO o tecnicas similares. Tampoco describe innovaciones tecnicas del modelo base mas alla de la propia cuantizacion. Lo que si se indica es el comportamiento del template de chat: el razonamiento deliberativo (etiquetas think) esta activado por defecto en esta build, al contrario del valor por defecto de upstream (`off`), y se desactiva automaticamente cuando se pasan herramientas, lo cual coincide con la recomendacion de upstream. Los valores de muestreo recomendados son `temperature: 0.8` y `top_p: 0.9`. Existe un paper asociado en arXiv (2610.15542) referenciado en el repositorio, pero su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think para razonamiento deliberativo, que llega separado en el campo `reasoning_content` de la API compatible con OpenAI.
- Comprension de imagenes: la pipeline es `image-text-to-text` y se puede invocar con `--image`, incluyendo preguntas sobre la imagen (descripcion, VQA).
- Comprension de audio: la torre de audio admite entrada de clips (`--audio`); la model card muestra como ejemplo una peticion de transcripcion.
- Tool calling nativo del host, con desactivacion automatica del razonamiento deliberativo cuando se pasan herramientas, segun la recomendacion de upstream.
- Flujo de trabajo para agentes mediante tool calling y razonamiento en varios pasos, explicito en la plantilla de chat.
- Capacidades multilingues heredadas del modelo base, segun las etiquetas `multilingual` del repositorio (sin lista de idiomas detallada).
- Exportacion mediante API compatible con OpenAI a traves de oMLX, con streaming y campos `content` y `reasoning_content` separados.
- Ejecucion local en Apple silicon con `mlx-vlm` (CLI) y oMLX (servidor).

## Casos de uso

- **Asistente local de escritorio en Mac**: usar oMLX para exponer el modelo por una API compatible con OpenAI y conectar el cliente de chat del usuario. La ventaja es que toda la inferencia (texto, imagen y audio) ocurre en la maquina, con 32.768 tokens de contexto para conversaciones largas.
- **Descripcion e interrogacion de imagenes en local**: el CLI de `mlx-vlm` acepta `--image` y un prompt en texto, lo que permite clasificar, describir o responder preguntas sobre capturas y fotos sin enviar datos a la nube.
- **Transcripcion y analisis de audio**: con `--audio` el modelo admite clips de audio; como ejemplo de partida, la propia model card propone la transcripcion, sobre la que se puede encadenar una tarea de resumen o extraccion de entidades.
- **Agentes con herramientas en un portatil**: la plantilla desactiva el razonamiento deliberativo al recibir herramientas, por lo que se puede construir un flujo de function calling (consulta de bases de datos locales, lectura de archivos) con el modelo como cerebro y sin GPU dedicada.
- **Pipelines de evaluacion y prototipado de IA multimodal**: al ser una build de 5,39 GiB con licencia Apache 2.0, es util para probar ideas de VQA o de audio-texto en un portatil antes de escalar a infraestructura con el modelo base `swiss-ai/Apertus-v1.5-8B`.
- **Procesamiento offline con requisitos de privacidad**: organizaciones que no pueden sacar imagenes o audios de su red pueden ejecutar esta build en un Mac de sobremesa, con la cuantizacion de 4 bits reduciendo el uso de memoria.
- **Desarrollo de aplicaciones con streaming y razonamiento visible**: la API de oMLX separa `reasoning_content` de `content`, lo que facilita construir interfaces que muestran el razonamiento reservado al usuario y el contenido final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos de la ficha incluyen cifras de MMLU, HumanEval, GSM8K, VQA ni de evaluaciones multilingues, ni del impacto de la cuantizacion DWQ de 4 bits frente al modelo base.

## Requisitos de hardware

- **VRAM / memoria unificada**: el paquete de pesos de la build multimodal ocupa 5,39 GiB, por lo que se necesita algo mas de memoria que esa cifra para cargar el modelo, el contexto KV y el preprocesado de imagen o audio. La model card advierte de que con imagenes grandes la fase de prefill puede empujar la memoria contra el limite de seguridad de oMLX, que aplica throttling o limpieza.
- **GPU recomendadas**: la build esta dirigida exclusivamente a Apple silicon (etiqueta `apple-silicon`, libreria `mlx`). No hay datos de ejecucion en A100, H100 ni RTX 4090; para GPU CUDA habria que usar el modelo base en otro formato.
- **Cabe en consumer**: no se especifica una lista de chips compatibles. Los datos disponibles son el tamano de pesos (5,39 GiB) y el peso total del repositorio (10,6 GB); no se documenta el rendimiento en Mac de gama base.
- **Despliegue**: `mlx-vlm` (CLI `mlx_vlm.generate`) y oMLX. Requiere `mlx-vlm` 0.8.5 y `mlx-lm` 0.32.2 (versiones probadas), y ejecutar `python install.py` dentro del directorio del modelo para registrar la arquitectura `apertus1p5`; hay que repetir el paso tras actualizar `mlx-vlm` o oMLX hasta que la arquitectura se integre en upstream.
- **No compatible con LM Studio** en su build MLX para esta arquitectura multimodal; el mismo autor publica una build solo-texto para LM Studio. vLLM, llama.cpp, Ollama y TGI no aparecen como opciones para esta build MLX.
- **Latencia y throughput**: no disponibles. La model card solo indica que `install.py --check` verifica la instalacion sin modificar archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato | Comentario |
|---|---|---|---|---|---|---|
| Apertus v1.5 8B MLX 4-bit DWQ (esta build) | 8,84 B (dato no verificado) | 32.768 recomendado | Texto, imagen, audio | Apache 2.0 | MLX, safetensors, 4-bit DWQ | Build comunitaria para Apple silicon; requiere `install.py` |
| Apertus v1.5 8B text — MLX 4-bit DWQ (m1rkocasu) | no disponible | no disponible | Texto | Apache 2.0 | MLX, safetensors, 4-bit DWQ | 4,53 GB, sin torres; pensada para LM Studio |
| swiss-ai/Apertus-v1.5-8B (modelo base) | no disponible | no disponible | Texto, imagen, audio | Apache 2.0 | safetensors | Original sin cuantizar; benchmarks no disponibles |
| Otras builds de modelos de ~8 B multilingues | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa de rendimiento frente a otros modelos de tamano similar no se puede establecer porque no hay cifras de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- **Dependencia de la instalacion**: la arquitectura `apertus1p5` no esta integrada en `mlx-vlm`; hay que ejecutar `install.py` y repetir el proceso tras cada actualizacion de `mlx-vlm` u oMLX. Ademas, `mlx-lm` no se instala automaticamente con `mlx-vlm` y su ausencia provoca `ModuleNotFoundError: No module named 'mlx_lm'`.
- **Solo Apple silicon**: la build es MLX y no puede ejecutarse en CUDA ni en CPU convencional mediante este paquete. LM Studio no carga la arquitectura multimodal.
- **Cuestion de calidad por cuantizacion**: la cuantizacion a 4 bits DWQ del decodificador no viene acompanada de evaluaciones que cuantifiquen la perdida de calidad respecto al modelo base.
- **Riesgo de alucinacion**: no hay datos publicados sobre la tasa de alucinacion del modelo base ni de esta conversion; debe considerarse no verificado.
- **Sesgos e idiomas**: la lista de idiomas no esta disponible y no hay informacion sobre sesgos o datos de entrenamiento, por lo que el comportamiento multilingue concreto no se puede evaluar.
- **Memoria con imagenes grandes**: la model card advierte de que el prefill de imagenes grandes puede activar el limite de memoria de oMLX, con throttling o limpieza que afectan al rendimiento.
- **Licencia**: Apache 2.0 permite uso comercial y modificacion, con las obligaciones de atribucion y aviso de licencia habituales; al ser una conversion comunitaria, conviene verificar tambien los terminos del modelo base.
- **Comportamiento de razonamiento**: el razonamiento deliberativo esta activado por defecto en esta build (distinto de upstream); si se necesita el comportamiento original, hay que pasar `chat_template_kwargs: {"enable_thinking": false}`.
- **Reputacion del repositorio**: la ficha tiene 120 descargas y 0 likes; es una conversion individual no auditada, aunque figura en la guia oficial de MLX de Apertus.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-4bit-DWQ
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build solo-texto del mismo autor: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-4bit-DWQ
- Paper: https://arxiv.org/abs/2610.15542
- Swiss AI Initiative / Apertus: https://apertus-ai.org/
- Guia oficial de MLX de Apertus: https://apertus-ai.org/docs/guides/mlx/
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
