# mlx-community/Muse-Glimmer-1.5-30B-OptiQ-4bit

## Resumen

Muse-Glimmer-1.5-30B-OptiQ-4bit es una cuantizacion de precision mixta en formato OptiQ del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por la comunidad mlx-community y construida con el toolkit mlx-optiq. Se trata de un modelo vision-lenguaje de tipo image-text-to-text con 30.000 millones de parametros nominales, pensado para razonamiento, generacion de codigo y tareas de agente ejecutandose en local sobre Apple Silicon, sin PyTorch ni servicios en la nube. El modelo trabaja con una arquitectura de decodificador de 52 capas, con modulos de atencion y proyecciones cuantizadas capa a capa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B con torre de vision en Macs de gama alta: el lenguaje ocupa 15,7 GB en disco y la torre de vision 3,8 GB, lo que reduce drasticamente los requisitos frente al modelo original en bf16. Segun la model card, la cuantizacion obtiene una puntuacion agregada Capability Score de 91,13, con 86,7 % en MMLU, 96,8 % en GSM8K, 87,2 % en HumanEval y 94,0 % en BFCL-V3 simple.

Requiere mlx-optiq para registrar la arquitectura `muse_glimmer`, ya que mlx-lm estandar no reconoce esta topologia. Se publica bajo licencia Apache 2.0 y no dispone de recuento de descargas relevante en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador multimodal (vision-lenguaje) de 52 capas; cuantizacion OptiQ de precision mixta por capa |
| Parametros totales | 30B nominales (repositorio de 19,5 GB; 15,7 GB en disco para el lenguaje y 3,8 GB para la torre de vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OptiQ 4-bit de precision mixta: 3, 4, 5, 6 u 8 bits por capa, con 417 proyecciones medidas; torre de vision en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para MLX (`optiq_vision.safetensors` para la torre de vision); libreria `mlx-optiq` |

## Arquitectura y entrenamiento

El modelo base es un transformer decodificador multimodal con 52 capas de decodificacion y una torre de vision acoplada. La cuantizacion aplicada en esta publicacion es OptiQ, una tecnica de precision mixta que selecciona el ancho de bits de cada capa (3, 4, 5, 6 u 8 bits) segun una medida empirica de sensibilidad sobre las 417 proyecciones del modelo. La torre de vision se mantiene en bf16 dentro de `optiq_vision.safetensors`, lo que explica que el repositorio pese 19,5 GB frente a los 15,7 GB del cuerpo de lenguaje.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Tampoco se detalla si el modelo emplea atencion lineal, decodificacion especulativa u otras optimizaciones. La model card indica que el modelo razona en un canal `self` y responde en un canal `user`, con etiquetas de fin de mensaje del tipo `<|eom|>` y `<|start|>`, un esquema de canales caracteristico de modelos con modo de razonamiento explicito.

## Capacidades

- Generacion de texto y razonamiento por canales: el modelo produce un bloque de razonamiento interno en el canal `self` antes de emitir la respuesta final en el canal `user`.
- Razonamiento matematico: 96,8 % en GSM8K con 1000 muestras.
- Generacion de codigo: 87,2 % en HumanEval pass@1 sobre 164 problemas.
- Tool calling y function calling: 94,0 % en BFCL-V3 simple con 200 llamadas.
- Seguimiento de instrucciones: 82,1 % en IFEval en modo estricto sobre el conjunto completo.
- Recuperacion en contexto largo: 100,0 % en HashHop.
- Multimodalidad/de vision: pipeline image-text-to-text; la model card reporta una prueba cualitativa con un circulo rojo y un cuadrado azul, en la que el modelo nombro ambos y los coloco correctamente.
- Despliegue local en Apple Silicon mediante mlx-lm con el registro de arquitectura que aporta `mlx-optiq`.
- Interfaz compatible con las APIs de OpenAI y Anthropic mediante `optiq serve`, con soporte de imagenes como contenido `image_url`.

## Casos de uso

- Asistente de programacion local en Mac: el modelo genera codigo y explica fragmentos con 87,2 % en HumanEval, ejecutandose integramente en el equipo sin enviar codigo propiedad de la empresa a servicios en la nube.
- Agente con tool calling en flujos de automatizacion: con 94,0 % en BFCL-V3 simple puede invocar funciones y encadenar llamadas en pipelines locales de CI/CD o tareas de escritorio automatizadas.
- Analisis documental con imagenes: al aceptar imagenes como `image_url` a traves de `optiq serve`, sirve para extraer datos de capturas, diagramas o documentos escaneados en un flujo conversacional.
- Razonamiento matematico y tutorizacion: con 96,8 % en GSM8K y un canal de razonamiento explicito, es adecuado para resolver problemas paso a paso y mostrar el desarrollo.
- Recuperacion sobre contexto largo: HashHop al 100,0 % lo hace viable para tareas de localizacion de informacion en pasajes extensos o summarizacion de documentos largos.
- Evaluacion de instrucciones y generacion estructurada: con 82,1 % en IFEval estricto puede usarse como generador de respuestas sujetas a formato y restricciones verificables.
- Prototipado de agentes de vision-lenguaje en Mac: la torre de vision en bf16 y la API compatible permiten construir demos locales sin GPU dedicada de datacenter.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluaciones de texto):

| Benchmark | Resultado | Configuracion |
|---|---:|---|
| MMLU | 86,7 % | 5-shot, 969 muestras |
| GSM8K | 96,8 % | 1000 muestras |
| IFEval | 82,1 % | Conjunto completo, estricto |
| BFCL-V3 simple | 94,0 % | 200 llamadas |
| HumanEval | 87,2 % | pass@1, 164 problemas |
| HashHop | 100,0 % | Recuperacion en contexto largo |
| Capability Score | 91,13 | Media de los seis anteriores |

No se han publicado resultados comparativos frente a modelos similares en la informacion disponible. Las pruebas de vision se limitan a una comprobacion cualitativa y no tienen metrica asociada.

## Requisitos de hardware

- Almacenamiento: 19,5 GB de repositorio (15,7 GB de lenguaje y 3,8 GB de torre de vision).
- Memoria unificada: la model card indica que la generacion solo de texto se probo en un Mac mini de 24 GB, pero `optiq serve`, que carga tambien la torre de vision, se quedo sin memoria en esa maquina; para servir el modelo completo recomienda un Mac con mas de 24 GB.
- GPU: disenado para Apple Silicon; no hay datos para GPU NVIDIA ni AMD.
- Despliegue: `optiq serve --model mlx-community/Muse-Glimmer-1.5-30B-OptiQ-4bit` (endpoint compatible con OpenAI y Anthropic) o la API de `mlx_lm` con el registro de `optiq`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OptiQ-4bit (esta ficha) | 30B nominales, cuantizacion 4-bit mixta | No disponible | Capability Score 91,13; MMLU 86,7 %; GSM8K 96,8 %; HumanEval 87,2 % | Apache 2.0 | Hugging Face, formato MLX |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | No disponible | No disponible | Apache 2.0 (segun esta derivada) | Hugging Face |
| Otras cuantizaciones OptiQ de la misma familia | No disponible | No disponible | No disponible; el autor la describe como la mejor puntuacion OptiQ hasta la fecha | No disponible | mlx-optiq.com/models |

No se dispone de comparativas con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Requiere `mlx-optiq`: mlx-lm estandar no reconoce la arquitectura `muse_glimmer` ni carga la torre de vision.
- El formato `self`/`user` con las etiquetas de canal implica que un presupuesto de tokens demasiado corto puede agotarse durante el razonamiento y dejar la respuesta final sin emitir.
- `optiq serve` supero la memoria disponible en un Mac con 24 GB al cargar tambien la torre de vision; es necesario mas de 24 GB para servirlo completo.
- No hay informacion sobre distribucion de idiomas ni sesgos, ni evaluacion cuantitativa de vision.
- Los benchmarks publicados son cifras de la model card de la cuantizacion y no incluyen intervalos de confianza; las muestras de MMLU (969) y BFCL-V3 (200) son reducidas.
- Riesgo de alucinacion no evaluado; el modelo puede emitir contenido incorrecto en tareas abiertas.
- La licencia Apache 2.0 de esta derivada permite uso comercial, pero no se ha verificado la licencia y las condiciones del modelo base mas alla de lo indicado en la model card.
- No se dispone de datos de longitud de contexto, lo que limita planificar cargas con pasajes largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-OptiQ-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Web del proyecto: https://mlx-optiq.com/
- Guia de la familia Muse-Glimmer: https://mlx-optiq.com/docs/muse-glimmer
- Catalogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentacion de mlx-optiq: https://mlx-optiq.com/docs/
