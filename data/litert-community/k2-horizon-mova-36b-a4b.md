# litert-community/K2-Horizon-MoVA-36B-A4B

## Resumen

K2-Horizon-MoVA-36B-A4B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el Institute of Foundation Models (IFM) y distribuido en el repositorio de la comunidad litert-community en una conversión optimizada para LiteRT-LM, el runtime de inferencia en dispositivo de Google. El modelo cuenta con 36.000 millones de parámetros totales, de los cuales 4.000 millones se activan por token, lo que permite un equilibrio entre capacidad y coste computacional por paso de decodificación.

Esta ficha corresponde a la versión cuantizada en formato `.litertlm` (22,0 GB) preparada para ejecutarse con LiteRT-LM 0.21.0 o superior. El modelo incorpora un modo de razonamiento explícito (etiquetas think) que no puede desactivarse, con tres niveles de esfuerzo configurables (`high`, `medium`, `low`), y está orientado a generación de texto en inglés.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo MoE de 36B en hardware de consumo (GPU de Apple M5 Max con 64 GB de memoria unificada) mediante cuantización mixta int4 y un runtime específico para dispositivos, con un rendimiento medido de 63,0 tokens por segundo en ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles internos no disponibles) |
| Parametros totales | 36.000 millones |
| Parametros activos | 4.000 millones por token |
| Longitud de contexto | 4.096 tokens (compartidos entre pregunta, razonamiento y respuesta) |
| Tipos de cuantizacion | Mixta int4 (`mixed_int4_ekv4096`) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 36.000 millones de parámetros totales y 4.000 millones activos por token. La model card no detalla la composición interna de los expertos, el número de capas ni el mecanismo de enrutamiento. El nombre "MoVA" sugiere una variante de atención o mezcla de expertos, pero no se proporciona documentación técnica al respecto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable en esta distribución es la cuantización mixta int4 combinada con el runtime LiteRT-LM, que permite ejecutar el modelo en memoria unificada de 64 GB con un pico de 23,6 GB en macOS. El modelo incorpora un mecanismo de razonamiento con etiquetas think que se emite antes de la respuesta y que el autor recomienda mantener en nivel `high`.

## Capacidades

- Generacion de texto en ingles con razonamiento explicito previo a la respuesta.
- Modo de pensamiento (etiquetas think) con tres niveles de esfuerzo: `high` (recomendado por el autor), `medium` y `low`.
- Razonamiento aritmetico basico y resolución de problemas de varios pasos (el ejemplo de la model card resuelve un problema de conteo de patas).
- Generacion de respuestas estructuradas en Markdown.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del bloque de pensamiento.
- Capacidades multilingues limitadas al ingles.
- El modelo es exclusivamente de texto: no acepta imagenes, audio ni video.

## Casos de uso

- Razonamiento matematico y aritmetico en dispositivo: el modelo resuelve problemas de varios pasos con un bloque de pensamiento previo, adecuado para asistentes educativos o calculadoras razonadas que se ejecutan localmente sin conexion.
- Asistencia en escritorio para macOS con Apple Silicon: con 23,6 GB de pico de memoria en un M5 Max de 64 GB, puede integrarse en aplicaciones de escritorio que requieran privacidad total y no quieran enviar datos a la nube.
- Prototipado de agentes de razonamiento en local: los tres niveles de esfuerzo permiten ajustar latencia frente a profundidad de razonamiento, util para experimentar con cadenas de pensamiento en entornos de desarrollo.
- Evaluacion de runtimes en dispositivo: sirve como caso de prueba para medir el rendimiento de LiteRT-LM en GPU de Apple Silicon y CPU Linux x86-64, con cifras de referencia publicadas (63,0 tokens/s en M5 Max).
- Generacion de texto tecnico en ingles: respuestas estructuradas en Markdown para documentacion, explicaciones paso a paso o resumenes de preguntas cortas.
- Investigacion sobre cuantizacion mixta int4: el artefacto permite estudiar el impacto de la cuantizacion int4 en un MoE de 36B con 4B activos, comparando el comportamiento del bloque de pensamiento entre niveles de esfuerzo.
- Demostraciones offline en portatiles: al no requerir conexion, es adecuado para talleres o entornos air-gapped donde se necesite un modelo de razonamiento de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica cifra de rendimiento publicada es de inferencia: 63,0 tokens por segundo en la GPU de un Apple M5 Max con 64 GB de memoria, con prompt de 1.024 tokens, respuesta de 256 tokens, contexto de 2.048 y decodificacion greedy (siempre el token mas probable). En CPU Linux x86-64 no se midio la velocidad.

## Requisitos de hardware

- VRAM/memoria estimada: 23,6 GB de pico en macOS con GPU (Apple M5 Max, 64 GB de memoria unificada); hasta 47,4 GB en CPU Linux x86-64.
- GPU recomendadas: Apple M5 Max con 64 GB de memoria unificada (unico entorno GPU probado por el autor). No se probaron GPU dedicadas bajo Linux.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con al menos 32 GB de memoria unificada (el pico medido fue de 23,6 GB). No hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: LiteRT-LM 0.21.0 o superior (unico runtime soportado para el formato `.litertlm`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 63,0 tokens/s en M5 Max con GPU; no disponible en CPU Linux ni en otros equipos.
- Telefonos moviles: no probados por el autor.
- Requisitos de software: Python 3.11 o superior, `litert-lm==0.21.0`, `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B (esta ficha) | 36B | 4B | 4.096 | Apache 2.0 | `.litertlm` (22,0 GB) | Conversion LiteRT-LM del modelo IFM; solo ingles; thinking obligatorio |
| K2-Horizon-7B (litert-community) | 7B (no disponible el detalle de activos) | no disponible | no disponible | no disponible | `.litertlm` (6,66 GB) | Version mas pequena de la misma familia, misma distribucion |
| IFM/K2-Horizon-MoVA-36B-A4B (original) | 36B | 4B | no disponible | Apache 2.0 | no disponible | Modelo base sin convertir a LiteRT-LM |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo piensa antes de responder y el pensamiento no puede desactivarse; esto consume tokens del presupuesto de 4.096 compartido entre pregunta, razonamiento y respuesta.
- Con contexto de 4.096 tokens, las preguntas deben ser cortas; cuando se agotan los tokens, la respuesta se corta sin aviso de error.
- Solo admite texto; no hay soporte multimodal.
- Solo ingles: no se documenta soporte de otros idiomas.
- El script de ejemplo `run.py` responde una unica pregunta y no es un chat multi-turno.
- En CPU Linux x86-64 el consumo de memoria llega a 47,4 GB, lo que lo hace inviable en equipos con menos RAM.
- No se ha probado en telefonos moviles ni en GPU dedicadas bajo Linux.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversion de un modelo base de IFM conviene verificar los terminos del modelo original.
- El archivo requiere LiteRT-LM 0.21.0 o superior; versiones anteriores no son compatibles.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/litert-community/K2-Horizon-MoVA-36B-A4B
- Modelo base IFM: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- Modelo hermano mas pequeno: https://huggingface.co/litert-community/K2-Horizon-7B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
