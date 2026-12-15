# geniustree/pruksa

## Resumen

Pruksa v3.0 es un modelo de reconocimiento automático del habla (ASR) en tailandés y tailandés-inglés desarrollado por Genius-Tree Co., Ltd. y publicado en Hugging Face. Se trata de un FastConformer-RNNT bidireccional de 618 millones de parámetros, afinado a partir de NECTEC Pathumma ASR (`nectec/Pathumma-asr-rnnt-0.6b`) sobre la infraestructura NVIDIA NeMo. El modelo está diseñado para transcripción offline de alta precisión en tailandés, incluyendo dialectos regionales como el isan y audio de reuniones o conferencias de larga duración.

La relevancia de esta versión radica en su entrenamiento con corpus 100 % comercialmente abiertos, sin datos de GigaSpeech2 ni de FLEURS en el conjunto de entrenamiento, lo que permite una evaluación limpia en esos benchmarks. Se distribuye en dos formatos: pesos completos NeMo (`.nemo`) para GPU y pesos ONNX Dynamic INT8 de aproximadamente 632 MB para inferencia en CPU, junto con un script de troceado por pausas VAD para audio largo. La licencia CC-BY-SA-4.0 permite uso comercial con atribución y share-alike.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT bidireccional (NeMo) |
| Parametros totales | 618 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de audio dependiente del chunker, 24 s en Pause-VAD) |
| Tipos de cuantizacion | Pesos completos (.nemo) y ONNX Dynamic INT8 |
| Idiomas soportados | Tailandes, ingles (tailandes-ingles) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | NeMo (.nemo), ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer con cabecera RNNT (Recurrent Neural Network Transducer) en configuración bidireccional, implementada sobre NVIDIA NeMo. Se parte del checkpoint base Pathumma ASR de 0,6 B de NECTEC y se reentrena con aproximadamente 3.257 horas de audio de corpus 100 % comercialmente abiertos, sin incluir GigaSpeech2 ni FLEURS en el entrenamiento. El proceso de ajuste incluye dos etapas de Noisy Student, un pulido con datos de etiqueta ultra-fina (CER ≤ 2,5 %) y un weight soup WiSE-FT con proporción 70/30.

El modelo se acompaña de un chunker de audio largo basado en detección de actividad de voz (Pause-VAD) con ventanas de 24 segundos, pensado para conferencias y reuniones de 10 a 15 minutos. La decodificación reportada en los benchmarks usa beam search de tamaño 6 (`malsd_batch`) sin componente LLM (0 % LLM) y sin oráculos de etiquetas de dataset.

## Capacidades

- Reconocimiento automático del habla en tailandés y tailandés-inglés en modo offline.
- Transcripción de audio de reuniones con múltiples micrófonos (close-talk y far-field).
- Manejo de dialectos regionales tailandeses, con resultados específicos para el dialecto isan.
- Transcripción de audio de larga duración (conferencias técnicas de 10 minutos y superiores) mediante el chunker Pause-VAD de 24 segundos.
- Inferencia en CPU mediante pesos ONNX Dynamic INT8 con un rendimiento declarado de aproximadamente 80× tiempo real.
- No se menciona soporte de tool calling, agentes, visión ni audio streaming en esta versión (existe una versión complementaria `pruksa-stream` para streaming en tiempo real).

## Casos de uso

- Transcripción de reuniones corporativas: el modelo está evaluado específicamente en audio close-talk (3 micrófonos: lapel, condenser y speakerphone) y far-field (2 micrófonos a 3 m y 10 m), lo que lo hace adecuado para actas automáticas de reuniones con múltiples fuentes de audio.
- Subtitulado y transcripción de contenido audiovisual tailandés: los resultados en TVSpeech (CER 6,15 %) indican buen comportamiento en audio de broadcast con habla rápida y música de fondo.
- Digitalización de conferencias y clases magistrales: el chunker Pause-VAD de 24 segundos permite transcribir charlas técnicas de 10 a 15 minutos con un CER declarado de 8,97 %.
- Procesamiento en servidores sin GPU: los pesos ONNX INT8 de 632 MB permiten desplegar transcripción en CPU a velocidad superior al tiempo real, útil para pipelines batch en entornos con recursos limitados.
- Investigación en ASR tailandés: al estar entrenado sin GigaSpeech2 ni FLEURS, sirve como referencia limpia para evaluar generalización en esos conjuntos.
- Aplicaciones de atención al cliente en tailandés: la cobertura de dialectos (isan) y de tailandés-inglés amplía el alcance frente a modelos solo de tailandés estándar.
- Sistemas de accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en contextos donde el tailandés es el idioma principal.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER, normalización VISAI spoken-form, 0 % LLM, beam=6):

| Modelo | VISAI All6 Public | FLEURS | Isan | TVSpeech | GigaSpeech2 (Zero-GS2) | Close (3-Mic) | Far (2-Mic) | Lec10m (Pause-VAD 24s) |
|---|---|---|---|---|---|---|---|---|
| Pruksa v3.0 | 12,34 % | 5,36 % | 3,73 % | 6,15 % | 11,13 % | 14,13 % | 40,84 % | 8,97 % |
| Pruksa v2.0 (checkpoint interno) | 12,54 % | 5,39 % | 4,46 % | 6,65 % | 10,85 % | 14,12 % | 41,46 % | 8,91 % |
| Pruksa v1.0 (baseline VISAI oficial) | 12,51 % | 5,86 % | 3,58 % | 7,01 % | 10,66 % | 14,24 % | 41,14 % | No disponible |

Mejoras declaradas de v3.0 frente a v2.0 y v1.0: VISAI All6 −0,20 % y −2,48 % frente a Pathumma base (14,82 %); TVSpeech −0,50 % y −0,86 %; FLEURS −0,50 % frente a v1.0; Isan −0,73 % frente a v2.0; Far-Field −0,62 % y −0,30 %; Lec10m −1,14 % frente a v1.0 y −2,66 % frente a Pathumma base (11,63 %). Los valores de GigaSpeech2 y Lec10m en v2.0 son ligeramente mejores que en v3.0 según los datos publicados.

## Requisitos de hardware

- Pesos completos `.nemo` (618 M parámetros): VRAM estimada no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo con al menos 4-6 GB de VRAM en fp32/fp16, aunque el autor no lo especifica.
- Pesos ONNX Dynamic INT8: aproximadamente 632 MB, ejecutables en CPU con un rendimiento declarado de ~80× tiempo real.
- GPU recomendadas: no especificadas por el autor. La inferencia con NeMo es compatible con GPUs NVIDIA (A100, H100, RTX 4090, etc.) por la dependencia de NeMo, pero no hay datos concretos de throughput por GPU.
- Opciones de despliegue: NVIDIA NeMo (`.nemo`) y ONNX Runtime (INT8). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput: solo se declara ~80× tiempo real en CPU con ONNX INT8; no hay cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | VISAI All6 | FLEURS Thai | TVSpeech | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Pruksa v3.0 | 618 M | th, en | CC-BY-SA-4.0 | 12,34 % | 5,36 % | 6,15 % | Hugging Face (NeMo + ONNX) |
| Pathumma ASR 0.6B (base) | ~0,6 B | th | CC-BY-SA-4.0 | 14,82 % | No disponible | No disponible | Hugging Face |
| Pruksa v1.0 | 618 M | th, en | CC-BY-SA-4.0 | 12,51 % | 5,86 % | 7,01 % | Baseline VISAI oficial |

No se dispone de datos de otros modelos ASR tailandeses comparables en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en audio far-field (2 micrófonos) es notablemente peor (CER 40,84 %) que en close-talk (14,13 %), por lo que no es adecuado para captación a distancia sin micrófonos cercanos.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- La licencia CC-BY-SA-4.0 exige atribución a Genius-Tree Co., Ltd. y compartir derivados bajo la misma licencia; el uso comercial está permitido pero con esas condiciones.
- El modelo está orientado a tailandés y tailandés-inglés; no se declara cobertura de otros idiomas.
- Riesgo de alucinación y errores en habla rápida, ruido o música de fondo, evidenciado por el CER de 6,15 % en TVSpeech y 11,13 % en GigaSpeech2.
- No se mencionan sesgos específicos, pero al ser un modelo entrenado en corpus tailandeses puede reflejar sesgos dialectales o de dominio de esos datos.
- La versión offline no soporta streaming en tiempo real; para ello existe el modelo complementario `pruksa-stream`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geniustree/pruksa
- Modelo base Pathumma ASR: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Versión streaming: https://huggingface.co/geniustree/pruksa-stream
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Web de Genius-Tree: https://geniustree.co.th
- Icono del modelo: https://huggingface.co/geniustree/pruksa/resolve/main/assets/pruksa_icon.png
