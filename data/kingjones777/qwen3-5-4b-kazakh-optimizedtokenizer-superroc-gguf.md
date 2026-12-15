# kingjones777/Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF es una cuantización en formato GGUF del modelo issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer, publicada por el usuario kingjones777. El modelo base es un Qwen3.5 de 4B de parámetros con un tokenizador optimizado para kazajo, y esta variante concreta emplea el formato ROCm-FP4 (denominado Super Roc) para ejecutarse sobre GPUs integradas Strix Halo de AMD (Ryzen AI Max+ 395, arquitectura gfx1151).

El problema que resuelve esta publicación es el despliegue eficiente del modelo base en hardware AMD Strix Halo con memoria unificada de 128 GB, ofreciendo una cuantización Q4_0-ROCmFP4 con calibración imatrix y un motor de inferencia específico (Super Roc 0.20.3). La relevancia actual radica en que permite ejecutar un modelo de 4B con contexto de hasta 131.072 tokens en un equipo local sin GPU discreta, con velocidades de generación de 66-96 tok/s y procesamiento de prompt superior a 3.000 tok/s.

El repositorio ocupa 2,5 GB y contiene un único archivo GGUF de aproximadamente 2.469 MB. El modelo está etiquetado como conversacional, es compatible con endpoints y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5, familia transformer; detalles no especificados en la información proporcionada) |
| Parámetros totales | 4.246.383.616 (aproximadamente 4,25B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según el comando de ejemplo de Super Roc) |
| Tipos de cuantización | Q4_0-ROCmFP4-FAST-imatrix (formato ROCm-FP4) |
| Idiomas soportados | No disponible (el modelo base está optimizado para kazajo según su nombre) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el nombre y la familia (Qwen3.5-4B), se trata presumiblemente de un transformer denso de 4B parámetros, pero no se confirman detalles como número de capas, dimensiones de atención o mecanismos específicos. Tampoco se especifican datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas del modelo base.

Lo que sí está documentado es el proceso de cuantización: se ha generado un GGUF con cuantización Q4_0 combinada con el formato ROCm-FP4 y calibración mediante imatrix, orientado al motor Super Roc (release 0.20.3) sobre Strix Halo. La perplejidad medida sobre un documento técnico en inglés de 11.000 tokens con contexto de 4096 es de 9,29, ligeramente superior a la del Q4_K_M estándar del mismo modelo (9,11). El modelo soporta un modo de razonamiento ("thinking") que puede activarse por petición mediante `chat_template_kwargs.enable_thinking`, y el comando de ejemplo lo desactiva por defecto.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, etiqueta conversational).
- Modo de razonamiento opcional (thinking), activable por petición con `chat_template_kwargs.enable_thinking`.
- Soporte de tool calling / function calling: se reportan 7/8 llamadas correctas en modo requerido y 6/8 en modo automático.
- Generación de código: se midió una velocidad de 67,1 tok/s en una media de dos prompts de código.
- Contexto largo de hasta 131.072 tokens, con caché de prompt eficiente (en el segundo turno se reutilizaron 6.961 de 6.986 tokens).
- Capacidad multilingüe presumible por el modelo base, con optimización específica del tokenizador para kazajo; no se detallan los idiomas soportados.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local en kazajo: el modelo base incorpora un tokenizador optimizado para kazajo, lo que lo hace adecuado para atención al usuario o generación de contenido en ese idioma en un equipo Strix Halo sin conexión a la nube.
- Generación de código en estación de trabajo: con 67,1 tok/s en prompts de código y soporte de tool calling, puede integrarse en asistentes de programación locales que invoquen herramientas (ejecución de tests, lectura de archivos) mediante function calling.
- Procesamiento de documentos largos: la ventana de 131.072 tokens y la caché de prompt (reutilización de casi 7.000 tokens en el segundo turno) permiten analizar informes técnicos, contratos o bases de código extensas en una sola pasada.
- Agentes multi-paso con herramientas: el modo de tool calling (7/8 en modo requerido) habilita flujos de agente que encadenan llamadas a funciones, aunque con una tasa de acierto no perfecta que exige validación.
- Razonamiento con modo thinking bajo demanda: para tareas que requieren cadena de razonamiento (matemáticas, depuración lógica), se puede activar el modo thinking por petición sin penalizar el resto de interacciones.
- Despliegue en infraestructura AMD integrada: gracias al formato ROCm-FP4 y al motor Super Roc, es una opción para servidores o estaciones con Ryzen AI Max+ 395 que quieran servir un modelo de 4B con contexto largo sin GPU dedicada.
- Integración con Lemonade: el repositorio documenta el flujo `lemonade pull` / `lemonade chat`, lo que facilita su uso en entornos de desarrollo local con esa herramienta.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de inferencia del autor sobre Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.3, una petición a la vez, medidas el 2026-11-24:

| Métrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 3.198,9 |
| Prompt tok/s (p8k) | 3.262,9 |
| Generación tok/s (p1k) | 66,45 |
| Generación tok/s (p8k) | 96,67 |
| Generación de código tok/s | 67,1 (media de 2 prompts) |
| Tool calls (requerido / automático) | 7/8 / 6/8 |
| Caché de prompt turno 2 (cacheados / total) | 6.961 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |
| Perplejidad (documento inglés 11K tokens, contexto 4096) | 9,29 (Q4_K_M estándar: 9,11) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa aproximadamente 2,47 GB (2.468.916.448 bytes); con memoria unificada de 128 GB en Strix Halo se cargó el contexto de 131.072 tokens sin problemas.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB es el hardware de referencia y el único validado en la documentación. No se reportan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo NVIDIA; el formato ROCm-FP4 está orientado a AMD ROCm.
- Opciones de despliegue: Super Roc 0.20.3 (motor propio para Strix Halo), integración con Lemonade (`lemonade pull` / `lemonade chat`). Al ser GGUF, podría ser compatible con llama.cpp en general, pero no se confirma en la documentación.
- Latencia y throughput: 66,45 tok/s de generación a p1k y 96,67 tok/s a p8k; procesamiento de prompt de 3.198,9 tok/s (p1k) y 3.262,9 tok/s (p8k); carga del modelo en 2 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF | 4,25B | 131.072 tokens | Q4_0-ROCmFP4 | Apache 2.0 | Strix Halo (ROCm) |
| issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer (modelo base) | 4,25B | No disponible | No disponible (pesos originales) | No disponible | Genérico |
| Q4_K_M estándar del mismo modelo (referenciado en la model card) | 4,25B | No disponible | Q4_K_M | Apache 2.0 (presumible) | Genérico (llama.cpp) |

La comparativa se limita al modelo base y a la cuantización Q4_K_M de referencia, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El formato ROCm-FP4 y el motor Super Roc están orientados específicamente a Strix Halo (gfx1151); no se garantiza su funcionamiento en otras GPUs AMD o NVIDIA.
- La perplejidad del Q4_0-ROCmFP4 (9,29) es ligeramente peor que la del Q4_K_M estándar (9,11), lo que implica una pequeña pérdida de calidad por la cuantización más agresiva.
- La tasa de acierto en tool calling es de 7/8 en modo requerido y 6/8 en modo automático, por lo que en producción conviene validar las llamadas generadas.
- No se detallan los idiomas soportados ni sesgos conocidos del modelo base; la optimización del tokenizador para kazajo no implica que el modelo tenga un rendimiento garantizado en ese idioma.
- Riesgo de alucinación no cuantificado en la documentación proporcionada.
- El modelo base no documenta su licencia en esta ficha; la variante GGUF se distribuye bajo Apache 2.0, pero conviene verificar la licencia del modelo original antes de uso comercial.
- Los datos de rendimiento proceden de una única medición con una petición a la vez; el throughput en concurrencia no está documentado.
- El repositorio tiene 466 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF
- Modelo base: https://huggingface.co/issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
