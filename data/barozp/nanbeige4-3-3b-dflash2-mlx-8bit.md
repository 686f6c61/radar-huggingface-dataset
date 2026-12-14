# barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit

## Resumen

Nanbeige4.3-3B-Dflash2-MLX-8bit es una conversion a 8 bits en formato MLX del modelo borrador (draft model) oficial de Nanbeige para decodificacion especulativa, publicado por el usuario barozp. No es un modelo generativo autonomo: es un modelo auxiliar de tipo DFlash2 (block-diffusion draft) disenado para acelerar la inferencia del modelo objetivo Nanbeige4.3-3B mediante decodificacion especulativa. El modelo base fue entrenado por Nanbeige; esta version solo aplica cuantizacion afin de 8 bits sobre las proyecciones lineales para su uso en Apple Silicon.

El modelo borrador original tiene 872 millones de parametros y una arquitectura DFlash2DraftModel con 5 capas de atencion completa, convoluciones agrupadas y un selector de candidatos de bajo rango. El modelo objetivo es un transformer con bucles (22 capas ejecutadas dos veces) de 3B parametros no de embedding. Esta version MLX 8-bit ocupa 1024,2 MiB y esta pensada para usuarios que quieren un borrador mas cercano al BF16 original que la variante de 4 bits del mismo autor.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversion sin mediciones publicadas de calidad, velocidad ni tasa de aceptacion. Su interes radica en habilitar decodificacion especulativa en hardware Apple Silicon, un ecosistema donde las herramientas de despliegue son mas limitadas que en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (block-diffusion draft model, 5 capas de atencion completa con convolucion agrupada y selector de candidatos de bajo rango) |
| Parametros totales | 872M (modelo borrador de origen); el recuento del repo no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con group_size=64 en 35 proyecciones lineales; 46 tensores restantes en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 1024,2 MiB |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa basado en difusion por bloques (DFlash2). Consta de 5 capas de atencion completa con convoluciones causales agrupadas y un selector de candidatos de bajo rango (selector_rank=256, selector_top_k=16). La configuracion DFlash2 se conserva en config.json con block_size=8 y target_layer_ids=[1, 10, 22, 32, 40], que corresponden a posiciones en las 44 capas desenrolladas del objetivo (22 capas ejecutadas dos veces). El token de mascara es 166143.

El entrenamiento del borrador fue realizado por Nanbeige para el objetivo Nanbeige4.3-3B; esta version no reentrena nada. La conversion aplica cuantizacion afin round-to-nearest de MLX sobre 35 proyecciones de atencion y MLP, copiando sin cambios los tensores restantes (normas, proyector de fusion fc, convoluciones y selector). No se uso datos de calibracion. La herramienta empleada fue mlx 0.32.5 en un entorno Google Colab A100 el 9 de diciembre de 2026. La revision del modelo fuente no se registro.

## Capacidades

- No genera texto de forma autonoma: requiere un runtime con soporte DFlash2 y un modelo objetivo Nanbeige4.3-3B.
- Acelera la decodificacion especulativa proponiendo tokens candidatos que el modelo objetivo verifica.
- Soporta los idiomas del modelo objetivo: ingles y chino.
- Integracion con el ecosistema MLX para Apple Silicon.
- No dispone de tool calling, vision, audio ni modo de razonamiento propio; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Mac: usar este borrador junto al objetivo Nanbeige4.3-3B-MLX-8bit en un runtime con soporte DFlash2 para reducir la latencia de generacion en equipos Apple Silicon.
- Despliegue de asistentes conversacionales en local: al reducir el coste por token generado, permite servir conversaciones multi-turno en hardware de consumo Apple.
- Prototipado de pipelines de decodificacion especulativa: sirve para experimentar con la integracion DFlash2 en MLX antes de adoptar la variante de 4 bits medida.
- Investigacion sobre tasa de aceptacion: util para medir como afecta la cuantizacion a 8 bits del borrador frente al BF16 en la longitud de aceptacion, un dato que el autor no proporciono.
- Evaluacion comparativa de cuantizaciones: permite contrastar el borrador 8-bit con el 4-bit del mismo autor en terminos de fidelidad y velocidad.
- Generacion de texto en chino e ingles con el objetivo emparejado: el borrador hereda el soporte bilingue del objetivo, util para aplicaciones de traduccion o redaccion en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se midio la fidelidad frente al borrador BF16 (KLD), ni la longitud de aceptacion con ningun objetivo, ni la velocidad o memoria con ningun dispositivo, ni la calidad de salida con el borrador activado.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 1024,2 MiB en 8-bit; el consumo total depende del modelo objetivo Nanbeige4.3-3B que se cargue en paralelo.
- GPU recomendadas: hardware Apple Silicon con soporte MLX; no se documentan requisitos para CUDA en esta build.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar borrador y objetivo.
- Opciones de despliegue: oMLX 0.8.6rc1 con parche local para DFlash2 (no probado con esta build); mlx-lm solo ejecuta el objetivo, no el par especulativo; LM Studio no probado.
- Latencia y throughput: no medidos para esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit (este) | 872M (borrador) | no disponible | 8-bit MLX | Apache-2.0 | Sin mediciones |
| barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit | 872M (borrador) | no disponible | 4-bit MLX | Apache-2.0 | Medido por el autor |
| aj9o9/Nanbeige4.3-3B-Dflash2-GGUF | 872M (borrador) | no disponible | GGUF | Apache-2.0 | Para llama.cpp, no comparado |
| Nanbeige/Nanbeige4.3-3B-Dflash2 (original) | 872M (borrador) | no disponible | BF16 | Apache-2.0 | Para SGLang y vLLM |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un runtime con soporte DFlash2 y el objetivo Nanbeige4.3-3B no produce salida util.
- Calidad no medida: no se evaluo la fidelidad frente al borrador BF16 ni la tasa de aceptacion con ningun objetivo.
- Sin registro de ejecucion: no consta que esta build se haya ejecutado en ningun runtime tras la conversion.
- Compatibilidad limitada: mlx-lm no soporta el par especulativo; solo oMLX con un parche local no upstream lo ha ejecutado (y con la variante de 4 bits).
- Riesgo en objetivos abliterated: el borrador se entreno para el modelo original, por lo que la aceptacion con variantes sin censura es desconocida.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de mediciones desaconseja su adopcion en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit
- Modelo borrador original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante 4-bit medida: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit
- Objetivo MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
- Objetivo MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Objetivo sin censura MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Objetivo sin censura MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Build GGUF del borrador: https://huggingface.co/aj9o9/Nanbeige4.3-3B-Dflash2-GGUF
- Coleccion del autor: https://huggingface.co/collections/barozp/nanbeige43-3b
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
