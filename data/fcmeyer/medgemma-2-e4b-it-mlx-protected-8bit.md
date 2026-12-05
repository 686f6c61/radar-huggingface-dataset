# fcmeyer/MedGemma-2-E4B-it-MLX-Protected-8bit

## Resumen

MedGemma-2-E4B-it-MLX-Protected-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal medico google/medgemma-2-E4B-it, publicada por el usuario fcmeyer. Se trata de una conversión pensada para ejecutar el modelo base en hardware Apple Silicon mediante el framework MLX y la librería mlx-vlm, manteniendo el pipeline any-to-any (entrada y salida multimodales) del original. El repositorio tiene acceso restringido y hereda la licencia health-ai-developer-foundations de Google.

El modelo base MedGemma-2-E4B-it es un modelo medico multimodal de Google derivado de la familia Gemma, orientado a tareas clínicas como interpretación de imágenes médicas, respuesta a preguntas sobre historiales y razonamiento sobre texto sanitario. Esta versión concreta no aporta cambios arquitectónicos: es una conversión de pesos a 8 bits para MLX con 7.941.100.874 parámetros almacenados en safetensors (11,1 GB de repositorio).

Su relevancia es practica: permite desplegar un modelo medico multimodal en un Mac con memoria unificada sin depender de CUDA ni de GPUs de centro de datos. No obstante, al ser una cuantizacion de terceros con cero descargas y sin benchmarks publicados, debe tratarse como un artefacto experimental y no como sustituto del modelo oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma (familia Gemma 4 segun tags), pipeline any-to-any; detalles completos no disponibles |
| Parametros totales | 7.941.100.874 (pesos safetensors del repo cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); otras variantes no disponibles en este repo |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (acceso restringido, gated) |
| Formato de pesos | safetensors (MLX), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de las etiquetas del repositorio: gemma4, mlx-vlm, multimodal y any-to-any. Esto indica que el modelo procesa y genera mas de una modalidad (texto e imagen, como minimo) y que la conversion esta preparada para la pila MLX de Apple. El numero de parametros del repo cuantizado (unos 7,94 mil millones) corresponde a los pesos en 8 bits, no necesariamente al conteo nominal del modelo original.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. Tampoco se documenta el proceso de cuantizacion aplicado por fcmeyer (calibracion, capas excluidas, etc.). Todo ello debe consultarse en la model card del modelo original google/medgemma-2-E4B-it.

## Capacidades

- Generacion de texto y respuesta a preguntas en el dominio medico, heredadas del modelo base.
- Procesamiento multimodal any-to-any: entrada de imagenes (por ejemplo, radiologia o documentacion clinica escaneada) y salida de texto.
- Razonamiento sobre texto clinico: resumenes, extraccion de entidades y respuestas contextualizadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repo.
- Capacidades especiales (modo thinking, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado en Mac de asistentes clinicos: ejecutar el modelo con MLX en un Apple Silicon permite iterar sobre prompts y flujos de preguntas medicas sin GPU dedicada, gracias a la cuantizacion de 8 bits que reduce el peso a unos 11 GB.
- Interpretacion asistida de imagenes medicas en local: al ser multimodal, puede emplearse para generar descripciones preliminares de radiografias o fotografias clinicas en entornos con requisitos de privacidad, manteniendo los datos en el dispositivo.
- Educacion medica y simulacion de casos: generar explicaciones y respuestas sobre escenarios clinicos en ingles para materiales de formacion, con la ventaja de un despliegue ligero en portatiles.
- Investigacion en NLP clinico: usar el modelo como linea base cuantizada para experimentos de extraccion de informacion en textos medicos, comparando el efecto de la cuantizacion 8-bit frente al modelo original.
- Demos y validacion de pipelines mlx-vlm: servir de referencia para equipos que quieran integrar modelos medicos multimodales en aplicaciones Swift/Python sobre macOS.
- Triaje documental no diagnostico: clasificar y resumir documentacion sanitaria en ingles como paso previo a revision humana, nunca como decision clinica automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 11 GB solo para pesos en 8 bits, mas overhead de activaciones y cache KV; se recomienda al menos 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para CUDA.
- GPU consumer: cabe en Mac con 16 GB o mas de memoria unificada; en GPUs NVIDIA no es directamente desplegable sin reconvertir los pesos.
- Opciones de despliegue: MLX y mlx-vlm; vLLM, llama.cpp, Ollama o TGI no son compatibles con este formato sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fcmeyer/MedGemma-2-E4B-it-MLX-Protected-8bit | 7,94 mil millones (8-bit) | no disponible | health-ai-developer-foundations | Gated, HF, formato MLX |
| google/medgemma-2-E4B-it (modelo base) | no disponible en la informacion | no disponible | health-ai-developer-foundations | Gated, HF, pesos originales |
| Otras cuantizaciones del mismo base (GGUF, AWQ) | no disponible | no disponible | heredada del base | no disponible en la informacion |

## Limitaciones y advertencias

- Es una cuantizacion de terceros: no hay garantia de equivalencia numerica con el modelo original; la perdida de calidad por 8 bits no esta documentada.
- Cero descargas y cero likes: artefacto sin validacion comunitaria; no usar en produccion sin evaluacion propia.
- Solo ingles: inadecuado para interacciones clinicas en castellano sin traduccion o ajuste.
- Riesgo de alucinacion elevado en dominio medico: nunca debe usarse como herramienta diagnostica ni para decisiones terapeuticas.
- Licencia health-ai-developer-foundations con acceso gated: revisar las condiciones de uso comercial y las obligaciones especificas de Google antes de cualquier despliegue.
- Sesgos del modelo base no documentados en esta ficha; pueden afectar a subpoblaciones y tipos de imagen infrarrepresentados.
- Formato MLX limita el despliegue a ecosistema Apple; no es portable a CUDA sin conversion.
- Sin informacion sobre contexto maximo, tool calling ni modo de razonamiento: verificar en la model card del modelo base antes de disenar integraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fcmeyer/MedGemma-2-E4B-it-MLX-Protected-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
