# babarzargar/tabaqmaaz

## Resumen

Tabaqmaaz es un modelo de traduccion automatica ingles-cachemir desarrollado por Babar Haneef Zargar y su equipo en el NIT Srinagar, obtenido mediante ajuste fino del modelo IndicTrans2 En-Indic 200M de AI4Bharat. Resuelve un problema de traduccion en un par de idiomas de muy bajos recursos: el cachemir (ks), hablado principalmente en Cachemira, con escasez de corpus paralelos de calidad.

El modelo se construyo para la competicion KATHE 2026 de traduccion ingles-cachemir organizada por Gaash Research Lab (NIT Srinagar), donde obtuvo el tercer puesto con una puntuacion de 15,55 en la media geometrica de BLEU y chrF sobre el conjunto de test reservado. Tiene 211,78 millones de parametros y un tamano de repositorio de 0,9 GB, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que demuestra que el ajuste fino de un modelo seq2seq de tamano moderado (200M) con apenas 16.000 pares paralelos puede ofrecer resultados competitivos en un idioma de bajos recursos, entrenando en una unica GPU NVIDIA Tesla T4 durante 5 epocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), fine-tune de IndicTrans2 En-Indic 200M |
| Parametros totales | 211.776.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea max_length=256 en generacion) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion via herramientas estandar de transformers) |
| Idiomas soportados | Ingles (eng_Latn) y cachemir (kas_Arab) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | ai4bharat/indictrans2-en-indic-dist-200M |
| Tamano del repositorio | 0,9 GB |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo seq2seq heredado de IndicTrans2 En-Indic 200M, disenado especificamente para traduccion automatica. Se ajusto fino para la direccion ingles a cachemir en escritura arabe (kas_Arab), utilizando el preprocesado y postprocesado del IndicProcessor de IndicTransToolkit con etiquetas de idioma (eng_Latn, kas_Arab).

El entrenamiento se realizo sobre mas de 16.000 pares paralelos ingles-cachemir procedentes de BPCC y de conjuntos de datos de Hugging Face, con una limpieza ligera de datos. Se entrenaron 5 epocas en una unica GPU NVIDIA Tesla T4. El autor indica que tambien se entreno una variante de 1B, pero se conservo la de 200M por limitaciones de computo. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Traduccion automatica de ingles a cachemir (escritura arabe, kas_Arab) en modalidad texto.
- Generacion autoregresiva con decodificacion por busqueda (beam search; el ejemplo usa num_beams=5).
- Procesamiento por lotes (batch) mediante preprocesado IndicProcessor.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada a los dos idiomas del par (ingles y cachemir).

## Casos de uso

- Traduccion de contenido web y noticias en ingles a cachemir: el modelo permite traducir articulos y textos informativos al cachemir con un pipeline sencillo de transformers, adecuado para medios locales que necesitan publicar contenido en ambos idiomas.
- Localizacion de interfaces y documentacion tecnica: se puede integrar en flujos de localizacion para traducir cadenas de interfaz y guias de usuario del ingles al cachemir, gracias a su procesamiento por lotes con IndicProcessor.
- Apoyo a la ensenanza y materiales educativos: el modelo puede asistir en la traduccion de materiales escolares y universitarios al cachemir, un idioma con recursos limitados donde las herramientas comerciales suelen fallar.
- Traduccion de consultas en servicios publicos: util para administraciones y ONG que atienden a hablantes de cachemir y necesitan traducir formularios o comunicados desde el ingles.
- Investigacion en traduccion de bajos recursos: sirve como punto de partida (baseline) para experimentos de fine-tuning y comparacion de tecnicas en pares de idiomas con pocos datos.
- Sistemas de subtitulado o transcripcion traducida: combinado con un sistema ASR en ingles, puede generar subtitulos en cachemir para videos y contenidos audiovisuales.
- Integracion en pipelines de datos multilingues: util para preprocesar y traducir corpus en proyectos de mineria de datos o anotacion para otros modelos de idiomas indicos.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| KATHE 2026 held-out test set (proporcionado por los organizadores) | Media geometrica de BLEU y chrF | 15,55 |

El modelo obtuvo el tercer puesto en la competicion KATHE 2026 de traduccion ingles-cachemir. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,85 GB solo para pesos, mas memoria para activaciones y KV cache; en la practica, menos de 2 GB con lotes pequenos.
- En fp16/bf16: aproximadamente 0,42 GB de pesos, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entreno en una NVIDIA Tesla T4. Tambien funciona en RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers con IndicTransToolkit (metodo documentado por el autor), y potencialmente vLLM o TGI para servir el modelo, aunque no estan documentados en la model card.
- Latencia y throughput estimados: no disponibles. El ejemplo usa num_beams=5 y max_length=256, lo que implica decodificacion por busqueda y cierta latencia adicional frente a decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| babarzargar/tabaqmaaz | 211,78M | No disponible | Ingles, cachemir | Apache 2.0 | Hugging Face |
| ai4bharat/indictrans2-en-indic-dist-200M | ~200M | No disponible | Ingles y 21 idiomas indicos (incluye cachemir) | MIT (segun el modelo base) | Hugging Face |
| IndicTrans2 En-Indic 1B (variante) | ~1B | No disponible | Ingles y 21 idiomas indicos | MIT (segun el modelo base) | Hugging Face |

El modelo es un fine-tune especializado del IndicTrans2 200M, por lo que su principal diferencia frente al modelo base es el ajuste especifico al par ingles-cachemir con datos de la competicion. No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El cachemir es un idioma de bajos recursos y el modelo se entreno con un corpus pequeno (16.000+ pares), por lo que se esperan errores en frases largas, vocabulario poco frecuente y dominios alejados de los datos de entrenamiento.
- La salida no ha sido evaluada por humanos, segun indica el propio autor.
- Riesgo de alucinacion y de traducciones inexactas en contextos especializados (medico, legal, tecnico).
- La longitud de contexto no esta documentada; el ejemplo de uso limita la generacion a 256 tokens, lo que puede truncar frases largas.
- Solo cubre la direccion ingles a cachemir (no cachemir a ingles).
- La licencia Apache 2.0 permite uso comercial, pero al derivar de IndicTrans2 conviene verificar las condiciones del modelo base.
- El identificador del repositorio en el ejemplo de uso ("babarzargar/indictrans2-en-kashmiri") difiere del ID del modelo en Hugging Face ("babarzargar/tabaqmaaz"), lo que puede causar confusion al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/babarzargar/tabaqmaaz
- Modelo base IndicTrans2 En-Indic 200M: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- GitHub de Babar Haneef Zargar: https://github.com/BabarZargar
- GitHub de Aatif Wani: https://github.com/Aatif-wani
- GitHub de Abdul Muhaimin: https://github.com/Muha1m1n
- GitHub de Syeda Ilha: https://github.com/syedailha17-arch
