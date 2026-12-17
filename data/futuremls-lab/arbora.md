# FutureMLS-Lab/Arbora

## Resumen

Arbora es un conjunto de pesos entrenados publicado por FutureMLS-Lab que acompaña al artículo "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters" (arXiv:2611.38735). No es un modelo de lenguaje generativo independiente, sino un conjunto de drafters (borradores), path scorers y expertos Arbora diseñados para acelerar la inferencia de modelos objetivo mediante decodificación especulativa con drafters de difusión por bloques.

El repositorio agrupa pesos para tres modelos objetivo distintos: Qwen3-8B, Qwen3.8-27B y MiniMax-M3.1-Flash. Cada carpeta contiene el drafter DFlash2, el path scorer y los expertos Arbora que permiten seleccionar entre múltiples candidatos de especulación. El tamaño total del repositorio es de 31,8 GB y los pesos están en formato safetensors.

La relevancia de Arbora radica en que propone una mezcla de especuladores consciente de candidatos para drafters de difusión por bloques, una técnica que busca reducir la latencia de generación sin modificar el modelo objetivo. Los pesos se publican bajo licencias mixtas: Apache-2.0 para los modelos Qwen y MiniMax Community License (solo uso no comercial) para MiniMax-M3.1-Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafters de difusión por bloques (DFlash2) con mezcla de especuladores Arbora y path scorer |
| Parametros totales | No disponible (el repositorio contiene múltiples conjuntos de pesos; tamaños por carpeta entre 0,16 GB y 8,93 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache-2.0 (Qwen3-8B y Qwen3.8-27B) y MiniMax Community License, solo uso no comercial (MiniMax-M3.1-Flash) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arbora se basa en drafters de difusión por bloques (DFlash2) que generan bloques de tokens candidatos de forma paralela para que el modelo objetivo los verifique mediante decodificación especulativa. Sobre esa base, el artículo introduce una mezcla de especuladores consciente de candidatos: varios expertos Arbora compiten por proponer el mejor bloque candidato y un path scorer evalúa las rutas de especulación para seleccionar la más prometedora.

Los pesos publicados corresponden a los drafters, path scorers y expertos Arbora empleados en los resultados principales del artículo. Para Qwen3-8B se incluye además el drafter DFlash2 con su selector de ruta, el path scorer y los expertos Arbora. Para Qwen3.8-27B se parte de z-lab/Qwen3.8-27B-DFlash2 entrenado tres épocas adicionales en el formato de la librería speculators. Para MiniMax-M3.1-Flash se publican el path scorer y los expertos Arbora sin la embedding ni la cabeza de salida del modelo objetivo, que el servidor toma del propio objetivo.

El repositorio también incluye los pesos finales de tres ejecuciones de aprendizaje online descritas en el texto principal del artículo: DFlash2 con todo el drafter entrenado, el nuevo experto Arbora y el nuevo experto Arbora con path scorer. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa con drafters de difusión por bloques.
- Selección de candidatos mediante path scorer entrenado para evaluar rutas de especulación.
- Mezcla de especuladores (expertos Arbora) para elegir entre múltiples borradores candidatos.
- Aprendizaje online de nuevos expertos y del drafter, con pesos finales publicados para tres ejecuciones.
- Compatibilidad con tres modelos objetivo: Qwen3-8B, Qwen3.8-27B y MiniMax-M3.1-Flash.
- Integración con la librería speculators para el formato de los drafters.
- No es un modelo de generación de texto autónomo: no ofrece tool calling, agentes, visión ni capacidades multilingües propias.

## Casos de uso

- Servicio de inferencia de baja latencia con Qwen3-8B: cargar el drafter DFlash2 y los expertos Arbora para reducir el tiempo por token en despliegues de chat o completado, aprovechando que los pesos están bajo Apache-2.0.
- Aceleración de modelos de 27B en producción: usar el drafter Qwen3.8-27B junto con el path scorer para servir un modelo grande con menor latencia sin cambiar el modelo objetivo.
- Evaluación de investigación en decodificación especulativa: reproducir las filas de las tablas del artículo cargando las carpetas concretas indicadas en el repositorio de código.
- Aprendizaje online de especuladores: partir de los pesos de las ejecuciones online para entrenar nuevos expertos Arbora sobre dominios específicos.
- Integración en frameworks de serving: construir los ficheros de serving a partir de los pesos publicados siguiendo las instrucciones del repositorio de código.
- Experimentación con MiniMax-M3.1-Flash en entornos no comerciales: emplear el path scorer y los expertos Arbora para estudiar el rendimiento de la mezcla de especuladores en un modelo de mayor escala.
- Benchmarking reproducible: combinar los pesos con los ficheros públicos de benchmark del dataset FutureMLS-Lab/arbora-public-benchmarks para comparar configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a las tablas del artículo arXiv:2611.38735 y a los ficheros públicos de benchmark en el dataset FutureMLS-Lab/arbora-public-benchmarks, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del conjunto de pesos cargado. Los path scorers ocupan entre 0,16 GB y 0,26 GB; los drafters entre 2,34 GB y 8,93 GB; los expertos Arbora entre 3,85 GB y 6,52 GB. A ello hay que sumar la VRAM del modelo objetivo (Qwen3-8B, Qwen3.8-27B o MiniMax-M3.1-Flash).
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los pesos, los conjuntos para Qwen3-8B y Qwen3.8-27B podrían caber en GPUs consumer de gama alta junto con el modelo objetivo, pero no hay datos oficiales que lo confirmen.
- Cabe en consumer GPU: no disponible de forma explícita; los pesos de Qwen3-8B (2,34-3,85 GB) son compatibles con GPUs de 16-24 GB si se suma el modelo objetivo cuantizado, pero es una estimación no confirmada.
- Opciones de despliegue: librería speculators para el formato de los drafters; el repositorio de código indica cómo construir los ficheros de serving. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arbora (Qwen3-8B) | Drafters + path scorer + expertos | 2,34-3,85 GB por conjunto | No disponible | Apache-2.0 | Hugging Face |
| Arbora (Qwen3.8-27B) | Drafters + path scorer + expertos | 6,52-8,93 GB por conjunto | No disponible | Apache-2.0 | Hugging Face |
| Arbora (MiniMax-M3.1-Flash) | Path scorer + expertos | 0,21-6,51 GB | No disponible | MiniMax Community License (no comercial) | Hugging Face |
| DFlash2 (z-lab/Qwen3-8B-DFlash-b16) | Drafter de difusión por bloques | No disponible | No disponible | No disponible | Hugging Face |
| DFlash2 (z-lab/Qwen3.8-27B-DFlash2) | Drafter de difusión por bloques | No disponible | No disponible | No disponible | Hugging Face |
| DFlash2 (incoai/MiniMax-M3.1-Flash-DFlash2) | Drafter de difusión por bloques | No disponible | No disponible | No disponible | Hugging Face |

Arbora se diferencia de los drafters DFlash2 base en que añade path scorer y expertos Arbora para seleccionar entre candidatos. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo independiente: requiere un modelo objetivo (Qwen3-8B, Qwen3.8-27B o MiniMax-M3.1-Flash) para funcionar.
- La carpeta minimax-m3.1-flash está bajo MiniMax Community License y es solo para uso no comercial.
- El drafter GLM-5.3-Flash DFlash2 (CC BY-NC-ND 4.0) no permite distribuir pesos derivados, por lo que su path scorer y expertos Arbora no están en el repositorio; deben entrenarse desde el código.
- Los pesos de MiniMax-M3.1-Flash no incluyen la embedding ni la cabeza de salida del modelo objetivo; el servidor debe tomarlas del objetivo.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- No se han publicado benchmarks en la información disponible; cualquier afirmación de rendimiento debe verificarse contra el artículo y el dataset de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/FutureMLS-Lab/Arbora
- Artículo arXiv: https://arxiv.org/abs/2611.38735
- Repositorio de código: https://github.com/FutureMLS-Lab/Arbora
- Documentación de pesos entrenados: https://github.com/FutureMLS-Lab/Arbora/blob/main/docs/models-and-data.md#trained-weights
- Dataset de benchmarks públicos: https://huggingface.co/datasets/FutureMLS-Lab/arbora-public-benchmarks
- Modelo base Qwen3-8B DFlash: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Modelo base Qwen3.8-27B DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo base MiniMax-M3.1-Flash DFlash2: https://huggingface.co/incoai/MiniMax-M3.1-Flash-DFlash2
