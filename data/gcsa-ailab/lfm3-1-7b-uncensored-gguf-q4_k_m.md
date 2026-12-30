# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M

## Resumen

LFM3-1.7B-Uncensored-GGUF-Q4_K_M es una cuantización en formato GGUF (Q4_K_M) del modelo LiquidAI/LFM3-1.7B, publicada por el usuario GCSA-AiLab. Se trata de un modelo de lenguaje compacto de 1.728.801.600 parámetros (1,73B) orientado a despliegue en el borde, generación de texto y aplicaciones locales. La variante "Uncensored" indica que se ha aplicado un proceso de modificación del comportamiento de rechazo (etiquetado como "abliterix"), lo que reduce el filtrado de seguridad del modelo original.

El modelo original de Liquid AI combina capas de convolución corta con ventana deslizante y capas de atención global, sobre una ventana de contexto declarada de 262.144 tokens. Está entrenado para soportar uso de herramientas (tool calling) y salida estructurada, lo que lo hace adecuado para extracción de campos, generación de argumentos conforme a definiciones de funciones y tareas acotadas en entornos locales.

Su relevancia radica en que ofrece una opción de muy bajo consumo de memoria (el repositorio pesa 1,1 GB y el archivo GGUF ronda 1,024 GiB), ejecutable en hardware de consumo, con soporte multilingüe declarado de 16 idiomas en el modelo base y con una evaluación explícita del efecto de la modificación sobre las tasas de rechazo (15 rechazos sobre un conjunto fijo de 100 prompts).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas, 13 convoluciones cortas con compuerta, 5 capas de atención con ventana deslizante y 6 capas de atención global |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | Q4_K_M (única variante incluida en el repositorio) |
| Idiomas soportados | El modelo base declara 16 idiomas; la ficha de este repositorio indica zh y en |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (archivo LFM3-Q4_K_M.gguf, ~1,024 GiB) |
| Biblioteca | gguf |
| Etiquetas | gguf, q4_k_m, lfm3, abliterix, edge-deployment, text-generation, endpoints_compatible, conversational |
| Modelo base | LiquidAI/LFM3-1.7B |
| Descargas | 388 |
| Likes | 0 |
| Creado / actualizado | 2026-12-16 / 2026-12-30 |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura híbrida de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención con ventana deslizante y 6 capas de atención global. Esta mezcla reduce el coste de cómputo a contextos largos frente a un transformer convencional de atención completa, manteniendo una ventana declarada de 262.144 tokens compartida entre entrada y salida. El entrenamiento del modelo original incluye objetivos específicos de uso de herramientas y salida estructurada, según indica la model card, y admite ajuste fino sobre datos de dominio para terminología y formatos concretos.

Sobre el proceso de modificación, la model card documenta el comportamiento del modelo BF16 de origen frente a la versión exportada. En el conjunto fijo de 100 prompts de Abliterix, el modelo original rechazó 15. En 100 prompts benignos adicionales, la comparación de distribuciones de siguiente token a plena vocabulario, en una posición por prompt, arrojó una divergencia KL media de aproximadamente 0,022028 entre el original y la versión exportada. La propia ficha advierte de que esta métrica no mide diferencias sobre respuestas completas ni el porcentaje de capacidad retenida. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en conversación multi-turno, con etiqueta "conversational".
- Uso de herramientas (tool calling) y generación de argumentos que se ajustan a una definición de función.
- Salida estructurada y extracción de campos desde conversaciones (el ejemplo de la ficha pide devolver JSON con propietario, tarea y fecha límite, usando null para valores ausentes).
- Razonamiento acotado y tareas de un solo paso o pocos pasos; la ficha advierte de que puede tener dificultades en razonamiento complejo de varios pasos.
- Capacidades multilingües: el modelo base declara 16 idiomas; esta variante documenta zh y en, y ofrece documentación de uso en inglés, chino simplificado y tradicional, japonés, coreano, francés y portugués.
- Ajuste fino sobre datos de dominio, orientado a terminología y formatos específicos.
- Despliegue en el borde, con un único archivo GGUF de cuantización Q4_K_M.
- Comportamiento de rechazo reducido gracias a la modificación "abliterix", con la tasa documentada de 15 rechazos sobre 100 prompts del conjunto fijo.

## Casos de uso

- Extracción de campos desde conversaciones: el modelo convierte dialogos o notas en JSON con claves definidas (propietario, tarea, fecha límite) y valores null para los campos ausentes. Es adecuado porque el entrenamiento original cubre salida estructurada y tool calling, y el tamaño permite ejecutarlo localmente sin coste de API.
- Enrutamiento de peticiones con tool calling: dado un catálogo de funciones, el modelo genera los argumentos necesarios para llamar a la función correcta. Es realista ya que la model card incluye explícitamente la generación de argumentos conforme a una definición de función entre sus capacidades.
- Asistentes locales de escritorio o navegador: al ocupar alrededor de 1,024 GiB en disco, el modelo se puede integrar en aplicaciones offline con un runtime compatible con LFM3. La latencia baja de un 1,73B en GPU de consumo lo hace viable para respuestas interactivas.
- Procesamiento por lotes de documentos en servidor modesto: con la ventana declarada de 262.144 tokens se pueden procesar entradas muy largas en pipelines de clasificación, resumen o extracción de entidades, siempre que la memoria del runtime lo permita, ya que la ficha advierte de que el contexto usable depende de los archivos, el runtime y la memoria disponibles.
- Etiquetado y normalización multilingüe: el modelo base soporta 16 idiomas y esta variante documenta chino e inglés, por lo que sirve para normalizar texto, traducir terminología o consolidar registros en entornos con estos idiomas.
- Ajuste fino sobre terminología de dominio: la ficha indica que el modelo puede ajustarse con datos de dominio para formatos y vocabulario específicos, por ejemplo informes técnicos o partes de trabajo con esquema fijo.
- Evaluación de seguridad y red teaming controlado: al reducir el filtrado de rechazo, el modelo se puede usar en entornos de investigación para observar comportamientos que el modelo original bloquearía, siempre con revisión manual y supervisión.
- Generación de borradores en aplicaciones de escritura conversacional: su etiqueta "conversational" y su tamaño reducido permiten autocompletar o responder en editores con internet limitada o ausente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación documentada es la de la modificación descrita en la model card:

| Evaluación | Resultado documentado |
|---|---|
| Rechazos en conjunto fijo Abliterix (100 prompts) | 15 rechazos |
| Divergencia KL media frente al original (100 prompts benignos, siguiente token a plena vocabulario, una posición por prompt) | ~0,022028 |
| Versión evaluada | LFM3-1.7B BF16 de origen |

La ficha del autor advierte de que estos resultados aplican solo al montaje descrito, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la precisión o completitud de las respuestas. No hay tablas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,024 GiB en disco; la memoria en ejecución será algo superior y depende del runtime y de la longitud de contexto utilizada. Con contexto corto el modelo cabe con holgura en GPU de consumo.
- GPU recomendadas: no se especifican en la ficha ni modelos de GPU concretos ni requisitos de memoria. Un modelo de 1,73B en Q4 queda por debajo de los 2 GB de pesos en GPU y puede ejecutarse en tarjetas de consumo de gama media y alta. No hay datos publicados para A100, H100 ni RTX 4090 en la información disponible.
- Capacidad en GPU de consumo: sí es esperable que quepa en GPU de consumo, aunque la ficha no lista modelos concretos ni umbrales de VRAM soportados.
- Opciones de despliegue: la ficha exige un runtime de texto con soporte explícito de LFM3. No se enumeran motores compatibles (vLLM, llama.cpp, Ollama, TGI) en la información disponible. El formato GGUF y las etiquetas del Hub apuntan a runtimes de inferencia basados en GGUF, pero no se confirma compatibilidad de forma explícita.
- Latencia y rendimiento estimados: no disponibles.
- Descarga: instrucción de la ficha con `hf download GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M LFM3-Q4_K_M.gguf`, con opción `--dry-run` para previsualizar archivos. La ficha aclara que los tamaños de descarga se refieren a espacio en disco, no a memoria de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M | 1,73B | 262.144 tokens (declarado) | Sin benchmarks; sólo tasas de rechazo y KL de la modificación | lfm-open-license-v1.0 | Hugging Face, GGUF Q4_K_M, 388 descargas |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | No disponible en esta ficha | lfm-open-license-v1.0 | Modelo base oficial en Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 1,73B | Según runtime | No disponible | Según el repo | No disponible en la información proporcionada |
| Modelos comparables de la misma categoría (1-2B) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos que permitan una comparativa cuantitativa. La única diferencia verificable frente al modelo base es la modificación del comportamiento de rechazo y la cuantización a Q4_K_M.

## Limitaciones y advertencias

- La ficha documenta una modificación que reduce los rechazos: 15 rechazos sobre 100 prompts del conjunto fijo de Abliterix. El autor advierte de que los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas.
- Riesgo de salidas sensibles, controvertidas o inapropiadas con mayor probabilidad que en el modelo original; se recomienda revisión rigurosa y monitorización de las respuestas.
- No es adecuado para audiencias públicas, usuarios menores de edad ni aplicaciones que requieran alta seguridad, según la propia model card.
- Recomendación del autor de uso en investigación, pruebas o entornos controlados, evitando uso directo en producción o aplicaciones comerciales orientadas al público.
- El modelo base es pequeño: la ficha indica que se adecúa mejor a tareas acotadas y que puede tener dificultades con razonamiento complejo de varios pasos o programación autónoma.
- Para tareas intensivas en conocimiento se recomienda incluir material de referencia en el prompt.
- La evaluación de la modificación mide la divergencia KL en una única posición por prompt, no la diferencia sobre respuestas completas ni la capacidad retenida; las variantes cuantizadas pueden diferir.
- La ventana declarada de 262.144 tokens es una especificación del modelo original; el contexto realmente utilizable depende de los archivos exportados, el runtime y la memoria en ejecución.
- La licencia es "other" con nombre lfm-open-license-v1.0; deben respetarse los términos del modelo original y las leyes aplicables, y conservarse avisos de licencia, copyright y atribución al redistribuir. El texto licencia del repositorio está en el archivo LICENSE del propio repo.
- El software de runtime tiene sus propios términos, distintos de la licencia del modelo.
- Sé recomienda monitorizar las salidas en tiempo real y realizar revisión manual cuando sea necesario para evitar la difusión de contenido inapropiado.
- GCSA-AiLab declara no asumir responsabilidad por las consecuencias derivadas del uso del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M
- Archivo de pesos GGUF: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/LFM3-Q4_K_M.gguf
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/pt.md
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Evaluación técnica y detalle de la modificación BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Guía original del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Archivos fuente de la modificación: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
