# collabo-tech/Lansy-ASR-Arabic-v1

## Resumen

Lansy-ASR-Arabic-v1 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por collabo-tech, disenado especificamente para arabe con cobertura de dialectos (golfo, emirati, egipcio, levantino y magrebi) y cambios de codigo arabe-ingles. El modelo resuelve el problema de la transcripcion precisa de habla arabe en contextos reales donde conviven multiples dialectos y mezclas con ingles, un escenario mal cubierto por los modelos ASR genericos.

Con 764 millones de parametros y arquitectura RNN-T (Recurrent Neural Network Transducer), el modelo esta optimizado para inferencia en CPU y en dispositivos (on-device), lo que lo posiciona como una opcion viable para despliegues en produccion sin infraestructura GPU dedicada. Segun la model card, alcanza un WER medio de 19,81 y un CER de 6,96 en el promedio de los seis conjuntos de test del Open Universal Arabic ASR Leaderboard, con un WER de 6,83 en Common Voice 18.0.

El modelo se distribuye con pesos abiertos bajo la licencia lansy-asr-research-license-1.0, pero el acceso en Hugging Face esta restringido (gated), requiriendo aceptar las condiciones de la licencia para su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Recurrent Neural Network Transducer) |
| Parametros totales | 764.489.726 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (con dialectos: golfo, emirati, egipcio, levantino y magrebi) e ingles |
| Licencia | lansy-asr-research-license-1.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura RNN-T (transducer) orientada a ASR, con soporte declarado para streaming y generacion de marcas de tiempo a nivel de palabra. Los metadatos tecnicos incluyen los tags rnnt, streaming y word-timestamps, lo que indica que la arquitectura permite transcripcion incremental y alineacion temporal del audio. El tamano de pesos (764 millones de parametros) y la orientacion a cpu-inference y on-device sugieren un diseno optimizado para eficiencia computacional en lugar de maximizar la escala.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (poco comun en ASR) ni innovaciones tecnicas especificas mas alla de las citadas. La model card menciona cobertura de dialectos arabes y code-switching arabe-ingles como caracteristicas centrales del entrenamiento.

## Capacidades

- Reconocimiento automatico del habla en arabe con cobertura de multiples dialectos: golfo, emirati, egipcio, levantino y magrebi.
- Manejo de code-switching arabe-ingles en el mismo enunciado.
- Generacion de marcas de tiempo a nivel de palabra (word-timestamps).
- Inferencia en streaming, apta para transcripcion en tiempo real.
- Inferencia en CPU y en dispositivos (on-device), sin requerir GPU.
- Reconocimiento de habla en ingles (en los tags de idioma se declara ar y en).
- No se declaran capacidades de vision, audio generativo, tool calling ni razonamiento multimodal.

## Casos de uso

- Transcripcion de reuniones y llamadas con participantes de distintos paises arabes: el modelo cubre varios dialectos en un mismo pipeline, lo que evita fragmentar la solucion por variante regional y reduce errores en conversaciones mixtas.
- Subtitulado en tiempo real: gracias al soporte de streaming y a las marcas de tiempo por palabra, puede alimentar sistemas de subtitulado que necesitan sincronizacion con el audio.
- Atencion al cliente en centros de contacto: con inferencia en CPU es posible desplegar transcripcion en servidores sin GPU, procesando llamadas en arabe dialectal y en mezclas arabe-ingles frecuentes en contextos comerciales.
- Sistemas de notas clinicas o legales dictadas: el modelo transcribe habla arabe continua y genera timestamps que facilitan la revision y el alineado de segmentos con el audio original.
- Aplicaciones moviles o de escritorio con transcripcion local: la orientacion on-device y cpu-inference permite integrar dictado por voz sin enviar audio a la nube, relevante por privacidad y coste.
- Analisis de contenido audiovisual en arabe: transcripcion masiva de podcasts, videos o archivos de archivo para indexacion y busqueda textual, aprovechando la cobertura dialectal y el reconocimiento de ingles intercalado.
- Evaluacion y generacion de datasets ASR en arabe: uso como modelo de referencia o para pseudo-etiquetado en corpus con dialectos poco representados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Conjunto de evaluacion | WER | CER |
|---|---|---|
| Open Universal Arabic ASR Leaderboard (media de sus seis test sets) | 19,81 | 6,96 |
| SADA (test) | 26,62 | 12,49 |
| Common Voice 18.0 (test) | 6,83 | 2,00 |
| MASC Clean (test) | 15,63 | 3,58 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 764 millones de parametros en fp32 el modelo ocupa aproximadamente 3,1 GB (tamano del repo), y en fp16/bf16 alrededor de 1,5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible; el modelo esta optimizado para CPU y on-device, por lo que no se especifican GPU objetivo.
- Cabe en GPU consumer: si, cualquier GPU con al menos 2-4 GB de VRAM puede alojar los pesos, aunque el diseno prioriza ejecucion en CPU.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); la libreria declarada es pytorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento o licencia de alternativas). No disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia lansy-asr-research-license-1.0: el nombre indica una licencia orientada a investigacion; deben revisarse las restricciones de uso comercial antes de desplegarlo en produccion.
- Los resultados de benchmarks son declarados por el autor y aparecen como no verificados (verified: false).
- El modelo esta limitado a arabe (con dialectos) e ingles; no se declara soporte para otras lenguas.
- No se documentan tecnicas de mitigacion de sesgos ni evaluaciones de robustez frente a ruido, acentos atipicos o audio de baja calidad.
- Como todo sistema ASR, existe riesgo de errores de transcripcion (especialmente en dialectos poco representados, como refleja el WER de 26,62 en SADA) y de alucinaciones textuales en segmentos ambiguos.
- No se dispone de informacion sobre longitud maxima de audio procesable ni sobre el comportamiento en streaming en terminos de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/collabo-tech/Lansy-ASR-Arabic-v1
