# Arm/mobile-sam-int8-xnnpack-executorch

## Resumen

MobileSAM es un modelo de segmentación de imágenes derivado de Segment Anything (SAM) que sustituye el codificador ViT-H pesado por un TinyViT de aproximadamente 5 millones de parámetros, manteniendo el decodificador de máscaras de SAM. Esta ficha describe la versión publicada por Arm, que cuantiza el checkpoint original a INT8 y lo exporta a formato ExecuTorch (.pte) para su despliegue en sistemas Linux de borde con CPU Arm. El modelo resuelve segmentación de instancias guiada por cajas (box-prompted instance segmentation), es decir, recibe una imagen y una caja delimitadora y devuelve la máscara del objeto contenido en ella.

La relevancia de esta variante es su orientación explícita a hardware de borde: reduce el peso del modelo de 42,685 MB a 21,744 MB (1,96x más pequeño) y rebaja el pico de memoria de 334,23 MB a 320,83 MB, con una latencia p50 de 1892,892 ms en una Raspberry Pi 5 (Cortex-A76 a 2,4 GHz). La precisión se mantiene prácticamente idéntica al modelo original: mIoU de 73,11 % frente a 73,09 % sobre COCO 2017 val con 5000 muestras.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en formato ExecuTorch y un ejemplo de inferencia en Python. Está pensado para desarrolladores que necesitan ejecutar segmentación de instancias en dispositivos con recursos limitados sin GPU dedicada, usando el delegado XNNPACK con aceleración KleidiAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT (codificador, ~5M parámetros) + decodificador de máscaras de SAM |
| Parametros totales | no disponible (checkpoint TinyViT-5M citado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024x1024) |
| Tipos de cuantizacion | INT8 dynamic post-training quantization: pesos simétricos per-channel, activaciones INT8 dinámicas per-tensor; TorchAO 8da8w en módulos Linear, PT2E dynamic INT8 en Conv2d y ConvTranspose2d |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch (.pte) |

## Arquitectura y entrenamiento

El modelo base es MobileSAM, desarrollado por Chaoning Zhang et al. (KAIST), que reemplaza el codificador de imágenes ViT-H de SAM por un TinyViT de unos 5 millones de parámetros mientras conserva el decodificador de máscaras original. Esta variante de Arm no reentrena el modelo: parte del checkpoint `weights/mobile_sam.pt` y aplica cuantización post-entrenamiento dinámica a INT8, sin necesidad de datos de calibración.

La optimización incluye varias adaptaciones de compatibilidad con el runtime: conversión a ExecuTorch, fusión de 27 módulos `Conv2d_BN` para que coincidan con los patrones de PT2E, y parcheo de `LayerNorm2d` para mantener tensores de rango 4 y permitir que XNNPACK forme particiones grandes. El delegado XNNPACK con KleidiAI cubre el 80,11 % de la computación. No se documentan datos de entrenamiento, número de tokens ni etapas de RLHF/DPO, ya que se trata de una conversión y cuantización de un modelo preentrenado, no de un entrenamiento nuevo.

## Capacidades

- Segmentación de instancias guiada por cajas: dada una imagen y una caja delimitadora, genera la máscara del objeto.
- Segmentación de imágenes a resolución de entrada 1024x1024.
- Inferencia en CPU Arm sin GPU, mediante el delegado XNNPACK y KleidiAI.
- Ejecución en formato ExecuTorch con un contrato de entrada/salida definido en `config.yaml`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- Sin soporte de agentes: es un modelo de percepción puro de un solo paso.

## Casos de uso

- Segmentación interactiva en dispositivos de borde: un usuario dibuja una caja sobre un objeto en una imagen capturada por una cámara conectada a una Raspberry Pi 5 y el modelo devuelve la máscara en aproximadamente 1,9 segundos, sin necesidad de conexión a la nube.
- Preprocesado en pipelines de visión industrial: separar objetos de interés en imágenes de inspección antes de pasarlas a un clasificador o a un sistema de conteo, aprovechando el bajo pico de memoria (320,83 MB) para ejecutarse junto a otros procesos en hardware embebido.
- Anotación asistida de datasets: generar máscaras preliminares a partir de cajas ya etiquetadas para acelerar el etiquetado manual de imágenes en proyectos de visión por computador.
- Robótica de bajo consumo: segmentar objetos señalados por un operador o por un detector de cajas previo en un robot con CPU Arm, donde no cabe un SAM completo de 600 MB ni se dispone de GPU.
- Análisis de imágenes en kioscos o terminales de borde: recortar productos o regiones concretas en capturas de cámara para tareas de inventario o control de calidad en local.
- Prototipado de aplicaciones de edición de imagen: integrar la segmentación por caja en herramientas de recorte o sustitución de fondo que deban funcionar offline en portátiles Arm o placas SBC.
- Evaluación comparativa de despliegue en borde: usar los registros de `benchmarks/` como referencia reproducible para medir latencia y memoria en nuevas plataformas Arm antes de adoptar el modelo en producción.

## Benchmarks y rendimiento

Rendimiento medido en Raspberry Pi 5 (Cortex-A76, 4 núcleos a 2,4 GHz, 8 GB de RAM, Raspberry Pi OS 64-bit basado en Debian 13 "Trixie"), ExecuTorch 1.1.0, backend CPU XNNPACK + KleidiAI, INT8, batch 1, entrada 1024x1024, 100 ejecuciones con 10 de calentamiento.

| Métrica | Baseline (FP32) | Arm-optimized (INT8) | Mejora |
|---|---:|---:|---:|
| Tamaño del modelo (MB) | 42,685 | 21,744 | 1,96x menor |
| Latencia extremo a extremo p50 (ms) | 2053,196 | 1892,892 | 1,08x más rápido |
| Latencia extremo a extremo p90 (ms) | 2064,113 | 1898,845 | 1,09x más rápido |
| Tiempo de carga del modelo (ms) | 34,061 | 42,683 | 1,25x más lento |
| Tiempo hasta la primera inferencia (ms) | 2110,23 | 1957,949 | 1,08x más rápido |
| Pico de memoria (MB) | 334,23 | 320,83 | 1,04x menos |
| Memoria media (MB) | 332,17 | 318,53 | 1,04x menos |
| Fotogramas por segundo | 0,49 | 0,53 | 1,08x |
| Delegación XNNPACK (%) | — | 80,11 | — |

Precisión sobre COCO 2017 val2017 (5000 muestras, máscaras guiadas por caja, mIoU):

| Métrica | Baseline | Arm-optimized | Cambio |
|---|---:|---:|---:|
| mIoU (%) | 73,09 | 73,11 | +0,02 pp |

El único retroceso es el tiempo de carga (1,25x más lento), atribuido a que la cuantización dinámica almacena escalas per-channel junto a los pesos, lo que aumenta el número de tensores a mapear al cargar; se paga una vez por proceso y se compensa en la primera inferencia.

## Requisitos de hardware

- Pico de memoria medido: 320,83 MB en INT8 (334,23 MB en el baseline FP32), sobre un sistema con 8 GB de RAM.
- Dispositivo de referencia: Raspberry Pi 5 con Cortex-A76 a 2,4 GHz y 8 GB de RAM.
- Clase de dispositivo objetivo: sistemas Linux de borde con CPU Arm (arm64).
- GPU: no requiere GPU; la ejecución es en CPU mediante XNNPACK y KleidiAI.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.) ni con aceleradores dedicados; el formato .pte está orientado a CPU Arm.
- Despliegue: runtime ExecuTorch 1.1.0 con delegado XNNPACK; se incluye `example.py` con dependencias fijadas en `pyproject.toml` y `uv.lock`.
- Latencia: p50 de 1892,892 ms y p90 de 1898,845 ms por inferencia a 1024x1024; throughput de 0,53 FPS.
- Tiempo de carga del modelo: 42,683 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileSAM INT8 ExecuTorch (esta ficha) | TinyViT ~5M + decodificador | Imagen 1024x1024 | mIoU 73,11 % en COCO val2017 | Apache-2.0 | Hugging Face, formato .pte |
| MobileSAM original (FP32) | TinyViT ~5M + decodificador | Imagen 1024x1024 | mIoU 73,09 % en COCO val2017 | Apache-2.0 | GitHub (checkpoint .pt) |
| SAM (ViT-H) | ~636M en el codificador | Imagen 1024x1024 | no disponible en esta información | Apache-2.0 | Repositorio oficial de Meta |
| SAM 2 | no disponible | Imagen y vídeo | no disponible en esta información | no disponible | Repositorio oficial de Meta |

La comparación directa con SAM y SAM 2 en precisión y latencia no está disponible en la información proporcionada; solo se dispone de los datos del baseline MobileSAM frente a esta versión cuantizada.

## Limitaciones y advertencias

- Solo acepta indicaciones por caja; no se documenta soporte de puntos, máscaras u otras indicaciones de prompt.
- El rendimiento medido corresponde a una Raspberry Pi 5 concreta; no se garantiza en otras plataformas Arm.
- El tiempo de carga del modelo empeora un 25 % respecto al baseline, lo que afecta a escenarios de arranque frecuente de procesos.
- Throughput bajo (0,53 FPS): no es adecuado para vídeo en tiempo real ni para cargas de alta frecuencia en el dispositivo de referencia.
- No se han documentado sesgos específicos del modelo ni evaluación de robustez ante dominios distintos de COCO; se recomienda reevaluar con datos propios antes de usar en producción.
- Riesgo de máscaras imprecisas en objetos pequeños, ocluidos o con cajas mal ajustadas, inherente al paradigma de segmentación guiada por caja.
- Sin capacidades de lenguaje, tool calling ni agentes; no debe emplearse fuera de tareas de segmentación de imágenes.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de las dependencias del runtime (ExecuTorch, XNNPACK, KleidiAI).
- El modelo se distribuye como demonstración de eficiencia en Arm; la model card indica explícitamente que los usuarios deben reevaluarlo con sus propios datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/mobile-sam-int8-xnnpack-executorch
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/mobile-sam-int8-xnnpack-executorch/mobilesam-int8-pte
- Repositorio original de MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Checkpoint original `mobile_sam.pt`: https://github.com/ChaoningZhang/MobileSAM/blob/master/weights/mobile_sam.pt
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
