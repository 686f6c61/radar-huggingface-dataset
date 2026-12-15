# MHkhan50/fracatlas-convnext-tiny

## Resumen

FracAtlas fracture classifier es un modelo de clasificación de imágenes de radiografías musculoesqueléticas para la detección de fracturas, desarrollado por Muzammal Hussain (MHkhan50) y publicado en Hugging Face. Se trata de un fine-tuning de ConvNeXt-Tiny (inicializado desde `convnext_tiny.fb_in22k_ft_in1k`) sobre el dataset FracAtlas, que cubre radiografías de mano, pierna, cadera y hombro. El repositorio incluye además un detector de cajas YOLO11s entrenado con la misma partición de datos.

Ambos modelos se distribuyen en formato ONNX para inferencia ligera, junto con los pesos originales en PyTorch/timm. El modelo resuelve la tarea de clasificación binaria a nivel de imagen (fractura sí/no) con una salida de logit único y calibración por temperatura, e incluye un mecanismo de abstención cuando la confianza es inferior a 0,8. Es relevante porque ofrece un pipeline reproducible y de código abierto (licencia MIT) para investigación en imagen médica, con métricas de calibración y umbrales documentados.

El modelo está explícitamente marcado como "solo para investigación, no es un dispositivo médico" y no debe usarse para atención al paciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (clasificador) + YOLO11s (detector) |
| Parametros totales | no disponible (ConvNeXt-Tiny tiene ~28 M; el dato no se indica en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 384x384 en clasificador, 640x640 en detector) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y PyTorch sin cuantizar) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`convnext_tiny_fracatlas.onnx`, `yolo11s_fracatlas.onnx`) y PyTorch/timm (`convnext_tiny_fracatlas.pt`) |

## Arquitectura y entrenamiento

El clasificador es un ConvNeXt-Tiny fine-tuneado desde los pesos `convnext_tiny.fb_in22k_ft_in1k` de timm, con una única clase de salida (logit de fractura). El preprocesado convierte la radiografía a escala de grises, redimensiona el lado mayor a 384 px manteniendo aspecto, rellena con negro centrado hasta 384x384, escala a [0, 1], replica a tres canales y normaliza con media y desviación estándar de ImageNet. La probabilidad se obtiene como `sigmoid(logit / T)` con temperatura T = 1,751, y el umbral de decisión (Youden sobre validación) es 0,370.

El detector YOLO11s se entrenó sobre la misma partición de FracAtlas y produce cajas en formato `[cx, cy, w, h, score]` sobre entradas de 640x640, requiriendo NMS posterior. El modelo liberado corresponde a la semilla 1 de tres, seleccionada por AUROC de validación (0,941); el conjunto de test no se usó para ninguna decisión. La exportación ONNX coincide con PyTorch hasta 3,0e-06 de diferencia absoluta máxima. El entrenamiento se realizó sobre FracAtlas (Abedeen et al., 2023, *Scientific Data* 10:521), un dataset de tres hospitales de Bangladés con licencia CC BY 4.0.

## Capacidades

- Clasificación binaria de fractura a nivel de imagen en radiografías musculoesqueléticas (mano, pierna, cadera, hombro).
- Detección de cajas delimitadoras de fractura mediante el modelo YOLO11s incluido.
- Salida calibrada por temperatura con umbral configurable (0,370 por defecto) y umbral de abstención (confianza < 0,8 implica derivar a un clínico).
- Inferencia en ONNX Runtime y en PyTorch/timm con el mismo preprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión puro).
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Triaje preliminar en investigación: el clasificador puede priorizar radiografías con probabilidad alta de fractura en estudios retrospectivos, usando el umbral de 0,370 y la abstención por debajo de 0,8 para separar casos dudosos.
- Validación de pipelines de imagen médica: sirve como referencia reproducible (MIT, ONNX, preprocesado documentado) para comparar nuevas arquitecturas contra una línea base con AUROC de 0,917 en test.
- Detección y localización aproximada de fracturas: el YOLO11s incluido permite obtener cajas delimitadoras para visualización o anotación asistida, aunque con mAP@0,5 de 0,321 y fiabilidad inferior al clasificador.
- Educación y demos interactivas: el Space `fracture-xray-check` permite probar el modelo en navegador para formación o divulgación sobre limitaciones de la IA médica.
- Investigación en calibración: el modelo publica ECE de 0,050 tras escalado por temperatura y una tasa de derivación del 14 %, útil como caso de estudio de incertidumbre en clasificación médica.
- Análisis de sesgo y generalización: al provenir de un único dataset de tres hospitales de Bangladés, es un punto de partida para estudiar degradación en dominios externos (otros dispositivos, hospitales o grupos de edad).

## Benchmarks y rendimiento

Resultados en el split de test reservado (614 imágenes, 109 con fractura) para la semilla liberada:

| Metrica | Valor |
|---|---|
| AUROC | 0,917 |
| Sensibilidad (umbral 0,370) | 0,75 |
| Especificidad (umbral 0,370) | 0,93 |
| Sensibilidad a 90 % especificidad | 0,77 |
| ECE tras escalado por temperatura | 0,050 |
| Imagenes derivadas (confianza < 0,8) | 14 % |
| mAP@0,5 del detector (YOLO11s) | 0,321 |

Comparativa de ensambles de tres semillas (logits promediados), AUROC con intervalos bootstrap del 95 %:

| Modelo | AUROC [IC 95 %] |
|---|---|
| CNN pequena | 0,809 [0,763, 0,852] |
| ConvNeXt-Tiny | 0,928 [0,891, 0,957] |
| DINOv2-S frozen probe | 0,873 [0,833, 0,909] |
| DINOv2-S fine-tuned | 0,902 [0,865, 0,934] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,3 GB) y la arquitectura ConvNeXt-Tiny, la inferencia en ONNX cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna de consumo; el dato exacto no está publicado.
- Opciones de despliegue: ONNX Runtime (documentado en el ejemplo de la model card), PyTorch/timm, y el Space de Hugging Face para pruebas en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | AUROC test (ensemble 3 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FracAtlas ConvNeXt-Tiny (este) | ConvNeXt-Tiny | 384x384 | 0,928 [0,891, 0,957] | MIT | Hugging Face (ONNX + PyTorch) |
| CNN pequena (misma benchmark) | CNN | no disponible | 0,809 [0,763, 0,852] | no disponible | no disponible |
| DINOv2-S frozen probe | ViT (DINOv2-S) | no disponible | 0,873 [0,833, 0,909] | no disponible | no disponible |
| DINOv2-S fine-tuned | ViT (DINOv2-S) | no disponible | 0,902 [0,865, 0,934] | no disponible | no disponible |

Las alternativas comparadas provienen del mismo benchmark del autor; no se han identificado en la información proporcionada otros modelos públicos comparables de detección de fracturas en FracAtlas con los que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- FracAtlas no incluye identificadores de paciente, por lo que la partición es por imagen; imágenes del mismo paciente pueden aparecer en entrenamiento y test, lo que puede inflar las métricas.
- Un único dataset de tres hospitales de Bangladés, sin validación externa; se espera un rendimiento inferior en otros hospitales, dispositivos, pacientes pediátricos o partes del cuerpo no presentes en FracAtlas.
- Cadera y hombro tienen pocas fracturas en test; las métricas por región son inciertas.
- Las cajas del detector son mucho menos fiables que la puntuación de imagen del clasificador (mAP@0,5 de 0,321).
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: sensibilidad de 0,75 implica que aproximadamente una de cada cuatro fracturas no se detecta al umbral por defecto.
- Restricción de uso: marcado como "solo para investigación, no es un dispositivo médico"; no debe usarse para atención al paciente ni como diagnóstico.
- La licencia MIT permite uso comercial de los pesos, pero el dataset FracAtlas es CC BY 4.0 y el uso clínico requiere validación regulatoria adicional no cubierta por la licencia.
- No se documentan sesgos específicos por sexo, edad o etnia más allá de la limitación de dominio geográfico.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/fracatlas-convnext-tiny
- Repositorio del benchmark: https://github.com/MHKhan50/fracatlas-fracture-benchmark
- Demo en navegador (Space): https://huggingface.co/spaces/MHkhan50/fracture-xray-check
- Paper del dataset FracAtlas: https://doi.org/10.1038/s41597-023-02432-4
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Perfil del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
