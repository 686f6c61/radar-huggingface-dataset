# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit

## Resumen
LFM3-1.7B-Uncensored-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. Se trata de un modelo de generación de texto de 1,73 mil millones de parámetros diseñado por Liquid AI para despliegue local y aplicaciones especializadas, con soporte nativo de tool calling y salida estructurada. Esta variante ha recibido una modificación de comportamiento de rechazo mediante el proceso Abliterix, lo que reduce sus filtros de seguridad.

El modelo base emplea una arquitectura híbrida poco convencional: 24 capas en las que se combinan 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global, en lugar de un transformer estándar. Su ventana de contexto es de 262.144 tokens (256K) compartida entre entrada y salida, y el modelo base está entrenado en 16 idiomas, aunque esta ficha y la model card declaran únicamente chino e inglés como idiomas soportados.

Resulta relevante porque permite ejecutar un modelo de 1,7B con contexto muy largo y tool calling en Apple Silicon mediante MLX, con un tamaño de repositorio de aproximadamente 0,923 GiB en pesos. La principal advertencia es que la reducción de salvaguardas y la cuantización a 4 bits pueden degradar tanto la seguridad como la precisión del modelo frente al BF16 original.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global (según el modelo base) |
| Parametros totales | 1,73B (especificación upstream de LiquidAI/LFM3-1.7B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no es un modelo MoE según la documentación) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | 4 bits (formato MLX); esta versión solo se publica en 4 bits |
| Idiomas soportados | Chino e inglés declarados en la model card; el modelo base upstream soporta 16 idiomas |
| Licencia | LFM Open License v1.0 (license_name: lfm-open-license-v1.0) |
| Formato de pesos | MLX (safetensors), cuantizado a 4 bits |

## Arquitectura y entrenamiento
La arquitectura del modelo base, LiquidAI/LFM3-1.7B, no es un transformer clásico: combina convoluciones cortas con compuerta, capas de atención de ventana deslizante y capas de atención global en 24 capas. Esta mezcla permite una ventana de contexto de 262.144 tokens compartida entre entrada y salida con un coste computacional menor que una atención completa. El modelo base fue entrenado por Liquid AI específicamente para tool use y salida estructurada, de modo que puede extraer campos de una conversación y generar argumentos conformes a la definición de una función.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO. Tampoco se documenta si se usó decodificación especulativa o atención lineal.

La modificación introducida en esta versión es el proceso Abliterix, que reduce el comportamiento de rechazo. Según las evaluaciones históricas del proyecto (realizadas sobre el modelo BF16 fuente, no sobre esta cuantización), sobre un conjunto fijo de 100 prompts de Abliterix el modelo rechazó 15. Además, en 100 prompts benignos separados se compararon las distribuciones de siguiente token sobre el vocabulario completo en una posición por prompt, obteniendo un KL medio de aproximadamente 0,022028 respecto al modelo original; esta métrica no mide diferencias en la respuesta completa ni la retención de capacidades.

## Capacidades
- Generación de texto y conversación multi-turno en inglés y chino (según la model card).
- Tool calling y function calling: extracción de campos a partir de conversaciones y generación de argumentos que respetan la definición de una función.
- Salida estructurada (por ejemplo, JSON) con valores como null para campos ausentes.
- Razonamiento limitado: el propio autor indica que el modelo es pequeño y puede tener dificultades con razonamiento complejo de múltiples pasos.
- Sin capacidades de visión, audio ni multimodalidad documentadas.
- Contexto muy largo aprovechable (258K tokens nominales compartidos), sujeto al runtime y a la memoria disponible.
- Fine-tuning sobre datos de dominio para terminología y formatos específicos, según la documentación del modelo base.

## Casos de uso
- Agentes locales en Apple Silicon: gracias a la cuantización 4 bits en MLX y a un tamaño de aproximadamente 0,923 GiB, el modelo puede ejecutarse en equipos con memoria unificada moderada para tareas acotadas de agente (selección de herramientas, extracción de parámetros).
- Extracción de información estructurada de conversaciones: el entrenamiento en tool use y salida estructurada lo hace adecuado para convertir diálogos en JSON con campos como propietario, tarea y fecha límite, devolviendo null cuando el dato no aparece.
- Enrutamiento y llamadas a funciones: puede procesar la petición del usuario y emitir argumentos válidos para una función definida, útil en pipelines de automatización.
- Clasificación y anonimización de texto en chino e inglés: su corta huella de memoria permite procesar lotes en local sin depender de la nube.
- Generación asistida de resúmenes de documentos largos: la ventana de 256K tokens combinada con atención de ventana deslizante y atención global permite resumir o buscar información en documentos extensos, aunque la calidad puede degradarse en tareas de razonamiento complejo.
- Experimentación en investigación sobre alineación y seguridad: la variante Abliterix es útil como objeto de estudio en entornos controlados para medir rechazo y deriva respecto al BF16 original (KL medio de aproximadamente 0,022 en una posición por prompt).
- Fine-tuning ligero en dominios con jerga específica: el tamaño reducido del modelo permite ajustes sobre datos propios en hardware de consumo, siempre que el runtime MLX soporte el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta dos métricas del proyecto: 15 rechazos sobre 100 prompts del conjunto Abliterix (medidos sobre el BF16 fuente) y un KL medio de aproximadamente 0,022028 entre las distribuciones de siguiente token del original y del exportado en 100 prompts benignos. No hay resultados de MMLU, HumanEval, GSM8K ni de otro benchmark estándar, y estas métricas no deben interpretarse como rendimiento de la cuantización 4 bits.

## Requisitos de hardware
- Tamaño en disco de los pesos 4 bits: aproximadamente 0,923 GiB (repositorio de 1,0 GB). El consumo de memoria en ejecución depende del runtime y de la longitud de contexto.
- Hardware objetivo: Apple Silicon con el framework MLX; no se documenta soporte para otras plataformas en esta versión.
- VRAM o memoria unificada estimada para inferencia: no disponible de forma oficial; debe calcularse según el runtime y la longitud de contexto elegida.
- Opciones de despliegue: runtime de texto con soporte explícito de LFM3 sobre MLX. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-4bit | 1,73B | 262.144 tokens | LFM Open License v1.0 | Solo MLX 4 bits |
| LiquidAI/LFM3-1.7B (original) | 1,73B | 262.144 tokens | LFM Open License v1.0 | Pesos BF16 originales de Liquid AI |
| Otras alternativas de ~1,7B | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base LiquidAI/LFM3-1.7B, del que esta variante deriva mediante cuantización 4 bits y modificación Abliterix. No se dispone de datos de rendimiento para comparar con otros modelos del mismo tamaño o de la misma tarea.

## Limitaciones y advertencias
- La model card advierte de que el filtrado de seguridad se ha reducido significativamente, por lo que puede generar contenido sensible, controvertido o inapropiado; la salida debe revisarse de forma sistemática.
- No es apta para audiencias infantiles ni para aplicaciones que requieran alta seguridad.
- No ofrece garantías de seguridad por defecto; el autor declara no responsabilizarse de las consecuencias de su uso.
- Recomendada para investigación, pruebas y entornos controlados; se desaconseja su uso directo en producción o aplicaciones públicas y comerciales.
- El modelo base es pequeño y puede fallar en razonamiento de múltiples pasos o programación autónoma; conviene incluirlo solo en tareas acotadas.
- En tareas intensivas en conocimiento, la documentación recomienda aportar material de referencia en el contexto.
- La cuantización 4 bits puede degradar la calidad frente al BF16 original; la evaluación histórica reportada corresponde al BF16, no a esta versión.
- Los idiomas declarados son chino e inglés; no hay datos sobre el rendimiento en castellano ni en otros idiomas.
- La licencia LFM Open License v1.0 impone obligaciones de atribución y conservación de avisos al redistribuir; deben revisarse las condiciones antes de un uso comercial.
- Una tasa de rechazo no indica la exactitud ni la completitud de las respuestas.
- El modelo requiere un runtime con soporte explícito de LFM3; verificarlo antes de desplegar.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/docs/pt.md
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Archivo de evaluación técnica: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Archivo del proyecto: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive
- Archivo README original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
- Ficheros fuente (commit f1801f21): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/tree/f1801f213782caa8fd0e127f943ed496375fc3d3
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/LICENSE
