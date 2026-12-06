# HilbertRaum/Ministral-3-8B-Instruct-2512-Q4_K_M-GGUF

## Resumen

Ministral 3 8B Instruct 2512 es un modelo de lenguaje de 8.489.553.920 parámetros desarrollado por Mistral AI, publicado bajo licencia Apache 2.0. Esta ficha concreta corresponde a una redistribución del archivo cuantizado en formato GGUF con método Q4_K_M, alojada por HilbertRaum como copia de respaldo del archivo que su aplicación de escritorio offline ha validado. No se trata de un modelo nuevo ni de una modificación: es una réplica bit a bit del fichero original de Mistral AI, con SHA-256 verificable.

El modelo base pertenece a la familia Ministral de Mistral AI, orientada a despliegue en entornos con recursos limitados. Con 8.489 millones de parámetros en precisión completa, la versión Q4_K_M ocupa 5,2 GB y está pensada para ejecutarse en GPUs de consumo desde 8 GB de VRAM o en sistemas con 12-16 GB de RAM mediante llama.cpp. La variante "Instruct" implica ajuste para seguir instrucciones y mantener conversaciones multi-turno, y el sufijo "2512" indica la revisión de diciembre de 2025.

La relevancia de esta ficha radica en su carácter de artefacto reproducible: permite a desarrolladores e investigadores obtener un archivo GGUF verificado, con requisitos de hardware documentados por el redistribuidor y una puntuación de calidad medida en un benchmark propio de 29 modelos. No obstante, la información pública sobre arquitectura interna, datos de entrenamiento y benchmarks estándar del modelo base no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de la familia Ministral, detalle no especificado) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la invocación de ejemplo usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (esta ficha); el repo original de Mistral AI ofrece otras variantes GGUF |
| Idiomas soportados | no disponible (el benchmark del redistribuidor evalúa alemán e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por la denominación "Ministral" y el tamaño de 8.489 millones de parámetros, se trata de un transformer denso de la familia Ministral de Mistral AI, pero no se especifican número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La única información técnica verificable es la cuantización Q4_K_M aplicada al archivo, que reduce los pesos a aproximadamente 4 bits por parámetro con escalas de cuantización por bloque (K-quants), manteniendo una calidad cercana al modelo en precisión completa según la práctica habitual de llama.cpp. El archivo tiene un SHA-256 documentado (`33e7a72cf5e6e2cfc2f2847075acc013d68bba023e35310cef86b5cf8fdca761`) que permite verificar su integridad.

## Capacidades

- Generación de texto conversacional multi-turno, con ajuste Instruct para seguir instrucciones.
- Razonamiento y respuesta a preguntas en alemán e inglés, según el benchmark del redistribuidor (puntuaciones de 60,9 y 65,0 respectivamente).
- Ejecución local completamente offline mediante llama.cpp, sin dependencia de servicios en la nube.
- Compatibilidad con el servidor `llama-server` y el flag `--jinja` para plantillas de chat.
- Integración con la aplicación de escritorio HilbertRaum, que descarga y verifica el archivo por SHA-256.
- Capacidades de tool calling, agentes, código o matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en escritorio: el modelo puede gestionar diálogos multi-turno en local gracias a su formato GGUF y a la integración con llama.cpp, sin enviar datos a terceros. Adecuado para entornos con requisitos de privacidad.
- Despliegue en equipos con GPU de consumo: con 5,2 GB de archivo y requisitos de 8 GB de VRAM según el redistribuidor, cabe en tarjetas como RTX 3060, 4060 o superiores, permitiendo inferencia local a coste cero por token.
- Procesamiento de documentos en inglés y alemán: el benchmark del redistribuidor evalúa ambas lenguas, por lo que es adecuado para tareas de resumen, extracción o reescritura en esos idiomas.
- Prototipado rápido de aplicaciones de IA: al ser un archivo único GGUF con servidor HTTP incluido (`llama-server`), se puede levantar un endpoint compatible con la API de OpenAI en minutos para pruebas de concepto.
- Uso en entornos air-gapped: al no requerir conexión, encaja en sistemas aislados (industria, defensa, sanidad) donde no se permite el acceso a APIs externas.
- Verificación de integridad en pipelines: el SHA-256 documentado permite validar el archivo en procesos de CI/CD o en despliegues reproducibles, garantizando que el modelo no ha sido alterado.
- Reserva de disponibilidad: como copia espejo del archivo original de Mistral AI, sirve para asegurar la continuidad si el repositorio upstream cambia o se retira.

## Benchmarks y rendimiento

El redistribuidor (HilbertRaum) publica un benchmark propio sobre 29 archivos de modelo, con siete tareas en alemán e inglés, 5.700 peticiones por modelo y ejecución local con llama.cpp. La puntuación mide calidad de respuesta, no velocidad.

| Metrica | Resultado |
|---|---|
| Calidad global (0-100) | 64,7 |
| Alemán | 60,9 |
| Inglés | 65,0 |
| Ranking (de 29) | 27 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este modelo. El propio redistribuidor advierte que una diferencia de uno o dos puntos no constituye un ranking fiable, ya que hay una sola ejecución por modelo.

## Requisitos de hardware

- VRAM estimada: 8 GB para ejecución completa en GPU con los ajustes de inicio de la aplicación HilbertRaum.
- RAM: 12 GB mínimo, 16 GB recomendado para ejecución en CPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, o superiores; también válidas GPUs de datacenter (A100, H100) aunque sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja -c 8192`), aplicación HilbertRaum; otras herramientas compatibles con GGUF (Ollama, LM Studio) no se mencionan explícitamente pero son estándar para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas concretas (parámetros, contexto, rendimiento y licencia de modelos comparables no están en la información proporcionada). Como referencia cualitativa, el benchmark del redistribuidor sitúa a este archivo en la posición 27 de 29, lo que sugiere que otros modelos del mismo catálogo obtienen mejor calidad en sus pruebas, pero no se identifican por nombre ni se detallan sus especificaciones.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ministral 3 8B Instruct 2512 Q4_K_M (esta ficha) | 8,49 B | no disponible | Apache 2.0 | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública sobre arquitectura, datos de entrenamiento y benchmarks estándar del modelo base es escasa; no se puede evaluar su rendimiento en tareas específicas (código, matemáticas, tool calling) con los datos disponibles.
- El benchmark del redistribuidor es propio, con una sola ejecución por modelo y siete tareas en dos idiomas; no es directamente comparable con MMLU, HumanEval u otros estándares.
- Posición 27 de 29 en el ranking del redistribuidor: indica calidad relativamente baja frente a otros modelos del mismo catálogo en esas pruebas.
- Idiomas soportados no documentados oficialmente; el benchmark solo cubre alemán e inglés, por lo que el rendimiento en castellano u otros idiomas es desconocido.
- Riesgo de alucinación inherente a los modelos de 8B en cuantización Q4_K_M; la reducción a 4 bits puede degradar ligeramente la calidad frente al modelo en precisión completa.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, modificación y redistribución, pero se recomienda conservar el aviso de licencia y atribución a Mistral AI.
- Esta ficha es una copia de respaldo; la fuente autoritativa es el repositorio original de Mistral AI, y el redistribuidor no ofrece soporte técnico sobre el modelo.
- Longitud de contexto no especificada; el ejemplo de uso fija `-c 8192`, pero el máximo real del modelo base no se confirma.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/HilbertRaum/Ministral-3-8B-Instruct-2512-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Repositorio GGUF original de Mistral AI: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-GGUF
- Aplicación HilbertRaum: https://hilbertraum.ai
- Benchmark del redistribuidor: https://hilbertraum.ai/en/benchmark/
