# HumanjavaEnterprises/GLM-5.4-upstream-GGUF

## Resumen

GLM-5.4 es un modelo de lenguaje de tipo MoE (mixture of experts) de 754.000 millones de parámetros desarrollado por Z.AI. Se trata del primer modelo de la compañía basado en una arquitectura "Loop Transformer", en la que determinadas capas (las capas 26 a 53) se ejecutan dos veces por cada token generado. El modelo está entrenado principalmente para inglés y chino y se distribuye bajo una licencia propia denominada glm-5.4-license.

La ficha que se describe aquí corresponde a una cuantización GGUF comunitaria publicada por HumanjavaEnterprises, derivada de la versión BF16 oficial de Z.AI. El objetivo de esta build es ejecutar el modelo completo, sin poda, en una única tarjeta de 96 GB de VRAM apoyada en memoria RAM del sistema, utilizando llama.cpp estándar (versión b13688 o superior). Los expertos enrutados se cuantizan a una media de 2,75 bits por peso con una matriz de importancia (imatrix) calculada específicamente sobre este modelo y que cubre los 256 expertos de cada capa MoE; el resto de tensores se mantiene en Q8_0.

La relevancia de esta publicación radica en que permite desplegar localmente un modelo de escala frontera (754B parámetros) con hardware de gama profesional, alcanzando velocidades de 10,9 a 16,8 tokens por segundo según la variante de cuantización y el uso de la cabeza de borrador (draft head) opcional. El repositorio ocupa 512,1 GB y acumula 4.419 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer con capas MoE (capas 26-53 ejecutadas dos veces por token) |
| Parametros totales | 743.377.032.194 (metadatos del Hub); 754B segun la model card |
| Parametros activos | No disponible |
| Longitud de contexto | Probado hasta 7.000 tokens en calidad de respuestas y hasta 32.768 tokens en velocidad; ejecución con `-c 40960` a 90.679 MiB de VRAM |
| Tipos de cuantizacion | IQ2_XS (2,75 bits por peso medio en expertos; Q8_0 en el resto), IQ2_S (2,51 bits por peso), Q4_K para la cabeza de borrador (`mtp-GLM-5.4-Q4_K.gguf`) |
| Idiomas soportados | Ingles, chino |
| Licencia | glm-5.4-license (etiqueta Hub: other) |
| Formato de pesos | GGUF (llama.cpp), con matriz de importancia (imatrix) propia; archivos divididos en 6 o 7 partes segun variante |

## Arquitectura y entrenamiento

GLM-5.4 es un modelo MoE de 754B parámetros construido sobre una arquitectura Loop Transformer: las capas 26 a 53 se ejecutan dos veces por cada token generado, lo que implica que cualquier error de cuantización en esas capas se aplica dos veces. La model card indica que el repositorio publica solo la cuantización, sin fine-tuning, fusiones ni ediciones de comportamiento, y que el modelo completo se conserva sin poda. La cuantización se realizó desde la versión BF16 de Z.AI con `llama-quantize` de llama.cpp y una imatrix calculada sobre este mismo modelo que cubre los 256 expertos de cada capa MoE. El mapa de tipos de cada tensor sigue el de la cuantización IQ2_S publicada por Xylolabs hasta el 30 de diciembre de 2026, aunque según la model card no se emplean pesos de esa fuente.

En la variante IQ2_XS, las capas 26 a 53 reciben más precisión (expertos a 3,06 bits por peso) que las capas que se ejecutan una sola vez, precisamente porque el error se aplica dos veces. La model card no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detalla la estrategia de atención ni innovaciones adicionales más allá del esquema de bucle de capas. El modelo incluye una cabeza de borrador (capa 78) distribuida como archivo separado `mtp-GLM-5.4-Q4_K.gguf`, que permite decodificación especulativa con `--spec-type draft-mtp`.

## Capacidades

- Generación de texto conversacional y de razonamiento en inglés y chino.
- Modo de razonamiento previo a la respuesta: la plantilla de chat de GLM-5.4 no tiene interruptor para desactivarlo, pero el parámetro `reasoning_effort` admite los valores `low`, `high` y `max` (por defecto). Con `low` el modelo respondió directamente a tres preguntas sencillas de prueba sin razonar antes.
- Procesamiento de contexto largo: se han probado respuestas con textos de hasta 7.000 tokens y velocidad de lectura con prompts de hasta 32.768 tokens.
- Decodificación especulativa mediante la cabeza de borrador opcional (capa 78), que incrementa la velocidad de generación.
- Capacidad de visión: no incluida en estos archivos (la model card indica que la parte de visión no está presente).
- Tool calling / function calling: no probado en esta build según la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente en la información disponible.

## Casos de uso

- Despliegue local de un modelo de escala frontera en una única GPU de 96 GB: la build está optimizada para ejecutarse con llama-server en una tarjeta de 96 GB más RAM del sistema (251 GiB), lo que permite usar un modelo de 754B parámetros sin infraestructura de clúster.
- Generación de texto en contexto largo: con prompts de hasta 32.768 tokens y velocidad de lectura de 157,9 a 186,4 tokens por segundo según variante, el modelo es adecuado para resumir documentos extensos, analizar informes largos o mantener conversaciones multi-turno con historial amplio.
- Razonamiento con esfuerzo configurable: el parámetro `reasoning_effort` (`low`, `high`, `max`) permite ajustar el coste computacional del razonamiento previo según la tarea, desde respuestas directas para consultas simples hasta razonamiento extendido para problemas complejos.
- Experimentación con arquitecturas Loop Transformer: investigadores pueden estudiar el comportamiento de las capas 26-53 ejecutadas dos veces por token, comparando el impacto de la precisión en esas capas (3,06 bits por peso en IQ2_XS) frente a las capas de ejecución única.
- Servidores de inferencia autohospedados en inglés y chino: para organizaciones que necesitan un modelo capaz en ambos idiomas con licencia propia (glm-5.4-license) y despliegue en llama.cpp estándar sin parches ni forks.
- Evaluación de cuantizaciones de bajo bit: el repositorio incluye datos de distancia KL frente a BF16 (KL medio de 0,140 para la comparativa IQ2_S de Xylolabs frente a 0,300 en la medición propia de este repositorio en WikiText-2), útil para investigadores que comparan técnicas de cuantización con imatrix.
- Aceleración mediante decodificación especulativa: la cabeza de borrador opcional eleva la velocidad en una tarjeta de 10,9 a 11,5 tok/s (IQ2_XS) y permite alcanzar 16,8 tok/s con IQ2_S, relevante para despliegues donde la latencia de generación es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos publicados son de velocidad de inferencia y distancia KL, que se recogen a continuación.

| Test de velocidad (misma tarjeta, con draft head) | IQ2_XS (tok/s) | IQ2_S (tok/s) |
|---|---|---|
| 8 tareas de chat, codigo y copia (segunda ejecucion) | 10,3-13,1 | 14,0-19,1 |
| Test de velocidad (3 x 256 tokens) | 12,03 | 16,80 |
| Lectura de prompt de 2.048 tokens | 176,1 +/- 1,6 | 186,4 +/- 1,8 |
| Lectura de prompt de 32.768 tokens | 157,9 +/- 0,2 | 165,2 +/- 0,4 |
| Escritura de 128 tokens sin contexto | 12,4 +/- 2,3 | 15,7 +/- 1,4 |
| Escritura de 128 tokens tras 4.096 | 11,4 +/- 0,5 | 15,3 +/- 1,1 |
| Escritura de 128 tokens tras 16.384 | 10,3 +/- 0,7 | 13,4 +/- 0,5 |
| Escritura de 128 tokens tras 32.768 | 9,7 +/- 0,4 | 14,0 +/- 1,1 |
| Distancia KL media vs BF16 (WikiText-2) | 0,300 (medicion propia) | 0,140 (Xylolabs) |

Según la model card, IQ2_S es un 41% más rápida que IQ2_XS en las 8 tareas (media geométrica, rango del 35% al 46% según tarea, dos ejecuciones por archivo). Estas cifras comparan dos archivos distintos, no dos configuraciones de un mismo archivo. La distancia KL mide la cercanía a BF16, no la calidad de las respuestas.

## Requisitos de hardware

- VRAM estimada: la variante IQ2_XS se ejecuta en una GPU de 96 GB con 90.679 MiB de VRAM usando `-c 40960` (sin draft head); la variante IQ2_S con draft head necesita aproximadamente 88.100 MiB de VRAM y unos 207.500 MiB (aproximadamente 203 GiB) de RAM libre.
- RAM del sistema: se requieren unos 251 GiB en el caso de una tarjeta de 96 GB, con expertos descargados a CPU mediante `-ot` y caché MoE configurada con `--moe-cache-mib` y `--moe-cache-cpu-share 0.7`.
- GPU recomendadas: tarjetas de 96 GB de VRAM (la model card se refiere a "one 96 GB card"); también se menciona ejecución con dos tarjetas alcanzando 26,5 tok/s con la cabeza de borrador.
- Cabe en GPU consumer: no. El tamaño del modelo (754B parámetros, repositorio de 512,1 GB) y los requisitos de VRAM y RAM impiden su despliegue en GPU de consumo.
- Opciones de despliegue: llama.cpp estándar (versión b13688 o superior) con `llama-server`; no requiere fork ni parche. Se usa `--jinja` para la plantilla de chat y `-fa on` para atención flash.
- Latencia y throughput conocidos: 10,9 tok/s en una tarjeta de 96 GB con IQ2_XS (11,5 con draft head); 16,8 tok/s con IQ2_S y draft head; 26,5 tok/s con dos tarjetas y draft head; lectura de prompts a 157,9-186,4 tok/s según variante y longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato y disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.4 (esta build, GGUF) | 754B (743.377.032.194 segun Hub) | Hasta 40.960 tokens en ejecucion; probado a 32.768 en velocidad | glm-5.4-license | GGUF, llama.cpp | Cuantizacion comunitaria IQ2_XS / IQ2_S con imatrix propia |
| GLM-5.4 (Xylolabs IQ2_S, GGUF) | 754B | No disponible en la informacion proporcionada | glm-5.4-license | GGUF, llama.cpp | Misma cuantizacion de referencia; KL medio 0,140 en WikiText-2 frente a 0,300 de esta build |
| zai-org/GLM-5.4-BF16 | 754B | No disponible en la informacion proporcionada | glm-5.4-license | BF16 (formato original) | Version de referencia sin cuantizar de Z.AI |

No se dispone en la información proporcionada de detalles sobre modelos de la competencia con los que comparar de forma cuantitativa. La única comparativa interna posible es la de las tres variantes de GLM-5.4 listadas arriba.

## Limitaciones y advertencias

- Solo texto: la parte de visión del modelo no está incluida en estos archivos.
- Tool calling no probado: la model card indica explícitamente que las llamadas a herramientas no se han probado en esta build.
- Modo de razonamiento sin interruptor: la plantilla de chat de GLM-5.4 no permite desactivar el razonamiento previo; solo se puede reducir el esfuerzo con `reasoning_effort` (`low`, `high`, `max`).
- Distancia KL superior a la referencia: la medición propia de este repositorio en WikiText-2 da un KL medio de 0,300 frente al 0,140 de la cuantización IQ2_S de Xylolabs del mismo tamaño. La model card reconoce que la de Xylolabs está más cerca de BF16 en los cinco textos evaluados y en WikiText-2.
- Contexto limitado en la práctica: las respuestas se han probado con textos de hasta 7.000 tokens; ventanas más largas requieren reducir `--moe-cache-mib` y aumentar los requisitos de memoria.
- Idioma: solo inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- Licencia: glm-5.4-license (etiqueta Hub "other"); no se detallan en la información disponible las restricciones concretas de uso comercial, por lo que deben revisarse en el archivo LICENSE del repositorio.
- Requisitos de hardware: la ejecución exige una GPU de 96 GB de VRAM más 251 GiB de RAM, lo que excluye su uso en hardware de consumo.
- Arquitectura con bucle de capas: el doble paso por las capas 26-53 amplifica los errores de cuantización en esa zona, lo que motivó mayor precisión en esas capas en la variante IQ2_XS.
- Fecha de referencia: la model card está actualizada al 2027-01-02 y algunos datos (como la comparativa con Xylolabs, que dejó de publicar IQ2_S el 30 de diciembre de 2026) tienen fecha límite explícita.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HumanjavaEnterprises/GLM-5.4-upstream-GGUF
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4
- Repositorio GitHub (receta, herramientas y datos de evaluación): https://github.com/HumanjavaEnterprises/glm54-upstream
- Tabla de KL y resultados de tareas: https://github.com/HumanjavaEnterprises/glm54-upstream/blob/main/KL-TABLE.md
- Tabla de KL (sección de tareas): https://github.com/HumanjavaEnterprises/glm54-upstream/blob/main/KL-TABLE.md#task-scores-xylolabs-iq2_m-on-one-96-gb-card
- Mapa de tipos IQ2_S: https://github.com/HumanjavaEnterprises/glm54-upstream/blob/main/build/recipes/glm54-iq2s-typemap.txt
- Cuantización GGUF de referencia: https://huggingface.co/Xylolabs/GLM-5.4-GGUF
- Lucencia del modelo: referida como LICENSE en el repositorio de Hugging Face (enlace directo no disponible en la información proporcionada)
