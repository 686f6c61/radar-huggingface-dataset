# matsuxr/AvaAvaDance-MotionSuggestion

## Resumen

AvaAvaDance-MotionSuggestion es un paquete de tres artefactos de inferencia (un GGUF, un cabezal ONNX y un desnoisador ONNX) publicado por el usuario matsuxr para la funcion de sugerencia de movimiento offline de la aplicacion de escritorio AvaAvaDance. El sistema convierte una instruccion de texto en japones, ingles, chino o espanol en una propuesta de movimiento de un avatar humanoide en formato SOMA30 a 30 fps.

Tecnicamente es un pipeline de dos etapas: primero un encoder de texto ajustado a partir de google/embeddinggemma-2 produce un embedding de 768 dimensiones con pooling medio y normalizacion L2; despues un cabezal proyecta ese vector a 2048 dimensiones de condicionamiento (1024 para la raiz y 1024 para el cuerpo) y finalmente una exportacion ONNX del desnoisador de nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2 genera la secuencia de poses mediante difusion.

Su relevancia actual es practica: permite animacion procedural controlada por lenguaje natural completamente local, sin dependencias de red, en un entorno de escritorio. Los metadatos del Hub registran 271.002.648 parametros totales y un repositorio de 1,5 GB, con licencias mixtas por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: encoder de texto tipo transformer (EmbeddingGemma 2) + cabezal MLP de condicionamiento + desnoisador de difusion de movimiento Kimodo (SOMA30) |
| Parametros totales | 271.002.648 (suma de pesos registrada en el Hub) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 128 tokens como maximo, incluyendo BOS y EOS |
| Tipos de cuantizacion | Q8_0 para el GGUF del encoder; ONNX en float32 para el cabezal y el desnoisador |
| Idiomas soportados | japones (ja), ingles (en), chino (zh), espanol (es) |
| Licencia | Component-licenses: Apache License 2.0 para el GGUF derivado de EmbeddingGemma 2 y para condition-head-v4.onnx; NVIDIA Open Model License para kimodo-denoiser.onnx |
| Formato de pesos | GGUF (ardy-text-v4-Q8_0.gguf), ONNX (condition-head-v4.onnx, kimodo-denoiser.onnx) |

## Arquitectura y entrenamiento

El paquete no es un unico modelo, sino tres archivos con funciones encadenadas. `ardy-text-v4-Q8_0.gguf` es una version cuantizada a Q8_0 y ajustada de google/embeddinggemma-2 que transforma texto en embeddings de 768 dimensiones; la model card indica que el texto debe ir precedido de `task: sentence similarity | query: `, procesarse en un maximo de 128 tokens con BOS y EOS y agruparse con pooling medio antes de normalizar a L2. `condition-head-v4.onnx` recibe un tensor `embedding` de forma `float32[1,768]` y devuelve `condition` de forma `float32[1,2048]`, donde las 1024 primeras dimensiones condicionan la raiz del esqueleto y las 1024 restantes el resto del cuerpo.

`kimodo-denoiser.onnx` es la exportacion ONNX del desnoisador SOMA30 de nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2. Acepta `motion` con forma `float32[1,T,366]`, `condition` con forma `float32[1,1,2048]` y `timestep` con forma `int64[1]`, y devuelve caracteristicas de pose. La aplicacion AvaAvaDance implementa el muestreo con un DDIM de 100 pasos, actualizando `clean` en cada paso y usando `pose` y `reference` del ultimo paso; la salida es una pose SOMA30 a 30 fps. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de movimiento de avatar humanoide a partir de instrucciones en texto libre, en el formato de esqueleto SOMA30 y con resampleo a 30 fps.
- Extraccion de caracteristicas de texto multilingue en ja, en, zh y es con embeddings de 768 dimensiones, normalizables para similitud coseno.
- Imputacion de condicionamiento de movimiento: el cabezal traduce el embedding hacia 2048 valores separados semanticamente en raiz y cuerpo.
- El pipeline se ejecuta completamente en local, sin llamadas a servicios externos.
- El no se plantea como un modelo de generacion de texto ni de codigo: no incluye capacidades de chat, tool calling, function calling, agentes, vision ni audio, y las etiquetas de think no aparecen en la documentacion.
- El muestreo de difusion es controlable por el implementador: el numero de pasos DDIM es un parametro del sampler (100 en la implementacion de referencia).

## Casos de uso

- Animacion de avatares en aplicaciones de escritorio: el usuario escribe una instruccion ("salta y saluda con la mano") y el pipeline produce una secuencia de pose SOMA30 que el motor de retargeting de AvaAvaDance aplica al avatar, todo sin conexion y con soporte multilingue.
- Prototipado de herramientas de previsualizacion de movimiento: al ser un pipeline de tres archivos en GGUF y ONNX, se puede integrar en herramientas de visionado de esqueletos con un muestreador DDIM minimo y validar poses antes de exportar a un motor 3D.
- Generacion de borradores para captura de movimiento: el modelo aporta una base de movimiento plausible que despues se refina manualmente en animacion, reduciendo el coste de iniciar una animacion desde cero.
- Demos de interaccion gestual controlada por lengua natural: el soporte simultaneo de japones, ingles, chino y espanol permite construir demostraciones de accesibilidad o de interfaces para usuarios que no escriben en el idioma principal de la aplicacion.
- Sistemas de avatares virtuales para entornos educativos: la ventana de 128 tokens es suficiente para describir acciones cortas y concretas, en un escenario donde la reproducibilidad y la inferencia local importan mas que la amplitud semantica.
- Aplicaciones de entrenamiento o rehabilitacion con visualizacion de referencia: se pueden pedir secuencias sencillas y mostrarlas a 30 fps como guia visual, con el caveat de que no hay validacion clinica documentada.
- Sugerencia de movimiento en motores de juego o simuladores con el usuario final como fuente de prompts: el GGUF Q8_0 mantiene un consumo moderado de memoria y el desnoisador ONNX se puede ejecutar en CPU o GPU segun el backend elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/CPU estimada para inferencia: el repositorio ocupa 1,5 GB, de los cuales el GGUF Q8_0 concentra la mayor parte del peso (el encoder ronda los 270 millones de parametros). El cabezal ONNX y el desnoisador son redes pequenas en terminos de memoria, pero la secuencia de movimiento de forma `float32[1,T,366]` crece con T, por lo que la memoria escala con la duracion de la animacion.
- El GGUF Q8_0 de ~270 millones de parametros cabe comodamente en GPUs de consumo (RTX 3060 8 GB, RTX 4060, RTX 4090) y tambien en CPU con backends como llama.cpp. El desnoisador ONNX puede ejecutarse en CPU via ONNX Runtime o en GPU segun el execution provider configurado.
- GPUs recomendadas: no hay recomendaciones oficiales en la documentacion. Por tamano, cualquier GPU con 8 GB o mas es sobrada; el cuello de botella real es el numero de pasos DDIM (100 en la referencia) y los pasos por muestra.
- Cabe en GPU de consumo: si, la restriccion relevante es la duracion de la secuencia y los 100 pasos de difusion, no el tamano de los pesos.
- Opciones de despliegue: llama.cpp u otro runtime GGUF para `ardy-text-v4-Q8_0.gguf`; ONNX Runtime para `condition-head-v4.onnx` y `kimodo-denoiser.onnx`; la implementacion de referencia es C# en Windows (`KimodoMotionSuggestion.cs`). No hay soporte documentado para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AvaAvaDance-MotionSuggestion | 271.002.648 registrados | 128 tokens (encoder de texto) | Pipeline texto -> movimiento SOMA30 | Mixta: Apache 2.0 + NVIDIA Open Model License | Hugging Face, GGUF + ONNX |
| google/embeddinggemma-2 | No disponible en la informacion proporcionada | No disponible | Modelo de embeddings de texto | No disponible en la informacion proporcionada | Hub de Hugging Face |
| nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2 | No disponible en la informacion proporcionada | No disponible | Desnoisador de difusion de movimiento | NVIDIA Open Model License (segun la model card) | Hub de Hugging Face |

No hay otros pipelines de sugerencia de movimiento equivalentes documentados en la informacion disponible; la comparacion mas util es la de los dos modelos base, de los cuales este repositorio ofrece variantes cuantizadas y exportadas a ONNX.

## Limitaciones y advertencias

- Verosimilitud fisica del movimiento no garantizada: la model card describe el muestreo DDIM con 100 pasos y el uso de `pose` y `reference`, pero no documenta control de colisiones, equilibrio ni restricciones articulares; las poses generadas pueden requerir postproceso.
- Ventana de texto limitada: 128 tokens incluyendo BOS y EOS, con un prefijo obligatorio (`task: sentence similarity | query: `) que consume parte del presupuesto, lo que restringe instrucciones largas o compuestas.
- Texto fuera de dominio: el encoder es un modelo de embeddings reutilizado para condicionar movimiento; no hay evaluacion publicada de la calidad de la respuesta ante instrucciones ambiguas o fuera de los cuatro idiomas declarados.
- Dependencia del preprocesado: la model card fija el prefijo, el pooling medio y la normalizacion L2; omitir cualquiera de estos pasos degrada la condicion sin aviso de error.
- Riesgo de alucinacion: no se ha publicado ninguna evaluacion al respecto.
- Licencia mixta y no estandar: el repositorio no usa una licencia unica. El desnoisador ONNX cae bajo NVIDIA Open Model License, cuyos terminos adicionales deben revisarse en `NOTICE.txt` antes de redistribuir o de uso comercial; el GGUF y el cabezal estan bajo Apache 2.0.
- Documentacion en japones: la model card y la documentacion del proyecto estan en japones, con un resumen en ingles; el resto de documentacion tecnica en espanol no esta disponible.
- Acoplamiento a la implementacion: el muestreador DDIM y el retargeting del avatar viven en el codigo de AvaAvaDance (C# en Windows), no en el repositorio de modelos, por lo que reimplementar el pipeline exige portar esa logica.
- Datos de entrenamiento no verificables: no consta el volumen de datos, la composicion del dataset ni si hubo optimizacion por retroalimentacion humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/matsuxr/AvaAvaDance-MotionSuggestion
- Proyecto AvaAvaDance: https://github.com/matsuvr/AvaAvaDance
- Guia de integracion de la sugerencia de movimiento: https://github.com/matsuvr/AvaAvaDance/blob/main/Docs/motion-suggestion.md
- Implementacion del muestreador en C#: https://github.com/matsuvr/AvaAvaDance/blob/main/Native/Desktop/Windows/KimodoMotionSuggestion.cs
- Codigo de escritorio Windows: https://github.com/matsuvr/AvaAvaDance/tree/main/Native/Desktop/Windows
- Aviso legal de componentes y atribuciones: https://huggingface.co/matsuxr/AvaAvaDance-MotionSuggestion/blob/main/NOTICE.txt
- Modelo base de embeddings: https://huggingface.co/google/embeddinggemma-2
- Modelo base del desnoisador: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2
