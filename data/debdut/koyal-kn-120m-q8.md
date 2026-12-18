# debdut/koyal-kn-120m-q8

## Resumen

koyal-kn-120m-q8 es un modelo de reconocimiento automatico del habla (ASR) en kannada, derivado de `adalat-ai/koyal-kn-120m-1.0` mediante conversion y cuantizacion a 8 bits. Lo publica el usuario debdut en Hugging Face y esta orientado a la transcripcion offline de audio de 16 kHz en mono, con soporte para ortografia rica (puntuacion y numerales) en escritura kannada.

El modelo emplea una arquitectura hibrida Conformer con cabeceras TDT y CTC, con 17 capas, dimension de modelo 512 y 80 bandas mel como entrada. Su decodificacion es TDT voraz (greedy), lo que reduce el coste computacional frente a decodificacion con beam search. Con un tamano en disco de 146,4 MB y un pico de memoria de 611,9 MB, esta disenado para entornos con recursos limitados.

Su relevancia practica radica en el rendimiento declarado por el autor: RTFx de 133,0x y tasas de error de 15,57 % WER y 3,82 % CER, con un tiempo de carga de 0,09 s. Es una opcion ligera para pipelines de transcripcion en kannada que necesiten baja latencia y despliegue en CPU o GPU modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrido TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 48.008.638 (metadatos de pesos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio de 16 kHz mono) |
| Tipos de cuantizacion | 8 bits (q8), segun el nombre del repositorio |
| Idiomas soportados | Kannada (escritura kannada) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Conformer hibrido con dos cabeceras de salida: TDT (Token-and-Duration Transducer) y CTC. La arquitectura Conformer combina bloques de atencion y convolucion para capturar dependencias locales y globales en la secuencia de audio. La entrada se procesa con 80 bandas mel y un factor de striding x4, y la cabecera TDT maneja duraciones en el rango 0-4. La decodificacion empleada es TDT voraz, sin beam search.

No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento, el uso de tecnicas de ajuste como RLHF o DPO, ni detalles del proceso de cuantizacion aplicado. La model card solo indica que el modelo procede de `adalat-ai/koyal-kn-120m-1.0` y que se ha convertido y cuantizado a 8 bits.

## Capacidades

- Reconocimiento automatico del habla offline en kannada a partir de audio de 16 kHz mono.
- Decodificacion TDT voraz, adecuada para inferencia de baja latencia.
- Ortografia rica: preserva puntuacion y numerales en escritura kannada.
- Salida con dos cabeceras (TDT y CTC), segun la arquitectura declarada.
- Soporte multilingue: no disponible; el modelo esta limitado a kannada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Modo de razonamiento o vision/audio adicional: no disponible.

## Casos de uso

- Transcripcion de reuniones y entrevistas en kannada: el modelo procesa audio de 16 kHz mono de forma offline y con decodificacion voraz, lo que permite transcribir grabaciones completas con un pico de memoria de 611,9 MB en entornos sin GPU dedicada.
- Subtitulado y accesibilidad para contenido en kannada: con RTFx de 133,0x, puede generar transcripciones en tiempo real o casi real para videos y retransmisiones, manteniendo puntuacion y numerales.
- Atencion al cliente en lengua kannada: integrado en un pipeline de voz a texto, permite transcribir llamadas o mensajes de voz para su posterior analisis o enrutamiento, con un WER declarado del 15,57 %.
- Archivado y busqueda de audio historico: la baja huella de memoria (611,9 MB en carga) facilita el procesamiento por lotes de grandes volumenes de grabaciones en servidores modestos.
- Investigacion en ASR para lenguas indias: sirve como punto de partida cuantizado a 8 bits para experimentos de ajuste fino o comparacion de arquitecturas Conformer TDT-CTC en kannada.
- Despliegue en dispositivos o edge: el tamano en disco de 146,4 MB y el tiempo de carga de 0,09 s permiten ejecutar el modelo en equipos con recursos limitados para dictado o notas de voz.
- Evaluacion comparativa con IndicFlexBench: la model card incluye un comando de evaluacion con `KoyalBench` sobre un manifiesto de datos en kannada, util para validar el modelo frente a otros sistemas ASR.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 15,57 % |
| CER global | 3,82 % |
| RTFx | 133,0x |
| Tamano en disco | 146,4 MB |
| Tiempo de carga | 0,09 s |
| Pico de memoria | 611,9 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico de memoria declarado es de 611,9 MB, compatible con CPU y GPU de gama baja.
- GPU recomendadas: no disponible; por su huella, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, segun el pico de memoria de 611,9 MB.
- Opciones de despliegue: la model card muestra descarga con `hf download` y evaluacion con `KoyalBench` (Swift). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: RTFx de 133,0x y tiempo de carga de 0,09 s, segun el autor.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base `adalat-ai/koyal-kn-120m-1.0` es la referencia directa, pero no se han incluido sus especificaciones para comparar.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario consultar el repositorio original `adalat-ai/koyal-kn-120m-1.0`.
- Limitado a kannada: no hay soporte declarado para otros idiomas o escrituras.
- Riesgo de alucinacion y errores de transcripcion: el WER declarado es del 15,57 %, lo que implica una tasa apreciable de errores en produccion.
- Entrada restringida a audio de 16 kHz mono; no se especifica soporte para otras frecuencias o canales.
- La cuantizacion a 8 bits puede introducir degradacion adicional respecto al modelo original, aunque no se cuantifica en la model card.
- No se documentan sesgos conocidos ni el proceso de entrenamiento, lo que dificulta evaluar su comportamiento en dominios especificos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-kn-120m-q8
- Modelo base: https://huggingface.co/adalat-ai/koyal-kn-120m-1.0
