# beezu/G4-LuneLight-v1.1-31B-mlx-6bit-gs32

## Resumen

G4-LuneLight-v1.1-31B-mlx-6bit-gs32 es una cuantizacion en formato MLX de 6 bits del modelo zerofata/G4-LuneLight-v1.1-31B, un modelo de lenguaje de aproximadamente 30.700 millones de parametros construido sobre la arquitectura Gemma 4. La conversion la ha realizado el usuario beezu mediante la libreria mlx-lm en su version 0.32.2, aplicando una cuantizacion de grupo con tamano de grupo 32 (gs32) y precision de 6 bits. El resultado es un artefacto de 30,7 GB pensado para ejecutarse en hardware Apple Silicon a traves del framework MLX.

El modelo resuelve el problema de desplegar un modelo de gran tamano (31B) en equipos con memoria unificada de Apple, donde el formato nativo de pesos (probablemente bf16, que rondaria los 61 GB) no cabria en configuraciones de consumo. La cuantizacion a 6 bits reduce el peso a la mitad aproximadamente, manteniendo una fidelidad superior a las cuantizaciones de 4 bits habituales. El modelo base es un ajuste fino de tipo conversacional y de generacion de texto, con licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de cuantizacion concreto y sus caracteristicas tecnicas; por otro, advierte de que la informacion publicada por el autor es muy escasa (sin datos de entrenamiento, benchmarks ni idiomas declarados), por lo que muchas especificaciones deben marcarse como no disponibles. El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto reciente y practicamente sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, segun tags del repo) |
| Parametros totales | 30.697.345.280 (30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits con group size 32 (MLX); el modelo base admite otras cuantizaciones no documentadas aqui |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

La arquitectura del modelo base corresponde a la familia Gemma 4, segun la etiqueta `gemma4` del repositorio. Se trata de un transformer decoder-only de 30.700 millones de parametros. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (si usa atencion local/global alternada como otras variantes de Gemma) ni sobre si incorpora innovaciones como decodificacion especulativa o atencion lineal. La model card original no aporta estos detalles.

En cuanto al entrenamiento, la informacion disponible no incluye el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. El nombre "LuneLight" y el sufijo "v1.1" sugieren un ajuste fino sobre una base Gemma 4, pero no se documenta el proceso. La unica innovacion tecnica verificable en este artefacto es la cuantizacion MLX de 6 bits con group size 32, que agrupa los pesos en bloques de 32 elementos para compartir escala, un compromiso entre la fidelidad de 8 bits y el ahorro de memoria de 4 bits.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y las etiquetas incluyen "conversational", lo que indica uso previsto para dialogos multi-turno.
- Razonamiento y generacion de codigo: no hay documentacion explicita, pero por herencia de la familia Gemma 4 se espera capacidad general de razonamiento y codigo; no verificable con los datos disponibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta relleno).
- Capacidades especiales (modo thinking, vision, audio): no disponible; el pipeline es solo de texto.
- Ejecucion en Apple Silicon: capacidad operativa garantizada por el formato MLX, que permite inferencia nativa en chips M-series.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse integramente en un Mac con memoria unificada suficiente (32 GB o mas segun la cuantizacion) usando MLX, lo que permite un asistente privado sin conexion a la nube y sin enviar datos a terceros.
- Prototipado de aplicaciones de chat en escritorio: desarrolladores que quieran iterar sobre una app de escritorio para macOS pueden usar este artefacto con mlx-lm para generar respuestas en local, reduciendo costes de API durante el desarrollo.
- Generacion de texto asistida en entornos con requisitos de privacidad: al ejecutarse en local, es adecuado para redactar borradores sobre documentos sensibles que no deben salir del equipo.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este artefacto de 6 bits gs32 como punto de comparacion frente a cuantizaciones de 4 y 8 bits del mismo modelo base para medir la perdida de calidad.
- Fine-tuning ligero o experimentacion con MLX: el formato y la libreria permiten adaptar el modelo con tecnicas de MLX (LoRA, por ejemplo) en hardware Apple, sirviendo de base para experimentos de ajuste.
- Educacion e investigacion sobre cuantizacion: util para estudiar el impacto del group size 32 frente a otros tamanos de grupo en la perplejidad y la calidad de generacion.
- Despliegue en estaciones de trabajo sin GPU dedicada: equipos Apple con memoria unificada pueden servir el modelo sin necesidad de tarjetas NVIDIA, ampliando el acceso a modelos de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del artefacto cuantizado ni la del modelo base incluyen tablas de MMLU, HumanEval, GSM8K u otras metricas. Tampoco se documenta la perdida de calidad introducida por la cuantizacion a 6 bits.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 30,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre para cargar los pesos, mas overhead para el contexto y el estado de inferencia; en la practica se recomienda un minimo de 36-40 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon con memoria unificada amplia, como M2 Max/Ultra, M3 Max/Ultra o M4 Max/Ultra; el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB (RTX 4090) en su formato MLX; en Apple Silicon, si en configuraciones de 48 GB o mas.
- Opciones de despliegue: mlx-lm (libreria nativa del artefacto), y herramientas compatibles con MLX como mlx-lm.server para servir una API compatible con OpenAI; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beezu/G4-LuneLight-v1.1-31B-mlx-6bit-gs32 | 30,7B | no disponible | MLX safetensors 6 bits | Apache 2.0 | Hugging Face |
| zerofata/G4-LuneLight-v1.1-31B (base) | 30,7B | no disponible | safetensors (bf16 presumiblemente) | Apache 2.0 | Hugging Face |
| Otros modelos Gemma 4 de ~31B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria. La comparacion mas directa es con el modelo base sin cuantizar, del que este artefacto deriva.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta datos de entrenamiento, idiomas, contexto ni benchmarks, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion: como todo modelo de lenguaje generativo, puede producir contenido facticamente incorrecto; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Sesgos conocidos: no documentados; al desconocerse la composicion del dataset de entrenamiento, no se pueden anticipar sesgos de genero, raza o idioma.
- Perdida por cuantizacion: la cuantizacion a 6 bits con group size 32 introduce una degradacion de calidad respecto al modelo base que no ha sido medida ni publicada.
- Restricciones de plataforma: el formato MLX limita el uso a hardware Apple Silicon; no es portable a GPUs NVIDIA sin conversion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base y los datos de entrenamiento no impongan restricciones adicionales no reflejadas en la model card.
- Sin validacion comunitaria: cero descargas y cero likes indican que el artefacto no ha sido probado por terceros; no se recomienda para produccion sin evaluacion propia.
- Idiomas: al no declararse idiomas soportados, no se garantiza un rendimiento adecuado en castellano ni en otras lenguas distintas del ingles.

## Enlaces

- Repositorio del artefacto cuantizado: https://huggingface.co/beezu/G4-LuneLight-v1.1-31B-mlx-6bit-gs32
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
