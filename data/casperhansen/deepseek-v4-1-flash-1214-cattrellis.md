# casperhansen/DeepSeek-V4.1-Flash-1214-CatTrellis

## Resumen

DeepSeek-V4.1-Flash-1214-CatTrellis es una cuantizacion del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario casperhansen (autor del proyecto DwarfTree/CatTrellis). El modelo emplea una tecnica propia de cuantizacion con asignacion mixta de tasas de bits guiada por sensibilidad, inicializacion block-LDLQ bilateral (YAQA), reconstruccion por ventana deslizante y destilacion KL end-to-end en dos fases, incluyendo una fase final de destilacion on-policy (OPD, Forward KL, con codigos trellis congelados).

La relevancia practica reside en que permite servir el modelo base en vLLM con un peso comprimido notablemente menor (el repositorio ocupa 850,5 GB en total, repartido entre varias ramas de tasas de bits), manteniendo la licencia MIT heredada del modelo original. Se publican cuatro ramas de cuantizacion: `1.76bpw`, `2.05bpw`, `2.25bpw` y `3.0bpw`, cada una en su propia revision del repositorio, lo que permite elegir el compromiso entre calidad y huella de memoria.

El modelo esta pensado para despliegue en produccion con vLLM, con soporte de paralelismo tensorial y de expertos, y con decodificacion especulativa mediante el metodo `dspark` (3 tokens especulativos). No se dispone de datos publicados sobre arquitectura interna, numero de parametros, contexto o idiomas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; cuantizacion CatTrellis con block-LDLQ y trellis) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CatTrellis en tasas de 1.76 bpw, 2.05 bpw, 2.25 bpw y 3.0 bpw (ramas independientes) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | pesos cuantizados para vLLM (libreria `vllm`; formato exacto no disponible) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. El proceso CatTrellis parte del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y aplica asignacion de tasas de bits mixta guiada por sensibilidad, inicializacion block-LDLQ bilateral (YAQA), reconstruccion por ventana deslizante, destilacion KL end-to-end en Stage 2 con calibracion de parada estacionaria, y una fase Stage 2.5 de destilacion on-policy suave (OPD, Forward KL) con los codigos trellis congelados.

La arquitectura interna del modelo base (transformer, MoE, hibrida, etc.), el numero de tokens de entrenamiento y la composicion del dataset no se detallan en la informacion disponible. El despliegue recomendado por el autor usa vLLM con `--tensor-parallel-size 8` y `--enable-expert-parallel`, lo que sugiere que el modelo base emplea mezcla de expertos, aunque este dato no se confirma explicitamente en la model card.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214, no detalladas en la informacion disponible.
- Codigo y matematicas: no confirmado explicitamente; la evaluacion prevista en la model card es Terminal-Bench 4.1, orientada a tareas de terminal y agentes.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: orientado a tareas de tipo Terminal-Bench, segun la evaluacion planificada.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa: soportada en vLLM mediante el metodo `dspark` con 3 tokens especulativos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue en produccion con vLLM: el modelo se sirve con `vllm serve` usando paralelismo tensorial de 8 y paralelismo de expertos, adecuado para infraestructura multi-GPU en centros de datos.
- Evaluacion de tecnicas de cuantizacion extrema: las cuatro ramas (1.76 a 3.0 bpw) permiten comparar el impacto de la tasa de bits en tareas de agentes mediante los artefactos archivados en `casperhansen/CatTrellis-results`.
- Investigacion en compresion de modelos: la combinacion de block-LDLQ, trellis y destilacion OPD sirve como referencia reproducible para estudiar cuantizacion post-entrenamiento de modelos grandes.
- Tareas de terminal y agentes autonomos: la evaluacion prevista en Terminal-Bench 4.1 indica que el modelo esta orientado a ejecucion de comandos y flujos multi-paso en entornos de terminal.
- Servicio con decodificacion especulativa: la configuracion `dspark` con 3 tokens especulativos reduce la latencia en generacion autoregresiva en despliegues vLLM.
- Seleccion de compromiso calidad/memoria: en entornos con VRAM limitada se puede escoger la rama de 1.76 bpw; en entornos con mas recursos, la de 3.0 bpw para maxima fidelidad al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de evaluacion se poblarán tras completar las ejecuciones de Terminal-Bench 4.1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repositorio completo ocupa 850,5 GB repartido entre cuatro ramas, por lo que cada rama individual es sustancialmente menor, pero el tamano exacto por rama no se detalla.
- GPU recomendadas: el autor recomienda despliegue con `--tensor-parallel-size 8` y `--enable-expert-parallel`, lo que implica al menos 8 GPU de clase centro de datos (A100, H100 o similar).
- GPU de consumo: no se confirma que quepa en GPU consumer; el requisito de 8 GPU en paralelo sugiere que no es viable en una unica RTX 4090.
- Opciones de despliegue: vLLM con la extension `cattrellis[serve]` instalada desde el repositorio DwarfTree; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona soporte de decodificacion especulativa `dspark` con 3 tokens especulativos para mejorar latencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base o de las ramas cuantizadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; dependen del modelo base DeepSeek-V4.1-Flash-1214.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: licencia MIT heredada del modelo base, permisiva para uso comercial; conviene verificar la licencia del modelo base original.
- Caveats de produccion: requiere la libreria `cattrellis` desde un repositorio Git (no un paquete publicado en PyPI), lo que introduce dependencia de una fuente externa; el despliegue exige al menos 8 GPU y la rama de cuantizacion debe seleccionarse explicitamente via `--revision`.
- Evaluaciones pendientes: los resultados de Terminal-Bench 4.1 aun no estan publicados, por lo que no hay evidencia publicada del impacto de la cuantizacion en calidad.
- Repositorio recien creado (0 descargas, 0 likes) y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/casperhansen/DeepSeek-V4.1-Flash-1214-CatTrellis
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio CatTrellis / DwarfTree: https://github.com/casper-hansen/DwarfTree
- Resultados de evaluacion: https://huggingface.co/datasets/casperhansen/CatTrellis-results
