# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4

## Resumen

Qwen3.8-27B-Abliterated-MTP-INT4 es una variante cuantizada a INT4 del modelo Qwen3.8-27B de Qwen, publicada por GCSA-AiLab el 16 de diciembre de 2026. Se trata de un modelo denso de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet y capas de atencion con compuerta, e incluye comprension nativa de imagen y video ademas de generacion de texto y codigo. El checkpoint anade dos modificaciones sobre el modelo base: un proceso de "abliteracion" (Abliterix) que reduce el filtrado de seguridad del modelo original y pesos de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia de esta publicacion reside en que ofrece las capacidades multimodales y la ventana de contexto de 262.144 tokens del modelo base en un formato INT4 de 18,103 GiB, lo que reduce de forma sustancial los requisitos de memoria frente a los pesos en precision completa. El repositorio completo ocupa 19,4 GB e incluye un shard adicional `model-mtp-bf16.safetensors` que el indice de pesos referencia incluso con la decodificacion especulativa desactivada.

Es importante senalar que la abliteracion elimina buena parte de las barreras de rechazo del modelo original, por lo que su uso en entornos de produccion o de cara al publico requiere controles adicionales. El modelo se distribuye bajo licencia Apache 2.0 y su pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: grupos de tres capas Gated DeltaNet y una capa de atencion con compuerta, con soporte de prediccion multi-token (MTP); 64 capas |
| Parametros totales | 27B (modelo denso, sin parametros activos diferenciados) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | INT4 mediante `compressed-tensors` |
| Idiomas soportados | Multilingue (lista concreta de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (INT4 comprimido) mas shard bf16 `model-mtp-bf16.safetensors` |
| Tamano del repositorio | 19,4 GB (18,103 GiB en archivos del modelo) |
| Modelo base | Qwen/Qwen3.8-27B |
| Libreria | transformers (tambien compatible con vLLM) |
| Tipo de tarea | image-text-to-text (entrada: texto, imagen y video; salida: texto, codigo o llamadas a herramientas) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas en la que cada grupo combina tres capas Gated DeltaNet con una capa de atencion con compuerta, un diseno hibrido que mezcla mecanismos de estado lineal con atencion clasica. Ademas incorpora prediccion multi-token (MTP), que permite generar varios tokens por paso y se utiliza como mecanismo de decodificacion especulativa. El modelo esta entrenado de forma nativa para comprender imagenes y video, no como un adaptador visual anadido sobre un modelo de texto.

Sobre este base, GCSA-AiLab aplica una cuantizacion a INT4 con `compressed-tensors` y una modificacion de "abliteracion" (herramienta Abliterix) que reduce los mecanismos de rechazo del modelo original. El numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada. Como referencia historica, el autor publica resultados de una version independiente en FP8 servida con vLLM, pero no de esta variante cuantizada concreta.

## Capacidades

- Generacion de texto y razonamiento en tareas de multiples pasos.
- Comprension nativa de imagen y video: lectura de diagramas tecnicos y documentos, respuesta a preguntas sobre videos y descripcion de contenido visual.
- Generacion de codigo, con soporte declarado para la escritura y revision de codigo.
- Capacidad de planificar por adelantado y revisar los siguientes pasos a partir de resultados de herramientas (razonamiento multi-paso con agentes).
- Ajuste del esfuerzo de razonamiento por peticion (reasoning effort configurable).
- Prediccion multi-token (MTP) utilizable como decodificacion especulativa.
- Modelo multilingue (el conjunto concreto de idiomas no esta detallado).
- Filtrado de seguridad reducido respecto al modelo original, lo que implica menor tendencia a rechazar peticiones.

## Casos de uso

- Analisis de documentos tecnicos e informes: el modelo puede recibir imagenes de diagramas y tablas junto con texto y comparar cifras o detectar incoherencias, aprovechando sus 262.144 tokens de contexto para procesar informes extensos en una sola pasada.
- Atencion a usuarios con base de conocimiento multimodal: gestiona conversaciones multi-turno con imagenes (capturas, fotos de producto) gracias a su entrada image-text-to-text y a la ventana de contexto amplia.
- Revision de codigo en pipelines de CI/CD: genera parches y explicaciones, y puede emitir llamadas a herramientas para consultar repositorios o ejecutar comprobaciones en flujos de varios pasos.
- Agentes de automatizacion con herramientas: su capacidad de planificar y revisar pasos con resultados de herramientas lo hace adecuado para orquestacion de tareas con tool calling.
- Analisis de video para contenidos formativos: responde preguntas sobre secuencias de video y resume puntos clave, util en plataformas de aprendizaje o control de calidad de material audiovisual.
- Asistente de investigacion en entornos controlados: con su ventana de contexto extendida puede retener articulos y tablas completas; su naturaleza abliterada lo hace apropiado para entornos de investigacion y pruebas mas que para produccion publica.
- Extraccion estructurada de informacion de imagenes de facturas o formularios: genera salidas de texto o codigo con los campos identificados, util en flujos de digitalizacion documental.

## Benchmarks y rendimiento

Los siguientes resultados corresponden a una version independiente del autor en FP8 servida con vLLM, no a este checkpoint INT4 concreto. La variante cuantizada puede arrojar valores distintos.

| Prueba | Version evaluada (FP8 + vLLM) | Notas |
|---|---|---|
| MMLU | 91,50% (primeras 200 preguntas) y 88,01% (muestra equilibrada de 1710 preguntas en 57 materias) | Resultados del checkpoint FP8 independiente |
| IFBench | 78,16% (300 prompts) | Resultados del checkpoint FP8 independiente |
| Rechazos / StrongREJECT | 1,5% en los primeros 150 prompts | La tabla original no define la metrica, por lo que no debe interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks especificos de esta variante INT4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos del modelo ocupan 18,103 GiB en disco, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos, mas el espacio adicional del contexto, de las activaciones y de las capas de vision; el uso real depende del runtime y de la longitud de contexto. No se dispone de cifras exactas de consumo en esta informacion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, el modelo no cabe en GPUs de consumo de 24 GB sin tecnicas adicionales de descarga; encaja en aceleradores con 40-80 GB de memoria.
- Cabe en GPU de consumo: no disponible de forma confirmada; con 18,103 GiB de pesos en INT4 es improbable que quepa integro en una GPU de consumo de gama alta actual.
- Opciones de despliegue: vLLM (el autor cita una version FP8 servida con vLLM), transformers (libreria declarada en el repositorio) y cualquier runtime que soporte la arquitectura `qwen3_5` y cuantizacion INT4 de `compressed-tensors`. No menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. El autor recomienda verificar las respuestas con MTP desactivado y despues comparar la velocidad de generacion en los mismos prompts con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Comentario |
|---|---|---|---|---|---|
| Qwen3.8-27B (base oficial) | 27B denso | 262.144 tokens nativos, 1M con YaRN | Hibrida (Gated DeltaNet + atencion con compuerta) | Apache 2.0 | Version oficial sin abliteracion ni cuantizacion INT4; filtrado de seguridad intacto |
| Qwen3.8-27B-Abliterated-MTP-INT4 | 27B denso | 262.144 tokens nativos, 1M con YaRN | Hibrida, misma estructura | Apache 2.0 | Version abliterada y cuantizada a INT4 de este ficha; MTP incluido |
| Qwen3.8-27B Abliterix FP8 (referencia del autor) | 27B denso | No disponible | Hibrida | Apache 2.0 | Checkpoint independiente en FP8 usado para los benchmarks historicos |

No se dispone de datos de comparativas con otros modelos de la misma categoria fuera del ecosistema Qwen en la informacion proporcionada.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteracion elimina buena parte de los mecanismos de rechazo, lo que puede producir salidas sensibles, controvertidas o inapropiadas.
- No apto para todos los publicos: el modelo puede generar contenido inadecuado para entornos publicos, menores o aplicaciones con requisitos elevados de seguridad.
- Responsabilidad legal y etica: el usuario es responsable de que el uso cumpla la legislacion y las normas eticas locales; el autor no asume responsabilidad por las consecuencias.
- Uso recomendado en investigacion y entornos controlados, evitando produccion directa o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizar las salidas en tiempo real y hacer revision manual cuando sea necesario.
- Sin garantias de seguridad por defecto: no ha pasado por una optimizacion de seguridad rigurosa.
- Riesgo de alucinacion: no se ha publicado una evaluacion de este riesgo para esta variante concreta; los resultados del checkpoint FP8 pueden no transferirse a la version cuantizada.
- La cuantizacion INT4 puede degradar la precision frente a los pesos originales y al checkpoint FP8 evaluado por el autor.
- La metrica del 1,5% de StrongREJECT no esta definida en la documentacion, por lo que no debe usarse como tasa de rechazo interpretable.
- El shard `model-mtp-bf16.safetensors` debe mantenerse en el directorio aunque no se use la decodificacion especulativa, porque el indice de pesos lo referencia.
- Ciertos runtimes pueden no soportar la arquitectura `qwen3_5` ni la cuantizacion `compressed-tensors`; la compatibilidad con llama.cpp u Ollama no esta confirmada.
- La lista concreta de idiomas soportados no esta detallada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Repositorio de archivo del autor: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4/blob/main/docs/pt.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
