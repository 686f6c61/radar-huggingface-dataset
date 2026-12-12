# jotap1101/tcc-coffee-segformer-emater

## Resumen

El modelo `jotap1101/tcc-coffee-segformer-emater` es un ajuste fino de SegFormer, concretamente de la variante `nvidia/mit-b1` (Mix Transformer B1), especializado en segmentación semántica binaria de cultivos de café a partir de imágenes satelitales Sentinel-2. Lo desarrolla João Pedro Alves en el marco de su trabajo de fin de grado en el IFSULDEMINAS, y se publica bajo licencia MIT. El problema que aborda es la delimitación automática de parcelas de café en la región de referencia EMATER (2018), una tarea relevante para agricultura de precisión, monitorización de cultivos y estimación de superficie cultivada.

Técnicamente es un modelo de visión por computador, no un modelo de lenguaje: recibe parches multiespectrales de 512x512 píxeles con cuatro bandas (B2, B3, B4 y B8 de Sentinel-2, es decir, azul, verde, rojo e infrarrojo cercano) y produce una máscara binaria de café frente a no café. La primera proyección del backbone se ha modificado para aceptar cuatro canales de entrada en lugar de tres, y la salida se reamuestrea a la resolución de entrada.

El paquete incluye cinco checkpoints independientes (`fold_0.pt` a `fold_4.pt`) correspondientes a una validación espacial k-fold de cinco dobles, lo que permite evaluar la variabilidad del rendimiento entre particiones geográficas. Es un modelo de nicho, con cero descargas en el momento de la consulta, pero con métricas de validación documentadas de forma inusualmente detallada para un repositorio de estas características.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer (encoder Mix Transformer B1, `nvidia/mit-b1`) con cabeza de decodificación ligera para segmentación semántica |
| Parametros totales | no disponible (el backbone `nvidia/mit-b1` ronda los 13-14 M, pero el total del modelo ajustado no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de 512x512 píxeles (`patch_size: 512`, múltiplo de 32) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`), cinco ficheros `fold_i.pt`; repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/mit-b1`, el encoder jerárquico de SegFormer basado en atención con reducción de complejidad (self-attention eficiente sin positional encoding fijo, con mezcla de información posicional mediante convoluciones depthwise). Sobre este backbone se monta una cabeza de decodificación de SegFormer que fusiona las características multiescala y produce el mapa de segmentación binaria. La modificación principal respecto al modelo original es la capa de proyección inicial, adaptada a `in_channels: 4` para ingerir las cuatro bandas de Sentinel-2 (B2, B3, B4, B8).

El entrenamiento se realizó con validación espacial k-fold de cinco dobles sobre la fuente de referencia EMATER (2018), región 310044. La configuración declarada incluye learning rate 1e-4, 100 épocas, batch size 16, weight decay 1e-4 y una función de pérdida compuesta con pesos unitarios de Dice, focal y boundary (pérdida de contorno). El umbral de decisión es 0,5. Cada fold contiene entre 18 y 31 parches de validación, lo que da una idea del tamaño reducido del conjunto de evaluación. No se documenta el número de tokens, la composición completa del dataset ni si hubo aumentos de datos más allá de lo implícito en el pipeline.

## Capacidades

- Segmentación semántica binaria de café en imágenes Sentinel-2 con cuatro bandas (B2, B3, B4, B8).
- Procesamiento de parches de 512x512 píxeles con salida reamuestreada a la resolución de entrada.
- Validación espacial k-fold: cinco checkpoints independientes para evaluar robustez geográfica.
- Inferencia en CPU o GPU mediante PyTorch puro (`torch.load` con `weights_only=True`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.
- No incluye decodificación especulativa ni optimizaciones de inferencia específicas.

## Casos de uso

- Monitorización de superficie cafetera: el modelo permite generar máscaras binarias de parcelas de café a partir de imágenes Sentinel-2, lo que facilita la estimación de hectáreas cultivadas por región y su evolución temporal.
- Agricultura de precisión: integrado en un pipeline de teledetección, puede alimentar sistemas de recomendación de insumos o de planificación de cosecha al delimitar las zonas productivas.
- Validación de declaraciones de cultivo: útil en organismos agrarios para contrastar superficies declaradas por agricultores frente a la evidencia satelital, con un IoU agregado de 0,688 que da una referencia cuantitativa del error esperado.
- Investigación académica en segmentación multiespectral: sirve como baseline reproducible (configuración, hashes y métricas por fold publicados) para comparar con U-Net u otras arquitecturas, tal como plantea el propio TCC.
- Detección de cambios en el uso del suelo: aplicando el modelo a series temporales de Sentinel-2 se pueden identificar transiciones entre café y otros usos, aunque requiere umbralización y post-procesado.
- Despliegue en entornos con recursos limitados: al ser un modelo ligero (repo de 0,3 GB, backbone B1) puede ejecutarse en CPU para lotes pequeños o en GPUs de consumo para procesar mosaicos completos.
- Generación de cartografía temática a escala regional: combinando los cinco folds o seleccionando el de mejor rendimiento (fold 4, IoU 0,7275) para producir mapas de café con control de incertidumbre.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de validación por fold sobre el conjunto EMATER 2018. No hay comparación con otros modelos en la información disponible.

| Fold | Parches | IoU | F1 | Precisión | Recall |
|---|---|---|---|---|---|
| 0 | 18 | 0,6362 | 0,7777 | 0,7753 | 0,7801 |
| 1 | 21 | 0,6646 | 0,7985 | 0,7750 | 0,8235 |
| 2 | 25 | 0,6645 | 0,7984 | 0,8079 | 0,7892 |
| 3 | 30 | 0,6920 | 0,8180 | 0,7991 | 0,8378 |
| 4 | 31 | 0,7275 | 0,8422 | 0,8244 | 0,8609 |
| Agregado micro | — | 0,6878 | 0,8150 | 0,8020 | 0,8285 |
| Media por fold ± desv. | — | 0,6770 ± 0,0308 | 0,8070 ± 0,0218 | 0,7963 ± 0,0191 | 0,8183 ± 0,0301 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del backbone B1 y parches de 512x512, la huella debería ser inferior a 1-2 GB en FP32, pero no se confirma en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería bastar; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX o equivalente, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: PyTorch nativo mediante `build_segformer()` del paquete `src` en `github.com/jotap1101/tcc-lab`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, el propio TCC compara SegFormer con U-Net, pero no se incluyen métricas de esa comparación en la model card. Alternativas de la misma categoría serían otros ajustes de SegFormer para segmentación multiespectral o arquitecturas U-Net aplicadas a Sentinel-2, pero no hay cifras disponibles para tabular.

| Modelo | Parámetros | Contexto/entrada | IoU café | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tcc-coffee-segformer-emater | no disponible | 512x512, 4 bandas | 0,6878 (micro) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho y altamente especializado: solo segmenta café en el dominio de Sentinel-2 y la región EMATER 2018; su generalización a otras regiones, años o sensores no está validada.
- Conjunto de validación muy reducido (18-31 parches por fold), lo que limita la significación estadística de las métricas y aumenta el riesgo de sobreajuste a la partición.
- Desviación entre folds de hasta 0,03 en IoU, lo que indica sensibilidad a la variabilidad espacial; conviene reportar incertidumbre al usar el modelo en producción.
- No es un modelo generativo: no alucina texto, pero sí puede producir falsos positivos y falsos negativos en la máscara (precisión 0,802, recall 0,829 en agregado).
- Sin sesgos lingüísticos, pero posibles sesgos geográficos y temporales derivados de la fuente EMATER 2018 y de la región 310044.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el código de inferencia depende del repositorio externo `tcc-lab`.
- No hay variantes cuantizadas ni formatos alternativos (ONNX, GGUF), lo que puede complicar el despliegue en entornos no PyTorch.
- La documentación está mayoritariamente en portugués y no cubre todos los detalles de preprocesado (normalización, orden de bandas) más allá de la referencia al fichero `normalization_stats_emater.json`.

## Enlaces

- Hugging Face: https://huggingface.co/jotap1101/tcc-coffee-segformer-emater
- Repositorio del proyecto: https://github.com/jotap1101/tcc-lab
- Modelo base: https://huggingface.co/nvidia/mit-b1
