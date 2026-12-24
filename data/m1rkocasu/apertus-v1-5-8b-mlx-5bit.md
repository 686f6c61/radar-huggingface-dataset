# m1rkocasu/Apertus-v1.5-8B-MLX-5bit

## Resumen

Apertus v1.5 8B MLX 5-bit es una conversion cuantizada a 5 bits en formato MLX del modelo multimodal Apertus 1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS). La conversion, de caracter comunitario, corre a cargo del usuario m1rkocasu y conserva el decodificador cuantizado junto con las torres de vision y audio en float32, lo que permite ejecutar localmente en Apple silicon un modelo capaz de procesar texto, imagenes y audio.

El modelo base es un modelo abierto y multilingue de 8,84 mil millones de parametros, disenado para tareas conversacionales, razonamiento y comprension multimodal. Esta variante resuelve el problema del despliegue en equipos con memoria unificada limitada: reduce el peso a 6,39 GiB y se integra con las librerias del ecosistema MLX (mlx-vlm, mlx-lm y oMLX), con soporte de tool calling nativo y modo de deliberacion activado por defecto.

Su relevancia actual radica en que ofrece una alternativa soberana europea, bajo licencia Apache 2.0, para inferencia local multimodal en macOS, sin depender de servicios en la nube y con una arquitectura registrada oficialmente en la guia MLX de Apertus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Apertus (decodificador tipo transformer con torres de vision y audio); arquitectura `apertus1p5` en MLX |
| Parametros totales | 8.837.630.960 (segun metadatos del autor; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de configuracion sugerido en oMLX) |
| Tipos de cuantizacion | 5 bits en decodificador; torres de vision y audio en float32 |
| Idiomas soportados | no disponible (el modelo base se describe como multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 12,8 GB; build de 6,39 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es el modelo Apertus 1.5 8B, que combina un decodificador de lenguaje de tipo transformer, reutilizado por MLX desde `mlx-lm`, con dos torres adicionales para vision y audio que permanecen en float32 tras la cuantizacion. La conversion a 5 bits afecta unicamente al decodificador, de modo que las capacidades perceptivas no se degradan por la cuantizacion. La implementacion requiere registrar el tipo de arquitectura `apertus1p5` dentro de `mlx-vlm` mediante un script de instalacion, ya que la libreria descubre arquitecturas mediante importacion directa.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card si menciona dos elementos destacables: el modo de deliberacion, que activa etiquetas think para razonamiento interno y se desactiva automaticamente cuando se pasan herramientas, y el soporte de tool calling nativo. Los valores de muestreo recomendados son temperatura 0,8 y top_p 0,9.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo de deliberacion, que devuelve el contenido de razonamiento en el campo `reasoning_content` separado de `content`.
- Comprension de imagenes mediante la torre de vision (`image-text-to-text`).
- Procesamiento de audio, incluida la transcripcion con la torre de audio.
- Tool calling y function calling nativo, compatible con la API OpenAI.
- Capacidades multilingues, heredadas del modelo base.
- Compatibilidad con streaming a traves de la API compatible con OpenAI de oMLX.

## Casos de uso

- Asistente local multimodal en macOS: el modelo permite consultar imagenes y audio desde la terminal con `mlx_vlm.generate`, sin enviar datos a servicios externos.
- Transcripcion y analisis de audio: la torre de audio en float32 permite transcribir clips y resumirlos con el decodificador en un mismo flujo.
- Atencion al cliente automatizada: con 32.768 tokens de contexto y soporte de tool calling, puede mantener conversaciones multi-turno e invocar sistemas internos de forma estructurada.
- Generacion de codigo con integracion en CI/CD: el soporte de function calling y la API compatible con OpenAI facilitan la conexion con pipelines de desarrollo.
- Procesamiento de documentos con imagenes: la combinacion de vision y texto permite extraer informacion de capturas, diagramas o documentos escaneados.
- Razonamiento asistido con deliberacion activada: adecuado para tareas de analisis donde interesa separar el razonamiento del resultado final.
- Despliegue en equipos Apple silicon con oMLX: el servidor local expone el modelo por API y sirve para prototipado rapido en portatiles y estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el build pesa 6,39 GiB; el repo completo ocupa 12,8 GB por los ficheros en float32 de las torres. Conviene reservar al menos 10-12 GB libres en Apple silicon para cargar el modelo y procesar imagenes grandes.
- Hardware recomendado: probablemente Mac con chip M1 Pro o superior de 16 GB; para prefill de imagenes de gran tamano, equipos con 24 GB o mas.
- Compatibilidad con GPU consumer: no aplica a GPU NVIDIA; el formato MLX esta disenado para Apple silicon.
- Despliegue: mlx-vlm (requiere mlx-lm, probado con mlx-vlm 0.8.5 y mlx-lm 0.32.2) y oMLX. LM Studio no carga todavia la arquitectura multimodal `apertus1p5`; para solo texto existe un build text-only de 5,54 GB.
- Latencia y throughput: no disponibles.
- Advertencia de memoria: en imagenes grandes, el prefill puede disparar el limite de memoria de oMLX, que ralentiza o rechaza la peticion; existe la opcion de elevar `iogpu.wired_limit_mb`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX 5-bit | 8.837.630.960 | 32.768 (configuracion sugerida) | Texto, imagenes y audio | Apache 2.0 | Hugging Face, MLX |
| Apertus v1.5 8B (base) | no disponible | no disponible | Texto, imagenes y audio | Apache 2.0 | Hugging Face |
| Apertus v1.5 8B text MLX 5-bit | no disponible | no disponible | Solo texto | Apache 2.0 | Hugging Face, MLX |
| Alternativas comparables de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parametros es un dato del autor sin verificar; no debe usarse para inferir tamano de pesos ni VRAM.
- Los modelos cuantizados a 5 bits pueden perder precision en tareas de razonamiento y generacion de codigo frente al modelo original.
- Riesgo de alucinacion inherente a los modelos de lenguaje conversacionales; no hay evaluaciones publicadas que lo cuantifiquen.
- La etiqueta `image-text-to-text` no cubre el audio en todos los entornos: LM Studio no carga la arquitectura multimodal y requiere el build text-only.
- El modo de deliberacion esta activado por defecto en esta conversion, lo que incrementa el consumo de tokens; debe desactivarse explicitamente con `enable_thinking: false`.
- Requiere un paso de instalacion manual (`install.py`) y reinstalarlo tras actualizar mlx-vlm u oMLX hasta que `apertus1p5` se incorpore upstream.
- La carga de imagenes grandes puede provocar rechazo o ralentizacion por limite de memoria en oMLX.
- La licencia Apache 2.0 permite uso comercial, pero es obligatorio conservar avisos de licencia y atribucion.
- No se dispone de informacion sobre sesgos ni de las limitaciones idiomaticas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-5bit
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build text-only MLX 5-bit: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-5bit
- Web de Apertus: https://apertus-ai.org/
- Guia MLX oficial: https://apertus-ai.org/docs/guides/mlx/
- Paper: https://arxiv.org/abs/2610.15542
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
