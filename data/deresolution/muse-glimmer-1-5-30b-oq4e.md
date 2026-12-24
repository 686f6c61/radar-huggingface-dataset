# deresolution/Muse-Glimmer-1.5-30B-oQ4e

## Resumen
Muse-Glimmer-1.5-30B-oQ4e es un checkpoint cuantizado de Muse-Glimmer 1.5 30B, un modelo de lenguaje publicado en Hugging Face por el usuario deresolution. Se trata de una reproducción mezclada en precisión mixta del modelo original, generada con la herramienta oQ (oMLX v0.8.9) y distribuida en formato MLX, lo que la orienta al ecosistema de Apple Silicon. El repositorio aparece el 24 de diciembre de 2026 y su interés actual es limitado: acumula 0 descargas y 0 likes, y el autor advierte de que la versión se re-cuantizó el 23 de diciembre, por lo que conviene descargar de nuevo si se tenía una copia anterior.

El checkpoint contiene 27.855B de pesos lógicos del modelo de lenguaje y ocupa 16.715 GB (15.567 GiB) en disco, con una media efectiva de 4.801 bits por peso. La cuantización es de tipo "mixed-precision": la mayor parte de las matrices se almacenan en affine 4-bit con grupo 64, mientras que una fracción menor se preserva en 5-bit, 6-bit y BF16 para reducir la degradación. La model card no documenta la arquitectura, el entrenamiento ni las capacidades del modelo base, y el autor no especifica licencia ni idiomas soportados.

La relevancia práctica es reducida: se trata de un artefacto de cuantización de terceros, sin verificación de calidad comparativa y con metadatos incompletos, útil únicamente si ya se conoce y se necesita Muse-Glimmer 1.5 30B en MLX 4-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.855B de pesos logicos (checkpoint cuantizado; tamano del modelo base no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 4-bit grupo 64 (74.850% de pesos), affine 5-bit grupo 64 (20.292%), affine 6-bit grupo 64 (4.852%), BF16 (0.005%); media efectiva 4.801 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), tag `oq` |

Distribucion detallada de la cuantizacion:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 4-bit, grupo 64 | 20.849B | 74.850% | 10.922 GiB | 4.50 |
| Affine 5-bit, grupo 64 | 5.652B | 20.292% | 3.619 GiB | 5.50 |
| Affine 6-bit, grupo 64 | 1.352B | 4.852% | 1.023 GiB | 6.50 |
| BF16 | 0.001B | 0.005% | 0.003 GiB | 16.00 |
| Total | 27.855B | 100% | 15.567 GiB | 4.801 |

## Arquitectura y entrenamiento
No hay informacion disponible sobre la arquitectura del modelo base: la model card unicamente documenta el proceso de cuantizacion. El checkpoint se genero con oQ (oMLX v0.8.9), una herramienta de cuantizacion de precision mixta para MLX que asigna bits por tensor o por grupo segun su sensibilidad, dando 4 bits al grueso de las matrices y 5 o 6 bits a las mas delicadas. El resultado son 15.567 GiB de almacenamiento para 27.855B de pesos logicos del componente de lenguaje, sin componentes adicionales (vision, audio o cabezales auxiliares) listados en la card.

Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo paso por RLHF o DPO. La unica innovacion tecnica explicita es la propia cuantizacion en precision mixta con grupos de 64 elementos; el autor indica que la version actual es una re-cuantizacion publicada el 23 de diciembre de 2026.

## Capacidades
- Generacion de texto: no documentada en la model card; se asume por tratarse de un modelo de lenguaje, pero no se detalla ninguna capacidad especifica.
- Razonamiento, matematicas y codigo: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas sin especificar).
- Vision, audio u otras modalidades: no disponibles.
- Modo de pensamiento o reasoning extendido: no disponible.

## Casos de uso
- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX, por lo que se puede ejecutar con MLX y librerias compatibles en equipos con memoria unificada suficiente, ocupando 15.567 GiB de espacio de pesos.
- Experimentacion con cuantizacion de precision mixta: sirve para estudiar el compromiso entre calidad y tamano de una cuantizacion oQ de 4.801 bits/peso frente a alternativas uniformes de 4-bit o 8-bit.
- Evaluacion offline en Mac: util para equipos que preparan prototipos sin GPU NVIDIA, siempre que se valide primero la calidad del checkpoint frente al modelo base.
- Benchmarking reproducible de MLX: el repositorio fija la version de herramienta (oMLX v0.8.9) y la distribucion exacta de bits, lo que facilita reproducir medidas de latencia y memoria.
- Distribucion interna de un modelo de 30B en infraestructura con memoria limitada, reduciendo el peso de 30B en BF16 (unos 60 GB teoricos) a 16.715 GB en disco.
- Uso como base para re-cuantizaciones adicionales o comparaciones de checkpoints dentro de un pipeline de evaluacion interno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Vram equivalente estimada: 15.567 GiB unicamente para los pesos del checkpoint en MLX; a esto hay que sumar buffers de inferencia, cache KV y la memoria del runtime de MLX, cuyo tamano depende del contexto, que no esta documentado.
- GPU recomendadas: no disponibles en la model card. El formato MLX apunta a Apple Silicon (familias M1/M2/M3/M4 con memoria unificada); para modelos de este tamano se necesita al menos 32 GB de memoria unificada y, con margen para contexto amplio, 48-64 GB.
- Cabe en GPU de consumo: en NVIDIA con 16 GB de VRAM no cabe en el formato MLX (que no es ejecutable directamente); en el ecosistema Apple, los equipos con 16 GB de memoria unificada quedan justos o por debajo del espacio de pesos, por lo que no es recomendable en esa configuracion.
- Opciones de despliegue: MLX (`mlx`, `mlx-lm` o librerias compatibles con checkpoints MLX). vLLM, llama.cpp, Ollama y TGI no son compatibles directamente con pesos MLX cuantizados de tipo oQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de informacion sobre el modelo base ni de alternativas comparables en la documentacion proporcionada. Se indican las caracteristicas verificables del checkpoint frente a categorias genericas:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4e (este) | 27.855B pesos logicos, 4.801 bits/peso | no disponible | MLX safetensors | no disponible |
| Muse-Glimmer 1.5 30B original | no disponible | no disponible | no disponible | no disponible |
| Alternativa de cuantizacion uniforme 4-bit del mismo modelo | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias
- La model card no documenta arquitectura, entrenamiento, idiomas ni licencia, por lo que el uso comercial no puede verificarse y debe consultarse la licencia del modelo base antes de desplegar.
- No se han publicado evaluaciones de calidad; la degradacion introducida por la cuantizacion a 4.801 bits/peso es desconocida y debe medirse internamente.
- Los metadatos apuntan a un checkpoint de autor individual con 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- El aviso del autor indica que la version se re-cuantizo el 23 de diciembre de 2026 (oMLX v0.8.9): las copias anteriores no son equivalentes.
- El tamano de parametros visible en el repo (27.855B) no coincide con el "30B" del nombre del modelo; el recuento de parametros no esta verificado, por lo que no debe inferirse de el ni el tamano del modelo base ni los requisitos de memoria del modelo sin cuantizar.
- La etiqueta de licencia aparece como "no disponible", lo que impide asumir permisos de redistribucion, uso comercial o modificacion.
- Riesgo de alucinacion, sesgos y limitaciones de contexto o idioma: no documentados; deben evaluarse con pruebas propias.
- La ejecucion esta restringida al runtime de MLX; no hay caminos de despliegue estandar como GGUF o vLLM listados en la informacion disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/deresolution/Muse-Glimmer-1.5-30B-oQ4e
- Repositorio de oQ (oMLX): https://github.com/jundot/omlx
- Enlaces a papers, blogs o demos: no disponibles
