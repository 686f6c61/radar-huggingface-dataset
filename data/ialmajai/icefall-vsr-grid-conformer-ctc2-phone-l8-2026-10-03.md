# ialmajai/icefall-vsr-grid-conformer-ctc2-phone-l8-2026-10-03

## Resumen

`icefall-vsr-grid-conformer-ctc2-phone-l8-2026-10-03` es un modelo de reconocimiento visual del habla (lectura de labios, VSR) solo con vídeo, entrenado sobre el corpus GRID con la receta `egs/grid/VSR/conformer_ctc2` de icefall (k2-fsa). Lo publica el usuario `ialmajai` como sucesor de la variante BPE-58 (`icefall-vsr-grid-conformer-ctc2-bpe-58-2026-04-29`) y acompaña a un artículo en preparación.

El sistema combina un front-end AV-HuBERT Base congelado (modalidad vídeo únicamente) del que se leen los estados ocultos de la capa 8 (768 dimensiones a 25 Hz) con una cabeza Conformer-CTC de 5,3 M de parámetros y un decodificador de atención auxiliar. La salida son 34 fonemas del léxico británico de kaldi-avsr más SIL, SPN y blank, decodificados mediante un grafo HLG basado en fonemas que impone el léxico y la gramática de GRID.

Su relevancia reside en el equilibrio entre dominio y generalización: con un entrenamiento corto y fuertemente regularizado (8 épocas, dropout de 0,4) alcanza un WER del 7,14 % en hablantes no vistos de GRID y del 8,39 % en Lombard GRID en modo zero-shot, frente a la degradación a 12,7 % de una programación convencional de 30 épocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AV-HuBERT Base congelado (capa 8, 768 d, 25 Hz) + Conformer-CTC (`conformer_ctc2`, 6 capas, dim. atencion 128, 8 cabezas, FFN 1024) + decodificador de atencion auxiliar de 3 capas |
| Parametros totales | 5,3 M en la cabeza Conformer-CTC publicada (el front-end AV-HuBERT Base no se distribuye en el repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por ventana de ROI labial a 25 fps; no se declara contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), restringido al vocabulario y la gramatica de GRID |
| Licencia | research-only (hereda la licencia no comercial de AV-HuBERT de Meta) |
| Formato de pesos | PyTorch (`exp/pretrained.pt`, diccionario `{"model": state_dict}`); grafos HLG en `data/lang_phone/` |

## Arquitectura y entrenamiento

La entrada es la región de boca (ROI) alineada a una cara media de referencia mediante ajuste de similitud sobre la punta de la nariz y las esquinas de los ojos, en un lienzo de 256x256 con recorte de boca de 96x96 centre-cropped a 88x88, vídeo remuestreado a 25 fps y normalización de imagen de AV-HuBERT. El front-end es AV-HuBERT Base (`base_vox_iter5`) en modalidad vídeo, congelado, leyendo la capa 8 del transformer; según la model card, la capa 8 está en el centro de un óptimo amplio (capas 7-9) y usar la pila completa de 12 capas empeora 1,2 puntos en Lombard GRID.

La cabeza es un Conformer-CTC de icefall sin etapa de subsampling (x1), con 6 capas de encoder y un decodificador de atención de 3 capas usado solo como pérdida auxiliar (`att_rate` 0,5). Las unidades de salida son 34 fonemas derivados de un léxico de inglés británico (kaldi-avsr) más SIL, SPN y blank; el archivo `tokens_model.txt` añade las etiquetas think de inicio/fin de secuencia del decodificador (38 salidas en total). El entrenamiento dura 8 épocas con dropout 0,4 (activation dropout y layer-dropout combinados), `max_duration` de 384 s, learning rate inicial 0,003, sin SpecAugment, precisión mixta, semilla 42, y promediado de los checkpoints de las épocas 5 a 8. La programación corta está elegida deliberadamente para no degradar en dominio cruzado.

## Capacidades

- Reconocimiento visual del habla (lectura de labios) solo con vídeo: transcribe locuciones a partir de la ROI de la boca, sin señal de audio.
- Salida a nivel de fonema mediante CTC y decodificación con grafo HLG que fuerza el léxico y la gramática de GRID.
- Evaluación zero-shot sobre otro corpus (Lombard GRID, vista frontal, 54 hablantes, 5.142 enunciados) sin adaptación.
- Lectura de características de la capa 8 de AV-HuBERT con alineación a cara media (`--roi-mode meanface`).
- No hay soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio; el modelo es de modalidad vídeo exclusivamente.
- No es un modelo de lenguaje general: su vocabulario efectivo está acotado por el léxico y la gramática de GRID.

## Casos de uso

- Investigación en lectura de labios sobre GRID: reproduce los resultados del artículo con `decode.py` y los ficheros `eval/` incluidos, re-puntuando las hipótesis con los grafos HLG.
- Evaluación de robustez cross-corpus: sirve como línea base zero-shot sobre Lombard GRID para medir la degradación por dominio con 1,2x respecto al dominio propio.
- Estudio de profundidad de capas en front-ends AV-HuBERT: la configuración de capa 8 documentada permite comparar con la pila completa, que empeora 1,2 puntos.
- Desarrollo de sistemas de reconocimiento con restricciones de léxico y gramática: el HLG por fonemas demuestra cómo imponer un lenguaje acotado en el decodificado CTC, aplicable a dominios con comandos fijos.
- Extracción de características audiovisuales congeladas: la tubería ROI + capa 8 puede servir de base para entrenar otras cabezas sobre la misma representación.
- Verificación de reproducibilidad: el repositorio incluye `exp/pretrained.pt`, `data/lang_phone/`, `log/`, `tensorboard/` y las salidas de `eval/`, así como la media de tres semillas (7,15 % frente a 7,14 %).

## Benchmarks y rendimiento

Resultados declarados en el model-index oficial (`verified: false`):

| Evaluacion | Dataset | WER (%) |
|---|---|---|
| VSR, HLG one-best, semilla 42 | GRID, hablantes no vistos (s1, s2, s20, s22) | 7,14 |
| VSR, media de tres semillas (7,14 / 7,13 / 7,19) | GRID, hablantes no vistos | 7,15 |
| Por hablante s1 / s2 / s20 / s22 | GRID, hablantes no vistos | 13,75 / 5,35 / 5,38 / 4,07 |
| VSR zero-shot, sin adaptacion | Lombard GRID, vista frontal, 54 hablantes, 5.142 enunciados | 8,39 |
| De los cuales habla inducida por ruido (Lombard) / habla normal | Lombard GRID | 7,99 / 8,80 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- No se declara VRAM estimada en la información disponible. La cabeza Conformer-CTC ocupa 5,3 M de parámetros (decenas de MB en fp32), pero el front-end AV-HuBERT Base congelado domina el consumo: es un transformer Base de 12 capas con entrada audiovisual, cuya inferencia debe ejecutarse para obtener las características de la capa 8.
- GPU recomendadas: no disponible en la documentación. Por tamaño del front-end, cualquier GPU con memoria suficiente para AV-HuBERT Base (varias unidades de GB) sería viable; no se especifican modelos concretos.
- No se indica si cabe en GPU de consumo ni en cuáles.
- Opciones de despliegue: receta de icefall (`k2-fsa/icefall`, rama `grid-vsr-update` en el fork de `ialmajai`), scripts `lipreader.py` (CLI) y `decode.py` (scoring del conjunto de test de GRID). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| icefall-vsr-grid-conformer-ctc2-phone-l8 (este) | 5,3 M (cabeza) | no disponible | GRID no vistos 7,14 % WER; Lombard GRID 8,39 % WER | research-only | HF, pesos de la cabeza y grafos; front-end no incluido |
| icefall-vsr-grid-conformer-ctc2-bpe-58-2026-04-29 | no disponible | no disponible | no disponible | no disponible | HF, misma cuenta; este modelo lo sustituye |
| AV-HuBERT Base (`base_vox_iter5`) | no disponible | no disponible | no disponible | no comercial (excluye vigilancia y biometría) | GitHub de facebookresearch/av_hubert; no incluido en el repo |
| Otras alternativas VSR sobre GRID | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial. Al estar entrenada sobre características de AV-HuBERT, hereda su licencia no comercial, que además excluye usos de vigilancia y biometría.
- Dependencias externas no incluidas por licencia: el checkpoint `base_vox_iter5.pt`, el predictor dlib de 68 puntos faciales y la plantilla `20words_mean_face.npy` deben descargarse por separado.
- Acoplamiento estricto a la configuración: `--roi-mode meanface`, `--layer 8` y el léxico/HLG deben coincidir con el checkpoint; si no, la precisión se degrada de forma silenciosa sin errores.
- Dominio muy restringido: el decodificado impone el léxico y la gramática de GRID (34 fonemas de inglés británico), por lo que no generaliza a vocabulario libre ni a otros idiomas.
- Variabilidad por hablante en GRID no visto: s1 presenta un 13,75 % de WER frente al 4,07 % de s22, una dispersión de más del triple.
- Sesgos: no se documentan análisis de sesgo por género, edad o etnia; la regulación experto-indicador proviene solo de resultados agregados.
- Riesgo de alucinación en el sentido de sustituciones fonéticas: la decodificación forzada por HLG tiende a producir la palabra más probable del grafo cuando la articulación es ambigua.
- Resultados de benchmarks marcados como `verified: false`: son cifras declaradas por el autor y pueden re-puntuarse con los ficheros `eval/` incluidos.
- Entrenamiento corto (8 épocas): no se reporta comportamiento con datos fuera de GRID y Lombard GRID.

## Enlaces

- Hugging Face: https://huggingface.co/ialmajai/icefall-vsr-grid-conformer-ctc2-phone-l8-2026-10-03
- Versión anterior (BPE-58): https://huggingface.co/ialmajai/icefall-vsr-grid-conformer-ctc2-bpe-58-2026-04-29
- Repositorio AV-HuBERT (licencia): https://github.com/facebookresearch/av_hubert/blob/main/LICENSE
- Repositorio AV-HuBERT: https://github.com/facebookresearch/av_hubert
- Receta icefall VSR/GRID (upstream): https://github.com/k2-fsa/icefall/tree/master/egs/grid/VSR
- Fork de autor con la rama `grid-vsr-update`: https://github.com/ialmajai/icefall/tree/grid-vsr-update/egs/grid/VSR
- Plantilla `20words_mean_face.npy`: https://github.com/mpc001/Lipreading_using_Temporal_Convolutional_Networks/blob/master/preprocessing/20words_mean_face.npy
