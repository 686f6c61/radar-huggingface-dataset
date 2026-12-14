# Lixiaoming/RePrime

## Resumen

RePrime es una receta de alineacion de representaciones para generadores de imagen de un solo paso (one-step) de estilo Priming, desarrollada por Lixiaoming (Mingxiao Li) y publicada en arXiv. El modelo parte de la observacion de que un generador Priming se entrena con imagenes reales corrompidas (que tienen una contrapartida limpia) y con ruido puro (que no la tiene). La misma perdida de alineacion estilo REPA ayuda en la ruta de reconstruccion emparejada pero colapsa la diversidad en la ruta generativa. RePrime resuelve esto alineando unicamente la ruta emparejada con un profesor congelado DINOv2-L/14 durante el priming.

El resultado es un generador de imagenes en espacio de pixeles que produce muestras en una sola evaluacion de red (1 NFE), sin guia libre de clasificador, alcanzando FID de 1.155 en ImageNet 256x256 con la variante L. La innovacion clave es que el proyector de alineacion se descarta tras el entrenamiento, por lo que la inferencia no cambia respecto a Priming: no hay coste adicional en produccion.

Los checkpoints liberados estan pensados para investigacion en generacion one-step sobre ImageNet-256. La relevancia actual radica en que demuestra que la alineacion de representaciones puede aplicarse de forma selectiva (solo en la ruta con pares limpios) para mejorar tanto la calidad como la velocidad de convergencia de generadores de un solo paso, un regimen historicamente dificil de entrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer one-step en espacio de pixeles (estilo Priming) |
| Parametros totales | no disponible (variantes B: 16 bloques, ancho 768; L: 32 bloques, ancho 1024) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagen, parches 16x16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagen) |
| Licencia | Apache 2.0 (sujeta a ImageNet Terms of Access) |
| Formato de pesos | .pth (PyTorch, formato del codigo de entrenamiento Priming) |

## Arquitectura y entrenamiento

RePrime emplea un transformer one-step en espacio de pixeles con tokens de parche de 16x16 y una sola evaluacion de red (1 NFE). Existen dos tamanos: B (16 bloques, ancho 768) y L (32 bloques, ancho 1024). El entrenamiento de priming se realiza durante 160 epocas con corrupcion fija s=0.8, usando MSE adaptativo en pixeles mas terminos perceptuales LPIPS y ConvNeXt, optimizador Muon y EMA 0.9999. La innovacion de RePrime anade una perdida coseno token a token entre los tokens de parche del bloque 5 (B) o bloque 10 (L) de la imagen corrompida x_s y los tokens del profesor congelado DINOv2-L/14 de la imagen limpia x_0, con lambda=0.5 durante toda la ventana de priming. El proyector se descarta tras el entrenamiento, de modo que la inferencia es identica a la de Priming.

El post-entrenamiento sigue la receta oficial de Priming OT con 25.000 actualizaciones AdamW, 16 clases x 64 muestras x 128 referencias por paso y EMA 0.999. La variante RePrime-J combina reconstruccion y OT (OT cada 2 actualizaciones) durante 200.000 actualizaciones, con refinamiento opcional de 25.000 pasos OT. El protocolo de evaluacion del paper emplea 50.000 imagenes, 3 semillas, batch 32, 4 rangos, Inception en FP32 y la referencia JiT.

## Capacidades

- Generacion de imagenes condicionada por clase en ImageNet 256x256 en un solo paso (1 NFE).
- Generacion sin guia libre de clasificador (no classifier-free guidance).
- Reconstruccion de imagenes corrompidas (ruta emparejada) en checkpoints de etapa 1.
- Alineacion de representaciones con profesor DINOv2-L/14 durante el entrenamiento (no en inferencia).
- Soporte de muestreo por lotes con identificadores de clase especificos.
- Evaluacion reproducible con el protocolo oficial (FID, FDr^5) mediante scripts incluidos.
- No soporta tool calling, agentes, texto ni vision multimodal: es exclusivamente un generador de imagenes.

## Casos de uso

- Investigacion en generacion one-step: el modelo sirve como referencia reproducible para estudiar el efecto de la alineacion de representaciones en generadores de un solo paso, con checkpoints y scripts de evaluacion incluidos.
- Generacion rapida de imagenes sinteticas de ImageNet: util para aumentar datasets de investigacion en clasificacion, con 1 NFE y sin guia, lo que reduce coste computacional frente a modelos de difusion multi-paso.
- Benchmarking de FID y FDr^5: el protocolo oficial (50.000 imagenes, 3 semillas, Inception FP32) permite comparar recetas de alineacion de forma controlada.
- Estudio de la ruta de reconstruccion: los checkpoints de etapa 1 permiten analizar como la alineacion afecta a la reconstruccion de imagenes corrompidas frente a la generacion pura.
- Ablacion de recetas de post-entrenamiento: la variante RePrime-J y el refinamiento OT de 25k permiten comparar estrategias de post-entrenamiento sobre la misma base.
- Reproduccion de resultados del paper: los archivos manifest.json y los scripts eval_paper.sh facilitan la verificacion independiente de las cifras publicadas.

## Benchmarks y rendimiento

ImageNet 256x256, una evaluacion de red, sin guia libre de clasificador.

| Modelo | FID paper | FID servidor | FDr^5 paper | FDr^5 servidor | Semillas |
|---|---:|---:|---:|---:|---:|
| RePrime-L / 160 | 1.155 | 1.1549 | 6.43 | 6.4298 | 3 |
| RePrime-B / 160, block 8 | 1.268 | 1.2684 | 9.82 | 9.8179 | 3 |
| RePrime-B / 160 | 1.303 | 1.2966 | 10.20 | 10.2089 | 3 |
| RePrime-J / B, refined 25k | 1.224 | 1.2284 | 10.60 | 10.5924 | 2 |
| RePrime-J / B, native 200k | 2.47 | 2.4705 | 9.75 | 9.7465 | 1 |
| Priming-B / 160 (oficial) | 1.373 | 1.3733 | 11.27 | 11.2654 | 3 |
| Priming-L / 160 (oficial) | 1.174 | 1.1738 | 7.41 | 7.4138 | 3 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint L pesa 6,48 GB y el B 1,84 GB en precision de entrenamiento; con pesos en FP32 la huella en memoria es aproximadamente el doble del tamano del archivo.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU con 16 GB o mas permite cargar la variante L en FP32, y 8 GB bastan para la B.
- Cabe en GPU de consumo: si, la variante B (1,84 GB) en tarjetas como RTX 3060/4060/4090; la L requiere al menos 16 GB.
- Opciones de despliegue: el codigo oficial de Priming (scripts/sample.py y scripts/eval_paper.sh); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el modelo opera con 1 NFE, lo que en principio reduce el coste frente a generadores multi-paso, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FID ImageNet 256 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RePrime-L / 160 | no disponible (32 bloques, ancho 1024) | no aplica | 1.155 | Apache 2.0 | Hugging Face |
| RePrime-B / 160 | no disponible (16 bloques, ancho 768) | no aplica | 1.303 | Apache 2.0 | Hugging Face |
| Priming-L / 160 (oficial) | no disponible | no aplica | 1.174 | no disponible | referencia del paper |
| Priming-B / 160 (oficial) | no disponible | no aplica | 1.373 | no disponible | referencia del paper |

## Limitaciones y advertencias

- Entrenado exclusivamente en ImageNet-1k: las clases y la distribucion de imagenes estan limitadas a ese dataset.
- Uso previsto solo para investigacion en modelado generativo; el autor prohibe explicitamente generar contenido enganoso o danino.
- Los pesos estan sujetos a los ImageNet Terms of Access, ademas de la licencia Apache 2.0.
- No es un modelo multimodal ni de texto: no soporta prompts en lenguaje natural, tool calling ni agentes.
- El formato de checkpoint (.pth) sigue el codigo de Priming e incluye pesos online, EMA y, en etapa 1, estado del optimizador; requiere usar --weights ema para reproducir las cifras del paper.
- El checkpoint de preentrenamiento reprime_b_160.pth no es el archivo exacto exp_s1_repa160e step-200160, que ya no esta en disco, aunque corresponde a la misma receta y paso.
- Riesgo de sesgos y alucinacion visual inherente a los datos de ImageNet; no se documentan analisis de sesgo.
- No se publican cifras de latencia, throughput ni requisitos minimos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Lixiaoming/RePrime
- Pagina del proyecto: https://mingxiao-li.github.io/RePrime/
- Codigo: https://github.com/Mingxiao-Li/RePrime
- Paper (arXiv): https://arxiv.org/abs/2611.29547
- ImageNet Terms of Access: https://image-net.org/download.php
