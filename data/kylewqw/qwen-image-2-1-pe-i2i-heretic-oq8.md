# Kylewqw/Qwen-Image-2.1-PE-I2I-Heretic-oQ8

## Resumen

Qwen-Image-2.1-PE-I2I-Heretic-oQ8 es una cuantizacion mixta en formato MLX del modelo Qwen-Image 2.1, publicada por el usuario Kylewqw. Se trata de una variante orientada a inferencia en hardware Apple Silicon, generada con la herramienta oQ (oMLX v0.8.5), que aplica cuantizacion de precision mixta: la mayor parte de los pesos se almacena en 8 bits afines con grupos de 64, mientras que una fraccion pequena se mantiene en BF16. El checkpoint resultante ocupa unos 10,4 GB y contiene 9.409.813.744 parametros reales segun los safetensors.

El modelo base pertenece a la familia Qwen-Image, orientada a generacion y edicion de imagenes, aunque la model card disponible no detalla el pipeline ni las capacidades concretas. El sufijo "I2I" sugiere edicion imagen-a-imagen y "Heretic" apunta a un ajuste fino que elimina o atenua restricciones de seguridad del modelo original, lo que tiene implicaciones relevantes para su uso en produccion. La etiqueta de arquitectura es qwen3_5, lo que indica un backbone basado en la familia Qwen 3.5 con un modulo de vision separado de 0,456B parametros.

La relevancia de esta ficha es limitada pero concreta: permite ejecutar un modelo multimodal de ~9,4B parametros en equipos Apple con memoria unificada de 16 GB o superior, a un coste de almacenamiento de aproximadamente 8,86 bits por peso efectivos. No obstante, la ausencia de model card detallada, benchmarks y licencia explicita obliga a tratar esta publicacion con cautela antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal con modulo de vision) |
| Parametros totales | 9.409.813.744 (~9,41B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 8-bit grupo 64 (95,143% de pesos) + BF16 (4,857%); media efectiva 8,864 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), repo de 10,4 GB |
| Libreria | mlx |
| Desglose de almacenamiento | Language model: 8,954B (9,514 GB); Vision: 0,456B (0,912 GB) |
| Fecha de publicacion | 2026-12-05 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. La etiqueta qwen3_5 y el desglose de componentes indican un modelo multimodal compuesto por un language model de 8,954B parametros y un modulo de vision de 0,456B parametros. El modulo de vision se mantiene integramente en BF16 (0,851 GiB), mientras que el language model se cuantiza a 8 bits afines con tamano de grupo 64, lo que sugiere que el autor considero mas sensible la parte visual o que la herramienta oQ aplico una politica de preservacion de precision a ciertas capas.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo original. El proceso de cuantizacion si esta documentado: oQ (oMLX v0.8.5) aplica cuantizacion de precision mixta con asignacion por capa o por tensor, resultando en una media efectiva de 8,864 bits por peso. El sufijo "Heretic" indica un ajuste fino posterior sobre el modelo original cuyo objetivo declarado en la comunidad es la eliminacion de comportamientos de rechazo, pero no se aporta informacion sobre el dataset o el metodo empleado en ese ajuste.

## Capacidades

- Generacion de imagenes a partir de texto: el modelo base Qwen-Image esta disenado para sintesis de imagenes, aunque la model card no detalla resoluciones ni calidad.
- Edicion de imagen a imagen (I2I): el sufijo del nombre sugiere capacidad de modificar imagenes de entrada segun instrucciones, pero no se documenta el mecanismo.
- Procesamiento multimodal: combinacion de un language model de 8,954B y un encoder de vision de 0,456B.
- Comprension de instrucciones en lenguaje natural: heredada del backbone Qwen 3.5.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Modo thinking: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Edicion de imagenes en local sobre Apple Silicon: el checkpoint en MLX permite cargar el modelo en un Mac con memoria unificada suficiente y aplicar transformaciones imagen-a-imagen sin depender de servicios en la nube, lo que resulta util para flujos de trabajo con datos sensibles.
- Prototipado rapido de pipelines multimodales: al ocupar 10,4 GB en disco y ejecutarse con la libreria mlx, sirve para validar ideas de generacion o edicion de imagenes en un portatil antes de migrar a infraestructura mayor.
- Investigacion sobre cuantizacion: el modelo es un caso practico de cuantizacion mixta con oQ, util para estudiar el impacto de mantener el modulo de vision en BF16 frente a cuantizarlo, comparando calidad visual y consumo de memoria.
- Generacion de assets para desarrollo de videojuegos o interfaces: un modelo I2I local puede producir variaciones de bocetos o mockups en un estudio pequeno sin coste por API.
- Automatizacion de tareas de retoque por lotes: integrado en scripts de Python con mlx, puede procesar carpetas de imagenes aplicando instrucciones de edicion consistentes, siempre que se valide la calidad de salida.
- Entornos educativos y de demostracion: su tamano contenido y su formato MLX lo hacen adecuado para talleres sobre modelos multimodales en hardware de consumo Apple, mostrando el ciclo completo de cuantizacion, carga e inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta metricas de almacenamiento y cuantizacion (8,864 bits/peso efectivos, 9,710 GiB de almacenamiento total), sin datos de calidad de generacion, FID, CLIP score ni evaluaciones de edicion de imagen.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 9,710 GiB en almacenamiento; en inferencia se necesita ademas memoria para activaciones, KV cache y buffers, por lo que se recomienda un minimo de 16 GB de memoria unificada y, para margen comodo con imagenes de resolucion alta, 24-32 GB.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la libreria mlx. No es compatible con CUDA ni ROCm en el formato publicado.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior; no aplica a GPUs discretas NVIDIA o AMD por el formato MLX.
- Opciones de despliegue: mlx y mlx-lm en Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este checkpoint.
- Latencia y throughput: no disponibles. Dependen del chip Apple concreto, de la resolucion de imagen y del numero de pasos de muestreo, ninguno de los cuales se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-PE-I2I-Heretic-oQ8 | ~9,41B | no disponible | MLX safetensors 8-bit mixto | no disponible | Hugging Face (0 descargas) |
| Qwen-Image 2.1 (original) | no disponible | no disponible | safetensors | no disponible | Hugging Face (repo oficial de Qwen) |
| FLUX.1-dev | ~12B | no aplica (difusion) | safetensors, GGUF | licencia no comercial para la variante dev | Hugging Face, amplia adopcion |
| SDXL | ~3,5B (UNet + encoders) | no aplica | safetensors, GGUF, ONNX | CreativeML Open RAIL++-M | Hugging Face, ecosistema muy amplio |

La comparacion con FLUX.1-dev y SDXL es aproximada: ambos son modelos de difusion para generacion de imagenes, mientras que Qwen-Image 2.1 combina un language model y un modulo de vision, por lo que la equivalencia funcional no esta confirmada en la informacion disponible. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El sufijo "Heretic" indica que el ajuste fino busca eliminar o reducir los mecanismos de rechazo del modelo original; esto puede aumentar la probabilidad de generar contenido inapropiado, danino o no filtrado, y traslada al desplegador toda la responsabilidad sobre moderacion.
- Ausencia total de model card descriptiva: no hay informacion sobre datos de entrenamiento, sesgos conocidos, idiomas ni evaluaciones de calidad, lo que impide una evaluacion rigurosa.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Al derivar del modelo Qwen-Image, habria que verificar la licencia del modelo base y las condiciones de los ajustes "Heretic" antes de cualquier uso en produccion.
- Riesgo de alucinacion y artefactos visuales: inherente a los modelos generativos de imagen; sin benchmarks no es posible cuantificarlo.
- Compatibilidad restringida: el formato MLX limita su uso a hardware Apple; no se puede desplegar en servidores con GPU NVIDIA sin reconvertir los pesos.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad, lo que aumenta el riesgo de defectos en la cuantizacion o en la conversion.
- Fecha de creacion futura (2026-12-05) en los metadatos: conviene verificar la integridad del repositorio y la procedencia de los pesos antes de confiar en el.
- Longitud de contexto desconocida: no se puede garantizar el manejo de instrucciones largas o conversaciones multi-turno extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kylewqw/Qwen-Image-2.1-PE-I2I-Heretic-oQ8
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Repositorio de MLX: https://github.com/ml-explore/mlx
- Repositorio de MLX-LM: https://github.com/ml-explore/mlx-lm
- Modelo base Qwen-Image (referencia de la familia, no verificado en la busqueda): https://huggingface.co/Qwen
