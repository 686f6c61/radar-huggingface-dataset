# dronefreak/OpenSTL-kitticaltech_simvp_convmixer_one_ep100

## Resumen

OpenSTL SimVP + ConvMixer para KITTI → Caltech Pedestrian es un checkpoint de prediccion video-espaciotemporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University). El modelo recibe 10 fotogramas consecutivos de 3×128×160 píxeles y predice el siguiente fotograma (10 → 1), una tarea de forecasting espaciotemporal propia de conduccion autonoma y videovigilancia. Este repositorio es un espejo no oficial del peso oficial `kitticaltech_simvp_convmixer_one_ep100.pth` de la release `kitti-weights` de OpenSTL, con una copia bit-identica en safetensors.

La arquitectura combina SimVP (un encoder-decoder convolucional puro para prediccion espaciotemporal, sin recurrencia ni atencion) con bloques ConvMixer en el translator, lo que reduce el coste computacional frente a alternativas tipo ConvLSTM o transformers de video. Con solo 1,53 M de parametros y 23,1 GFLOPs por inferencia, el modelo alcanza 129 FPS en el benchmark reportado, lo que lo hace apto para despliegue en tiempo real en GPUs de gama media.

El interes actual de este checkpoint es acotado pero concreto: sirve como referencia reproducible del benchmark OpenSTL para la tarea KITTI → Caltech Pedestrian, y como pieza ligera para pipelines de prediccion de video donde el coste por frame importa. No es un modelo de lenguaje ni un modelo multimodal generativo: su unica funcion es predecir el siguiente frame a partir de una secuencia corta de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ConvMixer (CNN pura, encoder-translator-decoder) |
| Parametros totales | 1.541.443 (1,53 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada (pre_seq_length = 10), 1 fotograma de salida (aft_seq_length = 1) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` (ambos incluidos) |
| Resolucion de entrada/salida | 3 × 128 × 160 (C × H × W) |
| FLOPs por inferencia | 23,1 GFLOPs |
| Throughput reportado | 129 FPS |
| Epocas de entrenamiento | 100 (schedule OneCycle) |

## Arquitectura y entrenamiento

SimVP es una arquitectura convolucional pura para prediccion espaciotemporal: un encoder que comprime la secuencia de entrada en representaciones latentes, un translator que modela la dinamica temporal y un decoder que reconstruye el fotograma futuro. En esta variante el translator incorpora bloques ConvMixer, que combinan convoluciones depthwise con mezclas de puntos para capturar dependencias espaciales y temporales sin atencion. El modelo no usa recurrencia ni mecanismos de attention, lo que simplifica el despliegue y reduce la latencia frente a ConvLSTM o transformers de video.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre el dataset KITTI raw (Geiger et al., IJRR 2013) y se evaluo sobre Caltech Pedestrian (Dollár et al., CVPR 2009), en la configuracion 10 → 1. La model card no detalla el numero total de tokens ni la composicion exacta del dataset mas alla de esas dos fuentes. No se documenta RLHF, DPO ni fine-tuning posterior: es un entrenamiento supervisado de regresion de fotogramas con perdida de reconstruccion. La innovacion tecnica principal es el uso de ConvMixer dentro del translator de SimVP para mejorar la mezcla espaciotemporal manteniendo un coste de 23,1 GFLOPs.

## Capacidades

- Prediccion de video: dado un tensor de 10 fotogramas de 3×128×160, genera el fotograma siguiente (1×3×128×160).
- Forecasting espaciotemporal en escenas de conduccion y peatones, gracias al entrenamiento sobre KITTI y evaluacion sobre Caltech Pedestrian.
- Inferencia en CPU y GPU: el forward pass esta verificado en CPU con OpenSTL v0.3.0.
- Carga estricta de pesos: el repositorio incluye un loader (`openstl_hub.py`) que reconstruye la configuracion desde el log de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No tiene modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Prediccion de trayectorias de peatones en sistemas ADAS: el modelo anticipa el siguiente fotograma de una escena de Caltech Pedestrian, lo que permite estimar el movimiento inmediato de viandantes en un horizonte de un frame y alimentar modulos de planificacion de trayectoria.
- Deteccion temprana de obstaculos en conduccion autonoma: integrado en un pipeline que procesa secuencias de 10 frames a 129 FPS, puede generar predicciones del siguiente frame para comparar con la observacion real y disparar alertas por discrepancia.
- Compresion de video predictiva: el fotograma predicho sirve como referencia para codificacion diferencial, reduciendo el residuo a transmitir en escenarios de ancho de banda limitado.
- Benchmarking reproducible de modelos espaciotemporales: al ser un checkpoint oficial de OpenSTL con metricas publicadas (MSE 174,7; SSIM 0,9232), sirve como linea base para comparar nuevas arquitecturas en la tarea KITTI → Caltech.
- Prototipado rapido en investigacion: con 1,53 M de parametros y 23,1 GFLOPs, se puede entrenar y evaluar en una sola GPU consumer, lo que facilita experimentos de ablation sobre el translator.
- Videovigilancia y analisis de flujo peatonal: el modelo puede predecir el siguiente frame en secuencias de camaras fijas para estimar densidad y direccion de movimiento de peatones.
- Educacion y demos de prediccion de video: el GIF incluido y el loader facilitan demostraciones interactivas del funcionamiento de SimVP + ConvMixer sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para la configuracion de 100 epocas (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 1,5 M | 23,1 G | 129 | 174,7 | 1854,3 | 0,9232 | 26,23 | 0,07758 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos en esta misma tabla mas alla de los valores absolutos del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (1,53 M de parametros mas activaciones de 10×3×128×160); en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para despliegue ligero. Una RTX 3060, RTX 4090, A100 o H100 no suponen cuello de botella por memoria, y el rendimiento dependera mas del ancho de banda que del compute.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos 10 anos, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; al ser una CNN pura, es compatible con exportacion a ONNX y TensorRT (no documentado en el repositorio, pero viable por la ausencia de operaciones dinamicas). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 129 FPS reportados en la documentacion de OpenSTL (hardware no especificado). En una GPU consumer moderna se espera un throughput del mismo orden o superior; no se han publicado mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + ConvMixer (este) | 1,53 M | 10 frames 3×128×160 | KITTI → Caltech, 10 → 1 | Apache-2.0 | Hugging Face (espejo) |
| SimVP base (OpenSTL) | no disponible en la informacion | 10 frames | Misma tarea, translator sin ConvMixer | Apache-2.0 | Release OpenSTL |
| ConvLSTM (linea base clasica) | no disponible en la informacion | variable | Prediccion espaciotemporal | variable | Multiples implementaciones |
| PredRNN / PredRNN++ | no disponible en la informacion | variable | Prediccion espaciotemporal | variable | Multiples implementaciones |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; la model card solo aporta las metricas absolutas de este checkpoint.

## Limitaciones y advertencias

- El modelo solo predice un fotograma futuro a partir de 10 de entrada; no soporta horizontes mas largos sin cambios en la configuracion.
- Resolucion fija de 128×160: entradas de otra dimension requieren redimensionado y pueden degradar la calidad de la prediccion.
- Entrenado sobre KITTI raw, cuyos terminos son CC BY-NC-SA 3.0 (no comercial); aunque los pesos se distribuyen con Apache-2.0, el uso comercial de los pesos puede estar restringido por las condiciones de los datos de entrenamiento.
- Riesgo de alucinacion visual: al ser un modelo de regresion de pixeles, puede generar fotogramas plausibles pero incorrectos en escenas fuera de distribucion (iluminacion, clima, geometria de camara distintos).
- Sesgos de dominio: el entrenamiento en escenas de conduccion alemana (KITTI) y la evaluacion en Caltech Pedestrian limitan la generalizacion a otras geografias, tipos de camara o entornos no viales.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones, tool calling ni agentes.
- El repositorio es un espejo no oficial; el autor no esta afiliado a OpenSTL y las metricas no han sido re-evaluadas, solo verificada la carga estricta y el forward en CPU.
- No se documentan variantes cuantizadas ni optimizaciones para despliegue en produccion.
- El checkpoint requiere la version OpenSTL v0.3.0 y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_convmixer_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KITTI: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- GIF de demostracion: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_convmixer_one_ep100/resolve/main/assets/kitticaltech_SimVP_Convmixer.gif
