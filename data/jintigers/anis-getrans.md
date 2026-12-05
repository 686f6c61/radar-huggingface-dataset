# jintigers/anis-getrans

## Resumen

anis-getrans es un adaptador LoRA (PEFT) para traduccion japones-coreano en el dominio de videojuegos y novelas visuales, publicado por el usuario jintigers sobre el modelo base TrevorJS/gemma-4-E2B-it-uncensored. Resuelve un nicho muy concreto: la traduccion de dialogos con jerga, registro coloquial y terminologia propia de juegos japoneses hacia coreano, un par de idiomas poco cubierto por los modelos generalistas y practicamente inexistente en modelos de traduccion dedicados de tamano pequeno. El repositorio incluye pesos en safetensors (adaptador) y una version en GGUF para inferencia local.

El modelo hereda la arquitectura del base, un Gemma de cuarta generacion en variante E2B (aproximadamente 4.628 millones de parametros totales segun los safetensors publicados), y se distribuye bajo una licencia propia denominada anis-getrans-license, con acceso restringido que requiere aceptar condiciones en Hugging Face. Su relevancia actual es doble: por un lado cubre un caso de uso concreto (localizacion de juegos ja-ko) que las APIs comerciales tratan de forma generica y costosa; por otro, demuestra el patron de especializacion mediante LoRA sobre modelos pequenos, desplegable en hardware de consumo.

La ficha se basa exclusivamente en los metadatos disponibles del repositorio; no se han publicado resultados de benchmarks ni detalles del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, variante E2B) con adaptador LoRA (PEFT) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (version cuantizada publicada en el repo); niveles concretos no disponibles |
| Idiomas soportados | japones (ja), coreano (ko) |
| Licencia | anis-getrans-license (acceso restringido, requiere aceptacion) |
| Formato de pesos | safetensors (adaptador LoRA), GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre TrevorJS/gemma-4-E2B-it-uncensored, un Gemma 4 en variante E2B con ajuste instructivo y sin censura. La arquitectura subyacente es un transformer decoder-only de la familia Gemma 4; el adaptador modifica un subconjunto de pesos para especializar el modelo en el par de traduccion ja-ko dentro del dominio de juegos y novelas visuales. El repositorio declara la libreria PEFT, lo que confirma que el artefacto principal es un adaptador y no un modelo completo fusionado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del adaptador. La etiqueta "uncensored" del modelo base sugiere que se ha evitado el alineamiento restrictivo, algo coherente con el dominio de novelas visuales, donde abundan contenidos que los modelos alineados rechazan traducir. El repositorio incluye ademas una version en GGUF, lo que facilita la inferencia con llama.cpp u Ollama sin necesidad de fusionar el adaptador manualmente.

## Capacidades

- Traduccion japones-coreano en el dominio de videojuegos y novelas visuales.
- Generacion de texto conversacional multi-turno (etiqueta conversational en el repo).
- Manejo de registro coloquial, jerga y dialogos propios de personajes.
- Traduccion de contenido sensible sin rechazos, gracias al base sin censura.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite desplegarlo tras una API compatible con el formato de Hugging Face.
- Capacidades generales heredadas del base Gemma 4 E2B (razonamiento basico, codigo, matematicas) no verificadas en el adaptador.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues fuera de ja/ko: no disponible.

## Casos de uso

- Localizacion de novelas visuales: el modelo traduce dialogos de personajes manteniendo el tono y el registro del original japones, un escenario donde los traductores genericos pierden matices de jerga y formas de tratamiento.
- Traduccion de dialogos de juegos indie japoneses al coreano: permite a estudios pequenos localizar sus titulos sin contratar traductores nativos para cada linea, con revision humana posterior.
- Pre-traduccion en pipelines de localizacion: se puede integrar como primer paso automatico que genera un borrador que el traductor profesional corrige, reduciendo el coste por palabra.
- Traduccion de guiones y textos de eventos en juegos live-service: el modelo puede procesar lotes de lineas nuevas en cada actualizacion de contenido con bajo coste de inferencia.
- Investigacion en traduccion de bajo recurso: sirve como caso de estudio de especializacion LoRA para pares de idiomas con pocos recursos paralelos.
- Despliegue local en estaciones de trabajo de traductores: al ser un modelo de ~4.6B con version GGUF, cabe en GPUs de consumo y permite trabajar con datos confidenciales sin enviarlos a APIs externas.
- Prototipado de mods y traducciones comunitarias: la comunidad de modding puede generar traducciones ja-ko de textos de juegos sin depender de servicios comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9-10 GB en FP16 para los ~4.6B parametros; unos 3-4 GB en cuantizacion Q4 GGUF; aproximadamente 5-6 GB en Q8.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion Q4, y en 12-16 GB con comodidad.
- Opciones de despliegue: llama.cpp y Ollama con el GGUF publicado; vLLM o TGI fusionando previamente el adaptador LoRA con el base; transformers con PEFT para cargar el adaptador directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anis-getrans | 4.628 M | no disponible | ja, ko | anis-getrans-license (gated) | Hugging Face, acceso restringido |
| Modelos de traduccion genericos (p. ej. NLLB-200) | variable | variable | multilingue | licencias abiertas | publicos |
| Gemma 4 E2B base (TrevorJS/gemma-4-E2B-it-uncensored) | ~4.6B | no disponible | multilingue | segun modelo base | Hugging Face |
| APIs comerciales de traduccion | no aplica | variable | multilingue | propietaria | servicios de pago |

La comparativa con modelos dedicados de traduccion ja-ko es limitada porque no existen alternativas abiertas ampliamente conocidas y especializadas en ese par con dominio de videojuegos; la principal diferencia de anis-getrans es la especializacion de dominio y el ajuste sin censura, frente a la cobertura mas amplia pero menos adaptada de los modelos genericos.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia anis-getrans-license en Hugging Face antes de descargar los pesos.
- Licencia no estandar: al no ser Apache, MIT ni Gemma, es necesario revisar los terminos concretos antes de uso comercial; no se dispone del texto completo en la informacion proporcionada.
- Solo cubre el par ja-ko; no es un modelo de traduccion multilingue general.
- Es un adaptador LoRA: requiere cargar el modelo base TrevorJS/gemma-4-E2B-it-uncensored, lo que anade dependencia y tamano de descarga.
- El modelo base esta marcado como "uncensored", lo que implica menor filtrado de contenido sensible; en produccion puede requerir capas adicionales de moderacion.
- Riesgo de alucinacion y de inventar terminologia en textos muy tecnicos o con neologismos propios de cada juego.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Longitud de contexto no documentada, lo que limita la planificacion de traduccion de escenas largas.
- Comunidad pequena (135 descargas, 7 likes) y fecha de creacion reciente: menor madurez y soporte que modelos establecidos.
- No se documentan sesgos especificos del adaptador; hereda los del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jintigers/anis-getrans
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-E2B-it-uncensored
- Repositorio PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
