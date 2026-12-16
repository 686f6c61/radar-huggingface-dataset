# freyavoice/miskal-en

## Resumen

miskal-en es un modelo de reconocimiento automático del habla (ASR) en inglés de tamano muy reducido, desarrollado por el usuario freyavoice y publicado bajo licencia Apache 2.0. Con 22,0 M de parámetros y apenas 5,9 MB en disco, el modelo busca ofrecer transcripción de voz en inglés con un consumo de memoria muy bajo (14-21 MB en modo greedy según la duración del clip), lo que lo hace apto para entornos con recursos muy limitados.

El modelo emplea una arquitectura poco convencional: un encoder en bucle (looped encoder) que aplica un mismo bloque de capas 8 veces con un camino de retroalimentación CTC entre pasadas, junto con un decodificador RNN-T sin estado. Los pesos son ternarios y de baja precisión, codificados con entropía en el contenedor propietario `.lct2`. Existe una variante con modelo de lenguaje externo, miskal-en-lm, que anade 1,9 MB y mejora el WER medio de 11,34 % a 10,67 % sobre siete conjuntos de test abiertos.

Su relevancia actual radica en la eficiencia extrema: el motor en Rust del proyecto balbal ejecuta la variante con LM a 40x tiempo real en un solo hilo de CPU de escritorio, con un pico de memoria de 37 MB para clips de 38 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped encoder con retroalimentacion CTC + decodificador RNN-T sin estado |
| Parametros totales | 22,0 M (modelo base); ~1,9 MB adicionales en el LM externo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; depende de la duracion del audio) |
| Tipos de cuantizacion | Pesos ternarios y de baja precision con codificacion entropica; kernels int8 y f32 en el motor Rust |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores propietarios LCT3 / TLM2 (`.lct2`, `.tlm`); tokenizer SentencePiece (`spm-en-1024-v1.model`) |

## Arquitectura y entrenamiento

miskal-en combina un encoder en bucle, en el que un mismo bloque de capas se aplica 8 veces con un camino de retroalimentacion CTC entre pasadas, y un decodificador RNN-T sin estado de 22,0 M de parámetros. Los pesos son ternarios y de baja precisión, almacenados con codificación entrópica dentro de los contenedores `.lct2` y `.tlm`, lo que explica el tamano de 5,9 MB en disco. El tokenizer es un modelo SentencePiece de 1024 piezas.

La decodificación usada para las puntuaciones publicadas emplea 8 bucles, RNN-T beam 8 con fusión de prefijos ("sum"), sesgo de blank de −0,5, peso CTC de 0,5 y remuestreo de 3 offsets de frame (0 / 27 / 53 ms) con normalización RMS de la entrada a −20 dB. La variante miskal-en-lm anade un modelo de lenguaje externo ternario tipo Transformer de 1,9 MB con peso 0,3 y bonus de inserción de 1,0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de voz en inglés (ASR) con salida en minúsculas, números escritos como palabras y sin puntuación.
- Decodificación CTC y RNN-T con búsqueda por haz (beam 8) y fusión de prefijos.
- Re-puntuación con modelo de lenguaje externo opcional (variante miskal-en-lm).
- Procesamiento de clips de audio de al menos 38 segundos con memoria constante y muy baja.
- Inferencia en CPU con kernels int8 y f32 (motor Rust `lct transcribe`).
- No soporta tool calling, function calling, agentes, visión, audio generativo ni razonamiento multi-paso.
- Capacidad multilingüe limitada exclusivamente al inglés.

## Casos de uso

- Transcripción en dispositivos embebidos o IoT: con 14-21 MB de pico de memoria en modo greedy y un modelo de 5,9 MB, puede ejecutarse en microcontroladores o SoCs con RAM limitada para comandos de voz y notas de voz.
- Subtitulado y transcripción de reuniones en inglés en servidores modestos: el motor Rust procesa clips de 38 s a 40x tiempo real en un hilo de CPU, permitiendo transcripción batch sin GPU.
- Pipeline de ASR en aplicaciones de escritorio: integrable mediante el motor `lct transcribe` o la librería PyPI `miskal` (en fase temprana) para dictado y búsqueda de voz local.
- Análisis de llamadas y atención al cliente: la variante con LM mejora el WER en dominios conversacionales (AMI 11,48 %, Earnings-22 12,59 %), útil para transcripción de grabaciones telefónicas o de soporte.
- Preprocesado de datos para entrenamiento de modelos mayores: transcripción rápida y económica de grandes volúmenes de audio en inglés en CPU, con coste energético mínimo.
- Transcripción de audio de dominio público y archivos históricos en inglés: el bajo consumo de memoria permite procesar lotes largos en máquinas sin GPU, con la variante miskal-en-lm para reducir errores.

## Benchmarks y rendimiento

Resultados de WER / CER (%) sobre conjuntos de test abiertos (manifests completos):

| Test set | miskal-en | miskal-en-lm |
|---|---|---|
| AMI | 11,88 / 7,00 | 11,48 / 6,90 |
| Earnings-22 | 14,26 / 7,05 | 12,59 / 6,55 |
| GigaSpeech | 11,24 / 5,95 | 10,72 / 5,80 |
| SPGISpeech | 5,80 / 2,94 | 5,30 / 2,76 |
| URGENT-2024 | 20,92 / 13,50 | 20,41 / 13,51 |
| Monsoon | 10,13 / 5,13 | 9,39 / 4,96 |
| VoxPopuli | 5,18 / 2,53 | 4,82 / 2,57 |
| **Media** | **11,34 / 6,30** | **10,67 / 6,15** |

El motor Rust con kernels int8 obtiene 4,79 / 2,57 en VoxPopuli con miskal-en-lm. Los kernels f32 producen los mismos tokens que el decodificador PyTorch. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está disenado para CPU y no requiere GPU.
- GPU recomendadas: no disponible (no se documenta uso en GPU).
- Cabe en cualquier CPU consumer: pico de memoria de 14 MB (5 s, greedy) a 37 MB (38 s, con LM) con kernels int8 y un hilo.
- Opciones de despliegue: motor Rust `lct transcribe` del repositorio github.com/erayyap/balbal (commit 5807905 o posterior); librería PyPI `miskal` (versión temprana, aún no transcribe); decodificador PyTorch para la variante con LM.
- Latencia y throughput: 40x tiempo real en un hilo de CPU de escritorio (63x en tres hilos) para clips de 38 s con miskal-en-lm e kernels int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miskal-en | 22,0 M | No disponible | 11,34 % | Apache 2.0 | Hugging Face (freyavoice/miskal-en) |
| miskal-en-lm | 22,0 M + LM 1,9 MB | No disponible | 10,67 % | Apache 2.0 | Hugging Face (freyavoice/miskal-en) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada. La gráfica publicada en la model card compara miskal-en con otros modelos de ASR en relación WER frente a tamano, pero no se detallan sus nombres ni sus puntuaciones en el texto disponible.

## Limitaciones y advertencias

- Idioma limitado exclusivamente al inglés; no soporta otros idiomas.
- Salida sin puntuación, en minúsculas y con números escritos como palabras, lo que puede requerir postprocesado para muchos usos.
- Riesgo de alucinación en pasajes de audio con ruido o habla no inglesa; el WER en URGENT-2024 (20,92 %) indica degradación en condiciones adversas.
- La librería PyPI `miskal` está en fase temprana y no transcribe todavía; el uso en producción requiere el motor Rust.
- Los archivos usan contenedores propietarios LCT3 / TLM2, lo que limita la portabilidad frente a formatos estándar como GGUF o safetensors.
- El modelo base miskal-en se puntuó con el motor Rust (int8) y miskal-en-lm con el decodificador PyTorch, por lo que las comparativas entre variantes no son estrictamente equivalentes en implementación.
- No se documentan sesgos demográficos ni de acento; el rendimiento en variedades no estándar del inglés no está cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/freyavoice/miskal-en
- PyPI (miskal): https://pypi.org/project/miskal/
- Repositorio del motor Rust (balbal): https://github.com/erayyap/balbal
- Gráfica WER vs tamano: https://huggingface.co/freyavoice/miskal-en/resolve/main/assets/wer-vs-size.png
