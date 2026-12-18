# debdut/koyal-hi-120m-mixed_4_8_tight

## Resumen

`debdut/koyal-hi-120m-mixed_4_8_tight` es una conversión y cuantización del modelo de reconocimiento automático del habla (ASR) `adalat-ai/koyal-hi-120m-1.0`, orientado específicamente al hindi escrito en devanagari. El modelo emplea una arquitectura híbrida Conformer con decodificación TDT (Token-and-Duration Transducer) y CTC, con 17 capas, dimensión de modelo de 512 y entrada de 80 canales mel, lo que lo sitúa en la categoría de modelos ASR compactos de aproximadamente 120 millones de parámetros nominales (los pesos completos en el Hub suman 37.686.718 parámetros, coherente con una cuantización agresiva).

Su relevancia radica en el equilibrio entre huella de memoria y precisión: el repositorio ocupa 0,1 GB, el modelo en disco pesa 105,1 MB, la carga tarda 0,09 s y el pico de memoria es de 500,7 MB, con un WER del 6,73 % y un CER del 1,51 % en hindi. Además, alcanza un RTFx de 124,6x, lo que lo hace apto para transcripción offline de audio de 16 kHz mono en entornos con recursos limitados, como CPU o GPUs de gama baja.

La ficha se basa únicamente en la información disponible en el Hub y en la model card del autor; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 37.686.718 (metadatos del Hub); nombre comercial "120m" |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | Cuantización mixta 4/8 bits (según el nombre `mixed_4_8_tight`); esquema exacto no disponible |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano en disco | 105,1 MB |
| Entrada de audio | 16 kHz mono, offline |
| Decodificacion | TDT greedy, con preservación de puntuación y numerales |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer híbrida con cabezales TDT (Token-and-Duration Transducer) y CTC, de 17 capas, dimensión de modelo 512, extractor de características con 80 bancos mel y un factor de reducción temporal (striding) de 4. Las duraciones TDT cubren el rango 0-4, lo que permite al decodificador predecir tanto el token como su duración, acelerando la inferencia frente a un transducer clásico. La combinación TDT-CTC es habitual en modelos ASR modernos porque el cabezal CTC simplifica el entrenamiento y el TDT mejora la latencia en decodificación.

No se dispone de información sobre el número de tokens o horas de audio empleados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en ASR). La model card indica que esta versión es una conversión y cuantización del modelo original `adalat-ai/koyal-hi-120m-1.0`, preservando las capacidades de decodificación TDT greedy y la ortografía rica (puntuación y numerales). El sufijo `mixed_4_8_tight` sugiere una cuantización mixta de 4 y 8 bits con un criterio de asignación "tight", pero el detalle del esquema no está publicado.

## Capacidades

- Reconocimiento automático del habla en hindi (devanagari) sobre audio de 16 kHz mono en modo offline.
- Decodificación TDT greedy con predicción de duraciones (0-4) para reducir pasos de decodificación.
- Preservación de ortografía rica: puntuación y numerales en la transcripción.
- Salida con métricas de calidad publicadas: WER 6,73 % y CER 1,51 % en hindi.
- Alto rendimiento: RTFx de 124,6x, carga en 0,09 s y pico de memoria de 500,7 MB.
- No se indica soporte de tool calling, function calling, agentes, visión, audio de entrada distinto de voz, ni modo de razonamiento.
- Capacidad multilingüe: no disponible; la model card solo declara hindi.

## Casos de uso

- Transcripción offline de reuniones y entrevistas en hindi: el modelo procesa audio de 16 kHz mono sin conexión y con un pico de memoria de 500,7 MB, adecuado para portátiles o servidores pequeños; su RTFx de 124,6x permite transcribir horas de audio en minutos.
- Subtitulado y generación de actas en devanagari: la preservación de puntuación y numerales reduce el postprocesado necesario para producir texto legible en hindi.
- Integración en pipelines de atención al cliente en hindi: al ser un modelo compacto (105,1 MB en disco) y cargar en 0,09 s, puede desplegarse como microservicio con arranque casi instantáneo y escalado horizontal.
- Procesamiento por lotes en CPU: con 500,7 MB de pico de memoria y cuantización mixta 4/8 bits, es viable ejecutar transcripciones masivas en máquinas sin GPU.
- Evaluación comparativa de ASR en hindi: el binario `KoyalBench` incluido en la model card permite reproducir el WER/CER sobre un manifiesto de evaluación, útil para validar conversiones y cuantizaciones.
- Aplicaciones de accesibilidad y dictado en hindi: la baja latencia de carga y el modo offline permiten integrarlo en herramientas de escritorio o móviles sin depender de la nube.
- Investigación en cuantización de modelos ASR: al ser una conversión cuantizada de un modelo base identificado (`adalat-ai/koyal-hi-120m-1.0`), sirve como punto de comparación para estudiar el impacto de la cuantización mixta 4/8 bits en WER y CER.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global (hindi) | 6,73 % |
| CER global (hindi) | 1,51 % |
| RTFx | 124,6x |
| Tamano en disco | 105,1 MB |
| Tiempo de carga | 0,09 s |
| Pico de memoria | 500,7 MB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos ASR en hindi) en la información disponible. Los valores anteriores proceden de la model card del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico de memoria publicado es de 500,7 MB, lo que sugiere que puede ejecutarse en CPU o en GPU con muy poca memoria.
- GPU recomendadas: no disponible; por su huella (105,1 MB en disco, ~500 MB de pico), cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) es más que suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, con amplio margen, según el pico de memoria de 500,7 MB.
- Opciones de despliegue: la model card muestra el uso mediante `hf download` y el binario `KoyalBench` (Swift). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el runtime habitual para modelos ASR Conformer/TDT.
- Latencia y throughput: RTFx de 124,6x (es decir, procesa audio 124,6 veces más rápido que en tiempo real en el entorno de evaluación del autor); tiempo de carga de 0,09 s. No se especifica el hardware empleado para estas cifras.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni contexto, ni rendimiento, ni licencia de alternativas ASR en hindi). La única referencia conocida es el modelo base del que deriva:

| Modelo | Relacion | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `adalat-ai/koyal-hi-120m-1.0` | Modelo original sin cuantizar | no disponible | no disponible | Hugging Face |
| `debdut/koyal-hi-120m-mixed_4_8_tight` | Conversion cuantizada mixta 4/8 bits | 37.686.718 (Hub) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos de ningún tipo.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: solo se declara hindi (devanagari); no hay soporte multilingüe documentado. La entrada debe ser audio de 16 kHz mono en modo offline.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor o al modelo original.
- Caveats para producción: el modelo es una conversión cuantizada de terceros (autor `debdut` a partir de `adalat-ai/koyal-hi-120m-1.0`); no se detalla el esquema exacto de cuantización mixta 4/8 bits ni el hardware usado en las métricas. Las cifras de WER/CER/RTFx proceden de la model card y no están verificadas de forma independiente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-hi-120m-mixed_4_8_tight
- Modelo original: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
