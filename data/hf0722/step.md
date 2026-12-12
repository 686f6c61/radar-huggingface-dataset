# HF0722/STEP

## Resumen

STEP (StrataEdge-PSP) es un cabezal de segmentacion semantica desarrollado por el usuario HF0722 que combina un backbone DINOv3 ViT-S/16 (preentrenado en LVD-1689M) con un decodificador PSPNet de金字塔 pooling al que se anaden dos mejoras propias: fusion por capas (Strata) y supervision de bordes (Edge). El modelo resuelve segmentacion semantica densa sobre PASCAL VOC2012, con especial enfasis en la calidad de los contornos, y es relevante porque demuestra que un backbone congelado de tipo ViT self-supervised puede alcanzar mIoU competitivos entrenando solo ~3,99 millones de parametros de decodificador.

El repositorio no contiene el backbone completo (los pesos de DINOv3 estan sujetos a su propia licencia y deben obtenerse por separado), sino exclusivamente los pesos del decodificador y adaptadores en formato `.pt` de PyTorch, cargables con `torch.load(..., weights_only=True)`. El tamano del repo es de 0,2 GB y no registra descargas ni likes en el momento de la consulta.

Por su naturaleza, no es un modelo generativo ni conversacional: es un componente de vision por computador orientado a produccion de mascaras de segmentacion, pensado para integrarse en pipelines propios mediante el codigo del proyecto en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 (backbone congelado) + decodificador PSPNet con fusion Strata y rama Edge |
| Parametros totales | no disponible (solo se especifican ~3,99 M de parametros entrenables del decodificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, resolucion no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | other (pesos del decodificador; el backbone DINOv3 se rige por su propia licencia) |
| Formato de pesos | `.pt` (PyTorch, `torch.load` con `weights_only=True`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone DINOv3 ViT-S/16 preentrenado en LVD-1689M, que permanece congelado durante todo el entrenamiento. Sobre el se monta un decodificador PSPNet con金字塔 pooling, al que se incorporan dos modificaciones: (1) Strata, que fusiona ponderadamente por posicion las caracteristicas de las capas 3, 6 y 9 del ViT e inyecta el resultado de forma residual en la capa 12; y (2) Edge, que anade supervision de fronteras y una perdida auxiliar soft Dice de primer plano, reduciendo el stride de salida de 16 a 4 para refinar los contornos.

El entrenamiento se realiza en dos protocolos: PASCAL VOC2012 estandar (1.464 imagenes de train, 1.449 de val) y VOC+SBD trainaug (10.582 imagenes). Solo se optimizan aproximadamente 3,99 millones de parametros del decodificador, manteniendo el backbone congelado. El repositorio incluye variantes adicionales: seis rondas extra de aumento de datos, ajuste fino de los dos ultimos bloques del ViT y LoRA de rango 8 sobre las proyecciones Q/V de las dos ultimas capas, ademas de un cabezal de presencia de clase a nivel de imagen.

## Capacidades

- Segmentacion semantica densa por pixel sobre las 21 clases de PASCAL VOC2012.
- Refinamiento de contornos mediante supervision de bordes y salida a stride 4.
- Fusion multi-capa de caracteristicas del backbone ViT (capas 3, 6, 9 y 12).
- Prediccion de presencia de clase a nivel de imagen mediante cabezal auxiliar (`voc_presence.pt`).
- Variantes con ajuste fino parcial del backbone (ultimos dos bloques) y con LoRA de rango 8.
- No soporta tool calling, agentes, generacion de texto, vision multimodal ni capacidades multilingues.

## Casos de uso

- Segmentacion de objetos en imagenes de escenas cotidianas: el modelo produce mascaras densas sobre las 21 clases VOC, adecuado para prototipos de analisis de escena con un backbone ViT congelado y bajo coste de entrenamiento.
- Refinado de contornos en pipelines de edicion de imagen: la rama Edge y el stride 4 mejoran el mIoU en banda de borde (de 54,84 a 61,13 en VOC single-scale), util para recorte automatico y matting asistido.
- Preetiquetado para anotacion humana: las mascaras generadas pueden servir como propuesta inicial en herramientas de etiquetado, reduciendo el coste de anotacion en datasets propios.
- Investigacion en decodificadores sobre backbones congelados: el repositorio incluye multiples variantes (base, Strata, Edge, LoRA, fine-tuning parcial) que permiten reproducir y comparar estrategias de adaptacion con un presupuesto de parametros minimo.
- Deteccion de presencia de clases a nivel de imagen: el cabezal `voc_presence.pt` permite filtrar imagenes antes de la segmentacion densa en sistemas de recuperacion o triaje.
- Integracion en pipelines de vision de produccion con PyTorch: los pesos se cargan directamente con `torch.load(..., weights_only=True)` y el codigo del proyecto, lo que facilita su despliegue en servicios de inferencia existentes.

## Benchmarks y rendimiento

Resultados publicados en la model card (mIoU en %, PASCAL VOC2012):

| Protocolo | Modelo | Single-scale | 10-view | Center 10-view |
|---|---|---:|---:|---:|
| VOC train (1.464) | base (PSP original) | 84,53 | 85,09 | 86,46 |
| VOC train (1.464) | dice (StrataEdge-PSP) | 84,68 | 85,64 | 86,38 |
| VOC train (1.464) | dice + guiado RGB | 85,02 | 85,45 | 86,24 |
| trainaug (10.582) | base | 83,25 | 83,61 | 83,92 |
| trainaug (10.582) | dice | 83,39 | 83,67 | 83,82 |
| trainaug (10.582) | dual (base+dice) | 83,76 | 84,07 | 84,14 |

mIoU en banda de borde: VOC single-scale 54,84 → 61,13; trainaug single-scale 56,13 → 59,86.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo pesa 0,2 GB y el backbone ViT-S/16 es de pequeno tamano, por lo que se espera un consumo moderado.
- GPU recomendadas: no especificadas; al ser un ViT-S/16 con decodificador ligero, es probable que quepa en GPUs consumer, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: no confirmado oficialmente.
- Opciones de despliegue: PyTorch nativo mediante el codigo del proyecto (`segmentor.SegmentationHead`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros entrenables | Contexto/entrada | mIoU VOC | Licencia |
|---|---|---|---|---|---|
| STEP (StrataEdge-PSP) | DINOv3 ViT-S/16 congelado | ~3,99 M (decodificador) | imagen (resolucion no especificada) | 85,64 (10-view, VOC train) | other |
| PSPNet clasico | ResNet | no disponible | imagen | no disponible en esta ficha | BSD/academica segun implementacion |
| DeepLabv3+ | ResNet / Xception | no disponible | imagen | no disponible en esta ficha | segun implementacion |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada; la comparacion cuantitativa con alternativas queda por tanto limitada a los resultados del propio STEP.

## Limitaciones y advertencias

- El backbone DINOv3 no se distribuye en el repositorio por restricciones de licencia; es necesario obtenerlo por separado y respetar sus terminos.
- La licencia es "other": no se especifican condiciones de uso comercial, por lo que debe consultarse el repositorio antes de un despliegue en produccion.
- Entrenado exclusivamente sobre PASCAL VOC2012 (y VOC+SBD trainaug); el rendimiento fuera de ese dominio o con clases no VOC no esta garantizado.
- No es un modelo generativo: no admite prompts, texto ni conversacion.
- Riesgo de sesgo heredado del dataset VOC (clases y escenas sesgadas hacia ciertos contextos visuales).
- No se han publicado datos sobre cuantizacion, latencia ni requisitos de VRAM.
- El modelo no incluye mecanismos de calibracion de incertidumbre mas alla del cabezal de presencia de clase.

## Enlaces

- Hugging Face: https://huggingface.co/HF0722/STEP
- GitHub del proyecto: https://github.com/HF0722/STEP
