# mlx-community/Ming-Image-0.2-Design-8bit

## Resumen

Ming-Image-0.2-Design-8bit es la version cuantizada a 8 bits en formato MLX del modelo de generacion de imagenes inclusionAI/Ming-Image-0.2-Design, publicada por la comunidad mlx-community. Se trata de un modelo de difusion text-to-image especializado en diseno grafico que genera imagenes en formato RGBA, es decir, con canal alfa nativo, lo que permite producir composiciones con transparencia real sin postprocesado. El modelo base lo desarrolla inclusionAI y se distribuye con licencia MIT.

La arquitectura combina un MLLM MoE (con 256 expertos enrutados y un conector Qwen2-1.5B) que actua como codificador de condicionamiento, un transformer de difusion DiT de tipo S3-DiT y un VAE para la decodificacion final. Esta version 8-bit reduce el peso del repositorio de 49,8 GB (bf16) a 28,3 GB, lo que permite ejecutarlo en un Mac de 48 GB de memoria unificada sin necesidad de mantener los pesos en bf16 en ningun momento del proceso.

Su relevancia actual radica en que es una de las pocas alternativas de generacion de imagenes con alfa nativo orientadas a diseno grafico (carteles, plantillas, tableros de texto) que puede ejecutarse localmente en hardware Apple Silicon mediante el port Swift/MLX ming-image-swift. La cuantizacion es de tipo weight-only affine con group size 64, manteniendo en bf16/f32 los componentes sensibles (routers del MoE, embeddings, norms, ViT, cabezas de proyeccion, VAE y capas de condicionamiento del DiT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion text-to-image: MLLM MoE (256 expertos enrutados) + conector Qwen2-1.5B + DiT (S3-DiT) + VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE en el MLLM; numero de expertos activos no indicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit weight-only affine, group size 64 (tier publicado); existe tambien tier bf16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, con `.scales` y `.biases` junto a cada peso cuantizado) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion para generacion de imagenes condicionada por texto. El condicionamiento lo produce un MLLM con arquitectura Mixture-of-Experts que incluye atencion, MLPs densos y de expertos compartidos, y 256 expertos enrutados; este MLLM se conecta al DiT mediante un conector basado en Qwen2-1.5B. El generador es un DiT de tipo S3-DiT, y la decodificacion final la realiza un VAE que en esta version se mantiene a precision completa y cuyo decode para resoluciones de clase 2048 esta acotado mediante atencion por chunks y una ruta de upsampling por tiles.

La cuantizacion de esta ficha es weight-only affine de 8 bits con group size 64, aplicada al MLLM, al conector y a las capas de atencion y feed-forward del DiT. Se mantienen a bf16 o f32 los routers del MoE, los embeddings, las norms, el ViT Qwen2.5, las cabezas de proyeccion en f32, el VAE y las capas de condicionamiento del DiT (adaLN, embedders y capa final). El autor indica que el DiT nunca baja de 8 bits porque int4 weight-only en un DiT degrada la calidad sin aportar velocidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de imagenes text-to-image con salida RGBA nativa, incluidos sujetos transparentes y huecos alfa reales.
- Generacion de diseno grafico: carteles, tableros de texto, composiciones con zonas reservadas para texto en vivo.
- Renderizado de cadenas de texto exactas en tableros: 119 de 122 cadenas correctas y 13 de 16 tableros completamente correctos segun las puertas de calidad del autor.
- Zonas reservadas para texto en vivo: 20 de 20 limpias y 20 de 20 sin texto, con 4 de ellas como hueco transparente real.
- Soporte de prompts cortos y de prompts estructurados en formato JSON (condicionamiento por capas, incluida capa de fondo).
- Idiomas de prompt: ingles y chino.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento multi-paso; es un modelo generativo de imagen, no un LLM conversacional.

## Casos de uso

- Creacion de carteles y piezas de diseno con transparencia: el modelo produce RGBA de forma nativa, por lo que un cartel puede exportarse directamente sobre distintos fondos sin recortes manuales; conviene indicar el fondo en el prompt para evitar el comportamiento de canvas transparente descrito por el autor.
- Plantillas de diseno con zonas reservadas para texto dinamico: las zonas reservadas se evaluan como limpias y libres de texto en 20 de 20 casos, lo que permite integrar el resultado en sistemas de maquetacion que insertan titulares o precios en postproduccion.
- Generacion de assets para interfaces y marketing en local: al ejecutarse en Apple Silicon con MLX, encaja en flujos de trabajo de disenadores que necesitan iterar sin enviar prompts a servicios en la nube.
- Prototipado rapido de conceptos visuales: con prompts estructurados en JSON se puede controlar la composicion por capas, util para explorar variantes de un mismo diseno manteniendo el fondo.
- Generacion de material bilingue en ingles y chino: adecuado para equipos que producen piezas graficas para ambos mercados.
- Integracion en pipelines de automatizacion de contenido: mediante el port Swift ming-image-swift (v0.4.0 o superior) se puede invocar el modelo desde codigo Swift y encadenar generacion, aplanado de transparencias y publicacion.
- Generacion de imagenes con sujetos recortables: la evaluacion de alfa nativo reporta 6 de 6 aciertos en ambos fraseos de prueba para sujetos transparentes, lo que sirve para producir stickers o elementos aislados.

## Benchmarks y rendimiento

| Puerta de calidad (mismo ruido y evaluadores que bf16) | bf16 | 8-bit |
|---|---|---|
| Tableros de texto: cadenas exactas · tableros totalmente correctos | 119/122 · 13/16 | 119/122 · 13/16 |
| Zonas reservadas para texto en vivo: limpias · sin texto | 20/20 · 20/20 | 20/20 · 20/20 |
| De las cuales la zona es hueco transparente, no respaldo (0.1: 1) | 4 | 4 |
| Alfa nativo: sujetos transparentes, frase 1 · frase 2 | 6/6 · 6/6 | 6/6 · 6/6 |
| Deriva de condicionamiento frente a verdad fp32 (relL2 aprendible, prompt corto / json) | 0,0030 / 0,0032 | 0,0034 / 0,0040 |
| Coseno por forward del DiT frente a bf16 (256² y 1024², dos timesteps) | n/a | 0,9945–0,9991 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de generacion de imagen.

## Requisitos de hardware

- Memoria: post-carga residente de 7,6 GB; pico de proceso de 27,8 GB tanto a 1024² como a 2048² y 2560×1440, medido en un M5 Max con cache de buffers MLX limitada a 2 GB. El pico corresponde a la etapa de condicionamiento, cuando se carga el MLLM de 8 bits, condiciona y se libera.
- MLXEngine declara 7,9 GB residentes mas 24,4 GB de activacion, lo que se admite en un Mac de 48 GB.
- Cabe en Apple Silicon de 48 GB de memoria unificada; no se documentan requisitos para GPU NVIDIA ni CUDA.
- Despliegue: exclusivamente mediante MLX y el port Swift ming-image-swift (v0.4.0 o superior), con MLXEngine. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles. El autor senala que la cuantizacion ahorra memoria, no tiempo, porque el DiT esta limitado por computo.
- Tamano del repositorio: 28,3 GB frente a los 49,8 GB del tier bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-8bit (esta ficha) | no disponible | no disponible | Puertas de calidad propias equivalentes a bf16; coseno DiT 0,9945–0,9991 | MIT | MLX, safetensors, Apple Silicon |
| mlx-community/Ming-Image-0.2-Design-bf16 | no disponible | no disponible | Referencia de calidad del tier 8-bit | MIT | MLX, safetensors, 49,8 GB |
| inclusionAI/Ming-Image-0.2-Design | no disponible | no disponible | Modelo base upstream | MIT | Pesos originales |

No se dispone de datos de benchmarks comparables con otros modelos de generacion de imagen en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Comportamiento de canvas transparente: el modelo dibuja RGBA sea cual sea la peticion y, en la version 0.2, a menudo deja parte del lienzo transparente cuando el prompt no declara fondo o pide un area "abierta". En las pruebas del autor, 4 de 6 prompts escuetos ("a poster for ...") devolvieron el diseno sobre lienzo transparente, y 4 de los 20 disenos con zona reservada presentan un hueco transparente donde deberia ir el respaldo. Ninguna frase de prompt probada lo evita.
- Mitigacion: un prompt que declare el fondo, o un prompt estructurado con capa de fondo, no filtra transparencia (0 de 16 tableros de texto). ming-image-swift 0.4.1 y posteriores aplanan sobre blanco cualquier peticion que no sea `background: .transparent`.
- Para respaldos de zonas reservadas, el autor recomienda el checkpoint 0.1, que se comporta mejor en ese aspecto.
- Idiomas: solo ingles y chino; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion visual y de errores en cadenas de texto: aunque las puertas de calidad reportan 119 de 122 cadenas exactas, persisten fallos en 3 cadenas y en 3 de 16 tableros.
- Restricciones de licencia: MIT, incluida la LICENSE upstream, por lo que el uso comercial esta permitido con atribucion segun los terminos de dicha licencia.
- Dependencia de plataforma: requiere Apple Silicon y el port Swift/MLX; no hay soporte documentado para CUDA ni para otros runtimes.
- La cuantizacion no acelera la inferencia: el DiT esta limitado por computo, por lo que el beneficio es exclusivamente de memoria.
- No se dispone de informacion sobre sesgos demograficos, de genero o culturales en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-8bit
- Modelo base upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Tier bf16 en MLX: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
- Coleccion Ming-Image (MLX): https://huggingface.co/collections/mlx-community/ming-image-mlx-6ab8008988cbe1b217f90c61
- Repositorio del port Swift/MLX: https://github.com/xocialize/ming-image-swift
- Licencia upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design/blob/main/LICENSE
