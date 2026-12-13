# abnerh/phonoq-2.0-german

## Resumen

PhonoQ 2.0 German es un modelo de reconocimiento de rasgos fonologicos a nivel de trama para habla en aleman. Lo desarrolla Abner Hernandez (usuario `abnerh`) en el marco de un trabajo academico presentado en Interspeech 2026 junto con investigadores de la Friedrich-Alexander-Universitat Erlangen-Nurnberg. El modelo no transcribe texto ni genera lenguaje: devuelve, para cada trama de audio, probabilidades sobre categorias fonologicas (modo de articulacion, altura y posterioridad vocalica, lugar de articulacion y sonoridad) y una representacion condicional dura de 22 dimensiones.

Tecnicamente es un modelo hibrido: un codificador auto-supervisado `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (cuyas primeras 20 capas se congelaron durante el ajuste fino) seguido de una cabeza Conformer de 256 dimensiones ocultas, 2 capas y 4 cabezas de atencion. El checkpoint liberado corresponde a la ejecucion alemana `output_de_256d_conf_e40_a25`, epoca 21, con un macro-F1 de validacion de 0,8996. Cuenta con 318.754.966 parametros y un repositorio de 3,1 GB.

Su relevancia es de nicho pero clara: cubre una tarea (extraccion de rasgos fonologicos multiframe) poco servida por modelos generalistas, con licencia MIT y una CLI propia. Es util para investigacion en fonetica computacional, analisis de pronunciacion y sistemas de ensenanza de idiomas, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador wav2vec2 (XLSR-53 espeak) congelado en sus 20 primeras capas + cabeza Conformer (hidden 256, 2 capas, 4 cabezas) |
| Parametros totales | 318.754.966 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas; el limite practico depende de la ventana del feature extractor) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32/bf16 sin variantes GGUF publicadas) |
| Idiomas soportados | aleman (de) |
| Licencia | MIT |
| Formato de pesos | safetensors (mas `best.ckpt` para compatibilidad con la CLI) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, un codificador auto-supervisado multilingue preentrenado con 53 idiomas y ajustado con etiquetas espeak. Sobre sus representaciones se anade una cabeza Conformer ligera (256 dimensiones, 2 capas, 4 cabezas) que produce las salidas fonologicas. Durante el ajuste fino se congelaron las 20 primeras capas del codificador, lo que reduce el coste de entrenamiento y preserva las representaciones acusticas generales. El checkpoint publicado corresponde a la ejecucion alemana `output_de_256d_conf_e40_a25`, epoca 21, con macro-F1 de validacion 0,8996.

El modelo predice simultaneamente varias cabeceras: modo (9 clases: silencio, oclusiva, nasal, rotaca, fricativa, africada, aproximante, lateral, vocal), altura vocalica (3), posterioridad vocalica (3), lugar de articulacion (5) y sonoridad (2). A partir de estas probabilidades construye una representacion condicional dura de 22 rasgos por trama. La innovacion principal es el enfoque multiframe y multilingue descrito en el paper de Interspeech 2026, que generaliza el sistema PhonoQ original a varios idiomas mediante modelos de habla auto-supervisados. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion exacta del corpus ni si se aplico RLHF o DPO (no procede en una tarea de clasificacion).

## Capacidades

- Reconocimiento de rasgos fonologicos por trama: modo de articulacion, altura vocalica, posterioridad vocalica, lugar de articulacion y sonoridad.
- Salida de 22 rasgos fonologicos duros por trama (`features`, `[B, T, 22]`) con nombres de caracteristica incluidos.
- Salidas probabilisticas por cabecera: `manner_probabilities` (9), `vowel_height` (3), `vowel_backness` (3), `place_probabilities` (5), `voice_probabilities` (2).
- Alineamiento implicito con fonemas IPA en el ejemplo de la model card (por ejemplo, "Licht anmachen" con /lɪçt ʔanmaxən/).
- Procesamiento de audio mono o multicanal (se promedia a mono en el ejemplo).
- Soporte de mascara de atencion (`attention_mask`) para tramas validas.
- No soporta tool calling, agentes, generacion de texto, vision, audio generativo ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion en fonetica computacional: extraer rasgos fonologicos por trama de corpus alemanes para estudiar variacion articulatoria, procesos de asimilacion o reduccion vocalica sin anotacion manual.
- Evaluacion de pronunciacion en ensenanza de aleman: comparar las probabilidades de rasgos del alumno con las esperadas para una palabra objetivo y generar retroalimentacion sobre lugar o modo de articulacion.
- Analisis de habla patologica: cuantificar desviaciones en sonoridad, nasalidad o lugar de articulacion en pacientes con trastornos del habla, usando las probabilidades por trama como variables continuas.
- Preprocesado para sistemas de sintesis o reconocimiento: usar la representacion de 22 rasgos como caracteristica intermedia en pipelines de TTS o ASR que necesiten informacion fonologica explicita.
- Segmentacion y etiquetado fonetico asistido: la CLI `phonoq predict --pretty` permite generar alineamientos legibles tipo IPA con probabilidades por segmento, util para anotadores.
- Analisis de corpus de Common Voice: el ejemplo de la model card usa `common_voice_de_18200902.wav`, de modo que se puede procesar el corpus aleman de Common Voice para obtener rasgos fonologicos a escala.
- Docencia e investigacion reproducible: al tener licencia MIT y una CLI publicada, se puede integrar en cuadernos y pipelines academicos sin restricciones de uso comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 de validacion | 0,8996 | Ejecucion alemana `output_de_256d_conf_e40_a25`, epoca 21 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni en tareas fonologicas estandar. El unico dato numerico es el macro-F1 de validacion indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 (318,7 M de parametros) mas el coste de activaciones del codificador wav2vec2, que depende de la duracion del audio. En la practica, 2-4 GB de VRAM son suficientes para audios de decenas de segundos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Una RTX 3060, RTX 4060 o superior es suficiente. Para procesar corpus grandes en lote, una A100 o H100 acelera el throughput, pero no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU para audios cortos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo custom), y la CLI oficial `phonoq` instalada desde `git+https://github.com/abnerLing/PhonoQ-2.0.git`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoQ 2.0 German | 318,7 M | no disponible | Rasgos fonologicos por trama (de) | MIT | Hugging Face |
| PhonoQ original (TAriasVergara) | no disponible | no disponible | Rasgos fonologicos por trama | no disponible | GitHub |
| wav2vec2-xlsr-53-espeak-cv-ft | no disponible | no disponible | Reconocimiento de fonemas (multilingue) | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, tarea y licencia. El modelo base `facebook/wav2vec2-xlsr-53-espeak-cv-ft` es el antecesor directo y no produce rasgos fonologicos estructurados, solo fonemas.

## Limitaciones y advertencias

- Solo aleman: el modelo esta ajustado para aleman y no se garantiza su comportamiento en otros idiomas, aunque el codificador base sea multilingue.
- Tarea restringida: no genera texto, no responde a instrucciones y no sirve como modelo de proposito general. Su unica salida son rasgos fonologicos.
- Requiere `trust_remote_code=True`: el codigo custom de Transformers debe auditarse antes de desplegarlo en produccion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las probabilidades por trama pueden ser erroneas en audio ruidoso, con solapamiento de hablantes o con acentos no representados en el entrenamiento.
- Dependencia de la calidad del audio: el ejemplo de la model card usa Common Voice, un corpus de audio relativamente limpio; el rendimiento en grabaciones telefonicas o con ruido de fondo no esta documentado.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias del modelo base `facebook/wav2vec2-xlsr-53-espeak-cv-ft` y del codigo de la CLI antes de integrarlo en un producto.
- Sin cuantizaciones publicadas: no hay variantes GGUF ni ONNX, lo que limita el despliegue en entornos sin PyTorch.
- Modelo con muy poca adopcion (45 descargas, 0 likes en el momento de la consulta): no hay comunidad que valide resultados ni corrija errores.
- Fecha de creacion futura (2026-12-09): el repositorio esta asociado a un paper de Interspeech 2026, por lo que su ecosistema y validacion externa aun pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/abnerh/phonoq-2.0-german
- Repositorio CLI: https://github.com/abnerLing/PhonoQ-2.0
- Sistema PhonoQ original: https://github.com/TAriasVergara/PhonoQ
- Paper (Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-2735
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
