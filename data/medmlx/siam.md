# MedMLX/siam

## Resumen

SIAM (Segment It All Model) es una red de segmentación 3D basada en nnU-Net con encoder residual, desarrollada por Romain Valabregue y coautores, que segmenta tejidos de cerebro y cabeza a partir de cualquier volumen de resonancia magnética (T1, T2, FLAIR) o tomografía computarizada. El modelo se entrena sobre imágenes sintéticas generadas a partir de unas pocas plantillas craneales de alta calidad, por lo que no depende del contraste de la imagen de entrada.

La versión 0.3 incorpora una etiqueta `Anomalies` para patología y predice a 0,75 mm isotrópicos, devolviendo las etiquetas sobre la rejilla original de la imagen de entrada. El modelo produce 17 etiquetas de tejido (materia gris cortical, sustancia blanca, LCR, ventrículos, cerebelo, tálamo, pálido, putamen, caudado, accumbens, amígdala, hipocampo, duramadre, tejido vascular, cráneo, tejido blando extracraneal y anomalías).

Este repositorio de Hugging Face, mantenido por MedMLX, no es el modelo original: repaqueta los pesos publicados por los autores en Zenodo (cinco pliegues) en formato MLX para ejecutarse localmente en Apple Silicon vía Metal, con un runner en Python 3.13. Su relevancia radica en que permite inferencia 3D completa en hardware de consumo Apple con fidelidad casi exacta respecto a la implementación PyTorch de referencia (99,995 % de coincidencia de vóxeles en un T1 de cabeza completa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net con encoder residual (red convolucional 3D, `3d_fullres`, trainer `nnUNetTrainerNoDA`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana deslizante 3D con Gaussian sliding windows a paso 0,5 |
| Tipos de cuantizacion | solo float32 (no se aplica cuantizacion en la conversion) |
| Idiomas soportados | en (etiquetas en ingles) |
| Licencia | CC-BY-4.0 (pesos); codigo upstream Apache-2.0 |
| Formato de pesos | safetensors (float32), empaquetado para MLX |

## Arquitectura y entrenamiento

SIAM emplea una arquitectura nnU-Net con encoder residual, configurada en modo `3d_fullres` sin data augmentation (`nnUNetTrainerNoDA`) y entrenada durante 4000 épocas. El entrenamiento se basa en imágenes sintéticas generadas a partir de un conjunto reducido de plantillas craneales de alta calidad, lo que confiere al modelo invarianza al contraste de la imagen de entrada y permite segmentar T1, T2, FLAIR o TC con el mismo peso. La resolución de predicción es de 0,75 mm isotrópicos, y la salida se reproyecta sobre la rejilla del volumen original.

Esta portación a MLX no reentrena ni poda los pesos: convierte los cinco pliegues originales del release `pred_DS108_LcsfP_Ano` a safetensors float32, descartando el estado del optimizador y los alias duplicados del decoder. La inferencia replica `siam-pred -m 0`: reorientación a orden de vóxel RAS sin interpolación, ensamblado de los cinco pliegues con ventanas deslizantes gaussianas a paso 0,5 y sin espejado, y reorientación exacta de vuelta a la rejilla de entrada. La validación frente a PyTorch nnU-Net 2.8.1 en CPU arroja un 99,995 % de vóxeles coincidentes y Dice mínimo de 0,9996 por etiqueta (0,998 en `Anomalies`), con diferencias de probabilidad de clase de como máximo 0,004.

## Capacidades

- Segmentación 3D automática de 17 clases de tejido craneal y cerebral en MRI y CT.
- Invarianza al contraste: el mismo modelo procesa T1, T2, FLAIR y CT.
- Etiqueta `Anomalies` (clase 17) para detectar patología, incluyendo glioma en los ejemplos de la model card.
- Predicción a resolución 0,75 mm isotrópicos con devolución de etiquetas sobre la rejilla original.
- Opción `fold=` para seleccionar un pliegue individual o el ensamblado completo de cinco pliegues.
- Opción `voxel_size=` para cabezas pequeñas (por ejemplo, neonatos).
- Ejecución local en Apple Silicon vía Metal; no depende de servicios en la nube.
- Integración mediante CLI de MedMLX y servidor MCP, o vía paquete independiente `nnunet-mlx`.
- No soporta tool calling, agentes, ni generación de texto; es exclusivamente un modelo de segmentación de imagen.

## Casos de uso

- Segmentación cerebral en estudios de investigación: procesar volúmenes T1 de cabeza completa (por ejemplo, OpenNeuro ds000001) localmente en un Mac con Apple Silicon para obtener 17 etiquetas de tejido sin enviar datos a servidores externos.
- Análisis de gliomas en múltiples contrastes: aplicar el modelo a T1, T1 con contraste, T2 y FLAIR del mismo paciente usando los mismos pesos, aprovechando la invarianza al contraste para comparar segmentaciones entre secuencias.
- Estudios pediátricos o neonatales: usar `voxel_size=` para adaptar la resolución a cabezas pequeñas y mantener la calidad de segmentación.
- Investigación en neuroimagen con datos anonimizados: ejecutar sobre volúmenes con defacing (como los ejemplos CC0) manteniendo todos los datos en local, requisito habitual en comités éticos.
- Extracción de regiones de interés para pipelines de radiomica: generar máscaras de tálamo, hipocampo, amígdala o ventrículos sobre la rejilla original para posterior análisis morfolómico o estadístico.
- Comparación de contraste en cohortes: procesar un mismo paciente en T1 y CT para estudiar correspondencias anatómicas entre modalidades con un único modelo.
- Reproducibilidad metodológica: validar resultados frente a la implementación PyTorch de nnU-Net 2.8.1 usando el mismo protocolo de inferencia (cinco pliegues, ventanas gaussianas a paso 0,5).
- Prototipado docente: demostrar segmentación 3D con nnU-Net en un portátil Apple sin GPU dedicada, con una sola dependencia (`nnunet-mlx>=0.13.0`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la conversión frente a la implementación PyTorch de referencia:

| Prueba | Metrica | Valor |
|---|---|---|
| T1 cabeza completa (cinco pliegues, inferencia `siam-pred -m 0`) | Voxeles coincidentes | 99,995 % |
| T1 cabeza completa | Dice minimo (excepto `Anomalies`) | >= 0,9996 |
| T1 cabeza completa | Dice de `Anomalies` | 0,998 (<0,5 mL en cabeza sana) |
| T1 cabeza completa | Diferencia maxima de probabilidad de clase | 0,004 |
| Gliona T1 skull-stripped en LPS (pliegue 0) | Voxeles coincidentes | 99,990 % |
| Gliona T1 skull-stripped en LPS (pliegue 0) | Dice minimo | 0,9995 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 16 GB en memoria unificada para un T1 de cabeza completa; el consumo crece con el campo de visión.
- GPUs recomendadas: hardware Apple Silicon con Metal (M-series); no se indica compatibilidad con CUDA en esta portación.
- Cabe en GPU de consumo: si, en Macs Apple con al menos 16 GB de memoria unificada (MacBook Air/Pro M1/M2/M3 con 16 GB o mas, Mac Studio).
- Opciones de despliegue: paquete `nnunet-mlx>=0.13.0` (Python 3.13), CLI de MedMLX (`medmlx run siam image_path=head.nii.gz output_dir=siam`) y servidor MCP de MedMLX. La referencia PyTorch de nnU-Net 2.8.1 se usa solo como base de validacion en CPU.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio ocupa 2,8 GB en disco (pesos float32 de cinco pliegues).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural de la misma categoria, la implementación original PyTorch de nnU-Net (`siam-pred -m 0`) sirve como baseline de fidelidad, pero no se dispone de tablas comparativas con otros modelos de segmentación craneal.

| Modelo | Parametros | Contexto | Datos disponibles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIAM MLX (MedMLX/siam) | no disponible | ventana deslizante 3D | fidelidad vs. PyTorch 99,995 % | CC-BY-4.0 | Hugging Face |
| SIAM PyTorch original | no disponible | ventana deslizante 3D | no disponible | CC-BY-4.0 (pesos) / Apache-2.0 (codigo) | Zenodo y GitHub |
| Otros segmentadores de cabeza | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No validado para uso clínico; declarado por el autor como apto solo para investigación y educación.
- Licencia CC-BY-4.0: el uso comercial es posible, pero exige atribución a Valabregue et al. y citar el paper de SIAM.
- La etiqueta `Anomalies` tiene menor rendimiento que el resto (Dice 0,998 frente a >=0,9996 en tejidos normales), por lo que su uso como detector de patología es orientativo.
- El modelo procede de un único conjunto de entrenamiento sintético derivado de unas pocas plantillas: cabe esperar sesgos hacia esa anatomía de referencia y menor generalización en cabezas atípicas.
- El requisito de aproximadamente 16 GB de memoria unificada limita su ejecución en tractores Apple con menos RAM.
- Solo se distribuyen pesos en float32; no hay versiones cuantizadas que reduzcan el uso de memoria.
- El campo de visión grande aumenta el consumo de memoria; volúmenes de cabeza completa con adquisiciones de alto slice count pueden exceder los 16 GB recomendados.
- No hay soporte en la model card para GPU NVIDIA/CUDA en esta portación; el despliegue está limitado a Apple Silicon con Metal.
- El repositorio tiene 109 descargas y 0 likes; la base de usuarios todavía es escasa y puede haber cambios en la API del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/siam
- Archivos del repositorio: https://huggingface.co/MedMLX/siam/tree/main
- Pagina del modelo MedMLX: https://medmlx.org/models/siam/
- Guia de inicio MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de la portacion: https://github.com/MedMLX/nnunet-mlx
- Repositorio GitHub original SIAM: https://github.com/romainVala/SIAM
- Paper SIAM (arXiv:2605.02737): https://arxiv.org/abs/2605.02737
- Paper nnU-Net (arXiv:1809.10486): https://arxiv.org/abs/1809.10486
- Pesos originales en Zenodo: https://zenodo.org/records/17733431
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache-2.0 del codigo upstream: https://github.com/romainVala/SIAM/blob/main/LICENSE
- Dataset OpenNeuro ds000001: https://openneuro.org/datasets/ds000001
- Dataset de glioma Bartnik et al. (Zenodo 22205631): https://doi.org/10.5281/zenodo.22205631
