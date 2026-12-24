# fodorad/personalitylinmult-fi-models

## Resumen

PersonalityLinMulT FI son un conjunto de pesos preentrenados para la predicción de rasgos de personalidad Big Five a partir de senales multimodales (audio, vídeo y texto), desarrollados por el autor fodorad y publicados en Hugging Face. El paquete incluye variantes que van desde modelos solo acústicos (WavLM, eGeMAPS) hasta un modelo de fusión multimodal completa (acústico + visual + textual) denominado `avt_best-ccc`.

El modelo resuelve una tarea de regresión sobre rasgos de personalidad (5 salidas continuas) evaluada sobre el corpus ChaLearn First Impressions. La arquitectura se basa en LinT (transformer lineal para una modalidad) y LinMulT (multimodal), con capas Lightning y soporte de exportación a ONNX. Los pesos se seleccionan por métrica de validación (CCC o L1) y se distribuyen mediante la librería `personalitylinmult`.

Es relevante para investigadores en computación afectiva y análisis de comportamiento que necesiten reproducir resultados del reto ChaLearn FI sin reentrenar. El repositorio ocupa 4,1 GB y contiene múltiples checkpoints listos para inferencia tanto en PyTorch como en ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LinT (monomodal) y LinMulT (multimodal), transformer con fusion por atencion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de entrenamiento de 15 s para audio) |
| Tipos de cuantizacion | no disponible (pesos en precision completa PyTorch/ONNX) |
| Idiomas soportados | no disponible |
| Licencia | chalearn-fi-derived (license: other) |
| Formato de pesos | PyTorch y ONNX (equivalentes con diferencia <1e-6) |

## Arquitectura y entrenamiento

Los modelos emplean bloques LinT y LinMulT, variantes de transformer con atencion lineal disenadas para secuencias largas. LinT procesa una sola modalidad; LinMulT fusiona multiples modalidades mediante atencion cruzada. Las variantes disponibles cubren: acustico puro con WavLM, acustico con descriptores eGeMAPS LLD (25 dimensiones a 100 Hz), combinacion WavLM + eGeMAPS, y fusion completa audio + vídeo + texto (`avt_best-ccc`).

El entrenamiento se realiza sobre el corpus ChaLearn First Impressions, con ventanas de audio de 15 s y extraccion de caracteristicas faciales y transcripciones (ASR con Whisper cuando no se proporciona transcripcion). Cada checkpoint se selecciona por una metrica concreta (CCC o 1-MAE) y se reportan tanto metricas globales como metricas por cola (clases L, M, H definidas por media ± desviacion estandar del conjunto de entrenamiento). Se incluyen lineas base (`train-mean` y `random-input_l1`) que confirman que la red aprende senal por encima de la media trivial.

## Capacidades

- Prediccion de los cinco rasgos Big Five como valores continuos (regresion multi-salida).
- Prediccion multimodal completa (audio + vídeo + texto) con `avt_best-ccc`.
- Prediccion solo acustica con WavLM, eGeMAPS o su combinacion.
- Inferencia desde audio bruto mediante `predict_from_audio` (modelos de audio) y desde media bruto mediante `predict_from_media` (solo el modelo multimodal, en ONNX).
- Deteccion y seguimiento facial automaticos en el pipeline ONNX multimodal.
- Extraccion de caracteristicas eGeMAPS mediante openSMILE (extra `[onnx]`) con normalizacion z-score precalculada.
- Integracion con servidor REST (`MODEL_ID=<id>`) y HF Space.
- Conversion automatica de checkpoint a arquitectura (LinT vs LinMulT) detectada en el propio archivo.

## Casos de uso

- Investigacion academica en computacion afectiva: reproducir metricas del reto ChaLearn FI cargando directamente cualquiera de los ids disponibles con `PersonalityModel.from_pretrained`.
- Analisis de entrevistas en video: emplear `avt_best-ccc` para obtener predicciones Big Five a partir de clips de 15 s, aprovechando la fusion de voz, expresion facial y transcripcion.
- Screening preliminar en recursos humanos: usar el modelo solo acustico (`wavlm_best-ccc`) sobre grabaciones de audio para estimar rasgos sin necesidad de vídeo ni transcripcion.
- Sistemas de evaluacion conductual en entornos controlados: integrar la inferencia ONNX en un pipeline C++/Python con `PersonalityModelONNX.from_pretrained` para desplegar predicciones de baja latencia.
- Analisis de sesgos y metricas de cola: emplear los modelos como referencia al estudiar regresion hacia la media en predicciones (bias L/H y recall L/H documentados).
- Servicio REST interno: desplegar el servidor incluido (`MODEL_ID=avt_best-ccc`) para exponer inferencia sobre clips de audio/vídeo a otros componentes del sistema.

## Benchmarks y rendimiento

Metricas publicadas en la model card sobre el conjunto de test de ChaLearn FI:

| Model id | Modalidad | Arq. | Test 1-MAE | Test CCC | Test Pearson r | Test std_ratio |
|---|---|---|---|---|---|---|
| `avt_best-ccc` | audio + visual + texto | LinMulT | 0.9074 | 0.6901 | 0.7086 | 0.9924 |
| `wavlm_best-ccc` | audio WavLM | LinT | 0.8918 | 0.5604 | 0.5609 | 1.0013 |
| `wavlm_best-l1` | audio WavLM | LinT | 0.9026 | 0.4908 | 0.5551 | 0.6106 |
| `wavlm-egemaps_ccc` | WavLM + eGeMAPS | LinMulT | 0.8856 | 0.5543 | 0.5600 | 1.0929 |
| `egemaps_ccc` | eGeMAPS | LinT | 0.8710 | 0.4908 | 0.5062 | 1.1519 |
| `egemaps_l1` | eGeMAPS | LinT | 0.8973 | 0.4461 | 0.4932 | 0.6378 |
| `random-input_l1` | ruido N(0,1) | LinT | 0.8810 | 0.0005 | 0.0039 | 0.0657 |
| `train-mean` | constante media | — | 0.8814 | 0.0000 | n/a | 0.0000 |

Metricas por cola (clases L/M/H segun media ± std de entrenamiento):

| Model id | 1-MAE L | 1-MAE M | 1-MAE H | bias L | bias H | recall L | recall H | AUC L | AUC H | tail 1-MAE |
|---|---|---|---|---|---|---|---|---|---|---|
| `avt_best-ccc` | 0.8778 | 0.9116 | 0.9179 | +0.0973 | -0.0336 | 0.424 | 0.631 | 0.871 | 0.851 | 0.8979 |
| `wavlm_best-ccc` | 0.8633 | 0.8998 | 0.8852 | +0.0984 | -0.0956 | 0.444 | 0.444 | 0.800 | 0.779 | 0.8743 |
| `wavlm_best-l1` | 0.8382 | 0.9266 | 0.8634 | +0.1588 | -0.1351 | 0.171 | 0.155 | 0.795 | 0.776 | 0.8508 |
| `wavlm-egemaps_ccc` | 0.8683 | 0.8917 | 0.8765 | +0.0747 | -0.0975 | 0.513 | 0.450 | 0.797 | 0.778 | 0.8724 |
| `egemaps_ccc` | 0.8221 | 0.8776 | 0.8899 | +0.1213 | -0.0668 | 0.369 | 0.556 | 0.769 | 0.743 | 0.8560 |
| `egemaps_l1` | 0.8288 | 0.9224 | 0.8575 | +0.1654 | -0.1410 | 0.190 | 0.151 | 0.758 | 0.737 | 0.8431 |
| `random-input_l1` | 0.7534 | 0.9296 | 0.8000 | +0.2466 | -0.2000 | 0.000 | 0.000 | 0.512 | 0.507 | 0.7767 |
| `train-mean` | 0.7693 | 0.9305 | 0.7835 | +0.2307 | -0.2165 | 0.000 | 0.000 | 0.500 | 0.500 | 0.7764 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo pesa 4,1 GB y contiene multiples checkpoints, por lo que la huella de un unico modelo es una fraccion de ese tamano.
- GPU recomendadas: no indicadas; el pipeline ONNX multimodal ejecuta detectores faciales, extractores de caracteristicas y un paso opcional de ASR (Whisper), lo que sugiere GPU con al menos varios GB de VRAM.
- Cabe en GPU de consumo: previsiblemente si para los modelos de audio puro; no confirmado para `avt_best-ccc` en ONNX con todos los extractores activos.
- Opciones de despliegue: `personalitylinmult` (PyTorch), `PersonalityModelONNX` (ONNX Runtime), servidor REST incluido y HF Space.
- Latencia y throughput: no disponibles. Se reporta que las predicciones sobre audio bruto quedan dentro de 0,015 por rasgo respecto a las metricas de test registradas.

## Comparativa con modelos similares

No se ha publicado comparativa con modelos externos en la informacion disponible. Internamente, `avt_best-ccc` supera a todas las variantes solo acusticas en 1-MAE, CCC y Pearson r, mientras que `wavlm_best-ccc` obtiene el mejor std_ratio (1,0013) frente al 0,9924 del multimodal.

## Limitaciones y advertencias

- Riesgo de regresion hacia la media: se documentan sesgos positivos en la cola L (+0,0747 a +0,1654) y negativos en H (-0,0336 a -0,1410), con recalls bajos en clases extremas.
- Licencia `chalearn-fi-derived` (license: other): restringe el uso derivado del corpus ChaLearn FI; revisar los terminos en el enlace de licencia antes de uso comercial.
- Entrenamiento solo en el dominio ChaLearn First Impressions (clips cortos de 15 s); la generalizacion a otros dominios o longitudes no esta documentada.
- Idiomas soportados no disponibles; la transcripcion se realiza con Whisper y depende del sistema externo.
- Los modelos eGeMAPS requieren openSMILE y el fichero de normalizacion `egemaps_zscore.json` para reproducir predicciones.
- La ruta ONNX multimodal (`predict_from_media`) no tiene equivalente PyTorch para extraccion en vivo.
- No se reportan parametros del modelo ni huella de VRAM; el repo tiene multiples checkpoints (4,1 GB total), no un peso unico.

## Enlaces

- Hugging Face: https://huggingface.co/fodorad/personalitylinmult-fi-models
- Licencia ChaLearn FI: https://chalearnlap.cvc.uab.cat/dataset/24/description/
- Experimentos: https://fodorad.github.io/PersonalityLinMulT/experiments.html
