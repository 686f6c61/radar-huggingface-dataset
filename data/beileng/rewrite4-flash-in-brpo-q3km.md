# beileng/rewrite4-flash-in-brpo-q3km

## Resumen

rewrite4-flash-in-brpo-q3km es una cuantización GGUF Q3_K_M de rewrite4-flash, un modelo de reescritura de texto en chino especializado en eliminar el "sabor a IA" (去 AI 味) de novelas web, ficción y textos de rol. Lo desarrolla el usuario beileng y deriva del modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de 56.376.690.560 parámetros totales según los metadatos del Hub. El checkpoint publicado corresponde a la ola 29 (Wave 29) del entrenamiento con aprendizaje por refuerzo, por lo que el modelo no está pensado para crear o continuar texto, sino únicamente para reescribir y pulir material existente.

La relevancia práctica de esta versión concreta es su perfil de memoria: al ser Q3_K_M, el repositorio ocupa 29,3 GB y el autor indica un total aproximado de 26,94 GiB, con una tabla de búsqueda PLE (per_layer_token_embd) de unos 20,5B parámetros mantenida en IQ4_NL (~11,5 GiB) que se consulta de forma dispersa y no interviene en los cálculos matriciales. En la práctica, el tronco MoE y de atención que debe residir en VRAM ronda los 14,5 GiB, lo que permite ejecutarlo en una GPU de 16 GiB descargando el PLE a la memoria del sistema con la opción `-ot "per_layer_token_embd=CPU"`.

Es un modelo de nicho pero muy concreto: está afinado para un formato de entrada específico con marcadores de probabilidad por frase generados por un modelo de puntuación externo (jev-novel-3-0.8b), y su licencia Apache-2.0 con las condiciones del modelo base lo hace estudiado para uso de investigación y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen/Qwen4-35B-A3B (transformer con mezcla de expertos), con tabla PLE y capa MTP de especulación nativa |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 14.336 o 16.384 tokens recomendados por el autor (no se documenta el máximo nativo) |
| Tipos de cuantizacion | Q3_K_M (este repo), con la tabla PLE en IQ4_NL; el autor publica además Q4_K_M y NVFP4 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0, sujeto a las condiciones del modelo base Qwen |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: 9.711 descargas, 0 likes, 29,3 GB de tamaño, creado el 19 de diciembre de 2026 y actualizado el 23 de diciembre de 2026. Pipeline: text-generation. Librería: gguf.

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura de mezcla de expertos, y sobre ella se ha aplicado un ajuste específico en dos fases. Primero un SFT y después un entrenamiento con aprendizaje por refuerzo —el identificador del repo hace referencia a "in-brpo", con etiquetas que mencionan también brpo y divpo— del que este repositorio es un checkpoint intermedio de la ola 29, no un modelo final. El autor menciona además un "jevnovel3 0.8B" como modelo auxiliar de puntuación de IA-idad por frase, y una capa MTP nativa que se incluye en el cuantizado GGUF.

La innovación técnica más distintiva es el formato de entrada: el modelo no recibe texto plano, sino texto con marcadores del tipo `【0.000】` a `【1.000】` al final de cada frase (o `【NA】` si no se dispone del modelo de puntuación), y combina esos marcadores con el archivo `INSTRUCTION.txt` del repositorio mediante una concatenación literal en un único mensaje de rol `user` (no se usa el rol `system`). El checkpoint intermedio se presenta como una mejora sustancial frente a los checkpoints SFT: el autor afirma que reduce a menos de la mitad los errores de lógica y gramaticales, mejora la estabilidad del punto de vista narrativo y refuerza la eliminación de las fórmulas repetitivas típicas del texto generado por IA.

La cuantización Q3_K_M se ha calculado con una matriz de importancia `imatrix_w29.dat` construida a partir de trayectorias reales de la misma ola 29, y usa una tabla de búsqueda dispersa PLE separada del cómputo denso. La alineación por refuerzo se realizó con `temperature = 0.85` y `min_p = 0.08`, y el autor recomienda no subir la temperatura para evitar incoherencias de persona gramatical y la reaparición de giros repetitivos.

## Capacidades

- Reescritura de prosa en chino: novelas web (网文), ficción larga y textos de rol, con eliminación de muletillas y fórmulas repetitivas características de texto generado por IA.
- Diagnóstico previo al texto: el modelo consume marcas de probabilidad de IA por frase y puede emitir un diagnóstico cuando se le suministra esa señal, o funcionar con `【NA】` si no hay puntuador local.
- Estabilidad de persona gramatical y coherencia narrativa, según el autor, mejoradas respecto a los checkpoints SFT.
- Razonamiento en modo de cadena de pensamiento largo: el autor recomienda un `max_tokens` de 10.240 para que la cadena de pensamiento y el cuerpo de salida no se trunquen.
- Capacidad conversacional según la etiqueta `conversational` del Hub, aunque el uso previsto y recomendado es el de una única petición `user` concatenando instrucción y texto.
- Integración con un backend de reescritura propio del autor (GitHub bei-leng/rewrite) que aporta localización del cuerpo del texto (`locate`), puntuación por frase con JEVnovel, un frontend web de reescritura, conector para SillyTavern y una API HTTP.
- Capacidades de tool calling, visión, audio o agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Limpieza de textos de novelas web: se pasa por el modelo un capítulo (800-3000 caracteres por lote, según la recomendación del autor) con marcas de puntuación por frase y se obtiene una versión reescrita que elimina las muletillas de texto IA; encaja porque el formato de entrada con marcas de probabilidad es exactamente el que el modelo ha visto durante el afinado.
- Integración con SillyTavern (酒馆) para escritura de rol: el backend del autor conecta directamente el modelo con SillyTavern, de modo que las respuestas generadas por el asistente en una conversación de rol se pueden reescribir antes de mostrarse; la capacidad de mantener persona gramatical estable es la que hace viable este flujo.
- Publicación de ficción generada: un autor que utilice un modelo de generación de texto para borradores puede pasar el resultado por rewrite4-flash para reducir el riesgo de que se detecte el estilo repetitivo; el modelo procesa lotes de 800 a 3000 caracteres y permite encadenar lotes junto a un puntuador local.
- Servicio HTTP de reescritura: el backend bei-leng/rewrite expone una API, por lo que se puede desplegar con `llama-server` y montar un servicio interno de pulido de texto; la versión Q3_K_M reduce el coste de hardware al caber en GPU de 16 GiB.
- Edición asistida de manuscritos en producción editorial: revisión de capítulos completos en cadena (con contexto de 14.336 o 16.384 tokens y hasta 10.240 tokens de salida) para resaltar y corregir frases con puntuación de IA alta, conservando los pasajes con puntuación baja.
- Investigación sobre desesgo de estilo: el modelo y su puntuador asociado (jev-novel-3-0.8b) permiten estudiar hasta qué punto una señal automática de probabilidad de IA es corregible por un modelo de reescritura y con qué coste en fidelidad semántica; el autor publica comparativas de texto completo (EXAMPLES.md).
- Prototipado local sin GPU grande: con la opción de descargar el PLE a CPU, se puede probar el flujo completo en una estación de trabajo con 16 GiB de VRAM, lo que hace viable la evaluación cualitativa del modelo antes de pasar a la versión Q4_K_M o NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La información que aporta el autor sobre mejora de calidad es cualitativa y comparativa frente a checkpoints SFT propios ("reduce a menos de la mitad los errores de lógica y gramática", "mejora la estabilidad de persona", "mayor eficacia eliminando fórmulas repetitivas") y remite a un informe técnico y a ejemplos completos de reescritura en el propio repositorio, sin cifras de MMLU, HumanEval, GSM8K ni comparativas con modelos externos.

## Requisitos de hardware

- Tamaño del cuantizado: 29,3 GB en el repositorio, aproximadamente 26,94 GiB según el autor. La tabla PLE (unos 20,5B parámetros) se almacena en IQ4_NL (~11,5 GiB) y el tronco MoE y de atención que va en VRAM ocupa unos 14,5 GiB.
- GPU de 16 GiB: soportado. Hay que ejecutar con `-ot "per_layer_token_embd=CPU"` para descargar la tabla PLE a la memoria del sistema; el resto del modelo va a VRAM con `-ngl 99`.
- GPU de 32 GiB o más: se puede cargar el modelo completo, incluido el PLE, en VRAM.
- Modelos concretos de GPU: la información disponible no cita GPU específicas (A100, H100, RTX 4090); solo se indica el requisito de VRAM de 16 GiB o 32 GiB según la configuración.
- Margen de contexto: el autor recomienda fijar `-c 14336` o `16384` y un `max_tokens` de 10.240; hay que tener en cuenta el consumo del KV cache a esas longitudes.
- Despliegue: pensado para llama.cpp, concretamente `llama-server`, actualizado a una versión mainline que soporte la arquitectura `qwen4exp`. No se documenta soporte para vLLM, TGI ni Ollama.
- Parámetros de muestreo obligatorios según el autor: `temperature = 0.85`, `min_p = 0.08`, `top_p = 1.0`, `top_k = 0` (o `-1` en la API de OpenAI) y `repetition_penalty = 1.0`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información proporcionada. Las alternativas más directas serían otros checkpoints del mismo autor, que sí aparecen referenciados: la versión GGUF Q4_K_M (beileng/rewrite4-flash-in-brpo-q4km), orientada a uso local principal con mayor fidelidad de cuantización, y la versión NVFP4 (beileng/rewrite4-flash-in-brpo-nvfp4), orientada a GPU de gran memoria y alta concurrencia. La misma colección incluye todos los checkpoints intermedios de rewrite4-flash.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-q3km | 56,38B totales (MoE; activos no disponibles) | 14.336-16.384 recomendados | Grandes: sin benchmarks numéricos | Apache-2.0 (condiciones Qwen) | Público en HF, 9.711 descargas |
| rewrite4-flash-in-brpo-q4km | no disponible | no disponible | no disponible | Apache-2.0 (condiciones Qwen) | Público en HF |
| rewrite4-flash-in-brpo-nvfp4 | no disponible | no disponible | no disponible | Apache-2.0 (condiciones Qwen) | Público en HF |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso restringido al dominio: es un modelo de reescritura, no de generación ni de continuación de texto; forzarlo a crear contenido original o a mantener una conversación general dará resultados fuera de distribución.
- Idioma: está afinado exclusivamente para chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- Dependencia del formato: la entrada debe seguir el esquema de marcadores por frase (`【0.000】`-`【1.000】` o `【NA】`) y concatenar el `INSTRUCTION.txt` del repositorio en un único mensaje `user`. Desviarse de ese formato degrada la salida; no se usa el rol `system`.
- Sensibilidad al muestreo: el autor advierte que subir `temperature` produce inconsistencias de persona gramatical y reaparición de giros repetitivos, porque el ajuste se hizo a `temperature = 0.85` y `min_p = 0.08`.
- Riesgo de alucinación y de alteración semántica: en reescritura, el riesgo característico no es inventar hechos sino modificar el sentido o la voz original del texto; no hay evaluación cuantitativa publicada de fidelidad semántica, solo comparativas manuales en EXAMPLES.md.
- Sesgos: no hay información sobre sesgos evaluados; al estar entrenado sobre novelas web chinas y textos de rol, hereda las convenciones y estereotipos de ese corpus.
- Licencia: los pesos están bajo Apache-2.0, pero el autor indica expresamente que se aplican también las condiciones de la licencia de Qwen; cualquier uso comercial debe verificarse contra la licencia del modelo base.
- Estado del artefacto: es un checkpoint intermedio de un proceso de refuerzo en curso (ola 29), no una versión final; pueden aparecer comportamientos inestables que se corrigen en olas posteriores.
- Cuantización Q3_K_M: al ser una cuantización agresiva (3 bits, con tabla PLE en IQ4_NL), es previsible una pérdida de calidad frente a Q4_K_M; los ejemplos publicados corresponden a la cadena completa y conviene verificar la calidad en el cuantizado concreto.
- Requisito de versión: el archivo usa la arquitectura `qwen4exp` y exige un `llama.cpp` mainline reciente; otras herramientas (vLLM, TGI, Ollama) no están documentadas para este formato.
- Longitud de entrada: el autor sugiere lotes de 800 a 3000 caracteres; textos mucho más largos en una sola petición pueden degradar la coherencia o truncar la cadena de pensamiento.
- Intención del autor: el modelo se publica con fines de investigación; el autor pide no usarlo para generación ilegal o contraria a las normas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Informe técnico: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km/blob/main/EXAMPLES.md
- Backend de reescritura del autor: https://github.com/bei-leng/rewrite
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Puntuador por frase jevnovel3 0.8B: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Colección de checkpoints intermedios de rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Versión GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
