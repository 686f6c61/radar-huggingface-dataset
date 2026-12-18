# asoba/nehanda-v4.2-27B

## Resumen

Nehanda v4.2 27B es un modelo de la serie Nehanda publicado por el usuario asoba en Hugging Face bajo licencia Apache 2.0. Segun la informacion disponible, se trata de un modelo de lenguaje y vision (VL) de 27.000 millones de parametros construido sobre la arquitectura Qwen3.6-27B VL, con un codigo de ventana de contexto de 262.144 tokens y un codificador de vision integrado. El modelo se publica en un repositorio con cero descargas y cero likes en el momento de la consulta, y su model card apenas contiene la declaracion de licencia, sin documentacion tecnica adicional.

La relevancia de este modelo radica en su combinacion de contexto muy largo (262.144 tokens) y capacidad multimodal nativa en un tamano de 27B, lo que lo situa en la categoria de modelos abiertos de rango medio-alto aptos para despliegue en una sola GPU de gama alta o en configuraciones multi-GPU. No obstante, la ausencia de datos publicados sobre entrenamiento, benchmarks y evaluaciones limita seriamente la evaluacion objetiva de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6-27B VL (transformer multimodal con codificador de vision integrado) |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Segun la informacion disponible, Nehanda v4.2 27B se basa en la arquitectura Qwen3.6-27B VL, un transformer multimodal con un codificador de vision integrado que permite procesar imagenes y texto de forma nativa. El contexto declarado es de 262.144 tokens, lo que corresponde a una ventana de contexto muy extensa para un modelo de 27B.

En cuanto al entrenamiento, la unica informacion disponible indica que el ajuste se realizo mediante SFT y DPO sobre datos de texto, y que los pesos del codificador de vision no fueron modificados durante dicho ajuste. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion ni innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto en castellano y otros idiomas (idiomas concretos no disponibles).
- Procesamiento de imagenes mediante el codificador de vision integrado, aunque los pesos de vision no fueron ajustados en el entrenamiento del modelo.
- Razonamiento y generacion de codigo: no confirmado por documentacion del autor.
- Matematicas y tareas de razonamiento complejo: no confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidad de contexto largo: confirmada por la ventana declarada de 262.144 tokens.

## Casos de uso

- Analisis de documentos extensos: con una ventana de 262.144 tokens, el modelo puede ingerir libros completos, informes regulatorios o expedientes legales en una sola pasada sin necesidad de fragmentacion, lo que simplifica pipelines de resumen y extraccion de entidades.
- Revision de codigo en repositorios completos: el contexto largo permite cargar archivos y dependencias de un proyecto pequeno o mediano para tareas de auditoria, explicacion de funciones o deteccion de errores entre modulos.
- Procesamiento de imagenes con contexto textual: al integrar un codificador de vision, puede recibir capturas de pantalla o diagramas junto con instrucciones largas, util en soporte tecnico o documentacion de productos.
- Generacion de informes a partir de multiples fuentes: el modelo puede combinar articulos, correos y notas en un mismo prompt y producir un borrador estructurado, aprovechando la ventana amplia para mantener coherencia entre secciones.
- Asistentes conversacionales de contexto largo: en atencion al cliente o asistencia interna, mantener historiales extensos de conversacion sin truncar reduce la perdida de informacion y mejora la continuidad.
- Experimentacion academica y evaluacion de modelos abiertos: al publicarse bajo Apache 2.0, investigadores pueden reproducir experimentos, hacer fine-tuning y comparar comportamiento con otros modelos de 27B sin restricciones de licencia.
- Prototipado de aplicaciones multimodales: desarrolladores pueden integrar el modelo en demos de descripcion de imagenes o extraccion de informacion visual en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 27B, la inferencia en FP16 requiere aproximadamente 54 GB de VRAM solo para pesos, mas memoria para KV-cache y activaciones; en cuantizacion de 8 bits rondaria los 27-30 GB, y en 4 bits unos 14-16 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este modelo concreto.
- GPU recomendadas: no disponible. Por tamano, un modelo de 27B en precision completa requiere GPUs de gama alta como A100 80GB, H100 80GB o configuraciones multi-GPU; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB, aunque no hay confirmacion del autor.
- Cabe en consumer GPU: probablemente en cuantizacion 4 bits en GPUs de 24 GB o superiores, no confirmado.
- Opciones de despliegue: no disponible. No se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni el formato de pesos publicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con modelos de 27B de codigo abierto de la familia Qwen, de la que deriva la arquitectura:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nehanda v4.2 27B | 27B | 262.144 tokens | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.6-27B VL (arquitectura base) | 27B | no disponible en la busqueda | no disponible | no disponible |
| Otros modelos abiertos de ~27B | ~27B | variable | variable | variable |

No se han encontrado datos suficientes para establecer una comparativa de rendimiento fiable con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado ni documentado.
- Limitaciones de contexto o idioma: la ventana de contexto es amplia (262.144 tokens), pero no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la model card.
- El ajuste se realizo solo sobre texto (SFT/DPO) y los pesos de vision no fueron modificados, por lo que el rendimiento en tareas visuales depende exclusivamente del modelo base Qwen3.6-27B VL y no ha sido optimizado para este modelo.
- Repositorio con cero descargas y cero likes: no hay evidencia publica de uso, validacion comunitaria ni mantenimiento activo.
- La model card no incluye informacion sobre formato de pesos, cuantizaciones, datos de entrenamiento ni benchmarks, lo que dificulta la evaluacion en produccion.
- Fecha de creacion y actualizacion registrada como 2026-12-17, lo que resulta inusual y no esta explicado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/asoba/nehanda-v4.2-27B
- Pagina del proyecto Nehanda Model - Asoba Open Source (enlace de busqueda web, URL no verificable): http://go/v1/ASRXgM7Xe0q4ayRqYAHX9bSSByMeSortRfBHDqmSgc5TDnqIw0zNIXJbHZNUzvlTrxa0Kxw_qBizjO4ZKP_FcUVCQ5lSgAjEEVaLh-Yqwu0TbGb5p71_ccYKMQPY-3yipp-rUPSeYQ_d2S1UyiLpDBl3I-ZtkTeJ_WMLvLp2VGwf3hJu1pGf7uSoNBklIyhCGjnu73QP
