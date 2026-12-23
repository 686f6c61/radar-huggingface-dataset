# alea-institute/alea-1p8b-posttrain-mix-v1

## Resumen

alea-1p8b-posttrain-mix-v1 es un checkpoint de investigacion publicado por alea-institute que corresponde a un ajuste fino (post-entrenamiento) del modelo base alea-1.8b-preview. Se trata de un modelo de lenguaje de 1.837.389.312 parametros (aproximadamente 1,8 mil millones) con arquitectura derivada de OLMo 2, segun la etiqueta `olmo2` del repositorio, distribuido en formato safetensors y con licencia CC-BY-4.0.

El checkpoint se encuentra en el paso 24.734 del optimizador de post-entrenamiento y continua desde el paso 038.689 del modelo base. El entrenamiento se realizo con supervision enmascarada sobre tokens de asistente (masked assistant-token supervision) empleando el conjunto de datos alea-posttrain-mix-v1, tras haber procesado 984.980.357 tokens puntuados en esta ejecucion.

Su relevancia es limitada y de caracter experimental: se trata de una vista previa de investigacion con cero descargas y cero likes en el momento de la consulta, publicada en diciembre de 2026, y sin model card detallada sobre capacidades, idiomas o resultados de evaluacion. Resulta util como referencia para quienes siguen el desarrollo del proyecto ALEA de alea-institute, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de OLMo 2 (etiqueta `olmo2`); detalles internos no disponibles |
| Parametros totales | 1.837.389.312 (aproximadamente 1,8B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Modelo base | alea-institute/alea-1.8b-preview |
| Conjunto de datos de post-entrenamiento | alea-institute/alea-posttrain-mix-v1 |
| Paso de optimizador | 24.734 |
| Tokens puntuados vistos | 984.980.357 |
| Tamano del repositorio | 51,4 GB |
| Tokenizador | Incluido en el repositorio; se indica usar el cargador estandar de Transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue una arquitectura de tipo OLMo 2 (transformer decoder-only), aunque no se detallan el numero de capas, dimensiones ocultas, mecanismo de atencion ni funcion de activacion. El modelo base es alea-1.8b-preview, del cual este checkpoint continua el entrenamiento a partir del paso 038.689.

El post-entrenamiento se realizo con supervision enmascarada sobre los tokens del asistente, es decir, la funcion de perdida se calcula unicamente sobre las respuestas generadas por el asistente y no sobre los turnos del usuario. El conjunto de datos empleado es alea-posttrain-mix-v1, una mezcla filtrada ("screened") de datos de post-entrenamiento publicada por el mismo instituto. En esta ejecucion el modelo ha procesado 984.980.357 tokens puntuados. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva mediante el cargador estandar de Transformers con el tokenizador incluido en el repositorio.
- Ajuste especifico para tareas de asistente conversacional, dado que el entrenamiento supervisa unicamente los tokens del asistente.
- Capacidades de razonamiento, codigo, matematicas, vision, audio o tool calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas en el repositorio).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Evaluacion de investigacion sobre post-entrenamiento: el checkpoint permite reproducir y analizar el efecto de la supervision enmascarada sobre tokens de asistente en un modelo de 1,8B, comparando su comportamiento con el modelo base alea-1.8b-preview en el paso 038.689.
- Experimentos academicos de ajuste fino: al ser un modelo pequeno (1,8B) con licencia permisiva CC-BY-4.0, sirve como punto de partida para estudios de alineacion, ablaciones de mezclas de datos o comparativas de tecnicas de post-entrenamiento.
- Generacion de texto en entornos con recursos limitados: con aproximadamente 1,8 mil millones de parametros, el modelo puede ejecutarse en GPU de consumo en cuantizacion de 16 bits o inferior, aunque no se publican variantes cuantizadas oficiales y habria que generarlas con herramientas como llama.cpp o similar.
- Prototipado de asistentes conversacionales: su entrenamiento con supervision enmascarada de tokens de asistente lo orienta a respuestas de tipo chat, por lo que puede emplearse en pruebas preliminares de dialogos de un solo turno o multi-turno, siempre que se valide su calidad mediante evaluacion propia.
- Analisis del conjunto de datos alea-posttrain-mix-v1: el checkpoint permite estudiar como una mezcla concreta de datos de post-entrenamiento afecta al comportamiento del modelo base, sirviendo de referencia experimental en publicaciones del proyecto.
- Base para destilacion o ajuste adicional: al estar bajo CC-BY-4.0, puede utilizarse como modelo profesor o estudiante en experimentos de destilacion o como inicializacion para ajustes especificos de dominio, siempre con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,7 GB en FP16/BF16 (1,837 mil millones de parametros a 2 bytes por parametro), mas overhead de activaciones y cache KV. En cuantizacion de 8 bits rondaria los 2 GB y en 4 bits aproximadamente 1 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (por ejemplo, RTX 3060, RTX 4060, RTX 4070). Para mayor throughput, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16, y en tarjetas de 4-6 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: Transformers con el tokenizador incluido en el repositorio; vLLM, TGI, llama.cpp u Ollama son compatibles en principio con arquitecturas OLMo 2, pero no se documenta soporte verificado para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alea-1p8b-posttrain-mix-v1 | 1,837B | No disponible | CC-BY-4.0 | Hugging Face (0 descargas) | Checkpoint experimental de post-entrenamiento sobre alea-1.8b-preview |
| alea-1.8b-preview | Aproximadamente 1,8B (modelo base) | No disponible | No disponible en la informacion | Hugging Face | Modelo base del que deriva este checkpoint (paso 038.689) |
| Modelos OLMo 2 de ~1B-2B | No disponible | No disponible | No disponible en la informacion | Hugging Face | Arquitectura de referencia; no se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de vista previa de investigacion: la model card lo etiqueta explicitamente como "research preview" en el paso 24.734; no esta validado para uso en produccion.
- Sin evaluaciones publicadas: no hay benchmarks, ni datos de calidad, ni comparativas frente al modelo base, por lo que su rendimiento real es desconocido.
- Idiomas no documentados: no se especifican los idiomas soportados; no puede asumirse un buen rendimiento en castellano ni en otros idiomas.
- Longitud de contexto desconocida: no se indica la ventana de contexto, lo que impide planificar tareas que dependan de contexto largo.
- Riesgo de alucinacion: como todo modelo de lenguaje de 1,8B sin alineacion documentada (no se menciona RLHF ni DPO), es probable que presente alucinaciones y errores factuales; se requiere verificacion humana en cualquier uso real.
- Sesgos conocidos: no documentados; la mezcla de datos de post-entrenamiento no se describe en detalle en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial y modificaciones con atribucion, pero no se documentan restricciones adicionales ni terminos de uso aceptable del proyecto ALEA.
- Repositorio de gran tamano (51,4 GB) frente a los aproximadamente 3,7 GB de pesos en FP16, lo que sugiere la presencia de multiples artefactos o checkpoints intermedios; conviene revisar los archivos antes de descargar.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion externa.
- Requiere usar el tokenizador incluido en el repositorio con el cargador estandar de Transformers; no se documenta compatibilidad con otros formatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alea-institute/alea-1p8b-posttrain-mix-v1
- Modelo base: https://huggingface.co/alea-institute/alea-1.8b-preview
- Conjunto de datos de post-entrenamiento: https://huggingface.co/datasets/alea-institute/alea-posttrain-mix-v1
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden a entidades homonimas sin relacion (aleaoffice.com, mathalea.fr, aleaonline.com, alea.com).
