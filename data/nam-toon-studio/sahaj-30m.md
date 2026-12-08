# Nam-toon-studio/sahaj-30m

## Resumen

Sehaj 30M es un modelo de lenguaje experimental de tipo transformer causal que opera directamente sobre bytes UTF-8, sin tokenizador (vocabulario de 256 entradas). Lo desarrolla Gurpreet Singh Dhillon bajo el sello Nam-toon Studio, y está orientado principalmente al punyabí escrito en gurmukhi, aunque su diseño byte-level le permite procesar cualquier secuencia UTF-8, incluido texto en hindi e inglés. Con unos 30,07 millones de parámetros reales (29,6 M según el autor), es lo bastante pequeño para ejecutarse en la CPU de un portátil.

El modelo pertenece a la línea interna SEHAJ v4.1 y se distribuye como un checkpoint de PyTorch afinado para pregunta-respuesta (`m30_qa_finetuned.pt`), junto con el código de definición del modelo y un script de generación. Su relevancia es acotada y de carácter investigador: explora si un modelo de escala muy reducida puede manejar morfología aglutinante y escritura gurmukhi sin depender de un tokenizador entrenado, lo que simplifica el preprocesado y elimina los fallos típicos de tokenización en lenguas de bajos recursos.

Conviene subrayar que el propio autor corrigió la model card el 1 de octubre de 2026 para retirar cifras de benchmarks (84,6 % en preguntas de salud, 91,4 % en seguimiento de instrucciones, 89,2 % en gramática, tablas de latencia en móvil) que, según admite, nunca se midieron. Por tanto, debe tratarse como un experimento temprano y no como un asistente validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal byte-level (linaje SEHAJ v4.1), 6 capas, d_model 640, 8 cabezas de atencion y 2 cabezas KV (GQA), SwiGLU, RoPE, variante de atencion de pesos rápidos (fast-weight) y pasos iterativos de refinamiento "vichar" |
| Parametros totales | 30.072.960 (29,6 M según el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 bytes |
| Tipos de cuantizacion | no disponible (el repo solo publica checkpoint PyTorch en fp32/fp16 sin variantes cuantizadas) |
| Idiomas soportados | punyabí (pa, gurmukhi) como objetivo principal; hindi (hi) e inglés (en) por el diseño byte-level; cualquier texto UTF-8 en la práctica |
| Licencia | MIT |
| Formato de pesos | PyTorch (`m30_qa_finetuned.pt`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 6 capas con dimensión de modelo 640, ocho cabezas de atención y dos cabezas de clave-valor (atención con consultas agrupadas, GQA), activación SwiGLU y codificación posicional rotatoria (RoPE). Incorpora una variante de atención de pesos rápidos y un mecanismo de refinamiento iterativo denominado "vichar", con 3 pasos durante el entrenamiento y hasta 5 en evaluación. La entrada se procesa como bytes UTF-8 crudos con vocabulario de 256 símbolos, de modo que no existe tokenizador y la longitud efectiva de contexto son 512 bytes, equivalentes a bastantes menos caracteres en gurmukhi (cada carácter de esa escritura ocupa tres bytes en UTF-8).

El checkpoint publicado corresponde a un ajuste fino de instrucciones del tipo pregunta-respuesta. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del corpus, ni si se aplicaron RLHF, DPO u otras técnicas de alineación. Tampoco se documentan detalles del dataset de ajuste fino más allá de su orientación a pares pregunta-respuesta. La innovación técnica declarada se limita al enfoque byte-level sin tokenizador y a los pasos de refinamiento "vichar"; no hay datos que permitan evaluar su efecto real.

## Capacidades

- Generación de texto autorregresiva sobre secuencias UTF-8, sin necesidad de tokenizador específico del idioma.
- Manejo nativo de escritura gurmukhi y de texto mixto punyabí-inglés, frecuente en contextos digitales del Punjab.
- Respuesta a preguntas en formato instruccional, fruto del ajuste fino `m30_qa_finetuned.pt`.
- Procesamiento de texto en hindi e inglés a nivel de bytes, aunque sin entrenamiento específico declarado para esas lenguas.
- Ejecución en CPU de portátil, sin GPU, gracias a su tamaño de 30 M de parámetros.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso con agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre tokenización byte-level en lenguas índicas: sirve como banco de pruebas controlado para medir cuánto aprende un modelo de 30 M sin vocabulario subpalabra, comparando con variantes con tokenizador en gurmukhi.
- Prototipado de correctores ortográficos o de normalización de texto punyabí: al operar sobre bytes, puede modelar secuencias gurmukhi sin depender de un vocabulario externo, útil para detectar patrones anómalos en corpus.
- Generación de texto sintético de bajo coste para aumento de datos: con muestreo y penalización de repetición puede producir borradores de frases en punyabí que un anotador humano filtre y corrija.
- Docencia y demostraciones de arquitecturas transformer: sus 6 capas y 640 de dimensión permiten ejecutar el modelo completo en un portátil y visualizar el flujo de atención sin infraestructura.
- Pruebas de despliegue en entornos con recursos mínimos: validar pipelines de inferencia (servidor local incluido en el repo, `sehaj_omni_service.py`) antes de escalar a modelos mayores de la misma familia.
- Experimentos de ajuste fino de instrucciones a pequeña escala: el checkpoint y el código de definición permiten reproducir el pipeline de QA con presupuesto de cómputo trivial.
- No es adecuado para atención al cliente, generación de código en producción, tareas médicas, legales o financieras, ni para cualquier escenario que exija precisión factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor retiró explícitamente las cifras que figuraban en una versión anterior de la model card por no haber sido medidas, y declara que no ha ejecutado una evaluación proper sobre conjunto reservado de este checkpoint.

## Requisitos de hardware

- VRAM estimada: el checkpoint en fp32 ocupa aproximadamente 120 MB (30,07 M de parámetros × 4 bytes); en fp16, unos 60 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; el modelo está pensado para CPU. Cualquier GPU con 1 GB o más de memoria (GTX 1050, RTX 3060, RTX 4090, A100, H100) lo ejecuta sin problema, pero el cuello de botella será el lanzamiento de kernels, no la memoria.
- Cabe en GPU consumer: sí, en todas las actuales, incluidas integradas con memoria compartida.
- Opciones de despliegue: el repo incluye `generate.py` (script de generación), `modeling_sahaj.py` (definición del modelo), `app.py` y `sehaj_omni_service.py` (servidor local y demo experimentales). No se publican pesos en GGUF, por lo que llama.cpp y Ollama no son viables sin conversión previa; tampoco hay integración con vLLM o TGI documentada, y la arquitectura personalizada (atención fast-weight, pasos "vichar") requeriría adaptaciones.
- Latencia y throughput: no disponibles. No se han publicado mediciones; las tablas de latencia en móvil que aparecían en la versión anterior de la card fueron retiradas por no ser reales.
- Nota: el APK `SahajAI-30M.apk` incluido es un prototipo de interfaz; el autor advierte que no está revisado en materia de seguridad ni se sabe que ejecute realmente el modelo en el teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sehaj 30M | 30,07 M | 512 bytes | Byte-level, sin tokenizador, orientado a gurmukhi | MIT | Hugging Face, checkpoint PyTorch |
| Nam-toon-studio/sahaj-86m | no disponible en la informacion (denominacion 86M) | no disponible | Mismo linaje, con cifras medidas y capa de recuperación (RAG) según el autor | no disponible | Hugging Face |
| Modelos índicos pequeños con tokenizador (p. ej. variantes reducidas de familias tipo IndicBERT o GPT pequeños para lenguas índicas) | no disponible | no disponible | Subpalabra (BPE/SentencePiece) | variable | variable |

La comparación cuantitativa con alternativas no es posible: no hay benchmarks publicados de este checkpoint ni datos de rendimiento de los modelos citados en la información proporcionada. La alternativa más directa y documentada por el propio autor es el modelo hermano sahaj-86m, que declara métricas medidas y soporte de recuperación.

## Limitaciones y advertencias

- Precisión factual muy baja: el autor advierte que modelos de esta escala recuerdan pocos hechos sin ayuda externa y que las respuestas suelen ser incorrectas. No debe usarse para decisiones médicas, legales o de cualquier índole crítica.
- Repetición y bucles: es frecuente que el modelo repita líneas; se recomienda muestreo con penalización de repetición.
- Ausencia de evaluación: no existe una evaluación proper sobre conjunto reservado de este checkpoint, y las métricas publicadas anteriormente fueron retiradas por no haberse medido nunca.
- Contexto muy corto: 512 bytes equivalen a pocos cientos de caracteres latinos y a un número aún menor de caracteres gurmukhi (3 bytes por carácter), lo que limita conversaciones multi-turno y documentos largos.
- Idiomas: el entrenamiento declarado se centra en punyabí; el soporte de hindi e inglés es incidental por el diseño byte-level y no está evaluado.
- Sin cuantizaciones publicadas: no hay GGUF ni safetensors, lo que complica el despliegue en herramientas estándar y obliga a cargar el checkpoint con código propio.
- Artefactos no auditados: el APK incluido no ha pasado revisión de seguridad ni se ha verificado que ejecute el modelo; el servidor y la demo son experimentales.
- Sesgos: no se documenta ninguna evaluación de sesgos, toxicidad o comportamiento en dominios sensibles; al entrenarse sobre corpus no especificado, los sesgos son desconocidos.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero ello no implica idoneidad técnica para producción; la ausencia de garantías es total.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nam-toon-studio/sahaj-30m
- Modelo hermano mayor: https://huggingface.co/Nam-toon-studio/sahaj-86m
