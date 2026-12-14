# ialmajai/icefall-vsr-grid-conformer-ctc2-phone-l8-2026-10-03

## Resumen

El modelo `ialmajai/icefall-vsr-grid-conformer-ctc2-phone-l8-2026-10-03` es un sistema de reconocimiento visual del habla (lectura labial) entrenado sobre el corpus GRID en inglés británico. Lo desarrolla el usuario ialmajai y se construye sobre la receta `egs/grid/VSR/conformer_ctc2` de icefall, la infraestructura de entrenamiento basada en k2/FSA de k2-fsa. Sustituye una versión anterior basada en BPE-58 y constituye el sistema descrito en un preprint de arXiv en preparación.

La arquitectura es un híbrido de dos etapas: un front-end AV-HuBERT Base congelado (solo modalidad vídeo, estados ocultos de la capa 8, 768 dimensiones a 25 Hz) y una cabeza Conformer-CTC de 5,3 millones de parámetros con 6 capas de encoder, atención de 128 dimensiones y 8 cabezas, más un decodificador de atención auxiliar de 3 capas. La decodificación se realiza sobre una HLG basada en fonemas que impone el léxico y la gramática de GRID, con 37 clases CTC.

Su relevancia radica en la eficiencia del entrenamiento (8 épocas con regularización fuerte) y en la robustez cross-corpus: alcanza un WER del 7,14 % en hablantes no vistos de GRID y del 8,39 % en Lombard GRID sin adaptación, una degradación de solo 1,2x. Es un modelo de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AV-HuBERT Base congelado (capa 8) + Conformer-CTC (6 capas encoder, 3 capas decoder auxiliar) |
| Parametros totales | 5,3 M (solo la cabeza Conformer-CTC; el front-end AV-HuBERT no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de vídeo; `max_duration` 384 s en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés británico, léxico kaldi-avsr) |
| Licencia | research-only (other; front-end AV-HuBERT bajo licencia no comercial de Meta) |
| Formato de pesos | PyTorch (`exp/pretrained.pt`, dict `{"model": state_dict}`); grafos L/HLG compilados en `data/lang_phone/` |

## Arquitectura y entrenamiento

El pipeline procesa ROIs de boca alineadas a una cara media de referencia (ajuste de similitud sobre punta de nariz y esquinas de ojos, lienzo de 256x256, recorte de boca de 96x96 centrado a 88x88), vídeo remuestreado a 25 fps y normalización de imagen de AV-HuBERT. El front-end AV-HuBERT Base (`base_vox_iter5`) se usa congelado y solo en modalidad vídeo; se leen los estados de la capa 8 (768 dimensiones, 25 Hz), que según el autor se sitúa en el centro de un óptimo amplio (capas 7-9). Leer la pila completa de 12 capas empeora 1,2 puntos en Lombard GRID.

La cabeza Conformer-CTC elimina la etapa de subsampling (x1) y consta de 6 capas de encoder con dimensión de atención 128, 8 cabezas y feed-forward 1024, más un decodificador de atención de 3 capas usado solo como pérdida auxiliar (`att_rate` 0.5). Las unidades de salida son 34 fonemas + SIL + SPN + blank, decodificadas mediante una HLG fonémica que impone el léxico y la gramática de GRID. El entrenamiento usa 8 épocas, dropout 0.4 (activation dropout y layer-dropout combinados), `max_duration` 384 s, lr inicial 0.003, sin SpecAugment, precisión mixta y semilla 42, promediando los checkpoints de las épocas 5-8. El autor señala que una programación convencional de 30 épocas con dropout 0.1 logra un WER in-domain similar pero degrada a 12,7 % en Lombard GRID, lo que justifica el régimen corto y fuertemente regularizado.

## Capacidades

- Reconocimiento visual del habla (lectura labial) a partir de vídeo, sin audio.
- Decodificación CTC con restricción de léxico y gramática mediante HLG fonémica.
- Salida a nivel de fonema (34 fonemas + SIL + SPN + blank) y a nivel de palabra tras la HLG.
- Robustez cross-corpus sin adaptación (evaluado en Lombard GRID).
- Procesamiento de habla inducida por ruido Lombard y habla normal.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés británico.

## Casos de uso

- Investigación en lectura labial: reproducción de los resultados del paper con los decodificados incluidos en `eval/`, permitiendo re-puntuar cada cifra de WER de forma independiente.
- Evaluación de robustez cross-corpus: uso del checkpoint como línea base zero-shot sobre Lombard GRID (8,39 % WER) para comparar futuras adaptaciones o fine-tunings.
- Estudio de representaciones de AV-HuBERT: análisis de la capa 8 como punto óptimo frente a la pila completa de 12 capas, útil para investigar qué información fonética codifican las capas intermedias.
- Reconocimiento asistido en entornos ruidosos: el modelo mantiene un WER del 7,99 % en habla Lombard, lo que lo hace adecuado como componente de investigación en sistemas que deban operar cuando el audio es poco fiable.
- Docencia y reproducción de recetas icefall: la receta `conformer_ctc2` con HLG fonémica sirve como ejemplo práctico de entrenamiento CTC con k2/FSA y grafos HLG.
- Prototipado de interfaces de lectura labial: el script `lipreader.py` permite reconocer un vídeo individual con una sola invocación, útil para validar pipelines de preprocesado de ROI antes de escalar.
- Comparación de esquemas de tokenización: la sustitución de la versión BPE-58 por el léxico fonémico ofrece un punto de comparación controlado para estudiar el efecto de la unidad de salida en el WER.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Evaluación | WER (%) |
|---|---|
| GRID hablantes no vistos (s1, s2, s20, s22), HLG one-best, seed 42 | 7,14 |
| Misma evaluación, media de tres semillas (7,14 / 7,13 / 7,19) | 7,15 |
| Por hablante: s1 / s2 / s20 / s22 | 13,75 / 5,35 / 5,38 / 4,07 |
| Lombard GRID vista frontal, 54 hablantes, 5.142 enunciados, zero-shot | 8,39 |
| De los cuales habla inducida por ruido (Lombard) / habla normal | 7,99 / 8,80 |

La degradación de in-domain a cross-corpus es de 1,2x. Los decodificados completos están incluidos en `eval/` para permitir re-puntuar cada resultado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la cabeza Conformer-CTC tiene solo 5,3 M de parámetros, pero el front-end AV-HuBERT Base congelado domina el consumo.
- GPU recomendadas: no disponible; por el tamaño del front-end, una GPU consumer reciente (RTX 3090/4090) debería ser suficiente, aunque el autor no lo especifica.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo, pero no confirmado en la información disponible.
- Opciones de despliegue: scripts de la receta icefall (`conformer_ctc2/lipreader.py` para un vídeo, `conformer_ctc2/decode.py` para evaluar GRID); requiere k2, el checkpoint AV-HuBERT y el predictor dlib de 68 landmarks.
- Latencia y throughput: no disponibles.
- Dependencias externas no incluidas por licencia: `base_vox_iter5.pt` (AV-HuBERT), predictor dlib y plantilla `20words_mean_face.npy`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER GRID | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| icefall-vsr-grid-conformer-ctc2-phone-l8 (este) | 5,3 M (cabeza) + AV-HuBERT Base | no disponible | 7,14 (unseen speakers) | research-only | Hugging Face |
| icefall-vsr-grid-conformer-ctc2-bpe-58-2026-04-29 | no disponible | no disponible | no disponible en la información | research-only | Hugging Face (versión anterior, sustituida) |
| AV-HuBERT Base (front-end original) | no disponible | no disponible | no disponible | no comercial (Meta) | GitHub facebookresearch/av_hubert |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda limitada al modelo principal.

## Limitaciones y advertencias

- Licencia research-only: el front-end AV-HuBERT de Meta es no comercial y excluye explícitamente vigilancia y uso biométrico; la cabeza hereda estas restricciones.
- El checkpoint AV-HuBERT, el predictor dlib y la plantilla de cara media no se distribuyen en el repositorio por licencia; hay que descargarlos por separado.
- Solo inglés británico y vocabulario restringido al léxico y la gramática de GRID; no es un sistema de reconocimiento abierto.
- Solo modalidad vídeo: no aprovecha audio, lo que limita su uso en escenarios donde el audio está disponible y es fiable.
- Tres ajustes deben coincidir con el checkpoint (`--roi-mode meanface`, `--layer 8` y el léxico/HLG fonémico); si no coinciden, la precisión degrada en silencio sin lanzar error.
- Riesgo de alucinación: la HLG impone gramática y léxico, por lo que las salidas fuera del vocabulario GRID no son representables y pueden producir sustituciones forzadas.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Sesgos conocidos: no documentados en la información disponible; la evaluación por hablante muestra un WER notablemente superior en s1 (13,75 %) frente al resto.
- No apto para producción: es un artefacto de investigación con 0 descargas y sin pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ialmajai/icefall-vsr-grid-conformer-ctc2-phone-l8-2026-10-03
- Versión anterior BPE-58: https://huggingface.co/ialmajai/icefall-vsr-grid-conformer-ctc2-bpe-58-2026-04-29
- Receta icefall (rama grid-vsr-update): https://github.com/ialmajai/icefall/tree/grid-vsr-update/egs/grid/VSR
- Receta icefall upstream (versión BPE): https://github.com/k2-fsa/icefall/tree/master/egs/grid/VSR
- Repositorio AV-HuBERT: https://github.com/facebookresearch/av_hubert
- Licencia AV-HuBERT: https://github.com/facebookresearch/av_hubert/blob/main/LICENSE
- Plantilla de cara media (20words_mean_face.npy): https://github.com/mpc001/Lipreading_using_Temporal_Convolutional_Networks/blob/master/preprocessing/20words_mean_face.npy
