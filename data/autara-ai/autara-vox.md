# autara-ai/Autara-Vox

## Resumen
Autara-Vox es una suite de modelos de neurointerfaz desarrollada por Autara Research Labs que convierte senales neuronales no invasivas en habla o texto. Combina tres componentes: un decodificador de habla silenciosa libre (EMG facial y de mandibula a texto con vocabulario abierto en ingles), un alineador temporal cerebro-habla basado en CLIP temporal sobre EEG cortical, y un clasificador dual-stream de EEG puro y EMG subvocal para habla interna, pronunciada y visualizada.

El modelo resuelve dos problemas abiertos en interfaces cerebro-computador: la decodificacion de vocabulario abierto (sin vocabulario cerrado) a partir de EMG silencioso, y la alineacion de senales EEG con representaciones de habla mediante Wav2Vec 2.0 congelado. Es relevante porque publica resultados verificados Contra controles de ruido gaussiano, algo poco comun en la literatura BCI, y libera pesos y codigo bajo licencia MIT.

La arquitectura combina un stem articulatorio temporal y log-STFT, una BiGRU de 2 capas empaquetada, un Conformer enmascarado de 4 capas, CTC a nivel de caracter y destilacion a nivel de frame contra Wav2Vec 2.0 (960 h) y Log-Mel a 62,5 Hz. El tamano del repositorio es de 0,9 GB, consistente con checkpoints PyTorch (`.pt`) y no con pesos en safetensors o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer enmascarado (4 capas) + BiGRU empaquetada (2 capas) + stem dual temporal/log-STFT; alineador temporal CLIP con convoluciones dilatadas + Conformer; clasificador dual-stream con 4 centros corticales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de 62,5 Hz para Log-Mel y 50 Hz para alineacion temporal) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` en punto flotante) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento
La suite integra tres modelos independientes. `AutaraVoxFreeSpeech` procesa EMG facial y de mandibula con un stem dual (tiempo y log-STFT), una BiGRU de 2 capas empaquetada y un Conformer enmascarado de 4 capas, con salida CTC de caracteres y destilacion a nivel de frame desde un Wav2Vec 2.0 congelado entrenado con 960 h de audio, ademas de supervision Log-Mel a 62,5 Hz. `AutaraVoxBrainSpeechAligner` emplea una capa de calibracion espacial por sujeto (`SubjectSpatialLayer`), gating cortical de 4 centros, convoluciones residuales dilatadas y Conformer, con alineacion CLIP a 50 Hz contra latentes de Wav2Vec 2.0. `AutaraVoxClassifier` segmenta el EEG en 4 centros neuroanatomicos (habla/Broca, auditivo/Wernicke, visual/occipital, memoria/prefrontal) con alineamiento euclideo (EA) no supervisado por sesion y supervision profunda independiente por stream.

El entrenamiento emplea datasets publicos: Gaddy & Klein EMG para habla silenciosa, `ds004408` (19 sujetos x 20 runs, 33.839 ventanas) para cerebro-habla, `ds003655` (48 sujetos + EA) para memoria de trabajo verbal y `ds003626` para las modalidades de habla interna, pronunciada y visualizada. Se aplican sondas de verificacion cada 10 epocas frente a controles de ruido gaussiano, lo que permite cuantificar la senal real por encima del azar. No se menciona RLHF ni DPO.

## Capacidades
- Decodificacion de habla silenciosa libre (vocabulario abierto de 7.353 palabras) a partir de EMG facial y de mandibula, con 77,7 % de exactitud de caracteres en frases no vistas.
- Decodificacion de habla silenciosa pura (sin sonido) con 69,5 % de exactitud de caracteres en 141 frases no vistas.
- Decodificacion de habla articulada con EMG vocalizado (81,0 % de exactitud de caracteres).
- Alineacion temporal cerebro-habla (CLIP temporal a 50 Hz) sobre EEG cortical con Top-1 de 5,85 %, Top-5 de 15,74 % y Top-10 de 23,99 % en frases no vistas.
- Clasificacion de memoria de trabajo verbal con 61,1 % de exactitud (60,4 % Macro-F1) en 9 sujetos no vistos.
- Clasificacion de habla interna, pronunciada y visualizada con 60,9 % de exactitud en EEG puro (3 modalidades) y 68,9 % en EMG de mandibula para 4 palabras pronunciadas.
- Gating de streams (`dual`, `pure_eeg`, `jaw_only`) con supervision profunda independiente y alineamiento euclideo no supervisado por sesion.
- Generalizacion a sujetos no vistos en modo zero-shot (Top-5 de 12,29 % en `ds004408`).
- Generacion de audio `.wav` mediante demo end-to-end (`scripts/demo_free_speech.py`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje generativo).

## Casos de uso
- Comunicacion asistida para personas con ELA o sindrome de enclaustramiento: decodificacion de habla silenciosa en ingles con 69,5 % de exactitud de caracteres en frases no vistas, sin necesidad de estimulacion invasiva.
- Rehabilitacion del habla tras accidente cerebrovascular: monitorizacion de habla interna y pronunciada con 60,9 % de exactitud en EEG puro y 68,9 % en EMG de mandibula, util para seguir la recuperacion por sesion.
- Interfaz de control por pensamiento en entornos de asistencia: clasificacion de memoria de trabajo verbal en 9 sujetos no vistos con 61,1 % de exactitud, adecuada para seleccion de opciones discretas.
- Investigacion en neurociencia del lenguaje: el alineador CLIP temporal permite mapear ventanas EEG de 50 Hz contra latentes de Wav2Vec 2.0 en 33.839 ventanas de `ds004408`.
- Sistemas de comunicacion aumentativa en entornos silenciosos: el modelo de EMG silencioso funciona sin sonido, apropiado para entornos donde vocalizar no es posible.
- Prototipado de BCI no invasivo en laboratorio: la suite incluye scripts de build de datasets, entrenamiento y demo con salida `.wav`, lo que acelera la reproduccion de resultados.
- Evaluacion de senal frente a ruido: las sondas cada 10 epocas frente a controles gaussianos permiten auditar si un resultado supera el azar antes de llevarlo a produccion.

## Benchmarks y rendimiento

| Experimento | Metrica | Autara-Vox v2 | Control de ruido |
|---|---|---|---|
| Exp 3 habla libre (563 frases no vistas) | Exactitud de caracteres | 77,7 % | CER 89,1 % |
| Exp 3 habla silenciosa pura (141 frases) | Exactitud de caracteres | 69,5 % | CER 89,4 % |
| Exp 3 EMG vocalizado (422 frases) | Exactitud de caracteres | 81,0 % | no disponible |
| Exp 2 cerebro-habla (`ds004408`, 3.043 ventanas) | Top-1 / Top-5 / Top-10 | 5,85 % / 15,74 % / 23,99 % | 0,46 % / 2,66 % / 5,69 % |
| Exp 2 cerebro-habla (358 ventanas zero-shot) | Top-5 / Top-10 | 12,29 % / 18,99 % | 3,07 % / 6,98 % |
| Exp 0 memoria verbal (`ds003655`, 1.080 ensayos) | Exactitud / Macro-F1 | 61,1 % / 60,4 % | no disponible |
| Exp 1 EEG puro 3 modalidades | Exactitud / Macro-F1 | 60,9 % / 62,2 % | no disponible |
| Exp 1 EMG mandibula 4 palabras | Exactitud / Macro-F1 | 68,9 % / 68,0 % | 2,76x azar |
| Exp 1 dual 4 palabras | Exactitud / Macro-F1 | 60,4 % / 61,4 % | no disponible |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Con un repositorio de 0,9 GB y checkpoints PyTorch en punto flotante, la inferencia cabe en GPUs de consumo de 8-16 GB; no se especifica la precision de los pesos.
- GPU recomendadas: no disponibles; el ejemplo de instalacion usa `torch` con `cu124`, por lo que se asume un entorno NVIDIA con CUDA 12.4.
- GPU de consumo: cabe previsiblemente en RTX 3060, RTX 4070 y RTX 4090 por el tamano del repositorio, aunque no hay confirmacion del autor.
- Despliegue: scripts propios de Python (`scripts/demo_free_speech.py`, `scripts/train_*.py`), con `uv` y `pytest`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas con modelos equivalentes en la informacion disponible. Para contexto, los modelos de EMG a habla como el de Gaddy & Klein sobre el mismo dataset suelen reportar exactitudes de caracteres en el rango de 60-80 % en vocabulario abierto, pero no se dispone de cifras verificables en esta ficha. En EEG-habla, los enfoques habituales basados en clasificacion de vocabulario cerrado no son directamente comparables con la alineacion CLIP temporal de Autara-Vox.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el entrenamiento se limita a corpus en ingles y a un numero reducido de sujetos por experimento.
- Riesgo de alucinacion: no aplica a un modelo generativo de lenguaje, pero la decodificacion CTC puede producir palabras plausibles distintas de la intencion del sujeto, como muestra el ejemplo `"did you thing guont excepmte wey bridge"`.
- Limitaciones de idioma: solo ingles; no hay soporte multilingue.
- Limitaciones de contexto: las ventanas son fijas (62,5 Hz en Log-Mel, 50 Hz en alineacion temporal) y el rango de procesamiento continuo no se especifica.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; los datasets subyacentes (`ds004408`, `ds003655`, `ds003626`, Gaddy & Klein EMG) tienen sus propias condiciones que deben respetarse.
- Caveats para produccion: las exactitudes de 60-77 % en tareas de habla silenciosa y los Top-1 de 5,85 % en cerebro-habla son insuficientes para uso clinico directo; el modelo esta pensado para investigacion. Requiere calibracion por sujeto (`SubjectSpatialLayer`, EA) lo que implicita una fase de sesion de calibracion. No hay datos de latencia, throughput ni estabilidad a largo plazo.

## Enlaces
- Hugging Face: https://huggingface.co/autara-ai/Autara-Vox
- Paper (incluido en el repositorio): `paper/autara_vox_paper.pdf`
- Resultados de sondas: `paper/results/*_probe_ep*.json`
- Repositorio de codigo: no disponible como URL independiente; se distribuye dentro del repositorio de Hugging Face
- Demo: `scripts/demo_free_speech.py`
- Datasets de referencia mencionados: Gaddy & Klein EMG, `ds004408`, `ds003655`, `ds003626`
