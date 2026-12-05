# 1bit-MONSTER/Llama-3.2-3B-Instruct-GGUF

## Resumen

Este repositorio es un espejo (re-host) del archivo GGUF `Llama-3.2-3B-Instruct-Q4_K_M.gguf` cuantizado por bartowski a partir de `meta-llama/Llama-3.2-3B-Instruct`, el modelo instructivo de 3.212.749.888 parametros publicado por Meta. El autor del repo, 1bit-MONSTER, no ha recuantizado ni reconvertido los pesos: redistribuye los bytes originales de bartowski en una revision concreta y anade mediciones de rendimiento propias para su motor de inferencia (1bit engine).

El interes de esta ficha no esta en el modelo en si, sino en la advertencia de calidad que acompana al archivo: el autor declara que este Q4_K_M queda por debajo de su umbral interno de calidad, con un 93,0 % de coincidencia en top-1 (KLD media de 0,0202) frente al BF16 del modelo base, medido sobre 16 fragmentos de 512 tokens de wikitext-2 en CPU. Su criterio para una cuantizacion "anunciada" es del 95 %, por lo que recomienda usar Q8_0 o superior si se busca fidelidad.

Se trata, por tanto, de un artefacto de distribucion para el motor de 1bit-MONSTER sobre hardware Strix Halo, con metricas de throughput medidas en 2026-09 con un backend Vulkan que ya ha sido retirado del motor. La relevancia practica es limitada: sirve como referencia de rendimiento y como ejemplo de evaluacion de cuantizaciones, no como una cuantizacion recomendada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (Llama 3.2, segun modelo base) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF |
| Tamano del repo | 2,0 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Cuantizador original | bartowski (revision 5ab33fa94d1d04e903623ae72c95d1696f09f9e8) |
| Descargas / likes | 193 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base de Meta: un transformer decoder-only de 3.212.749.888 parametros en la familia Llama 3.2, ajustado con instrucciones. Este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original; esos datos deben consultarse en la model card de `meta-llama/Llama-3.2-3B-Instruct`.

La unica contribucion tecnica del repo es la evaluacion de la cuantizacion Q4_K_M: 93,0 % de coincidencia top-1 y KLD media de 0,0202 frente al BF16, sobre 16 ventanas de 512 tokens de wikitext-2 ejecutadas en CPU el 2026-11-29. El autor fija su umbral de aceptacion en el 95 % de coincidencia top-1, de modo que este archivo queda por debajo. El proceso de cuantizacion en si (metodo, imatrix, parametros) no se documenta aqui; la etiqueta `imatrix` aparece en los tags del repo, pero sin detalle de como se genero la matriz de importancia.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del ajuste instructivo del modelo base.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 3B parametros.
- Generacion de codigo y matematicas a nivel basico; no hay evaluacion publicada en este repo.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en este repositorio.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, vision o audio: no disponibles.
- Ejecucion en el motor 1bit engine mediante la ruta llama.cpp GGUF sobre dispositivo HRX GPU.

## Casos de uso

- Evaluacion de cuantizaciones: usar este archivo como referencia para medir la perdida de fidelidad de Q4_K_M frente a BF16 con wikitext-2 y decidir si conviene subir a Q8_0 en un despliegue concreto.
- Pruebas de integracion del motor 1bit engine: validar la ruta llama.cpp GGUF sobre HRX GPU con un modelo pequeno y un unico archivo de 2 GB antes de pasar a modelos mayores.
- Prototipado rapido en local: generar borradores de texto y respuestas conversacionales en maquinas con poca VRAM, aceptando la perdida de calidad documentada.
- Clasificacion y extraccion de informacion simple: tareas de etiquetado o resumen de fragmentos cortos donde el coste computacional importa mas que la fidelidad fina.
- Benchmarking de hardware Strix Halo: reproducir las cifras de pp512 y tg128 como linea base de throughput del equipo.
- Docencia y experimentacion: comparar el comportamiento de un mismo modelo en Q4_K_M y Q8_0 para ilustrar el impacto de la cuantizacion en la calidad de salida.

## Benchmarks y rendimiento

El unico dato de calidad publicado es la comparacion de la cuantizacion frente al BF16 del modelo base:

| Metrica | Valor | Umbral del autor |
|---|---|---|
| Coincidencia top-1 | 93,0 % | 95 % |
| KLD media | 0,0202 | no disponible |
| Metodo | 16 x 512 tokens, wikitext-2, CPU, 2026-11-29 | no disponible |

Rendimiento de inferencia medido en Strix Halo con backend Vulkan (2026-09, backend ya retirado del motor):

| Metrica | Valor |
|---|---|
| pp512 (prefill) | 2775 tok/s |
| tg128 (generacion) | 85,8 tok/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,0 GB para el archivo Q4_K_M, mas overhead de contexto KV cache; el repo no detalla el consumo real.
- GPU recomendadas: el autor solo documenta ejecucion en Strix Halo mediante la ruta HRX GPU del motor 1bit; no hay lista de GPU compatibles.
- GPU de consumo: por tamano, el archivo cabe en cualquier GPU con 4 GB o mas de VRAM, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: 1bit engine (`1bit serve -m ... --device hrx`) y, por ser GGUF estandar, llama.cpp y derivados; vLLM y TGI no estan documentados para este archivo.
- Latencia y throughput: 2775 tok/s en prefill y 85,8 tok/s en generacion sobre Strix Halo con Vulkan; las cifras para la ruta HRX actual estan pendientes de re-medicion segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Llama-3.2-3B-Instruct Q4_K_M, re-host) | 3,21B | no disponible | Q4_K_M | llama3.2 | Hugging Face, 193 descargas |
| bartowski/Llama-3.2-3B-Instruct-GGUF | 3,21B | no disponible | multiple (Q2 a Q8, incluido Q4_K_M) | llama3.2 | Hugging Face, origen de estos bytes |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible | BF16 original | llama3.2 | Hugging Face, modelo oficial |

La diferencia practica frente a bartowski es la medicion de calidad y rendimiento anadida; frente al modelo oficial, la perdida de fidelidad cuantificada en el 93,0 % de coincidencia top-1. No se dispone de datos para comparar con alternativas de otro fabricante en la misma franja de 3B parametros.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: 93,0 % de coincidencia top-1 frente al 95 % exigido; se recomienda Q8_0 o superior para uso con requisitos de fidelidad.
- Modelo de 3B parametros: capacidad limitada de razonamiento, matematicas y codigo en comparacion con modelos mayores; riesgo elevado de alucinacion en tareas de conocimiento especializado.
- Sin datos publicados sobre sesgos, idiomas soportados ni evaluaciones de seguridad en este repositorio.
- Las metricas de throughput corresponden a un backend Vulkan retirado del motor; no son representativas del rendimiento actual en la ruta HRX GPU.
- Licencia Llama 3.2 Community License: exige atribucion "Built with Llama" y una licencia separada si el producto o servicio supera los 700 millones de usuarios activos mensuales.
- Al ser un re-host sin modificaciones, cualquier problema de la cuantizacion original de bartowski se hereda sin cambios.
- El repositorio tiene 0 likes y 193 descargas, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia del modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt
- Cuantizacion original de bartowski: https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Pagina del autor con familias de modelos: https://huggingface.co/1bit-MONSTER#families
