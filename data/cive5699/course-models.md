# CIVE5699/course-models

## Resumen

CIVE5699/course-models es un repositorio de la asignatura CIVE 5699 "AI Applications in Architecture, Engineering, and Construction" (Northeastern University, primavera de 2027) que agrupa checkpoints de visión por computador entrenados por el instructor para la detección y segmentación de fisuras en hormigón. Incluye tres modelos: un clasificador CNN pequeño fisura/no fisura, una U-Net para máscaras de segmentación y la cabeza de salida de un clasificador ResNet-18. Todos se entrenaron sobre el dataset METU de Özgenel (2019) y se usan en notebooks de Colab del curso que los descargan sin autenticación.

El repositorio es relevante como material docente reproducible y como ejemplo de buenas prácticas de atribución y trazabilidad de datos (incluye `ATTRIBUTION.md` y `MANIFEST.sha256` por carpeta). No es un modelo de propósito general ni un sistema de inspección validado: el autor advierte explícitamente de que no debe usarse para decisiones estructurales reales. A fecha de la última actualización, la model card indica que los ficheros están planificados pero aún no se han subido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN pequeña, U-Net y cabeza de ResNet-18 (torchvision `IMAGENET1K_V1`, backbone congelado) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelos de imagen) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El repositorio contiene tres modelos independientes. La CNN pequeña clasifica parches de imagen en fisura/no fisura. La U-Net predice máscaras de segmentación de fisuras; se entrena a escala de trabajo 0,5 y en inferencia se aplica sobre fotos a resolución completa mediante inferencia por teselas (`predict_tiled`). El tercer componente es únicamente la cabeza de salida (`resnet18_metu_head.pt`, de pocos kB) de un clasificador ResNet-18: el backbone ResNet-18 de torchvision se descarga en tiempo de ejecución y permanece congelado durante el entrenamiento, de modo que el repositorio no redistribuye pesos derivados de ImageNet. La función `model_def.load_resnet18_crack()` reconstruye el backbone, verifica su huella y carga la cabeza.

Los datos de entrenamiento proceden del Concrete Crack Segmentation Dataset de Özgenel (2019) y del trabajo asociado en ISARC 2018, con partición por fotografía para evitar fuga de datos. SDNET2018 se empleó para evaluación y experimentos de ajuste fino. No se documentan número de épocas, hiperparámetros, aumentos de datos ni detalles de optimización en la información disponible.

## Capacidades

- Clasificación binaria de imagen (fisura / no fisura) sobre parches.
- Segmentación de fisuras a nivel de píxel mediante U-Net.
- Inferencia por teselas sobre imágenes de alta resolución.
- Clasificación con backbone ResNet-18 preentrenado en ImageNet y cabeza ajustada al dominio.
- No soporta generación de texto, razonamiento, código ni tool calling.
- No dispone de capacidades multilingües ni de modo de razonamiento.
- Verificación de integridad de los ficheros mediante `MANIFEST.sha256`.

## Casos de uso

- Docencia universitaria en ingeniería civil: los notebooks del curso cargan los checkpoints con `hf_hub_download` y permiten al alumnado evaluar clasificación y segmentación de fisuras sin credenciales.
- Evaluación comparativa de arquitecturas: la CNN pequeña, la U-Net y la cabeza ResNet-18 permiten comparar enfoques de clasificación y segmentación sobre el mismo conjunto de datos y la misma partición por foto.
- Práctica de ajuste fino con backbone congelado: el diseño de la cabeza ResNet-18 sirve para ilustrar transferencia de aprendizaje desde ImageNet a un dominio industrial.
- Ejercicios de segmentación con inferencia por teselas: la U-Net entrenada a escala 0,5 y ejecutada con `predict_tiled` es un caso práctico de procesamiento de imágenes de gran tamaño con memoria limitada.
- Análisis de fallos y límites de modelos: el autor propone usarlos para estudiar dónde fallan, lo que encaja en sesiones de evaluación crítica de modelos de visión.
- Reproducibilidad y atribución de datos: el repositorio ejemplifica el uso de licencias CC BY 4.0, ficheros de atribución y sumas de verificación para auditar procedencia de datos y pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño descrito (CNN pequeña, U-Net y cabeza de ResNet-18 con backbone congelado), la inferencia es viable en GPU de consumo, aunque no se aportan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí (los notebooks están pensados para Google Colab), sin datos concretos de modelo.
- Opciones de despliegue: PyTorch y torchvision; carga de pesos mediante `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni métricas que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelos docentes: el autor indica explícitamente que no son herramientas de inspección validadas y que no deben usarse para decisiones estructurales reales.
- Sesgos conocidos: no disponibles; los datos provienen de un único conjunto (METU) con condiciones de captura limitadas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en clasificación y segmentación.
- Dominio restringido: entrenados sobre fisuras en hormigón; no se documenta generalización a otros materiales, iluminaciones o cámaras.
- Idiomas: no aplica; son modelos de imagen.
- Licencia: CC BY 4.0 permite uso comercial con atribución ("CIVE 5699 course models, Northeastern University" más las atribuciones de datos).
- Estado del repositorio: la model card indica que los ficheros están planificados y aún no subidos, por lo que la descarga puede fallar.
- El backbone ResNet-18 se descarga de torchvision en tiempo de ejecución; no se redistribuyen pesos ImageNet en el repositorio.
- Los resultados de ajuste fino completo de la red solo aparecen como cifras precalculadas en el curso; esos pesos no se distribuyen.

## Enlaces

- Hugging Face: https://huggingface.co/CIVE5699/course-models
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset METU (Özgenel, 2019): https://doi.org/10.17632/jwsn7tfbrp.1
- Artículo ISARC 2018 (Özgenel y Gönenç Sorguç): https://doi.org/10.22260/ISARC2018/0094
- Dataset SDNET2018: https://doi.org/10.15142/T3TD19
