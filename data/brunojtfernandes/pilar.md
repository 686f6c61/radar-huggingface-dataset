# brunojtfernandes/PILAR

## Resumen

PILAR (Pyramidal Inhibitory Lightweight Autoassociative Reconstruction) es un método de detección de anomalías visuales orientado a inspección industrial con restricciones de coste computacional. Lo desarrolla Bruno J. T. Fernandes y se publicó en *Discover Artificial Intelligence* (2026). El repositorio de Hugging Face no contiene pesos del modelo en sí, sino el código fuente y los resultados de referencia que acompañan al artículo; los checkpoints entrenados se distribuyen en un repositorio separado (`brunojtfernandes/PILAR-MVTec-AD`).

El enfoque es reconstructivo: el modelo aprende a reconstruir imágenes normales (o características congeladas de un backbone preentrenado) mediante un encoder piramidal compacto, inhibición lateral, un cuello de botella espacial y un decoder de reconstrucción. La puntuación de anomalía es el residuo de reconstrucción. La variante Feature-PILAR-FCN emplea ResNet18 congelado en entrenamiento e inferencia, y solo se entrenan las cabezas PILAR.

Es relevante para quienes despliegan sistemas de control de calidad en entornos con hardware limitado, ya que el diseño busca reducir el coste frente a métodos de detección de anomalías más pesados, manteniendo resultados competitivos en los benchmarks industriales estándar MVTec AD y VisA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder piramidal con inhibición lateral, cuello de botella espacial y decoder de reconstrucción; variante Feature-PILAR-FCN con backbone ResNet18 congelado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 512×512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y código) |
| Licencia | MIT para el código; checkpoints MVTec AD bajo CC BY-NC-SA 4.0 |
| Formato de pesos | checkpoints de PyTorch (repositorio de pesos separado) |

## Arquitectura y entrenamiento

PILAR combina un encoder piramidal compacto con mecanismos de inhibición lateral y un cuello de botella espacial que fuerza al modelo a retener únicamente la información estructural necesaria para reconstruir patrones normales. La reconstrucción se realiza mediante un decoder dedicado y la puntuación de anomalía se obtiene como residuo de reconstrucción. En la variante Feature-PILAR-FCN se utiliza ResNet18 (pesos ImageNet-1K V1 de TorchVision) congelado tanto en entrenamiento como en inferencia, y solo se entrenan las cabezas PILAR.

El entrenamiento es no supervisado en el sentido de que solo emplea imágenes normales. Los experimentos principales entrenan diez épocas por categoría con entrada de 512×512, batch size 8 y cinco semillas. Las ablaciones sobre MVTec AD cubren las 15 categorías con semilla 42 y comparan cuatro alternativas: sin inhibición, sin término residual duro, solo capa 2 y solo capa 3. No hay selección de checkpoint basada en test ni búsqueda de hiperparámetros en los comandos de reproducción. Los experimentos de referencia se ejecutaron en Apple MPS.

## Capacidades

- Detección de anomalías visuales no supervisada: aprende la distribución de imágenes normales y puntúa desviaciones mediante residuos de reconstrucción.
- Localización de defectos a nivel de píxel, con mapas de evaluación y métricas por categoría.
- Reconstrucción de imágenes RGB y de características congeladas (feature reconstruction).
- Entrenamiento e inferencia sobre CPU, CUDA (NVIDIA) y MPS (Apple), con selección explícita de dispositivo.
- Exportación de resultados por imagen, mapas de evaluación y métricas agregadas (`category_metrics.csv`, `image_scores.csv`, `summary.json`).
- Reanudación de ejecuciones interrumpidas y evaluación de un export sin reentrenar.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de visión especializado.

## Casos de uso

- Inspección de defectos en línea de fabricación: entrenar con imágenes de piezas correctas de cada categoría y desplegar inferencia para puntuar y localizar defectos en piezas nuevas, aprovechando el bajo coste del encoder compacto.
- Control de calidad en superficies textiles: usar los mapas de píxel para señalar la región exacta del defecto (manchas, roturas) y priorizar la revisión humana.
- Verificación de componentes electrónicos: aplicar la variante Feature-PILAR-FCN con ResNet18 congelado para detectar soldaduras frías o componentes desplazados sin reentrenar el backbone.
- Detección de anomalías en alimentos y packaging: emplear el modelo entrenado solo con muestras conformes para identificar envases mal sellados o contaminaciones.
- Despliegue en hardware de borde: ejecutar en CPU o Apple MPS cuando no hay GPU dedicada disponible, gracias a la selección explícita de dispositivo y al diseño ligero.
- Reproducción de investigación: usar los scripts y configuraciones para replicar los resultados del artículo en MVTec AD y VisA y servir de línea base en estudios comparativos.
- Evaluación de pipelines de inspección: generar métricas por categoría y por imagen para auditar el rendimiento antes de integrar el detector en producción.

## Benchmarks y rendimiento

Resultados de referencia del artículo, en porcentajes, calculados como macro por categoría dentro de cada semilla y agregados como media ± desviación estándar muestral sobre cinco semillas.

| Dataset | Image-AUROC | Image-AP | Pixel-AUROC | AUPRO@30 |
|---|---:|---:|---:|---:|
| MVTec AD | 96,91 ± 0,10 | 98,86 ± 0,04 | 96,49 ± 0,04 | 92,63 ± 0,05 |
| VisA | 92,53 ± 0,07 | 92,41 ± 0,13 | 97,84 ± 0,04 | 90,30 ± 0,14 |

No se han publicado en la información disponible resultados comparativos frente a otros métodos en forma de tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el diseño compacto y el uso de ResNet18 congelado sugieren requisitos moderados, pero no se proporcionan cifras.
- GPU recomendadas: no se especifican; los experimentos de referencia usaron Apple MPS y se documenta soporte para CUDA y CPU.
- Cabe en GPU de consumo: probablemente sí, dado el carácter ligero del encoder y el backbone ResNet18, aunque no hay cifras oficiales.
- Opciones de despliegue: scripts de Python del propio repositorio (`scripts/reproduce_paper.py`), con soporte para `--device mps`, `--device cuda` y `--device cpu`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas frente a otros métodos de detección de anomalías visuales (por ejemplo, PatchCore, PaDiM o EfficientAD). Los únicos datos cuantitativos son los resultados propios en MVTec AD y VisA.

## Limitaciones y advertencias

- El repositorio de Hugging Face contiene código fuente y resultados, no pesos listos para usar; los checkpoints están en un repositorio separado.
- Los checkpoints de MVTec AD se distribuyen bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de esos pesos concretos; el código es MIT.
- El modelo está diseñado para imágenes y no ofrece capacidades de texto, razonamiento ni agentes.
- Requiere datasets con estructura oficial (MVTec AD, VisA) y no incluye selección de checkpoint basada en test ni búsqueda de hiperparámetros, lo que limita el ajuste fino automático.
- Los resultados pueden variar según hardware y versiones de librerías; la referencia se obtuvo en Apple MPS.
- Riesgo de falsos positivos y negativos en dominios distintos al de entrenamiento; no se documentan sesgos específicos.
- No se proporcionan cifras de latencia, VRAM ni cuantización, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brunojtfernandes/PILAR
- Repositorio de checkpoints MVTec AD: https://huggingface.co/brunojtfernandes/PILAR-MVTec-AD
- Código fuente en GitHub: https://github.com/bjtf/PILAR
- Artículo: https://doi.org/10.1007/s44163-026-02671-5
- Descarga del código: https://huggingface.co/brunojtfernandes/PILAR/resolve/main/pilar-source.zip?download=true
- Manifiesto de integridad: https://huggingface.co/brunojtfernandes/PILAR/resolve/main/SOURCE_MANIFEST.json
- Guía de reproducibilidad: https://github.com/bjtf/PILAR/blob/06eef17fc14a2e870f82d5ea297dcd1efcc3d897/REPRODUCIBILITY.md
- Resultados de referencia: https://github.com/bjtf/PILAR/blob/06eef17fc14a2e870f82d5ea297dcd1efcc3d897/RESULTS.md
- Dataset MVTec AD: https://www.mvtec.com/research-teaching/datasets/mvtec-ad
- Dataset VisA: https://github.com/amazon-science/spot-diff
