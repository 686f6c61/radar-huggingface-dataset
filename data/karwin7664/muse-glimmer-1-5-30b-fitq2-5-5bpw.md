# karwin7664/Muse-Glimmer-1.5-30B-FITQ2-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-5.5bpw es una version cuantizada con FITQ 2.0 del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario karwin7664. Se trata de un punto de control cuantizado con una tasa efectiva de 5,50 bits por peso (bpw), pensado para ejecutar el modelo original en GPU de 24 GB o mas sin perdida apreciable de calidad segun el autor.

El modelo resuelve el problema del coste de memoria del modelo base de 30B en BF16, reduciendo los pesos de texto a 18,32 GiB (19,67 GiB sumando la parte de vision de 1,35 GiB) mediante cuantizacion trellis de 15 codigos con redondeo bilateral `H_out`. El pipeline declarado es `image-text-to-text`, por lo que cubre tareas de vision-lenguaje y conversacion multimodal.

Es relevante ahora porque permite desplegar un modelo de 30B de clase multimodal en una unica GPU de 24 GB con soporte nativo previsto en el ecosistema CUDAXceed v1.1, aunque la adopcion practica depende de que ese motor de inferencia este disponible y de que el formato FITQ 2.0 no tenga soporte en los motores habituales (vLLM, llama.cpp, TGI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de tipo transformer segun el pipeline declarado; detalles no publicados en la informacion disponible) |
| Parametros totales | 6.556.744.592 (metadatos del Hub; el nombre indica 30B, discrepancia no explicada en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 (v2.0.1), trellis de 15 codigos, 5,50 bpw; 13 tensores de atencion en plain8 y 562 tensores en fq6; vision en fq6 (1,35 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base; `LICENSE` preservado literalmente) |
| Formato de pesos | safetensors (7 shards), formato FITQ 2.0 (`2.0`), libreria `trellis` |

## Arquitectura y entrenamiento

La informacion disponible corresponde al checkpoint cuantizado, no al entrenamiento del modelo base. El modelo deriva de `meta-models/Muse-Glimmer-1.5-30B` y conserva su licencia Apache-2.0. El proceso de cuantizacion se realizo con la herramienta Morrowmake/fitq v2.0.1 (codigo Apache-2.0, especificacion de formato CC BY 4.0) y emplea una cuantizacion trellis de 15 codigos con redondeo bilateral `H_out`.

El checkpoint mantiene en precision superior (plain8) los 13 tensores de atencion de mayor sensibilidad y cuantiza 562 tensores en fq6, lo que explica que la tasa efectiva sea de 5,50 bpw en lugar de un valor mas agresivo. El autor indica que la evaluacion se hizo directamente contra el modelo BF16 original con `fitq eval`, pero no se publican los resultados numericos de esa comparacion. No hay datos disponibles sobre arquitectura interna del modelo base, volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multimodal (pipeline `image-text-to-text`), con entrada de imagen y texto.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub esta vacio).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.
- Inferencia nativa del formato FITQ 2.0 prevista en CUDAXceed v1.1 y sus forks por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell).

## Casos de uso

- Analisis de imagenes en un unico equipo de 24 GB: el checkpoint ocupa 19,67 GiB en GPU incluyendo la torre de vision (1,35 GiB en fq6), por lo que permite describir imagenes, responder preguntas visuales o extraer texto de capturas en una RTX 3090, RTX 4090 o L40S sin necesidad de multi-GPU.
- Asistente multimodal en local para equipos de desarrollo: al mantener los 13 tensores de atencion mas sensibles en plain8, el autor lo presenta como nivel casi sin perdida, adecuado para prototipos de chat con imagen donde no se puede usar el modelo BF16 completo.
- Clasificacion y etiquetado de imagenes documentales: el pipeline `image-text-to-text` permite generar descripciones y etiquetas en lote sobre documentos escaneados, con la ventaja de que los pesos de texto caben en 18,32 GiB.
- Despliegue en infraestructura con GPUs heterogeneas: el ecosistema CUDAXceed cubre `sm_61` a `sm_121a`, lo que permite usar el mismo checkpoint en tarjetas antiguas (V100, T4) y nuevas (H100, B200) sin reconvertir el formato.
- Evaluacion comparativa de cuantizacion: el propio flujo `fitq eval` frente al BF16 lo convierte en una referencia para medir el impacto de 5,50 bpw en tareas de vision-lenguaje.
- Integracion en pipelines de investigacion sobre cuantizacion trellis: al ser un formato y una herramienta abiertos (fitq v2.0.1), sirve como caso reproducible para estudiar cuantizacion de modelos multimodales de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solamente se indica que el checkpoint fue evaluado con `fitq eval` contra el modelo BF16 original, sin cifras publicadas.

## Requisitos de hardware

- VRAM para inferencia: 19,67 GiB de pesos totales en GPU (21,12 GB), de los cuales 18,32 GiB son texto y 1,35 GiB corresponden a vision en fq6. Hay que sumar memoria para KV cache y activaciones, no cuantificada en la informacion disponible.
- GPU recomendadas: el autor apunta a GPUs de 24 GB o mas, por ejemplo RTX 3090, RTX 4090, L40S o RTX 6000 Ada.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores con margen limitado para el contexto.
- Opciones de despliegue: motores nativos FITQ 2.0 del ecosistema CUDAXceed v1.1 (hub y forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-5.5bpw | 6.556.744.592 segun metadatos del Hub (nombre: 30B) | No disponible | No disponible (evaluacion `fitq eval` sin cifras publicadas) | Apache-2.0 | Hugging Face, repo de 21,1 GB; 7 shards safetensors |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B (segun nombre) | No disponible | Linea base de referencia sin cifras publicadas | Apache-2.0 | Hugging Face |
| No hay otros modelos comparables en la informacion disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El formato FITQ 2.0 no es compatible con los motores de inferencia estandar: solo los motores del ecosistema CUDAXceed v1.1 lo soportan, y su disponibilidad practica no esta verificada en la informacion proporcionada.
- Existe una discrepancia no resuelta: el identificador y el titulo hablan de 30B, mientras que los metadatos del Hub declaran 6.556.744.592 parametros de pesos.
- No hay informacion sobre sesgos, idiomas, riesgo de alucinacion ni evaluacion de calidad en tareas reales; el termino "casi sin perdida" es una afirmacion del autor sin cifras respaldatorias.
- El repo ocupa 21,1 GB en disco, por lo que el almacenamiento y la descarga no son triviales.
- Aunque la licencia es Apache-2.0 (uso comercial permitido), se recomienda revisar los terminos de la herramienta fitq y del motor CUDAXceed, cuyas licencias son independientes.
- Es un checkpoint generado por un usuario externo con solo 1 like y 1.210 descargas; no es una publicacion oficial del desarrollador del modelo base.
- No hay advertencias de contexto o calidad especificas por idioma porque no se ofrece ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ2-5.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Herramienta de cuantizacion fitq: https://github.com/Morrowmake/fitq
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
