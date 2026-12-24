# akhtargharsheen/roman-urdu-asr-qwen3-1.7b

## Resumen

Roman Urdu ASR — Qwen3-ASR-1.7B es un ajuste fino completo del modelo Qwen/Qwen3-ASR-1.7B de Qwen, publicado por el usuario akhtargharsheen. Su proposito es transcribir voz en urdu paquistani con cambio de codigo urdu-ingles directamente a urdu romanizado en alfabeto latino, por ejemplo «mera laptop kal update ho gaya tha lekin whatsapp par notification nahi aa rahi». Resuelve un problema practico: la mayoria de sistemas ASR devuelven urdu en escritura arabe-nasta'liq, poco util para usuarios que escriben en redes sociales o mensajeria con caracteres latinos.

El modelo se publica como vista previa de investigacion (research preview), con un ajuste fino completo de una epoca sobre 21.226 filas (56,84 horas) que combinan el conjunto Azizkhan22 `roman-urdu-cs-asr` (sobremuestreado 2x) y UrduSpeech US-CS romanizado. La evaluacion se realizada sobre referencias plateadas (silver references), no verificadas por humanos, con un WER del 26,46 % en el conjunto de prueba de 587 clips. Es relevante ahora porque demuestra la viabilidad de ASR con salida en escritura latina para variedades de bajo recursos y cambio de codigo, usando modelos de 1.700 millones de parametros en lugar de sistemas dedicados de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-ASR, tarea de reconocimiento automatico del habla) |
| Parametros totales | Aproximadamente 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio limitada a clips de 28 segundos como maximo en entrenamiento) |
| Tipos de cuantizacion | GGUF disponible; cuantizaciones especificas no disponibles |
| Idiomas soportados | Urdu (romanizado) e ingles |
| Licencia | apache-2.0-with-additional-noncommercial-terms (condicion no comercial sobre el delta de ajuste fino) |
| Formato de pesos | Safetensors y GGUF (compatible con llama.cpp) |

Otros datos tecnicos: modelo base `Qwen/Qwen3-ASR-1.7B` revision `7278e1e70fe206f11671096ffdd38061171dd6e5`; tamano del repositorio 11,1 GB; libreria `transformers`; pipeline `automatic-speech-recognition`; token de idioma requerido `Roman urdu`; fecha de creacion 2026-12-20.

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un modelo de transcripcion automatica del habla de Qwen con arquitectura Transformer, y aplica un ajuste fino completo (no LoRA ni adaptadores). El ajuste consiste en 1 epoca, 332 pasos de optimizador con tamano de lote efectivo de 64, tasa de aprendizaje 2e-5 con decaimiento lineal, calentamiento del 2 %, precision bf16, checkpointing de gradientes y clips de audio de hasta 28 segundos. El checkpoint final seleccionado es el paso 200, elegido unicamente por WER en un conjunto de desarrollo limpio de Azizkhan (124 clips, 5 hablantes), nunca por datos de prueba.

Los datos de entrenamiento suman 21.226 filas y 56,84 horas: 4.537 clips de Azizkhan22 `roman-urdu-cs-asr` sobremuestreados dos veces (9.074 filas) y 12.152 clips de UrduSpeech US-CS romanizado, filtrados con criterios de duracion maxima 28 s, mezcla de escrituras, repeticiones, bucles numericos y relacion de longitud, con normalizacion de apostrofes y contracciones y deduplicacion de contenido por 13-gramas entre entrenamiento y prueba. No se menciona RLHF ni DPO; el metodo es un ajuste supervisado directo sobre etiquetas humanas originarias de Azizkhan y etiquetas plateadas de un romanizador unico.

## Capacidades

- Transcripcion automatica del habla en urdu paquistani con cambio de codigo urdu-ingles, con salida en urdu romanizado en alfabeto latino (99,83 % de Caracteres puramente latinos en el conjunto de prueba).
- Reconocimiento de palabras prestadas del ingles integradas en el discurso urdu (por ejemplo, «laptop», «whatsapp», «notification»).
- Manejo de clips de audio de hasta 28 segundos de duracion.
- Soporte de generacion autoregresiva de texto con decodificacion avida y parametro de idioma explicito (`language="Roman urdu"`).
- Capacidad multilingue limitada a urdu e ingles (en la combinacion de cambio de codigo presente en el entrenamiento).
- No se documenta soporte de tool calling, function calling, uso de agentes, modo de razonamiento (etiquetas think), vision, audio como salida ni otras capacidades adicionales.

## Casos de uso

- Transcripcion de mensajes de voz en aplicaciones de mensajeria (WhatsApp, Telegram): el modelo convierte notas de voz en urdu-ingles a texto en alfabeto latino, que es el formato preferido por hablantes de urdu que escriben en redes sociales. Es adecuado porque su salida es practicamente 100 % latina (99,83 %).
- Generacion de subtitulos para contenido audiovisual paquistani: dado que el conjunto de prueba esta sesgado hacia drama, cine y noticias (83,7 % de los clips), el modelo puede mantener una calidad razonable en series de television y boletines informativos.
- Atencion al cliente automatizada en mercados donde el urdu romanizado es habitual en comunicaciones digitales: integrado en un pipeline de ASR mas procesamiento de lenguaje, permite registrar y analizar reclamaciones de clientes que hablan en cambio de codigo urdu-ingles.
- Dictado de notas para profesionales sanitarios, legales o de servicios publicos en Pakistan: el modelo produce texto latino directamente utilizable sin conversor adicional de nasta'liq a latino, aunque la precision para dictado es incierta porque los datos de entrenamiento y prueba no incluyen grabaciones de dictado.
- Investigacion en variedades de bajo recursos y cambio de codigo: el modelo y su documentacion de evaluacion (metricas con intervalos de confianza por clusters de hablante, perfil de errores, normalizador norm-v1.0) sirven como linea base reproducible para desarrollos posteriores en urdu romanizado.
- Extraccion de contenido para busqueda y accesibilidad en plataformas de video locales: transcribir audio de clips de drama o informativos a texto latino facilita indexacion y subtitulado automatico, siempre que los clips no superen los 28 segundos o se segmenten previamente.
- Modelo de referencia comparativo en estudios de normalizacion textual: el normalizador norm-v1.0 y la evaluacion de errores por variantes ortograficas (`us/is`, `hai/hain`, `ki/ke`, `mein/main`) son utiles para calibrar sistemas de revision ortografica de urdu romanizado.

## Benchmarks y rendimiento

Los resultados siguientes proceden de la evaluacion del autor. Advertencia: las referencias del conjunto de prueba son **plateadas** (generadas por un romanizador de 0,8 mil millones de parametros, `zaltahir/qwen3.5-0.8b-urdu-romanizer` mas LoRA), **no verificadas por humanos**, por lo que no son comparables con WER de referencias humanas.

| Conjunto | Clips | Hablantes | Horas de audio | WER | IC 95 % (bootstrap por hablante) | CER | Caracteres latinos puros | WER macro |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| UrduSpeech US-CS limpio (referencias plateadas) | 587 | 269 | 1,41 | 26,46 % | 23,88–29,63 % | 13,79 % | 99,83 % | 36,38 % |
| Azizkhan limpio (desarrollo, etiquetas humanas de origen) | 124 | 5 | 0,38 | 12,37 % | 8,77–32,20 % | 6,80 % | 100 % | 22,03 % |

Datos adicionales de evaluacion:

- WER con normalizador heredado: 26,51 % (prueba), 12,61 % (desarrollo).
- Decodificacion: avida (greedy), `max_new_tokens=512`, `language="Roman urdu"`, lote de 8 en A100. Sin guardia de repeticion: 0 salidas degeneradas en los 587 clips de prueba.
- Referencia comparativa del propio autor: el baseline Whisper large-v3-turbo ajustado con LoRA en el mismo conjunto tiene 32,13 % de WER sin guardia (14 clips con bucles degenerados); con `no_repeat_ngram_size=4` baja a 20,91 %, aunque la guardia modifica 140 de 587 hipotesis. Los numeros deben compararse con el mismo regimen de guardia.
- Sesgo de categorias: el conjunto de prueba es 83,7 % drama, cine y noticias (272 drama, 123 film, 96 noticias de 587), sin clips de podcast o YouTube y con solo 4 entrevistas y 3 vlogs. El WER agregado no es representativo de dictado, entrevistas o podcasts; por ejemplo, la categoria FOOD marca 38,0 % en 8 clips.
- El conjunto de desarrollo tiene 100 de 124 clips (80,6 %) de un solo hablante y 97,2 % de las palabras de dos hablantes; su intervalo de confianza (8,77–32,20 %) es muy amplio y no debe leerse como estimacion precisa de generalizacion.
- Velocidad: procesamiento amortizado con lote de 8 en A100 40 GB, 10,4 veces el tiempo real mediano (incluye carga de audio); no comparable con otros modelos ni con inferencia de un solo flujo en un portatil.
- Perfil de errores: palabras funcionales y variantes ortograficas o de concordancia del urdu romanizado (`us/is`, `hai/hain`, `ki/ke`, `mein/main`) y ortografia de prestamos ingleses (`wiski/whiskey`).

No hay comparaciones con MMLU, HumanEval ni GSM8K por no ser un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en bf16/fp16 para 1,7 mil millones de parametros de pesos, mas memoria para el codificador de audio y activaciones; el repositorio completo ocupa 11,1 GB por incluir multiples formatos y puntos de control. Las variantes GGUF reducen la huella segun el nivel de cuantizacion, no disponible en la model card.
- GPU recomendadas: A100 40 GB es la referencia usada por el autor para la evaluacion (lote 8). Para lote pequeno y baja latencia son suficientes GPU con 8 GB o 12 GB de VRAM.
- En GPU de consumo: cabe en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) en bf16 para lote 1 o con cuantizacion GGUF; los niveles exactos de VRAM por cuantizacion no estan documentados.
- Opciones de despliegue: `transformers` (libreria declarada), `llama.cpp` (se menciona soporte GGUF), servidores compatibles con endpoints (`endpoints_compatible` en los tags) y despliegues basados en safetensors. No se documenta vLLM, Ollama, TGI ni Triton, aunque la arquitectura puede permitir otros backends no verificados.
- Latencia y throughput: 10,4 veces el tiempo real mediano con lote de 8 en A100 40 GB, incluyendo carga de audio; no se reportan cifras de latencia por clip ni de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Salida en urdu romanizado | WER publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Roman Urdu ASR — Qwen3-ASR-1.7B (este modelo) | ~1.700 M | Clips de hasta 28 s | Si, nativa (99,83 % latina) | 26,46 % (referencias plateadas, 587 clips) | Apache-2.0 con condicion no comercial en el delta | Hugging Face: akhtargharsheen/roman-urdu-asr-qwen3-1.7b |
| Qwen/Qwen3-ASR-1.7B (base) | ~1.700 M | No disponible | No garantizado (modelo base multilingue) | No disponible para urdu romanizado | Apache-2.0 | Hugging Face: Qwen/Qwen3-ASR-1.7B |
| Baseline Whisper large-v3-turbo con LoRA (datos del autor) | ~800 M (turbo) | Audio de 30 s | No especificado | 32,13 % sin guardia (14 clips con bucles); 20,91 % con guardia `no_repeat_ngram_size=4` | No disponible en la informacion | No disponible |

Nota: no hay otros modelos comparables con datos publicados en la informacion proporcionada; el WER del baseline Whisper procede de la misma evaluacion con referencias plateadas y regimen distinto de guardia de repeticion.

## Limitaciones y advertencias

- Vista previa de investigacion (research preview): las referencias de prueba son plateadas, generadas por un romanizador de 0,8 mil millones de parametros, sin verificacion humana ni acuerdo interanotador; el WER del 26,46 % incluye ruido ortografico del romanizador y no es comparable con WER de referencias humanas.
- Licencia no comercial: el delta de ajuste fino tiene una condicion no comercial (apache-2.0-with-additional-noncommercial-terms, politicas en USE_POLICY.md); la licencia del audio de UrduSpeech esta sin resolver, lo que impide uso comercial directo del modelo ajustado sin revision legal.
- Sesgo de dominio: el conjunto de prueba es 83,7 % drama, cine y noticias, sin podcasts ni YouTube y con solo 4 entrevistas y 3 vlogs; el WER agregado no representa dictado, entrevistas ni podcasts. Categorias pequenas como FOOD marcan 38,0 % en 8 clips.
- Duracion limitada: el entrenamiento y la evaluacion usan clips de hasta 28 segundos; audios mas largos requieren segmentacion previa y no hay datos de comportamiento con audios largos o sin pausas.
- Riesgo de errores en palabras funcionales y variantes ortograficas del urdu romanizado (`us/is`, `hai/hain`, `ki/ke`, `mein/main`) y en la ortografia de prestamos ingleses (`wiski/whiskey`); el WER macro del 36,38 % indica alta variabilidad entre hablantes.
- Conjunto de desarrollo no representativo: 124 clips, 5 hablantes, 80,6 % de los clips de un solo hablante; su intervalo de confianza (8,77–32,20 %) es inestable y no debe usarse como estimacion de generalizacion.
- Sin guardia de repeticion activa en la evaluacion de este modelo (0 salidas degeneradas en 587 clips); si se anaden guardias en produccion, hay que volver a evaluar porque cambian las hipotesis, como muestra el experimento con Whisper (140 de 587 hipotesis modificadas).
- Idiomas: solo urdu (romanizado) e ingles; no hay soporte documentado para otros idiomas ni para escritura arabe-nasta'liq del urdu.
- Cero descargas y cero «likes» en el momento de la consulta; el repositorio ocupa 11,1 GB por incluir varios formatos, lo que puede complicar su despliegue en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/akhtargharsheen/roman-urdu-asr-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Politica de uso (USE_POLICY.md): https://huggingface.co/akhtargharsheen/roman-urdu-asr-qwen3-1.7b/blob/main/USE_POLICY.md
- Romanizador empleado para las referencias plateadas: `zaltahir/qwen3.5-0.8b-urdu-romanizer` (referencia citada en la model card; URL no proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
