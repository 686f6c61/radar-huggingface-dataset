# balllvin/d1-omni-600M-MLX-8bit

## Resumen

d1-omni-600M-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal LiquidAI/d1-omni-600M, publicada por el usuario balllvin. El modelo base pertenece a la familia d1-omni de Liquid AI, disenada para tareas de decision y razonamiento sobre entradas de imagen y texto (pipeline image-text-to-text). Esta version concreta convierte los pesos originales a safetensors optimizados para el framework MLX de Apple, lo que permite ejecutar el modelo en hardware Apple Silicon con un consumo de memoria reducido en comparacion con los pesos en precision completa.

El modelo cuenta con 587.161.089 parametros totales (aproximadamente 600M, como indica su nombre) y el repositorio ocupa 1.6 GB. Al tratarse de una cuantizacion de 8 bits, el peso en disco y en memoria es notablemente inferior al de la version original, lo que facilita su despliegue en equipos con memoria unificada limitada. La licencia declarada es lfm1.0 (Liquid Foundation Model License), que impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en produccion.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo pequeno (600M) orientado a decision multimodal, una cuantizacion especifica para MLX (ecosistema Apple) y un acceso restringido en Hugging Face que obliga a aceptar condiciones. Es un artefacto pensado para experimentacion local en Mac con Apple Silicon mas que para despliegues en servidores GPU tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | d1_omni (transformer multimodal, segun tag d1_omni; detalles internos no disponibles) |
| Parametros totales | 587.161.089 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (Liquid Foundation Model License) |
| Formato de pesos | safetensors (MLX), custom_code |
| Tamano del repositorio | 1.6 GB |
| Modelo base | LiquidAI/d1-omni-600M |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base LiquidAI/d1-omni-600M en los datos proporcionados. Las etiquetas del repositorio indican que se trata de un modelo de la familia d1_omni, con capacidades multimodales de imagen y texto, y que requiere codigo personalizado (custom_code) para su carga, lo que sugiere componentes de arquitectura no estandar en la libreria transformers. El tag "liquid" apunta a la familia de modelos de Liquid AI, si bien no se confirma en la informacion disponible si emplea capas de tipo liquid neural network, SSM o un transformer convencional.

Respecto al entrenamiento, no se han proporcionado datos sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Esta version concreta es una cuantizacion post-entrenamiento a 8 bits realizada con herramientas MLX, no un reentrenamiento: los pesos originales se convierten y se empaquetan en safetensors junto con el codigo personalizado necesario para su ejecucion en MLX. No se documenta ninguna innovacion adicional de decodificacion o atencion en la informacion disponible.

## Capacidades

- Procesamiento conjunto de imagen y texto (image-text-to-text): el modelo acepta entradas visuales y textuales y genera respuestas de texto.
- Tareas de decision: el nombre d1-omni y el tag "decision" sugieren un enfoque hacia tareas de decision o razonamiento estructurado, aunque no se detalla el mecanismo.
- Generacion de texto condicionada por imagen: descripcion, respuesta a preguntas visuales y similares.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del repositorio.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la informacion proporcionada.
- Ejecucion en Apple Silicon mediante MLX y mlx-vlm.

## Casos de uso

- Experimentacion local en Mac con Apple Silicon: gracias a la cuantizacion 8-bit y al formato MLX, el modelo puede cargarse en equipos con memoria unificada moderada, lo que permite probar un modelo multimodal de 600M sin GPU dedicada.
- Prototipado de asistentes visuales: un desarrollador puede construir un prototipo de asistente que responda preguntas sobre imagenes (capturas, fotografias, diagramas) usando mlx-vlm como runtime.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de una cuantizacion 8-bit frente al modelo base LiquidAI/d1-omni-600M en tareas de imagen-texto.
- Docencia y formacion: su tamano reducido y su licencia especifica lo hacen util en entornos academicos para ilustrar el flujo de cuantizacion y despliegue de modelos multimodales en MLX.
- Investigacion en modelos de decision multimodal: permite explorar el comportamiento de la familia d1-omni en tareas de decision con entrada visual sin requerir infraestructura de gran escala.
- Pruebas de integracion con pipelines MLX: util para validar la compatibilidad de custom_code y safetensors con versiones concretas de mlx y mlx-vlm antes de invertir en modelos mayores.
- Generacion de descripciones de imagenes en local: para catalogacion o accesibilidad en flujos offline donde no se desea enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: al ser una cuantizacion 8-bit de un modelo de 587M parametros, los pesos ocupan aproximadamente 0.6 GB; con overhead de runtime MLX y buffers de activacion, se estima un consumo de memoria unificada en torno a 1-2 GB, aunque no se dispone de cifras oficiales.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada suficiente; no esta pensado para GPU NVIDIA por el formato MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama consumer con al menos 8 GB de memoria unificada (estimacion; no confirmado oficialmente).
- Opciones de despliegue: MLX y mlx-vlm; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI por el formato y el custom_code.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/d1-omni-600M-MLX-8bit | 587M | no disponible | imagen-texto | lfm1.0 | gated, MLX |
| LiquidAI/d1-omni-600M (base) | ~600M | no disponible | imagen-texto | lfm1.0 | Hugging Face |
| Otros modelos multimodales pequenos (p. ej. familia SmolVLM) | 256M-2B | variable | imagen-texto | variable | publicos |

La comparativa con alternativas concretas no puede completarse con datos verificados en la informacion proporcionada; se indica "no disponible" para los campos de rendimiento y contexto de los modelos comparables.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia lfm1.0: impone restricciones especificas para uso comercial; es obligatorio revisar los terminos antes de cualquier despliegue en produccion.
- Solo ingles: el campo de idiomas declara unicamente "en", por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Modelo pequeno (600M): la capacidad de razonamiento y la fidelidad factual seran limitadas en comparacion con modelos multimodales de mayor tamano; riesgo elevado de alucinacion en tareas abiertas.
- Cuantizacion 8-bit: puede introducir degradacion adicional respecto al modelo base, especialmente en tareas sensibles a la precision numerica.
- Dependencia de MLX: no es portable a ecosistemas CUDA/ROCm sin reconversion; el custom_code puede romper con actualizaciones de mlx-vlm.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en la informacion disponible.
- Sesgos: no documentados en la informacion proporcionada; al ser un modelo entrenado predominantemente en ingles, es probable que herede sesgos culturales y linguisticos de sus datos de entrenamiento.
- Falta de documentacion sobre contexto maximo y estrategia de atencion, lo que dificulta planificar su uso en conversaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/d1-omni-600M-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
