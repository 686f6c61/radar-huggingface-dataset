# berkimren/adherent-nsc-phase-contrast-yolo26s-seg-640-v1

## Resumen

El modelo `adherent-nsc-phase-contrast-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren para detectar y segmentar células madre neurales adherentes en imágenes de microscopía de contraste de fase. Resuelve un problema concreto de bioimagen: la cuantificación automática de células en cultivos de células madre neurales (NSC), una tarea habitual en laboratorios de neurobiología que tradicionalmente requiere anotación manual.

El modelo parte de pesos preentrenados en COCO y se ha ajustado fino durante hasta 100 épocas a resolución de 640 píxeles sobre un conjunto de datos de 93 imágenes de microscopía Incucyte S3 a 20x, con 5.831 instancias de células completas (clase única `nsc_cell`), incluyendo co-cultivos con células endoteliales bEnd.3. La segmentación se realiza mediante máscaras poligonales convertidas desde máscaras de instancia enteras.

Es relevante porque ofrece un baseline reproducible y ligero (variante S de YOLO26) para segmentación de células en imágenes de contraste de fase, un dominio donde los modelos genéricos de segmentación suelen fallar por la baja relación señal-ruido y la ausencia de bordes nítidos. El modelo está publicado con licencia AGPL-3.0 y pesos en formato `.pt` de Ultralytics.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias de una etapa, basado en CNN) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantización | no disponible (pesos `.pt` en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen; etiquetas de clase en inglés: `nsc_cell`) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de una etapa que predice simultáneamente cajas delimitadoras y máscaras de instancia a partir de una imagen de entrada de 640×640 píxeles. Se inicializó desde pesos preentrenados en COCO y se ajustó fino durante hasta 100 épocas en una única GPU sobre el conjunto de datos `berkimren/adherent-nsc-phase-contrast-yoloseg`.

Los datos de entrenamiento proceden del conjunto de Carrillo-Barberà et al. (2026, Zenodo, DOI 10.5281/zenodo.24634284, CC BY 4.0): 93 imágenes de microscopía de contraste de fase (Incucyte S3, objetivo 20x) con 5.831 instancias de células completas de la clase `nsc_cell`, incluyendo co-cultivos con células endoteliales bEnd.3. Las máscaras de instancia enteras se convirtieron a polígonos (ratio de área mediana 1,00; se descartaron 4 fragmentos diminutos). Se mantuvo la partición original `cell_pooled` del conjunto fuente: 71 imágenes de entrenamiento y 22 de validación, divididas por campo de visión. El entrenamiento se realizó en la plataforma EVREN. No se documenta el uso de RLHF, DPO ni técnicas de alineación, al no tratarse de un modelo de lenguaje.

## Capacidades

- Segmentación de instancias de células madre neurales adherentes en imágenes de microscopía de contraste de fase, con una única clase (`nsc_cell`).
- Predicción conjunta de cajas delimitadoras y máscaras poligonales por instancia.
- Funciona sobre imágenes de cultivo celular de 640 px de resolución, incluyendo co-cultivos con células endoteliales bEnd.3.
- Inferencia mediante la librería Ultralytics (`YOLO(...).predict(...)`), con salida visualizable (`results[0].show()`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión general fuera del dominio de microscopía entrenado.

## Casos de uso

- **Cuantificación automática de células en cultivos de NSC**: el modelo segmenta instancias celulares en imágenes de contraste de fase para contar células y estimar área o confluencia, sustituyendo el conteo manual en experimentos de proliferación o diferenciación.
- **Análisis de co-cultivos NSC/bEnd.3**: al haberse entrenado con co-cultivos, permite segmentar células madre neurales en presencia de células endoteliales, un escenario habitual en estudios de nicho vascular.
- **Monitorización de cultivos en vivo (live-cell imaging)**: las imágenes de Incucyte S3 son de adquisición seriada; el modelo puede aplicarse a series temporales para seguir cambios en número y morfología celular a lo largo del tiempo.
- **Pipeline de cribado de fármacos**: integrado en un flujo de análisis por lotes, permite procesar placas de microscopía y extraer métricas por campo de visión para comparar condiciones experimentales.
- **Generación de máscaras para reentrenamiento o curación de datos**: las predicciones del modelo pueden servir como preanotaciones para revisión humana y ampliación del conjunto de datos anotado.
- **Prototipado rápido en laboratorio**: al ser un modelo ligero (variante S) con inferencia en GPU de consumo, permite validar hipótesis de segmentación en estaciones de trabajo sin infraestructura de servidor.
- **Control de calidad de imágenes de microscopía**: la detección de instancias puede usarse para señalar campos con densidad celular anómala o imágenes fuera de foco (con las limitaciones propias de un modelo entrenado solo para segmentación).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Métrica | Caja (box) | Máscara (mask) |
|---|---|---|
| mAP@50 | 60,8 % | 59,5 % |
| mAP@50-95 | 25,8 % | 21,9 % |
| Precisión | 67,3 % | 66,0 % |
| Recall | 53,7 % | 54,1 % |

Resultados por clase:

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| `nsc_cell` | 60,7 % | 68,3 % | 53,5 % |

Métricas del model-index oficial:

| Métrica | Valor |
|---|---|
| box mAP@50 | 0,60834 |
| box mAP@50-95 | 0,25806 |

No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; por el tamaño de la variante S de YOLO26-SEG a 640 px, es esperable que quepa en GPUs de consumo con pocos GB de VRAM, pero el dato no está documentado.
- **GPU recomendadas**: no disponible; el entrenamiento se realizó en 1 GPU sin especificar modelo.
- **GPU de consumo**: no se documenta compatibilidad explícita, aunque el tamaño del repositorio (0,0 GB) y la variante S sugieren que es viable en GPUs de consumo; no confirmado por el autor.
- **Opciones de despliegue**: librería Ultralytics (`YOLO` + `predict`), con descarga de pesos mediante `huggingface_hub.hf_hub_download`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia de categoría, el modelo se sitúa frente a otros segmentadores de instancia de una etapa (otras variantes de YOLO-SEG o modelos tipo Mask R-CNN) y frente a modelos de segmentación celular específicos de microscopía, pero no hay datos de rendimiento de esos alternativas en la información disponible para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adherent-nsc-phase-contrast-yolo26s-seg-640-v1 | no disponible | imagen 640 px | box mAP@50 60,8 %; mask mAP@50 59,5 % | AGPL-3.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos y dominio limitado**: entrenado exclusivamente con 93 imágenes de un único equipo (Incucyte S3, 20x) y un único tipo celular (`nsc_cell`); el rendimiento puede degradarse con otras modalidades de microscopía, aumentos, iluminaciones o tipos celulares.
- **Riesgo de falsos negativos**: el recall es moderado (53,7 % en cajas, 54,1 % en máscaras), por lo que pueden perderse células, especialmente en zonas densas o con bajo contraste.
- **Precisión de máscaras limitada**: el mask mAP@50-95 es 21,9 %, indicando que los contornos segmentados son aproximados y no aptos para mediciones morfológicas de alta precisión sin revisión.
- **Conjunto de validación pequeño**: 22 imágenes de validación; las métricas tienen alta varianza y no están verificadas (`verified: false`).
- **Licencia AGPL-3.0**: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del conjunto de datos.
- **Sin soporte multilingüe ni de texto**: no es un modelo de lenguaje; no debe esperarse razonamiento, generación de texto ni tool calling.
- **Formato único**: solo se publican pesos `.pt`; no hay variantes cuantizadas ni exportaciones a otros formatos documentadas.
- **Uso en producción**: requiere validación en el dominio concreto del laboratorio antes de emplearlo en decisiones experimentales, dado el tamaño reducido del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/adherent-nsc-phase-contrast-yolo26s-seg-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/adherent-nsc-phase-contrast-yoloseg
- DOI del conjunto de datos (Zenodo): https://doi.org/10.5281/zenodo.24634284
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/faz-kontrast-mikroskobunda-yapiskan-sinir-kok-yolo26s-seg
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
