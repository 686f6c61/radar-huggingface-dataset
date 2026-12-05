# dronefreak/OpenSTL-human_simvp_van_cos_ep50

## Resumen

OpenSTL-human_simvp_van_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos Human3.6M, publicado como espejo no oficial de los pesos oficiales del proyecto OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es una red neuronal convolucional recurrente para forecasting de fotogramas, concretamente la combinacion SimVP + VAN, que predice 4 fotogramas futuros a partir de 4 fotogramas observados de 256x256 píxeles en color.

El modelo resuelve el problema de la prediccion de movimiento humano a corto plazo: dado un clip de 4 frames, genera los 4 siguientes. Es relevante para investigacion en vision por computador, analisis de movimiento, compresion de video y como baseline reproducible del benchmark OpenSTL, publicado en NeurIPS 2023 Datasets and Benchmarks Track. El checkpoint tiene 37,52 millones de parametros y fue entrenado durante 50 epocas con un schedule de learning rate coseno.

Este repositorio es un espejo no oficial: el autor (dronefreak) ha convertido el `.pth` original a safetensors con verificacion bit a bit, ha anadido un `config.json` con los hiperparametros del log de entrenamiento y un loader (`openstl_hub.py`) para cargar el modelo con OpenSTL v0.3.0. Las metricas no se han re-evaluado; proceden de la documentacion oficial de OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + VAN (red convolucional espacio-temporal, no transformer) |
| Parametros totales | 37.539.843 (37,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 4 fotogramas x 3 canales x 256 x 256 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Entrada / salida | 4 x 3 x 256 x 256 → 4 x 3 x 256 x 256 |
| FLOPs | 182,0 |
| FPS | 24 |
| Epocas de entrenamiento | 50, schedule coseno |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video totalmente convolucional que prescinde de mecanismos de atencion y de recurrentes explicitas: un encoder espacial reduce la resolucion de cada fotograma, un traductor espacio-temporal modela la evolucion entre frames y un decoder reconstruye los fotogramas futuros. En esta variante, el modulo traductor se sustituye por VAN (Visual Attention Network), que emplea convoluciones de gran kernel con atencion para capturar dependencias de largo alcance de forma eficiente. El resultado es un modelo de 37,5 M de parametros con 182 FLOPs y 24 FPS de inferencia reportados.

El entrenamiento se realizo sobre Human3.6M (Ionescu et al., TPAMI 2014), un conjunto de captura de movimiento humano con video multi-camara, durante 50 epocas con schedule coseno. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de refinamiento posteriores. Las metricas publicadas (MSE 111,4; MAE 1454,5; SSIM 0,9831; PSNR 33,93; LPIPS 0,03335) provienen de la documentacion de OpenSTL y no han sido re-medidas en este espejo.

## Capacidades

- Prediccion de video a corto plazo: genera 4 fotogramas futuros a partir de 4 fotogramas de entrada a 256x256.
- Forecasting espacio-temporal de movimiento humano: modela la dinamica de articulaciones y cuerpos en secuencias de Human3.6M.
- Reconstruccion visual de alta fidelidad: SSIM de 0,9831 y PSNR de 33,93 sobre el conjunto de evaluacion reportado.
- Inferencia por lotes en GPU o CPU mediante PyTorch (forward pass verificado en CPU con OpenSTL v0.3.0).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de proposito especifico.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible de SimVP + VAN sobre Human3.6M para comparar nuevas arquitecturas espacio-temporales con las mismas metricas (MSE, SSIM, PSNR, LPIPS).
- Analisis de movimiento humano: dado un clip corto de una persona, el modelo anticipa la pose en los siguientes 4 frames, util para estudios biomecanicos o de animacion.
- Previsualizacion en pipelines de animacion y motion capture: generar fotogramas intermedios o siguientes para validar secuencias antes del renderizado final.
- Compresion de video predictiva: usar la prediccion de frames como referencia para codificar solo el residuo, reduciendo el bitrate en escenarios de baja latencia.
- Deteccion temprana de anomalias en video de vigilancia: comparar el frame predicho con el real para senalar comportamientos atipicos en entornos controlados.
- Docencia y reproduccion de benchmarks: el loader `openstl_hub.py` y el `config.json` permiten reconstruir el experimento exacto sin depender del `.pth` original.
- Robotica y planificacion visual: anticipar la evolucion de una escena a muy corto plazo como entrada para modulos de control predictivo.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint de 50 epocas (no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 37,5 M | 182,0 | 24 | 111,4 | 1454,5 | 0,9831 | 33,93 | 0,03335 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark OpenSTL para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 (37,5 M de parametros, ~150 MB de pesos, mas activaciones de 4x3x256x256).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe holgadamente en GPU consumer e incluso en CPU; el forward pass en CPU esta verificado por el autor.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 24 FPS reportados en la documentacion oficial; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + VAN (este) | 37,5 M | 4x3x256x256 → 4x3x256x256 | 4 frames | Apache-2.0 | Hugging Face (espejo) |
| SimVP original (OpenSTL) | ~13,8 M (variante base) | 4x3x256x256 → 4x3x256x256 | 4 frames | Apache-2.0 | GitHub OpenSTL |
| PredRNN / PredRNN++ | ~23 M (aprox.) | variable | variable | codigo de investigacion | repos academicos |
| ConvLSTM | ~14 M (aprox.) | variable | variable | codigo de investigacion | repos academicos |

Los datos de parametros de los modelos alternativos no estan confirmados en la informacion proporcionada y deben tomarse como orientativos; no se dispone de una comparativa de metricas homogenea publicada para este checkpoint.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice 4 frames de 256x256 a partir de 4 frames; no admite otras resoluciones, longitudes ni modalidades sin reentrenamiento.
- Entrenado exclusivamente sobre Human3.6M: el rendimiento fuera de ese dominio (otras personas, escenas, iluminacion o camaras) puede degradarse notablemente.
- Riesgo de alucinacion visual: los frames generados son plausibles pero no reales; no deben usarse como evidencia de lo ocurrido en una secuencia.
- Sesgos del dataset: Human3.6M contiene un numero limitado de sujetos y acciones en entorno de laboratorio, lo que puede introducir sesgos de pose, vestimenta o iluminacion.
- Restricciones de licencia de los datos: aunque el codigo y los pesos son Apache-2.0, Human3.6M se distribuye bajo su propia licencia academica tras registro y sus terminos pueden restringir usos comerciales del modelo entrenado. Verificar antes de desplegar en produccion.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- No apto para tareas de lenguaje, razonamiento, codigo ni agentes; carece de cualquier capacidad textual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_van_cos_ep50
- Repositorio benchmark Human3.6M del mismo autor: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos oficiales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
