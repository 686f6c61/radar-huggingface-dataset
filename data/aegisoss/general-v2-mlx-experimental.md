# AegisOSS/general-v2-mlx-experimental

## Resumen

Aegis multi-tissue binary classifier v2 es un experimento de investigación publicado por AegisOSS en formato MLX para Apple Silicon. No es un modelo generativo: se trata de un clasificador binario de parches de imagen histopatológica que combina características extraídas de dos encoders congelados (EfficientNet-B0 y ResNet-50) y las pasa por un clasificador logístico. El repositorio ocupa 0,1 GB e incluye pesos MLX y un script de inferencia (`predict.py`).

El modelo se entrenó con 2.481 imágenes y se validó con 602 imágenes, alcanzando una precisión de validación del 91,53 %. En el conjunto de test (602 imágenes, 41 grupos de pacientes o casos) obtuvo un 86,71 % de precisión, frente al 67,44 % del clasificador binario por defecto. Los resultados varían por subconjunto: 85,00 % en BreaKHis, 84,81 % en LungHist700, 84,90 % en CAMELYON17-WILDS y 100 % en histología pancreática.

Es relevante únicamente como referencia metodológica para experimentos de clasificación histopatológica en Apple Silicon. El propio autor advierte de que no tiene validación clínica, no debe usarse para atención al paciente y es incompatible con el cargador estándar de Stage 1 de un solo backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos encoders congelados (EfficientNet-B0 y ResNet-50) con clasificador logístico sobre características concatenadas y promediadas de cinco recortes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos MLX incluidos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El clasificador no entrena los encoders: congela un EfficientNet-B0 y un ResNet-50 ya existentes de Aegis y ajusta un clasificador logístico sobre las características concatenadas, promediadas a lo largo de cinco recortes (crops) de cada parche de imagen. El entrenamiento usó ponderación inversa de frecuencia por fuente y clase sobre 2.481 imágenes; el pooling, la regularización y la selección de umbral se realizaron con 602 imágenes de validación.

La evaluación se hizo sobre 602 imágenes de test agrupadas en 41 grupos de pacientes o casos. El umbral de decisión desplegado en el script es de −0,5 sobre el logit del clasificador. El autor advierte de que experimentos anteriores evaluaron algunas de estas imágenes de test y de que no puede excluirse solapamiento con el entrenamiento original de los backbones, especialmente en CAMELYON17.

## Capacidades

- Clasificación binaria de parches de imagen histopatológica (positivo/negativo).
- Puntuación de parches individuales; no predice subtipos.
- Extracción de características multi-escala mediante dos backbones convolucionales.
- Ejecución local en Apple Silicon mediante MLX.
- Inferencia por línea de comandos con `python predict.py image.png`.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Prototipado de pipelines de clasificación histopatológica en Mac con Apple Silicon: permite ejecutar un clasificador de parches sin GPU dedicada gracias a los pesos MLX incluidos.
- Investigación comparativa de ensembles de encoders congelados: sirve para evaluar el impacto de combinar EfficientNet-B0 y ResNet-50 frente a un único backbone.
- Reproducción de experimentos académicos: el script y los pesos permiten replicar las métricas reportadas sobre BreaKHis, LungHist700, CAMELYON17-WILDS y el subconjunto pancreático.
- Estudio de calibración de umbrales: el umbral de −0,5 sobre el logit puede ajustarse para analizar el compromiso entre falsos positivos y falsos negativos.
- Análisis de sesgo por fuente de datos: los resultados por subconjunto permiten estudiar cómo varía el rendimiento según la procedencia de las imágenes.
- Docencia y formación en visión por computador aplicada: como ejemplo didáctico de clasificación binaria con encoders congelados y ponderación de clases.
- No debe usarse en atención al paciente ni en ningún flujo clínico real.

## Benchmarks y rendimiento

| Conjunto | Correctas | Precisión |
|---|---|---|
| Validación (602 imágenes) | no disponible | 91,53 % |
| Test global (602 imágenes, 41 grupos) | no disponible | 86,71 % |
| BreaKHis | 153/180 | 85,00 % |
| LungHist700 | 134/158 | 84,81 % |
| CAMELYON17-WILDS | 163/192 | 84,90 % |
| Histología pancreática | 72/72 | 100 % |

En el test global el modelo experimental obtuvo 312 verdaderos positivos, 210 verdaderos negativos, 47 falsos positivos y 33 falsos negativos, frente a un 67,44 % del clasificador binario por defecto. En 65 imágenes mixtas adicionales con etiquetas proxy, las clasificaciones correctas bajaron de 60 a 46.

## Requisitos de hardware

- Repositorio de 0,1 GB; los pesos MLX caben con holgura en la memoria unificada de cualquier Mac con Apple Silicon.
- Ejecución prevista en Apple Silicon (MLX); no se documenta soporte para CUDA ni para GPUs NVIDIA.
- No se especifican requisitos mínimos de memoria unificada; por el tamaño del repositorio, 8 GB deberían ser suficientes.
- Despliegue mediante el backend Python de Aegis instalado en modo editable y el script `predict.py` incluido.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- No se documentan latencia ni throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El propio autor solo compara el clasificador experimental con el clasificador binario por defecto de Aegis (86,71 % frente a 67,44 % en test).

## Limitaciones y advertencias

- Modelo de investigación sin validación clínica; el autor prohíbe explícitamente su uso en atención al paciente.
- No predice subtipos, solo clasifica parches como positivos o negativos.
- Incompatible con el cargador estándar de Stage 1 de un solo backbone.
- No alcanzó el objetivo del 90 % en tres de las cuatro fuentes evaluadas.
- Posible solapamiento entre las imágenes de test y el entrenamiento original de los backbones, especialmente en CAMELYON17.
- El subconjunto pancreático tiene solo 12 imágenes positivas de test procedentes de un único paciente positivo, y las etiquetas correlacionan con la fuente de recogida.
- Los resultados no permiten establecer generalización externa.
- En 65 imágenes mixtas adicionales con etiquetas proxy, las clasificaciones correctas cayeron de 60 a 46.
- Licencia no disponible: no puede confirmarse el uso comercial.
- El repositorio no incluye imágenes de pacientes ni identificadores.

## Enlaces

- Hugging Face: https://huggingface.co/AegisOSS/general-v2-mlx-experimental
- Backend Python de Aegis: https://github.com/AegisOSS/Aegis
