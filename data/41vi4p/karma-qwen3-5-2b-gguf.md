# 41vi4p/karma-qwen3.5-2b-gguf

## Resumen

karma-qwen3.5-2b-gguf es un espejo del archivo `Qwen3.5-2B-Q4_0.gguf` publicado por Unsloth, redistribuido por el usuario 41vi4p para que la aplicación Karma pueda descargarlo desde un único punto. No se trata de un modelo nuevo ni de un ajuste fino: el autor declara explícitamente que el archivo es idéntico byte a byte al original (SHA-256 `cd70221bebaee0503e0f6717e174250cd7825aa88438b3aabec9ad55731d9bb1`), sin modificaciones. El modelo subyacente es Qwen3.5-2B, desarrollado por el equipo Qwen, con licencia Apache-2.0.

El interés del repositorio es, por tanto, logístico más que técnico: empaqueta un modelo de 1.880 millones de parámetros en cuantización Q4_0 para ejecución en CPU de teléfonos mediante llama.cpp, con un tamaño de repositorio de 1,2 GB. La aplicación Karma lo ejecuta siempre bajo una gramática JSON y valida todo lo que extrae antes de almacenarlo, lo que convierte este artefacto en un componente de un pipeline de extracción de datos estructurados en el dispositivo (on-device).

La relevancia actual radica en la creciente demanda de inferencia local en móviles sin conexión: un modelo de menos de 2.000 millones de parámetros cuantizado a 4 bits cabe en la memoria de un teléfono de gama media y permite procesar conversaciones o documentos sin enviar datos a la nube. La información disponible no detalla la arquitectura interna ni los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF); el repositorio solo contiene esta variante |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-2B en los materiales proporcionados: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de capas, dimensión de atención o mecanismo de atención empleado. Tampoco se detallan los datos de entrenamiento (número de tokens, composición del corpus, fases de RLHF o DPO) ni innovaciones técnicas como decodificación especulativa.

Lo único documentado es el proceso de cuantización: Unsloth generó la variante Q4_0 en formato GGUF a partir del modelo original, y el autor de este repositorio la copió sin alteraciones. El archivo resultante ocupa 1,2 GB y está pensado para ser ejecutado por llama.cpp en la CPU del dispositivo, con decodificación restringida por gramática JSON. No se menciona el uso de imatrix en el proceso de cuantización, aunque la etiqueta aparece en los tags del repositorio.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y la orientación de la aplicación Karma indican uso en diálogo multi-turno.
- Extracción de información estructurada: el modelo se ejecuta siempre bajo una gramática JSON, lo que sugiere capacidad para producir salidas conformes a un esquema.
- Ejecución en dispositivo (on-device): diseñado para correr en CPU de teléfono mediante llama.cpp, sin GPU ni conexión a red.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a través de infraestructura compatible con la API de Hugging Face.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.

## Casos de uso

- Extracción de datos estructurados en el móvil: la aplicación Karma ejecuta el modelo bajo una gramática JSON y valida cada campo extraído antes de almacenarlo; el formato Q4_0 y los 1,2 GB permiten hacerlo en la CPU del teléfono sin enviar datos a un servidor.
- Asistentes conversacionales offline: al caber en la memoria de un dispositivo móvil, puede gestionar diálogos multi-turno en escenarios sin conectividad, como aplicaciones de notas o diarios personales.
- Procesamiento de texto privado: al no requerir red, es adecuado para aplicaciones que manejan información sensible (salud, finanzas personales) donde enviar datos a la nube no es aceptable.
- Clasificación y etiquetado local de contenido: con salida forzada a JSON, puede asignar categorías, sentimiento o entidades a textos capturados por el usuario directamente en el dispositivo.
- Prototipado rápido de aplicaciones móviles con LLM: al ser un GGUF estándar de llama.cpp, se integra en proyectos Android o iOS que ya usan llama.cpp como runtime, sin necesidad de infraestructura de servidor.
- Redistribución unificada para aplicaciones: el repositorio sirve como punto de descarga único para la app Karma, lo que facilita la gestión de versiones y la verificación de integridad mediante el hash SHA-256 publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el archivo GGUF ocupa 1,2 GB en disco y requiere una cantidad similar de RAM para cargarse en memoria.
- GPU recomendadas: no se indican; el caso de uso declarado es CPU de teléfono mediante llama.cpp.
- Ejecución en GPU de consumo: no documentada, aunque al ser un GGUF estándar podría cargarse en GPUs con al menos 2 GB de VRAM libre mediante llama.cpp con offload, sin datos de rendimiento publicados.
- Opciones de despliegue: llama.cpp (runtime declarado por el autor); otros runtimes compatibles con GGUF (Ollama, servidores compatibles con endpoints) no se mencionan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| karma-qwen3.5-2b-gguf | 1.881.825.088 | no disponible | Q4_0 | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-2B (original) | 1.881.825.088 | no disponible | completa (safetensors) | Apache-2.0 | safetensors |
| unsloth/Qwen3.5-2B-GGUF | 1.881.825.088 | no disponible | múltiples variantes GGUF | Apache-2.0 | GGUF |

La comparación relevante es con el modelo base y con el repositorio de cuantizaciones de Unsloth, de los que este repositorio es una copia directa. No se dispone de datos de rendimiento para comparar con otras familias de modelos de tamaño similar.

## Limitaciones y advertencias

- Este repositorio no aporta ninguna mejora técnica sobre el original: es una copia byte a byte del archivo de Unsloth, por lo que hereda todas las limitaciones del modelo Qwen3.5-2B.
- No se documentan sesgos conocidos, pero al no haber información sobre los datos de entrenamiento no es posible evaluar sesgos de género, idioma o dominio.
- Riesgo de alucinación inherente a los modelos de 2.000 millones de parámetros; la aplicación Karma lo mitiga parcialmente validando las extracciones antes de almacenarlas.
- La cuantización Q4_0 introduce pérdida de precisión respecto al modelo original en safetensors; no se han publicado evaluaciones del impacto en calidad.
- No se declaran idiomas soportados; el rendimiento en castellano no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a la model card de Qwen para los términos y límites de uso del modelo base.
- Longitud de contexto no documentada: no es posible planificar aplicaciones que dependan de ventanas largas sin verificarla empíricamente.
- El repositorio tiene 286 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/41vi4p/karma-qwen3.5-2b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizaciones originales de Unsloth: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
