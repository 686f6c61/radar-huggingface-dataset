# AXONVERTEX-AI-RESEARCH/AXV-3B-D-GGUF

## Resumen

AXV-3B-D-GGUF es la distribucion cuantizada en formato GGUF de AXV-3B-D, un modelo de 3.429.006.336 parametros desarrollado por AXONVERTEX-AI-RESEARCH que no genera texto libre sino que devuelve una probabilidad para cada una de las opciones que se le proponen. Esta disenado para tareas de clasificacion, enrutamiento, triaje, comprobacion de politicas y verificacion de afirmaciones, con entre 2 y 26 opciones por consulta y un pipeline declarado de `text-classification`.

La version GGUF anade el soporte de llama.cpp para ejecutar el modelo en GPU NVIDIA y AMD, CPU convencionales y Apple Silicon sin depender de PyTorch, e incluye un codificador de imagen opcional (mmproj BF16) para consultas multimodales. Se distribuye en dos cuantizaciones (Q8_0 de 8 bits y Q5_K_M de 5 bits) con licencia Apache 2.0 y soporte de ocho idiomas: ingles, frances, portugues, ruso, italiano, aleman, chino y espanol.

Su relevancia reside en el enfoque: en lugar de pedir al modelo que escriba una respuesta y parsearla, expone directamente distribuciones de probabilidad deterministas (misma entrada, misma salida), lo que lo hace adecuado para decisiones automatizadas auditables. Admite un modo de razonamiento opcional con calculadora integrada para sumas y calculos con fechas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base AXV-3B-D; el modelo card no detalla la arquitectura) |
| Parametros totales | 3.429.006.336 (3,43 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens para texto (pregunta + opciones); 16.384 tokens para texto con imagenes; el modelo base soporta contexto mayor |
| Tipos de cuantizacion | Q8_0 (8 bits) y Q5_K_M (5 bits); codificador de imagen mmproj en BF16 |
| Idiomas soportados | en, fr, pt, ru, it, de, zh, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix) |

Archivos disponibles en el repositorio (tamano total del repo: 7,0 GB):

| Archivo | Descripcion | Tamano |
|---|---|---|
| `AXV-3B-D-Q8_0.gguf` | 8 bits | 3,65 GB |
| `AXV-3B-D-Q5_K_M.gguf` | 5 bits | 2,47 GB |
| `AXV-3B-D-mmproj-BF16.gguf` | Codificador de imagen (solo necesario para imagenes) | 0,84 GB |

## Arquitectura y entrenamiento

El modelo card de esta version GGUF no documenta la arquitectura interna ni los datos de entrenamiento: remite a la model card del modelo base AXV-3B-D para los resultados completos, limitaciones, datos de entrenamiento y licencias. Lo unico confirmado es que se trata de una cuantizacion del modelo base AXV-3B-D (relacion `quantized`), con 3.429.006.336 parametros y un cabezal de decision que produce una probabilidad por opcion en lugar de tokens de texto.

El comportamiento por defecto no incluye paso de razonamiento ni respuesta escrita. De forma opcional, con `reasoning=True`, el modelo genera hasta 360 tokens de notas internas, utiliza una calculadora integrada para operaciones aritmeticas y de fechas (incluidas fechas con hora, como `2025-03-10T08:15:00Z`) y despues emite la decision. El determinismo esta explicitado: la misma entrada produce la misma salida en la misma configuracion porque no hay muestreo aleatorio. El archivo `decision_config_gguf.json` debe mantenerse junto al modelo, ya que cada archivo GGUF tiene sus propias temperaturas que fijan cuan confiadas son las probabilidades.

Un detalle operativo relevante: para texto que exceda los 4.096 tokens, el codigo asociado conserva los primeros 64 tokens y los ultimos 4.032, descartando el tramo intermedio. En peticiones con imagenes que excedan 16.384 tokens, la peticion se rechaza en lugar de recortarse.

## Capacidades

- Clasificacion y decision entre 2 y 26 opciones por consulta, devolviendo una probabilidad por opcion.
- Enrutamiento, triaje y comprobacion de politicas como eleccion dentro de un conjunto de opciones definido por el usuario.
- Verificacion de afirmaciones (claim checking) mediante preguntas si/no.
- Preguntas si/no con semantica explicita de "si" y "no" mediante `criteria={"true": "...", "false": "..."}`.
- Modo de razonamiento opcional (`reasoning=True`) con hasta 360 tokens de notas y calculadora integrada para sumas, fechas y plazos.
- Entrada multimodal con imagenes mediante el codificador mmproj BF16 (hasta 16.384 tokens).
- Soporte multilingue en ocho idiomas.
- Salida determinista, reproducible, sin muestreo aleatorio.
- Servicio web local incluido (`axv_decide_gguf.py serve`) con el mismo formato de peticion que el modelo completo.
- No incluye tool calling, function calling ni modo agente conversacional en el sentido habitual: la salida es una distribucion de probabilidad sobre opciones, no texto ni llamadas a herramientas.

## Casos de uso

- Triaje de incidencias en soporte: el modelo recibe el texto del ticket como pregunta y una lista de categorias o colas como opciones, y devuelve la probabilidad de cada una para asignar el ticket de forma automatizada y auditable.
- Enrutamiento de peticiones en una plataforma interna: con 2 a 26 opciones por consulta, se puede decidir a que servicio, equipo o flujo derivar una solicitud manteniendo la probabilidad calculada como registro de decision.
- Comprobacion de politicas en procesos de negocio: por ejemplo, validar si un pedido cumple una regla de envio o devolucion; con el modo de razonamiento se cubren reglas que dependen de sumas o de plazos con fechas (la model card reporta 27 de 48 en reglas dependientes de calculo en cuantizacion de 8 bits sin razonamiento).
- Verificacion de afirmaciones en revision de contenido: formular la afirmacion como pregunta si/no y usar la probabilidad como umbral de confianza, con `criteria` para definir exactamente que significa "si" y "no".
- Clasificacion de documentos acompanados de imagen: con el codificador mmproj se pueden procesar solicitudes que incluyan capturas o fotos hasta 16.384 tokens, util en revision de incidencias con adjuntos.
- Despliegue en entornos sin GPU dedicada: al ejecutarse con llama.cpp sobre CPU convencionales o Apple Silicon, permite incorporar la decision automatica en portatiles, estaciones de trabajo o servidores sin acelerador.
- Post-procesado y control de calidad en pipelines de generacion de texto: usar el modelo como juez binario para decidir si una salida cumple un criterio, aprovechando su naturaleza determinista para pruebas reproducibles.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la model card de esta version GGUF son los de la evaluacion interna del modo de razonamiento y de preguntas sencillas:

| Archivo | Calculo, sin razonamiento | Calculo, con razonamiento | Preguntas faciles, sin | Preguntas faciles, con | Tiempo con razonamiento |
|---|---|---|---|---|---|
| 8 bits | 100 de 180 | 164 de 180 | 100 de 104 | 101 de 104 | 1,6 s |
| 5 bits | 100 de 180 | 171 de 180 | 100 de 104 | 101 de 104 | 1,3 s |

Desglose por tipo de calculo (cifras parciales, la model card queda truncada):

| Archivo | Sumas, de 66 | Fechas, de 66 | Reglas dependientes de calculo, de 48 |
|---|---|---|---|
| 8 bits, sin razonamiento | 36 | 37 | 27 |
| 8 bits, con razonamiento | no disponible (texto truncado en la fuente) | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para texto: 4,3 GB con la cuantizacion de 8 bits y 3,2 GB con la de 5 bits, medidos en una NVIDIA L4.
- Memoria adicional si se cargan imagenes: segun el calculo del autor, aproximadamente 2 GB mas, o 3 GB mas con razonamiento, cuando el codificador de imagen esta presente en la carpeta y se carga.
- GPU: probado en NVIDIA L4; la model card indica ejecucion en GPU NVIDIA y AMD, CPU convencionales y Apple Silicon mediante llama.cpp. No se enumeran modelos concretos recomendados (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Consumer GPU: el modelo cabe en GPU de consumo por tamano (4,3 GB en 8 bits, 3,2 GB en 5 bits), aunque la model card no lista modelos concretos verificados.
- Despliegue: `axv_decide_gguf.py` sobre llama.cpp (version 1.2.0 o posterior), con servicio web local incluido y opcion `--cpu`. La model card indica explicitamente que no se ha probado con Ollama, vLLM ni SGLang.
- Rendimiento: en la NVIDIA L4, el tiempo mediano con razonamiento es de 1,6 s (8 bits) y 1,3 s (5 bits). El autor senala que el archivo de 5 bits es mas rapido en CPU convencional y que en la L4 la velocidad de ambos es similar. Hay un script `speed_test.py` para medir velocidad y memoria en la maquina del usuario.
- Detalle de plataforma: la compilacion lista para Linux con soporte NVIDIA requiere Ubuntu 24.04 o superior; en Ubuntu 22.04 el autor uso la build de conda-forge (`llama.cpp=13636=cuda129*`).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables publicados en la informacion proporcionada (ni parametros, ni contexto, ni benchmarks de alternativas de la misma categoria de "decision model" o juez binario).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AXV-3B-D-GGUF | 3,43 B | 4.096 tokens (texto), 16.384 con imagenes | Apache 2.0 | Hugging Face, formato GGUF | Devuelve probabilidades por opcion; 2 a 26 opciones |
| AXV-3B-D (base) | no disponible en la informacion | mayor segun la model card base | Apache 2.0 | Hugging Face | Version de referencia completa |
| AXV-3B-D-MLX-8bit / 5bit | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face | Versiones para Mac (MLX) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte explicitamente de que hay que usar el script y no una aplicacion de chat: un chat respondera con texto y no devolvera las probabilidades.
- Sin razonamiento, el modelo es debil en aritmetica en una sola pasada (100 de 180 en la prueba de calculo, frente a 164-171 de 180 con razonamiento).
- Con razonamiento, el texto debe mantenerse por debajo de unos 3.700 tokens, porque las notas internas (hasta 360 tokens) cuentan dentro del limite de 4.096.
- El recorte de entradas de texto largas (se conservan los primeros 64 y los ultimos 4.032 tokens, se descarta el centro) puede eliminar informacion relevante de la pregunta.
- Las peticiones con imagenes que superen 16.384 tokens se rechazan, no se truncan.
- La configuracion de temperatura de cada archivo GGUF (`decision_config_gguf.json`) afecta a la confianza de las probabilidades; debe mantenerse junto al modelo.
- La model card remite a la del modelo base para limitaciones, sesgos y datos de entrenamiento; en esta version GGUF no se documentan sesgos conocidos ni evaluaciones por idioma.
- No probado con Ollama, vLLM ni SGLang; el despliegue validado es llama.cpp con el script proporcionado.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales declaradas en la informacion disponible.
- La model card esta truncada en la fuente consultada: no se han podido leer el resto de la seccion de razonamiento ni las secciones posteriores sobre limitaciones, datos de entrenamiento y licencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-GGUF
- Modelo base: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D
- Sitio del proyecto (Hugging Face Spaces): https://huggingface.co/spaces/AXONVERTEX-AI-RESEARCH/AXV-3B-D
- Guia de uso (HOWTO): https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D/blob/main/HOWTO.md
- Versiones para Mac MLX, 8 bits: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-8bit
- Versiones para Mac MLX, 5 bits: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-5bit
- Web del autor: https://axonvertex.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
