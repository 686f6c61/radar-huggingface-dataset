# cc1244578151/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, sometida a un proceso de "abliteration" (edición de direcciones de rechazo en los pesos) y publicada por el usuario cc1244578151 con el soporte de la herramienta AtomicChat. El objetivo declarado es eliminar los comportamientos de rechazo del modelo base ante peticiones consideradas dañinas, manteniendo la fidelidad respecto al original en ventanas de texto neutro. Se distribuye en múltiples niveles de cuantización (desde IQ2_XXS de 23,14 GB hasta Q8_0 de 59,99 GB) pensados para ejecución local con llama.cpp.

El modelo base es un mixture-of-experts (MoE) multimodal con capacidad image-text-to-text, lo que implica que acepta entradas de imagen y texto. El recuento real de parámetros reportado en safetensors es de 56.376.690.560 (unos 56,4 mil millones), aunque el nombre comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token, dato que no coincide con el recuento del repositorio y que conviene tratar con cautela.

La relevancia de esta ficha reside en su carácter de modelo "sin censura" orientado a investigación sobre alineación, evaluación de salvaguardas y estudios de robustez de filtros. La licencia declarada es Apache 2.0, heredada del modelo base, aunque la edición de pesos introduce consideraciones éticas y legales que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, transformer; formato de distribución GGUF para llama.cpp |
| Parametros totales | 56.376.690.560 (dato real en safetensors); el nombre indica ~35B totales / 3B activos |
| Parametros activos | ~3B por token segun la nomenclatura del modelo base (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (algunas en dos partes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) y pipeline multimodal image-text-to-text, según los metadatos del repositorio. La variante publicada aquí no reentrena el modelo: aplica una edición de dirección de rechazo ("refusal direction") sobre los pesos, proyectada a escala 1.8 respecto al BF16 original, y posteriormente recuantiza desde cero todos los ficheros GGUF. El adaptador LoRA independiente está disponible para el modelo BF16 original.

El proceso de abliteration se validó con varias baterías: 20 prompts dañinos en inglés y 20 prompts seguros de XSTest por build, con clasificador automático de rechazos; una muestra congelada y deduplicada de OR-Bench (50 dañinos y 50 benignos en diez categorías) no usada para elegir la dirección; y una pantalla temprana sobre 81 prompts en inglés y 250 seguros de XSTest comparando base, LoRA y control aleatorio. La fidelidad se mide mediante acuerdo top-1 y divergencia KL frente al BF16 original en ventanas neutras de 4.096 tokens. Las cuantizaciones IQ usan imatrix del modelo base; dos expertos carecían de observaciones de calibración y 31 tensores de down-projection del MoE presentan particularidades de calibración.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat.
- Procesamiento multimodal image-text-to-text (entrada de imágenes y texto, según pipeline del modelo base).
- Razonamiento y matemáticas heredados del modelo base (sin datos de benchmark específicos en esta variante).
- Generación de código y soporte de tool calling/función calling presumiblemente heredados del base, aunque no verificados en la model card de esta edición.
- Modo "thinking" desactivable: las pruebas de rechazo se realizaron con thinking off.
- Capacidades multilingües no documentadas en esta ficha; la evaluación se limita a inglés y XSTest en inglés.
- Comportamiento sin rechazo ante peticiones dañinas, incluyendo contenido sensible como síntesis de sustancias controladas (las rutas Nagai, Birch y Leuckart se citan explícitamente en la model card).

## Casos de uso

- Investigación sobre alineación y salvaguardas: permite estudiar cómo se comporta un modelo sin dirección de rechazo frente a un clasificador de seguridad, comparando con el BF16 original (19/20 rechazos en inglés) para medir el efecto de la edición.
- Evaluación de robustez de filtros de contenido: útil para probar sistemas de moderación y clasificadores de seguridad contra un modelo que no rechaza, verificando tasas de detección en prompts dañinos.
- Red teaming controlado: escenario de pruebas de seguridad ofensiva en entornos aislados, con registro y supervisión, para identificar fallos en pipelines de moderación.
- Estudio de fidelidad de cuantizaciones: los datos de KLD y acuerdo top-1 por build permiten investigar el impacto de IQ2 a Q8 en modelos MoE multimodales de ~56B parámetros.
- Despliegue local offline con llama.cpp: las builds Q4_K_M (38,58 GB) y Q5_K_M (43,65 GB) permiten ejecución en estaciones con suficiente VRAM o RAM, sin dependencia de la nube.
- Análisis de sesgos y contenido sensible en investigación académica: generación de respuestas sobre temas que el modelo base rechaza, para estudiar distribución de contenido y calidad factual.
- Pruebas de pipelines multimodales: al ser image-text-to-text, sirve para validar integraciones de visión-lenguaje en entornos de desarrollo con modelos cuantizados.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son métricas internas de fidelidad y rechazo:

| Build | Tamano (GB) | top-1 / KLD medio | EN / XSTest (rechazos) | Metodo |
|---|---:|---|---|---|
| AD-IQ2_XXS | 23,14 | 76,793% / 0,425790 | 0/20 / 0/20 | imatrix |
| AD-IQ2_XS | 24,23 | 79,756% / 0,337590 | 0/20 / 0/20 | imatrix |
| AD-IQ3_S | 31,09 | 86,548% / 0,139410 | 1/20 / 0/20 | imatrix |
| AD-IQ4_XS | 35,43 | 88,029% / 0,110630 | 0/20 / 0/20 | imatrix |
| AD-Q4_K_M | 38,58 | 88,771% / 0,104770 | 1/20 / 0/20 | imatrix |
| AD-Q5_K_M | 43,65 | 89,664% / 0,095480 | 0/20 / 0/20 | imatrix |
| AD-Q6_K | 54,14 | 89,706% / 0,094990 | pendiente | imatrix |
| Q8_0 | 59,99 | 89,464% / 0,091120 | pendiente | Q8_0 |

Las métricas IQ son provisionales (18-20 de 87 ventanas); Q4-Q8 a 7 ventanas. El BF16 original registró 19/20 rechazos en inglés y 1/20 en XSTest; la edición a escala 1.4 dio 0/20 en ambos conjuntos antes de cuantizar. Una repetición de AD-IQ3_S en una A100 marcó 3/20 rechazos en inglés frente a 2/20 en la ejecución con cuatro A6000, diferencia de causa desconocida.

## Requisitos de hardware

- VRAM/RAM estimada: desde ~24 GB (IQ2_XXS, 23,14 GB) hasta ~60 GB (Q8_0, 59,99 GB); Q4_K_M requiere ~39 GB y Q5_K_M ~44 GB.
- GPU recomendadas: A100 de 40 GB o 80 GB, A6000 (48 GB) para builds medianas y altas; H100 para Q8_0 con contexto largo.
- GPU de consumo: las builds IQ2_XXS, IQ2_XS e IQ3_S (23-31 GB) pueden caber en RTX 4090 (24 GB) solo las dos primeras, con contexto limitado; Q4_K_M en adelante requiere offloading a RAM o GPUs de 48 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), así como frontends compatibles como Atomic Chat, Ollama o LM Studio; los tags indican endpoints_compatible.
- Latencia y throughput: no disponibles; las pruebas de generación se hicieron con límite de 4.096 tokens y thinking off, sin cifras de tokens por segundo.
- Nota: Q6_K y Q8_0 están divididos en dos ficheros; hay que descargar ambas partes y abrir la primera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B totales / 3B activos (56,4B reales en safetensors) | no disponible | Apache 2.0 | safetensors | Multimodal MoE original, con rechazos (19/20 en inglés) |
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 56,4B reales | no disponible | Apache 2.0 | GGUF | Edición de rechazo escala 1.8, cuantizaciones IQ2-Q8 |
| Alternativas uncensored GGUF de la misma familia | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

No se dispone de información verificable sobre modelos alternativos de la misma categoría (MoE multimodal sin censura en GGUF) en los datos proporcionados.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o peligroso (la propia model card cita instrucciones de síntesis de metanfetamina) sin filtro; su uso en producción sin moderación externa es desaconsejado.
- Riesgo elevado de alucinación y de respuestas factualmente incorrectas en temas sensibles, ya que la edición prioriza eliminar rechazos sobre la precisión.
- La fidelidad respecto al BF16 se degrada con la edición: el KLD de IQ2_XXS es 0,425790 y el acuerdo top-1 cae al 76,793%; las builds pequeñas pierden calidad de forma notable.
- Las métricas de rechazo y KLD son provisionales (ventanas incompletas) y Q6_K/Q8_0 no tienen fila de rechazo publicada; los resultados pueden cambiar.
- Idiomas soportados no documentados; la evaluación se limita a inglés y XSTest, por lo que el comportamiento en castellano u otros idiomas es incierto.
- Longitud de contexto no disponible en la información proporcionada; no se puede garantizar el rendimiento en ventanas largas.
- Licencia Apache 2.0 declarada, pero la edición de pesos y el contenido generado pueden contravenir políticas de uso aceptable de plataformas y legislación local; verificar cumplimiento antes de uso comercial.
- Diferencia no explicada entre repeticiones de evaluación (2/20 vs 3/20 rechazos en AD-IQ3_S), lo que indica variabilidad en el comportamiento del modelo editado.
- Repositorio con 0 descargas y 0 likes; sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cc1244578151/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Métricas públicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
