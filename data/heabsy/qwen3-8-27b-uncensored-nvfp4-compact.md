# heabsy/Qwen3.8-27B-Uncensored-NVFP4-Compact

## Resumen

Qwen3.8-27B-Uncensored-NVFP4-Compact es una cuantizacion en NVFP4 (formato de 4 bits de NVIDIA) del modelo heabsy/Qwen3.8-27B-Uncensored, un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura qwen3_5. Lo publica el usuario heabsy en Hugging Face y su proposito es ofrecer una version compacta y sin censura alineada del modelo original, reduciendo el peso del repositorio a 18,8 GB frente a los aproximadamente 55 GB que ocuparian los pesos en BF16 de sus 27.781 millones de parametros.

El modelo conserva las capacidades declaradas del original: razonamiento, tool calling, contexto largo y conversacion multilingue, ademas de entrada de imagen. La cuantizacion se ha realizado con modelopt (el kit de NVIDIA para optimizacion y cuantizacion), lo que produce pesos de 8 bits empaquetados segun los tags del repositorio, aunque la nomenclatura NVFP4 hace referencia al esquema de 4 bits de NVIDIA.

Es relevante ahora porque permite desplegar un modelo de casi 28.000 millones de parametros con requisitos de VRAM notablemente menores, manteniendo la ventana de contexto largo y el soporte de tool calling, algo critico para pipelines de agentes. El acceso esta restringido (gated) y la licencia es propia (heabsy-model-license), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text) |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag long-context sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantizacion | NVFP4 (4 bits, via modelopt); tag de 8-bit |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (acceso restringido/gated) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo se basa en la arquitectura qwen3_5 y que es un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El modelo original (heabsy/Qwen3.8-27B-Uncensored) es un ajuste "uncensored" del que esta version es una cuantizacion; no se detallan en la informacion proporcionada los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica principal de esta variante es la cuantizacion NVFP4 realizada con modelopt, que reduce el peso de los pesos a 4 bits con metadatos de escala, permitiendo cargar 27,78 mil millones de parametros en un repositorio de 18,8 GB. No se especifican en la informacion disponible detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento (tag reasoning) y soporte de modo de pensamiento segun los tags del repositorio.
- Tool calling / function calling.
- Entrada de imagenes (image-text-to-text), lo que habilita tareas de vision-lenguaje.
- Contexto largo (tag long-context), adecuado para documentos extensos y dialogos prolongados.
- Capacidades multilingues (tags en y multilingual), con enfasis principal en ingles.
- Variante "uncensored": el modelo original elimina parte de las restricciones de alineacion, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, manteniendo el hilo de la conversacion y consultando herramientas internas mediante tool calling para resolver incidencias.
- Generacion de codigo en produccion: al soportar tool calling, puede integrarse en pipelines de CI/CD para revisar parches, ejecutar tests y proponer correcciones dentro de un bucle de agente.
- Analisis de documentos con imagenes: su naturaleza image-text-to-text permite extraer informacion de capturas, diagramas y formularios escaneados junto con el texto adjunto.
- Agentes multi-paso: el tag reasoning y el soporte de herramientas lo hacen apto para tareas de planificacion descompuestas en varios pasos, como investigacion web asistida o automatizacion de back-office.
- Asistente de investigacion: con contexto largo puede resumir y comparar articulos extensos, manteniendo referencias cruzadas a lo largo de la ventana.
- Despliegue en hardware limitado: la cuantizacion NVFP4 reduce la huella de VRAM, lo que permite servir el modelo en una sola GPU de gama alta en lugar de requerir un nodo multi-GPU.
- Prototipado de aplicaciones multimodales sin restricciones de contenido: util para investigación sobre seguridad y alineacion, siempre que se cumplan los terminos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos NVFP4 de aproximadamente 18,8 GB, se necesita un minimo de ~20-24 GB de VRAM para cargar el modelo, mas overhead de KV cache para contexto largo.
- GPU recomendadas: NVIDIA H100, A100 80 GB o L40S para produccion con contexto largo; una RTX 4090 (24 GB) puede ser suficiente para contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB), con margen ajustado para contexto extendido.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM y TensorRT-LLM para NVFP4; llama.cpp y Ollama no soportan NVFP4 de forma nativa, por lo que requeririan otra cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-NVFP4-Compact | 27,78 mil millones | no disponible (long-context) | heabsy-model-license | Gated en Hugging Face |
| heabsy/Qwen3.8-27B-Uncensored (base) | 27,78 mil millones | no disponible | heabsy-model-license | Hugging Face |
| Qwen3 (familia oficial) | no disponible | no disponible | Apache 2.0 (tipica de Qwen) | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminacion de alineacion aumenta el riesgo de generar contenido inapropiado, ofensivo o inseguro; no recomendado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; la cuantizacion NVFP4 puede introducir degradacion adicional respecto al modelo en BF16.
- Contexto e idioma: aunque se declara multilingue, el enfasis esta en ingles; el rendimiento en castellano no esta verificado y la longitud exacta de contexto no se publica.
- Licencia: heabsy-model-license con acceso restringido (gated); es necesario aceptar condiciones en Hugging Face y revisar los terminos para uso comercial antes de desplegar en produccion.
- Cuantizacion: NVFP4 requiere hardware NVIDIA compatible (generacion Hopper o posterior para soporte optimo); en GPUs mas antiguas puede no haber kernels eficientes.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni de pruebas independientes de calidad.
- Fecha de creacion en 2026: verificar la vigencia y el soporte de la libreria transformers para la arquitectura qwen3_5.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored-NVFP4-Compact
- Modelo base: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
