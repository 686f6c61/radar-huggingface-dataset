# keystats/african-roads-upernet-convnext-l

## Resumen

`keystats/african-roads-upernet-convnext-l` es un modelo de segmentación semántica binaria de carreteras sobre imágenes aéreas y de satélite de África, desarrollado por keystats. Se trata de un fine-tune de `keystats/world-roads-upernet-convnext-l`, un modelo base entrenado con 46.863 teselas de 110 países en el que África se excluyó deliberadamente; este ajuste incorpora 48.836 teselas de 28 países africanos para cubrir ese vacío geográfico.

La arquitectura combina un encoder ConvNeXt-Large de timm con un decoder UPerNet de `segmentation-models-pytorch`, con 208,2 millones de parámetros y una entrada de 3x256x256 píxeles normalizada con estadísticas de ImageNet. La salida es un único canal de logits; aplicando `sigmoid` se obtiene una probabilidad de carretera por píxel.

Su relevancia radica en que la cobertura de carreteras en África es incompleta en OpenStreetMap y en que la validación se ha hecho con partición por mosaico de survey (35 mosaicos completos retenidos), lo que ofrece una estimación más honesta de la generalización a surveys no vistos que una partición por tesela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UPerNet (decoder, `decoder_channels` 256, batchnorm) + ConvNeXt-Large (encoder, `tu-convnext_large` de timm) |
| Parametros totales | 208.189.505 (208,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 3x256x256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0-odbl-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (librería `segmentation-models-pytorch`) |

## Arquitectura y entrenamiento

El modelo es un segmentador binario de dos etapas: encoder ConvNeXt-Large preentrenado de timm y decoder UPerNet con 256 canales y batch normalization. La entrada es una tesela RGB de 256x256 normalizada con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]`; la salida es un mapa de logits 1x256x256. Durante el entrenamiento se aplicó `drop_path_rate` de 0,2.

El fine-tune usó el dataset `keystats/african-roads` (48.836 teselas, 28 países africanos; 46.393 de entrenamiento y 2.443 de validación), con etiquetas derivadas de las líneas centrales `highway=*` de OpenStreetMap rasterizadas como bandas de 5 píxeles. Se entrenó 15 épocas con AdamW (lr 5e-06 en el encoder y 5e-05 en el decoder, weight decay 0,05), warmup lineal de 0,5 épocas seguido de coseno hasta cero, autocast bf16 y gradient clipping en 5,0. La aumentación consistió en las 8 orientaciones d4 más ajustes suaves de brillo y contraste. La función de pérdida combina BCE tolerante, Dice y 0,3 de clDice, con un anillo de 3 píxeles marcado como "don't care" alrededor de cada banda de etiqueta. Los pesos publicados son los de EMA (decay 0,999) de la época 8, seleccionados por `val_f1`. El learning rate se fijó deliberadamente a una décima del usado en el entrenamiento base para adaptar el modelo a la imagen africana sin sobrescribir lo aprendido en los 110 países.

## Capacidades

- Segmentación semántica binaria de carreteras píxel a píxel sobre teselas aéreas y de satélite de 256x256.
- Salida de probabilidad por píxel mediante `sigmoid` sobre un único canal de logits.
- Entrenado específicamente para cobertura geográfica africana (28 países), con el modelo base cubriendo 110 países no africanos.
- Inferencia con `segmentation-models-pytorch` mediante `smp.from_pretrained`.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Mapeo de carreteras en zonas sin cobertura de OpenStreetMap: el modelo predice la probabilidad de carretera por píxel sobre teselas aéreas de 256x256, lo que permite generar candidatos de trazado en regiones africanas donde las etiquetas `highway=*` son escasas o inexistentes.
- Actualización de inventarios viales a partir de surveys aéreos: al haberse validado con partición por mosaico de survey, el modelo está pensado para generalizar a imágenes de vuelos nuevos, por lo que encaja en flujos de procesamiento de campañas de OpenAerialMap.
- Detección de carreteras no registradas para priorizar trabajo de campo: combinando la probabilidad con umbralización por histéresis (fuerte ~0,45, débil ~0,30) y esqueletonización se obtienen líneas centrales que pueden cruzarse contra OSM para señalar vías ausentes.
- Análisis de conectividad rural: la máscara binaria de carreteras permite calcular métricas de accesibilidad y conectividad entre núcleos de población en estudios de desarrollo.
- Control de calidad de etiquetas OSM: comparando la predicción con las líneas `highway=*` existentes se pueden localizar desalineaciones o tramos incompletos en el mapa.
- Planificación de respuesta ante desastres: la extracción rápida de la red vial a partir de imágenes post-evento permite evaluar cortes y rutas alternativas en zonas con cartografía desactualizada.
- Integración en pipelines de teledetección: el modelo se carga con `segmentation-models-pytorch` y se ejecuta en GPU con bf16, por lo que puede encadenarse a flujos de teselado y mosaico existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la información disponible; se trata de un modelo de segmentación y la model card solo reporta la curva de validación propia.

| Epoca | Train loss | Val loss | Train F1 | Val F1 | Val precision | Val recall |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1.0923 | 1.0244 | 0.2579 | 0.2843 | 0.2005 | 0.4884 |
| 4 | 1.0421 | 1.0130 | 0.2717 | 0.2909 | 0.2046 | 0.5029 |
| 8 (publicada) | 1.0178 | 1.0031 | 0.2795 | 0.2949 | 0.2062 | 0.5176 |
| 12 | 1.0053 | 1.0046 | 0.2830 | 0.2939 | 0.2054 | 0.5165 |
| 15 | 1.0037 | 1.0056 | 0.2839 | 0.2932 | 0.2047 | 0.5162 |

La validación corresponde a teselas retenidas por mosaico (35 mosaicos completos), con pesos EMA y sin aumentación. El mejor `val_f1` es 0,2949 en la época 8, con precisión 0,2062 y recall 0,5176.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 208,2 M de parámetros en fp32 los pesos ocupan aproximadamente 0,83 GB, y en bf16/fp16 unos 0,42 GB, más el coste de activaciones para teselas de 256x256.
- GPU recomendadas: no disponible en la documentación; por tamaño, el modelo cabe en cualquier GPU consumer moderna con al menos 4 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no se han publicado mediciones concretas.
- Opciones de despliegue: `segmentation-models-pytorch` (carga con `smp.from_pretrained`), exportación a TorchScript/ONNX no documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna, el modelo base `keystats/world-roads-upernet-convnext-l` comparte arquitectura y número de parámetros (208,2 M) pero se entrenó con 46.863 teselas de 110 países sin incluir África; este fine-tune añade 48.836 teselas de 28 países africanos y cambia la distribución objetivo.

| Modelo | Parametros | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| `keystats/african-roads-upernet-convnext-l` | 208,2 M | 28 países africanos (fine-tune) | cc-by-4.0-odbl-1.0 | Hugging Face |
| `keystats/world-roads-upernet-convnext-l` | 208,2 M | 110 países, sin África | no disponible | Hugging Face |
| Otros modelos de segmentación de carreteras | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está hecho para imagen africana: al haber excluido África del entrenamiento base y añadirla en el fine-tune, las imágenes fuera de África quedan ligeramente fuera de la distribución de entrenamiento.
- La validación por mosaico de survey mide generalización a un survey no visto y da cifras más bajas que una partición por tesela; el `val_f1` de 0,2949 debe interpretarse en ese contexto.
- El umbralizado importa más que las probabilidades brutas: con un corte ingenuo de 0,5 el modelo sobrepredice. Se recomienda umbralización por histéresis (fuerte ~0,45, débil ~0,30) y esqueletonización si se necesitan líneas centrales.
- Las etiquetas son automáticas (líneas centrales de OpenStreetMap), no anotación manual, y pueden estar incompletas o desalineadas.
- Las licencias de las imágenes varían por tesela (CC-BY-4.0, CC-BY-NC-4.0, CC-BY-SA-4.0 o sin especificar, de contribuidores de OpenAerialMap); las etiquetas son ODbL-1.0. Hay que comprobar las teselas de origen antes de un uso comercial.
- La licencia combinada cc-by-4.0-odbl-1.0 impone obligaciones de atribución y share-alike sobre los datos derivados de OSM.
- No se han publicado datos de sesgo, latencia ni rendimiento en hardware concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keystats/african-roads-upernet-convnext-l
- Modelo base: https://huggingface.co/keystats/world-roads-upernet-convnext-l
- Dataset de fine-tune: `keystats/african-roads` (referenciado en la model card, sin URL directa en la información proporcionada)
- Librería `segmentation-models-pytorch`: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
