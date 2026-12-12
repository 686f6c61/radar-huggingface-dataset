# 1bit-MONSTER/ZAYA1-8B-GGUF

## Resumen

ZAYA1-8B-GGUF es la conversión a formato GGUF del modelo ZAYA1-8B desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER como parte del catálogo de arquitecturas soportadas por su motor de inferencia (1bit engine). Se trata de una conversión realizada desde cero, no de una re-publicación de un GGUF existente: el autor implementó el soporte de la arquitectura ZAYA1 en su fork de llama.cpp (fichero `zaya.py`) para poder generar estos ficheros. El modelo base cuenta con 8.840.233.464 parámetros y se distribuye bajo licencia Apache 2.0.

La relevancia de este repositorio no reside tanto en el modelo en sí como en la documentación exhaustiva de calidad de cuantización que acompaña a cada fichero. El autor publica mediciones de divergencia KL y de coincidencia top-1 frente a la referencia F16 para 18 cuantizaciones distintas, además de los resultados de una comprobación de respuesta conocida ("la capital de Francia") que actúa como filtro de publicación. Esta transparencia permite al usuario elegir una cuantización con conocimiento cuantitativo de la degradación que introduce.

El repositorio ocupa 139,7 GB e incluye desde F16 completo (17,74 GB) hasta IQ3_XXS (3,66 GB). El autor recomienda explícitamente un único fichero, `ZAYA1-8B-ZQ8L0b.gguf` (10,90 GB), por ser el único que supera su umbral de calidad del 95 % de coincidencia top-1 frente a precisión completa. El resto de cuantizaciones se mantienen publicadas solo por compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZAYA1 (transformer con expertos enrutados y ruta de atención recurrente), según la model card |
| Parametros totales | 8.840.233.464 (8,84 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, ZQ8L0b (propietaria), Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_1, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, Q3_K_S, IQ3_S, IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe en detalle la arquitectura del modelo base, más allá de mencionar que ZAYA1 combina "expertos enrutados" (routed experts) con una "ruta de atención recurrente" (recurrent attention path). Esta combinación se cita como la causa de la sensibilidad inusual del modelo a la cuantización: los expertos enrutados y la atención recurrente acumulan error de forma distinta a un transformer denso convencional. Para los detalles completos de arquitectura, datos de entrenamiento y proceso de alineación (RLHF/DPO) es necesario consultar la model card original de Zyphra/ZAYA1-8B, no incluida en la información disponible.

El trabajo técnico destacable de este repositorio es la conversión en sí: implementación de la arquitectura ZAYA1 en un fork de llama.cpp, generación de los ficheros GGUF y validación contra el modelo original en transformers con FP32 sobre CPU. La validación reporta una coincidencia top-1 forzada por profesor de 95/96 posiciones para F16, mientras que el propio checkpoint BF16 de Hugging Face coincide en 91/96 frente a FP32; es decir, la conversión introduce menos error que el redondeo a BF16. La tokenización coincide exactamente con la del tokenizador original en pasajes de wikitext, código y texto multi-escritura. Las cuantizaciones se generaron con una imatrix calibrada con texto disjunto del de evaluación, usando una compilación de llama.cpp solo-CPU fijada al pin `7c4f4885`.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como "conversational" y el autor verifica el formato de chat en las comprobaciones de respuesta conocida.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que los ficheros pueden servirse a través de infraestructura de endpoints compatible.
- Ejecución en el motor 1bit: los ficheros están validados para servirse en la ruta GGUF de llama.cpp dentro del motor HRX del autor.
- Razonamiento y código: no hay documentación específica en esta conversión sobre capacidades de razonamiento, matemáticas o generación de código; debe consultarse la model card del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: no disponible; el repositorio no declara idiomas soportados.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo con calidad controlada: usar `ZAYA1-8B-ZQ8L0b.gguf` (10,90 GB) en una GPU con 12-16 GB de VRAM permite servir un modelo de 8,84 mil millones de parámetros con un 96,7 % de coincidencia top-1 frente a F16, un compromiso cuantificado y verificable que no suele documentarse en otras conversiones GGUF.
- Evaluación comparativa de cuantizaciones: el repositorio funciona como banco de pruebas para estudiar cómo degrada la cuantización a una arquitectura con expertos enrutados y atención recurrente; las tablas de KLD y top-1 permiten correlacionar tamaño de fichero con pérdida de calidad y decidir umbrales de publicación para otros modelos.
- Inferencia en CPU con llama.cpp: las mediciones de velocidad incluyen ejecución en CPU (la tabla de calidad se midió en CPU con `llama-perplexity`), por lo que es viable desplegar el modelo en servidores sin GPU para tareas de baja concurrencia donde el throughput no sea crítico.
- Servicio conversacional de baja latencia en GPU integrada: el autor reporta aproximadamente 46,9 tok/s de decodificación en Strix Halo con el fichero ZQ8L0b, lo que habilita asistentes conversacionales interactivos en equipos compactos sin GPU dedicada.
- Archivado y reproducibilidad de cuantizaciones: al publicar ficheros con receta de generación, fecha, pin de compilación y métricas asociadas, el repositorio sirve como referencia reproducible para auditar regresiones en futuras versiones de llama.cpp o del motor 1bit.
- Investigación sobre sensibilidad a la cuantización: los datos muestran que Q8_0 cae al 91,6 % de top-1 y Q4_K_M al 69,3 %, cifras notablemente peores que las típicas en transformers densos; esto es material directo para estudiar el impacto de la cuantización en arquitecturas híbridas con enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son métricas de fidelidad de cuantización y velocidad de inferencia.

| Fichero | Tamano (GB) | KLD medio vs F16 | Coincidencia top-1 | pp512 / tg128 (tok/s, HRX) |
|---|---|---|---|---|
| zaya1-8b-f16.gguf | 17,74 | 0 (referencia) | 100 % | 1.439 / 47 |
| ZAYA1-8B-ZQ8L0b.gguf | 10,90 | 0,0075 | 96,7 % | 553 / 46,9 |
| zaya1-8b-Q8_0.gguf | 9,49 | 0,0320 | 91,6 % | 6.273 / 87 |
| zaya1-8b-Q6_K.gguf | 7,35 | 0,1089 | 85,1 % | 5.376 / 97 |
| zaya1-8b-Q5_K_M.gguf | 6,43 | 0,2186 | 79,2 % | 5.908 / 92 |
| zaya1-8b-Q4_K_M.gguf | 5,57 | 0,5722 | 69,3 % | 5.975 / 134 |
| zaya1-8b-IQ4_XS.gguf | 4,96 | 0,5776 | 69,1 % | 3.799 / 92 |
| zaya1-8b-Q3_K_M.gguf | 4,51 | 0,9299 | 60,7 % | 4.682 / 98 |
| zaya1-8b-IQ3_XXS.gguf | 3,66 | 1,9008 | 45,1 % | 1.203 / 61 |

Las cuantizaciones Q2_K, IQ2_M, IQ2_S, IQ2_XXS e IQ1_M se midieron pero no se publicaron: fallaron la comprobación de respuesta conocida con bucles o ruido, coherente con sus KLD de 2,74 a 13,85. La columna de velocidad procede de un barrido de octubre de 2026 sobre GPU HRX con ficheros propios de ese barrido, no re-medidos sobre los bytes actuales del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-14 GB para ZQ8L0b (10,90 GB de pesos más caché KV y overhead), 11-12 GB para Q8_0, 6-7 GB para Q4_K_M y 5-6 GB para IQ3_XXS, sin contar la caché KV que depende de la longitud de contexto.
- GPU recomendadas: el autor valida sobre GPU HRX (Strix Halo, GPU integrada AMD). Para el resto de hardware no hay datos publicados; por tamaño, una RTX 4090 (24 GB) aloja cualquier cuantización del repositorio, y una RTX 4060 Ti de 16 GB aloja ZQ8L0b con margen ajustado.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB con cuantizaciones IQ3 (a costa de una calidad top-1 del 45-54 %, por debajo del umbral recomendado por el autor). Para calidad aceptable se recomienda un mínimo de 12 GB.
- Opciones de despliegue: llama.cpp (ruta validada por el autor), motor 1bit con backend HRX, y cualquier runtime compatible con GGUF. No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 46,9 tok/s de decodificación y 553 tok/s de prefill en Strix Halo con ZQ8L0b; 47 tok/s de decodificación y 1.439 tok/s de prefill con F16 en la misma plataforma. El autor señala que la velocidad de decodificación pasó de 20,9 a 46 tok/s al mover la cabeza de 262.147 filas a la GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks de tareas que permitan una comparación significativa con otros modelos de 8 mil millones de parámetros, ni se detallan alternativas de la misma categoría.

## Limitaciones y advertencias

- Sensibilidad extrema a la cuantización: todas las cuantizaciones salvo ZQ8L0b quedan por debajo del 95 % de coincidencia top-1 frente a F16, y las de 4 bits caen al 66-71 %. Usar Q4_K_M o inferiores en producción supone una degradación sustancial, no marginal.
- El fichero recomendado (ZQ8L0b) es una cuantización propietaria del autor, no un estándar de llama.cpp; su portabilidad a otros runtimes distintos del motor 1bit o del fork de llama.cpp del autor no está garantizada.
- Las velocidades publicadas proceden de un barrido de octubre de 2026 sobre GPU HRX con ficheros de esa fecha; no se han re-medido sobre los bytes actuales y no son extrapolables a otras GPUs.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe en esta conversión; deben consultarse en la model card del modelo base.
- Idiomas soportados no declarados: no se puede asumir un rendimiento adecuado en castellano sin evaluación previa.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al modelo base; conviene verificar que la model card de Zyphra/ZAYA1-8B no añada restricciones adicionales.
- El repositorio estuvo bajo revisión (engine#3660) por publicar cuantizaciones por debajo del umbral de calidad del autor; los ficheros afectados siguen accesibles y podrían descargarse por error si no se lee la recomendación.
- No se documentan capacidades de tool calling, agentes ni modo thinking para esta conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/ZAYA1-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue de revisión de cuantizaciones: https://github.com/1bit-MONSTER/engine/issues/3660
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
