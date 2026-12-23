# MATLOWAI/platoear-moss-to-qwen4-35b

## Resumen

PlatoEar v5 es un puente de audio neural directo (denominado "Direct Neural Audio Bridge") que conecta un codificador de audio continuo congelado, MOSS-Audio-8B-Instruct (0,6B de parametros, 12,5 Hz), con un modelo de lenguaje congelado Qwen4-35B-A3B, sin etapa intermedia de reconocimiento de voz a texto. Lo desarrolla MATLOWAI dentro de la familia de puentes Plato* (PlatoEar, PlatoKey, PlatoKey-VL) y se distribuye como un unico fichero safetensors BF16 de 76,25 MB con 39,97 millones de parametros.

El problema que resuelve es dotar de percepcion continua de habla y prosodia vocal a un modelo de lenguaje sin codificador de audio nativo, evitando el coste de latencia y la perdida de informacion paralinguistica (tono, ritmo, afecto) que implica un pipeline STT. Para ello inyecta vectores neuronales continuos en Qwen4-35B-A3B a traves de `audio_embeds_spans` sobre `VisionFeatureState.arena`, reutilizando el espacio reservado a vision, con 0 actualizaciones de pesos del modelo base y 0 MiB de VRAM adicional.

Es relevante porque demuestra un enfoque de adaptacion multimodal por prefijo con coste de almacenamiento minimo (76,25 MB frente a los 8B+0,6B del sistema de referencia) y mantiene el rendimiento de texto puro bit-exacto (`code2k` Text KL de 0,00000000), lo que permite convivir con capacidades de codigo y razonamiento sin degradarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente neural de audio sobre transformer congelado; compresor adaptativo bimodal de frames (3,34-10,76 Hz) + prefijos de turno y prosodia |
| Parametros totales | 39,97M (fichero del puente, 76,25 MB BF16); modelo base Qwen4-35B-A3B y codificador MOSS-Audio-8B-Instruct (0,6B) congelados |
| Parametros activos | No disponible para el puente; el modelo base es Qwen4-35B-A3B (MoE, parametros activos no disponibles en la informacion) |
| Longitud de contexto | No disponible (la evaluacion usa `max_tokens = 262.144`) |
| Tipos de cuantizacion | BF16 (unico formato indicado en la informacion) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El puente toma la salida de un codificador continuo MOSS-Audio-8B-Instruct de 0,6B a 12,5 Hz, usando los bloques crudos [8, 16, 24, 31] con RMSNorm por profundidad (4 x 1280 dimensiones), combinados con DSP alineado de 8 x 10 ms relativo al hablante (F0, pendiente, sonoridad y energia). Sobre esa representacion aplica un compresor adaptativo de tasa de frames bimodal que opera entre 3,34 y 10,76 Hz, con delta de pesos bloqueado a 0,00000000 durante el acondicionamiento por prefijo, y genera 8 tokens de prefijo a nivel de turno (4 etiquetas de prosodia y 4 etiquetas jelar). La secuencia inyectada en Qwen4-35B-A3B tiene la forma `[<audio_start>, <prosody_0..3>, <jelar_0..3>, <content_0..T_adapt-1>, <audio_end>]` con forma `[T_total, 2048]`.

La inyeccion se realiza a traves del runtime compilado `matlowai/hyperflare-inference` (commit `bac220a1`) mediante `audio_embeds_spans` sobre `VisionFeatureState.arena`, con `placeholder_token_id = 248044`, sin reexportar el nucleo y sin actualizar pesos de Qwen4. El acondicionamiento por prefijo multi-organo queda "curado" tras bricks `.kvb` comprimidos de 4k/8k montados y coexiste con vision y con bricks E8P-18b. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Percepcion continua de habla y prosodia vocal (tono, ritmo, sonoridad, energia) sin etapa de transcripcion intermedia.
- Comprension de audio con representaciones neuronales BF16 continuas inyectadas en el modelo de lenguaje.
- Preguntas y respuestas habladas (spoken QA): 93,75% de exact match en el split evaluado.
- Clasificacion de atributos paralinguisticos: AUROC de 0,9941 en tono (Pitch) y 0,9647 en ritmo (Pace) en el split de hablantes no vistos.
- Preservacion del razonamiento y la generacion de codigo de texto puro: KL de 0,00000000 frente a la linea base en `code2k`.
- Convivencia con capacidades de vision y con bricks comprimidos `.kvb` de 4k/8k.
- Acondicionamiento por prefijo a nivel de turno con 8 tokens dedicados (4 de prosodia y 4 jelar).
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de llamadas de atencion al cliente: el puente permite al modelo detectar cambios de tono, ritmo y energia en la conversacion sin transcribir, lo que sirve para marcar escaladas de enfado o urgencia en tiempo real sobre el modelo congelado.
- Evaluacion de calidad de locucion y doblaje: con AUROC de 0,9941 en tono y 0,9647 en ritmo, puede usarse para detectar desviaciones de prosodia respecto a una referencia en flujos de control de calidad.
- Asistentes de voz con matiz emocional: al conservar pitch y pace en lugar de solo texto, permite respuestas adaptadas al estado afectivo del usuario sin anadir latencia de un pipeline STT.
- Moderacion de audio en plataformas: clasificacion de segmentos por atributos prosodicos y contenido hablado para priorizar revision humana, aprovechando la ventana de evaluacion de 262.144 tokens.
- Sistemas de accesibilidad para personas con dificultades de habla: el DSP relativo al hablante (F0, pendiente, sonoridad) y el WER de 8,46% en hablantes no vistos lo hacen adecuado para reconocimiento asistido en poblaciones con variabilidad vocal.
- Integracion en pipelines de codigo y razonamiento con entrada de audio: al mantener KL de 0,00000000 en texto puro, puede anadirse percepcion de audio a un asistente de programacion existente sin degradar sus capacidades de codigo.
- Analisis de interacciones con menores: con AUROC de 1,0000 en tono y ritmo en el conjunto "kids", resulta aplicable a deteccion de patrones prosodicos en contextos infantiles.

## Benchmarks y rendimiento

Evaluacion sobre split retenido 100% disjunto por hablante (`eval_unseen_spk`, n=32, 10 hablantes no vistos, sin solapamiento de hablante ni enunciado), en `flare-h7` compilado (`MTP-0`, `C8`, `max_tokens = 262.144`, `Cutoffs = 0`):

| Sistema / runtime | Tamano del puente | WER corpus | CER | Word F1 | Spoken QA EM | Pitch AUROC | Pace AUROC | Text KL `code2k` | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PlatoEar v5, `flare-h7` `MTP-0` (`C8`) | 76,25 MB | 8,46% | 6,15% | 0,9104 | 93,75% | 0,9941 | 0,9647 | 0,00000000 | 0 |
| PlatoEar v5, PyTorch (3,34-10,76 Hz adaptativo) | 76,25 MB | 10,66% | no disponible | no disponible | 90,62% | 1,0000 | 0,9745 | 0,00000000 | 0 |
| PlatoEar v4, Flare compilado `MTP-0` (archivado) | 51,89 MB | 13,48% | 7,81% | 0,8622 | 87,50% | 0,8980 | 0,9451 | 0,00000000 | 0 |
| PlatoEar v3, Flare compilado `MTP-0` (archivado) | 52,41 MB | 17,55% | 11,00% | 0,8435 | 87,50% | 0,9140 | 0,9120 | 0,00000000 | 0 |
| MOSS-Audio-8B-Instruct autonomo (referencia 9B) | 8B + 0,6B | 2,82% | 0,61% | 0,9667 | 53,12% | 0,9060 | 0,7020 | nativo 8B | 0 |

Datos adicionales declarados en la model card: mejora de -5,02 puntos de WER en hablantes no vistos frente a v4 (13,48% a 8,46%), WER de 7,21% con ancla limpia (-6,84 puntos), throughput de 760,19 tok/s en `flare-h7` compilado con C8, y AUROC de 1,0000/1,0000 en tono y ritmo del conjunto "kids".

## Requisitos de hardware

- VRAM del puente: 76,25 MB en BF16; el modelo declara 0 MiB de VRAM adicional sobre el modelo base al reutilizar `VisionFeatureState.arena`.
- El consumo dominante proviene de Qwen4-35B-A3B (modelo base) y de MOSS-Audio-8B-Instruct (codificador de 0,6B); la informacion disponible no detalla requisitos de VRAM de esos componentes.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: runtime compilado `matlowai/hyperflare-inference` (commit `bac220a1`) y ejecucion en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento declarado: 760,19 tok/s en `flare-h7` compilado con C8; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (hablantes no vistos) | Spoken QA EM | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| PlatoEar v5 (MOSS-0,6B a Qwen4-35B) | 39,97M (puente) | no disponible (eval. a 262.144 tokens) | 8,46% | 93,75% | Apache-2.0 | Hugging Face, repo de 0,2 GB |
| PlatoEar v4 (archivado) | no disponible (51,89 MB) | no disponible | 13,48% | 87,50% | Apache-2.0 | carpeta `deprecated/` del repo |
| MOSS-Audio-8B-Instruct autonomo | 8B + 0,6B | no disponible | 2,82% | 53,12% | no disponible | Hugging Face (OpenMOSS-Team) |
| Qwen4-35B-A3B (base sin puente) | 35B MoE | no disponible | no aplica (sin audio) | no aplica | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- El WER en hablantes no vistos (8,46%) es notablemente peor que el del sistema MOSS-Audio-8B-Instruct autonomo (2,82%), aunque el puente obtiene mejor exact match en preguntas habladas (93,75% frente a 53,12%).
- El rendimiento depende del runtime compilado `hyperflare-inference` en un commit concreto (`bac220a1`); en PyTorch el WER sube a 10,66% y el EM baja a 90,62%.
- La evaluacion se limita a n=32 y 10 hablantes no vistos, una muestra pequena que reduce la fiabilidad estadistica de las cifras reportadas.
- La libreria es `custom` y el pipeline no esta disponible en Hugging Face, lo que complica la carga estandar con `transformers`.
- No se declaran idiomas soportados, por lo que no hay garantia de cobertura multilingue.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera de dominio.
- El repositorio tiene 49 descargas y 0 likes, sin validacion externa de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero los modelos base (Qwen4-35B-A3B y MOSS-Audio-8B-Instruct) tienen condiciones propias no detalladas aqui que deben verificarse antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Runtime de inferencia: https://github.com/matlowai/hyperflare-inference
- Proyecto KVDeck: https://github.com/matlowai/KVDeck
- Modelo base de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen4-35B-A3B
