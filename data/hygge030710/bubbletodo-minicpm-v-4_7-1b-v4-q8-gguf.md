# Hygge030710/BubbleTodo-MiniCPM-V-4_7-1B-V4-Q8-GGUF

## Resumen

BubbleTodo-MiniCPM-V-4_7-1B-V4-Q8-GGUF es una cuantización GGUF en Q8_0 especializada en una única tarea: extraer borradores de tareas pendientes (todo) a partir de capturas de pantalla de chats en chino, devolviendo un JSON estructurado con título, fecha, hora y nota para cada elemento. El modelo lo publica el usuario Hygge030710 y deriva del modelo multimodal OpenBMB MiniCPM-V 4.7 1B (revisión `ad9bf379feb71204c888b22923d63322452407f9`), sobre el que se ha aplicado un ajuste LoRA en la capa de lenguaje.

El objetivo es resolver la fricción de convertir conversaciones de mensajería en tareas accionables sin subir capturas a servicios en la nube: el propio autor recomienda ejecutarlo en local y tratar con cautela los registros de terceros. La ficha es relevante para desarrolladores que quieran integrar extracción estructurada de tareas desde imágenes con un modelo de ~1.000 millones de parámetros cuantizado en 8 bits, ejecutable en portátiles con llama.cpp.

El artefacto son dos ficheros GGUF (modelo de lenguaje + componente de proyección visual) que suman 1.809.488.960 bytes, con contexto configurado en el ejemplo de 4.096 tokens y 192 tokens de salida máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto basada en MiniCPM-V 4.7 1B (torre visual congelada + proyector + modelo de lenguaje ajustado con LoRA) |
| Parametros totales | 1.006.209.856 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en el ejemplo de uso (`-c 4096`); límite máximo del modelo no disponible |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje (`v4-Q8_0.gguf`) y Q8_0 para el componente vision-proyección (`mmproj-MiniCPM-V-4_7-1B-Q8_0.gguf`) |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, `llama-mtmd-cli`) |

## Arquitectura y entrenamiento

El modelo parte de OpenBMB MiniCPM-V 4.7 1B, una arquitectura multimodal imagen-texto con torre visual y proyector multimodal sobre un modelo de lenguaje de ~1.000 millones de parámetros. En esta cuantización el ajuste se aplica en la capa de lenguaje: LoRA de rango 16 continuando desde el step-0042 de la tercera versión del ajuste, con 40 actualizaciones de parámetros sobre 320 capturas sintéticas generadas con Createdate, tomando el paso step-0040. La torre visual y el proyector permanecen congelados; el componente visual GGUF se obtiene por conversión y cuantización del original.

Cada imagen usa una única anotación JSON y el ajuste pondera la marca separadora entre el primer elemento y los siguientes, con énfasis en escenarios de múltiples tareas, cancelaciones, reprogramaciones y cambios de responsable. El paquete final incluye la fusión del adaptador de lenguaje, la conversión a GGUF, la desactivación de la plantilla de razonamiento (etiquetas think) y la cuantización Q8_0. No se distribuyen capturas de entrenamiento, chats de usuarios, estados de optimizador ni LoRA independiente.

## Capacidades

- Extracción estructurada de tareas desde capturas de chat en chino, con salida JSON: `{"items":[{"title":..., "date":..., "time":..., "note":...}]}`.
- Manejo de múltiples tareas en una misma captura y de campos ausentes: sin fechas fiables devuelve `date` y `time` en `null`, y sin tareas devuelve `{"items":[]}`.
- Detección de eventos relativos (cambios, cancelaciones y reasignaciones) mediante la ponderación de marcadores de separación durante el ajuste.
- Entrada temporal explícita: requiere la imagen, la hora de la conversación y la hora de la captura para resolver fechas relativas; el ejemplo usa `imported_at` como hora de captura y filtra tareas caducadas en una pasada adicional.
- Inferencia local con llama.cpp b11998 o posterior y `--jinja`, pensada para modo determinista (`--temp 0 --seed 42`).
- Sesgo de logit experimental (`--logit-bias '35607-1.7535'`) para el token separador, válido solo para este vocabulario.
- No se declaran capacidades de tool calling, generación de agentes, audio ni otros idiomas distintos del chino.

## Casos de uso

- Reconocimiento de tareas en aplicaciones de mensajería: captura → JSON de tareas para que la aplicación pida confirmación humana elemento a elemento, aprovechando el formato estricto del modelo y los 4.096 tokens de contexto del ejemplo.
- Cliente de escritorio en local respetando la privacidad de terceros: el autor insiste en ejecutarlo en local por los datos de otras personas, encajando en un portátil con ~2 GB de pesos más memoria de inferencia.
- Extracción de fechas relativas en debates distribuidos: el modelo usa la hora de conversación como referencia, lo que permite fijar plazos cuando el texto dice "mañana" o "el viernes".
- Detectores de eventos programados para tarjetas de tareas: los campos `date`, `time` y `note` se pueden mapear directamente a un backend de calendario o CRM tras validación y parseo JSON.
- Filtrado de tareas caducadas en flujos de importación: el paso de posprocesado con `imported_at` como hora real de captura permite descartar temporales vencidos antes de crear tareas.
- Pipeline de evaluación y retesteo de la propia tarea: la alternativa V4 combinada (detección de texto con Apple Vision + reprogramación + filtrado) y el conjunto de 98 capturas sintéticas permiten medir regresiones de la extracción directa frente a la cadena completa.
- Prototipado de productos de gestión personal en macOS: la ruta llama.cpp + `llama-mtmd-cli` con `--image` y prompt templado sirve para demos sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados de la validación sintética de desarrollo (98 capturas sintéticas, prompt original; la última columna añade decodificación ajustada, verificación de burbujas de texto y filtrado de tareas vencidas):

| Metrica | V4 inferencia directa | V4 flujo combinado |
|---|---|---|
| Positivos con cantidad, fecha y hora correctas | 27/56 | 49/56 |
| Capturas sin tareas con falsos positivos | 4/42 | 0/42 |
| Salidas con estructura invalida | 9/98 | 0/98 |

El propio autor advierte que el conjunto de entrenamiento y el de validación comparten la misma generación sintética, que las métricas no evalúan la semántica de los títulos y que no permiten inferir la precisión en chats reales.

## Requisitos de hardware

- VRAM/ memoria necesaria estimada: los dos GGUF suman 1.809.488.960 bytes (~1,69 GiB); el ejemplo recomienda contar con margen para la biblioteca de inferencia, la imagen y la caché de contexto en los 4.096 tokens configurados.
- GPU dedicadas: no se publican cifras concretas de rendimiento por GPU ni curva de latencia/throughput.
- Cabe en GPU de consumo: la cuantización Q8_0 de ~1B en dos ficheros es apta para ejecución en CPU y en GPU de gama media; el autor indica ejecución local sin exigir hardware específico.
- Opciones de despliegue: llama.cpp (build b11998 probado) con `llama-mtmd-cli -m v4-Q8_0.gguf --mmproj mmproj-MiniCPM-V-4_7-1B-Q8_0.gguf --image chat.png --jinja --temp 0 --seed 42 -c 4096 -n 192`. El ejemplo fija 192 tokens de salida y decodificación determinista (temp 0).
- Integración con aplicaciones: llama.cpp como biblioteca o servidor, compatible con `endpoints_compatible` según los tags del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BubbleTodo MiniCPM-V 4.7 1B V4 Q8 (este) | 1.006.209.856 | 4.096 en el ejemplo; máximo no disponible | zh | Apache-2.0 | GGUF en el Hub; 0 descargas y 0 likes en el momento de la consulta |
| openbmb/MiniCPM-V-4.7-1B (base) | No disponible en los datos de la ficha | No disponible | No disponible | Apache-2.0 (según declara el autor) | Modelo base referenciado; detalles fuera de esta ficha |
| Otras cuantizaciones MiniCPM-V derivadas | No disponible | No disponible | No disponible | No disponible | No comparadas en la información proporcionada |

No hay datos comparativos de benchmarks frente a otros modelos en la información disponible.

## Limitaciones y advertencias

- Sesgos: la validación se hizo sobre capturas sintéticas generadas por el propio autor, no sobre chats reales; no hay evaluación de sesgos lingüísticos más allá del sesgo de dominio (conversaciones en chino en estilos de chat).
- Riesgo de errores específicos: puede perder la segunda tarea, leer mal las fechas, confundir hablantes o conservar planes ya cancelados; el autor recomienda confirmar cada elemento antes de guardar.
- Salidas inválidas: en inferencia directa, 9 de 98 salidas carecen de JSON válido; el parseo debe validarse y pedir revisión si falla.
- Contexto y formato: no se declara la ventana máxima real; el ejemplo usa 192 tokens de salida, por lo que capturas con muchas tareas o títulos largos pueden exceder la longitud y truncarse.
- Valores de ejemplo: las fechas del prompt son de muestra y no deben reutilizarse; el modelo espera que se le indiquen la hora y zona horaria de la conversación.
- Licencia: Apache-2.0, con atribución a OpenBMB —permitido el uso comercial según esa licencia— pero la cadena de verificación de texto con Apple Vision y el filtrado posterior son código de la aplicación y no están empaquetados en los pesos.
- Uso responsable: el propio autor advierte de que se procesan registros de conversación de terceros y recomienda ejecución local y cuidado con los datos.
- Adopción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la cuantización depende de un token de logit (`35607`) y del vocabulario de esta versión, por lo que cualquier cambio de tokenizador invalida el sesgo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Hygge030710/BubbleTodo-MiniCPM-V-4_7-1B-V4-Q8-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
