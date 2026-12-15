# asim-alam/ghurni-person-aerial

## Resumen

Ghurni person aerial es un detector de personas en imágenes aéreas de dron, desarrollado por el usuario de Hugging Face asim-alam como parte del proyecto Ghurni, orientado a respuesta ante desastres. El modelo se distribuye en formato ONNX con un pipeline de detección de objetos y una única clase (persona, clase 0), pensado para priorizar la revisión humana de fotogramas capturados por drones en escenarios de búsqueda y rescate.

Se trata de un piloto de investigación con métricas de rendimiento modestas: recall de 0,159 en imágenes de validación con 0,764 falsos positivos por imagen, y AP50 que oscila entre 0,145 y 0,390 según el conjunto de test. El autor advierte explícitamente de que no debe usarse para decisiones operativas o críticas para la seguridad sin revisión humana. La licencia es research-only y el entrenamiento empleó el dataset AFO bajo CC BY-NC-SA 3.0, lo que restringe el uso comercial.

El modelo es relevante ahora como ejemplo de detección aérea de personas en contextos humanitarios, pero su utilidad práctica está limitada por la baja sensibilidad y la ausencia de validación en escenarios específicos como Bangladés o personas atrapadas bajo escombros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor indica que usa Torchvision bajo BSD-3-Clause, sin especificar el backbone) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (artefacto ONNX en float32) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Research-only (otra, con nombre "research-only") |
| Formato de pesos | ONNX |
| Entrada | Tensor float32 `image` RGB 0–1, forma `[1,3,1024,1024]` |
| Salida | Tensor `detections` de forma `[1,300,6]` en orden `x1,y1,x2,y2,score,class` |
| Clases | 1 (persona, clase 0) |
| NMS | Incluido en el modelo (one-class NMS) |
| Umbral de decisión | 0,82 (congelado) |
| Calibración | Temperature scaling ajustado en validación; ECE 0,1214 antes y 0,0903 después |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El autor no detalla la arquitectura concreta más allá de indicar que emplea Torchvision bajo licencia BSD-3-Clause. El modelo es un detector de objetos de una sola clase (persona) que opera sobre imágenes RGB de 1024×1024 píxeles e incluye NMS de una clase y la temperatura de calibración ajustada en validación dentro del propio artefacto ONNX. La salida es un tensor fijo de 300 detecciones con filas de relleno de score cero.

Los datos de entrenamiento y validación provienen de AFO (Aerial Dataset of Floating Objects) y VisDrone. Los escenarios de test independientes proceden de prefijos de vídeo distintos de AFO, SeaDronesSee, HERIDAL y una muestra de validación de 60 imágenes de SARD extraída de un espejo YOLO a resolución completa. El entrenamiento usó AFO bajo CC BY-NC-SA 3.0 para investigación no comercial. No se especifican el número de tokens, épocas, aumentos de datos ni si hubo ajuste fino con RLHF/DPO (no aplica en un detector).

## Capacidades

- Detección de personas en imágenes aéreas diurnas capturadas por dron.
- Salida de cajas delimitadoras con score de confianza y clase única (persona).
- NMS de una clase integrado en el modelo.
- Calibración de confianza mediante temperature scaling incluida en el artefacto.
- Inferencia en formato ONNX, compatible con runtimes ONNX estándar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).
- No dispone de modo de razonamiento ni capacidades de audio.
- No se ha validado en imágenes nocturnas, con lluvia intensa, personas bajo techos, interiores, rodeadas de árboles ni en escenarios de Bangladés o personas atrapadas.

## Casos de uso

- Priorización de revisión humana en operaciones de búsqueda y rescate: el modelo genera cajas candidatas sobre fotogramas de dron y un operador revisa las detecciones con score alto, usando el umbral congelado de 0,82 y los falsos positivos por imagen como referencia para dimensionar la carga de revisión.
- Triaje de imágenes en respuesta ante desastres: dado que el recall es bajo (0,159 en validación), el modelo sirve como filtro preliminar para señalar fotogramas que merecen atención, no como sistema de detección autónoma.
- Investigación en detección aérea de personas: el artefacto ONNX, el manifiesto de splits, el informe de paridad ONNX y los registros de ejecución permiten reproducir y comparar experimentos en el ámbito académico.
- Evaluación de transferencia entre dominios: las métricas por dominio (AFO, HERIDAL, SeaDronesSee, agua, tierra, SARD) permiten estudiar cómo degrada el rendimiento al cambiar de escenario, con tasas de falsos positivos por imagen documentadas.
- Análisis de calibración de confianza: el modelo incluye temperature scaling y valores ECE antes y después, útil como caso de estudio de calibración en detectores de una clase.
- Prototipado de pipelines ONNX para visión aérea: el formato de entrada `[1,3,1024,1024]` y salida `[1,300,6]` facilita integrar el modelo en prototipos de inferencia con runtime ONNX.
- Docencia y experimentación con datasets aéreos: al documentar licencias (AFO CC BY-NC-SA 3.0, Torchvision BSD-3-Clause) y restricciones de redistribución, sirve como ejemplo de buenas prácticas de trazabilidad de datos.

## Benchmarks y rendimiento

| Test set | AP50 | Precision | Recall | Falsos positivos/imagen |
|---|---:|---:|---:|---:|
| AFO | 0,390 | 0,7265 | 0,200 | 0,951 |
| HERIDAL | 0,148 | 0,6338 | 0,031 | 0,053 |
| SeaDronesSee | 0,145 | 0,3791 | 0,176 | 1,155 |
| water | 0,236 | 0,5122 | 0,188 | 1,104 |
| land | 0,148 | 0,6338 | 0,031 | 0,053 |
| SARD (60 imágenes) | 0,182 | no disponible | 0,041 | 0,000 |

Recall global en imágenes de validación retenidas: 0,159, con 0,764 falsos positivos por imagen en el umbral seleccionado en validación. ECE de validación: 0,1214 antes y 0,0903 después de temperature scaling. No hay métrica específica para escombros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto ONNX en float32 ocupa aproximadamente 0,1 GB en disco y la entrada es de 1024×1024×3, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; al ser un modelo ONNX pequeño, cabe en GPUs consumer, pero el autor no publica requisitos ni latencias.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte ONNX Runtime; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El autor no ofrece tablas comparativas frente a otros detectores aéreos de personas, y no se dispone de datos de parámetros ni de rendimiento de alternativas en la documentación proporcionada.

## Limitaciones y advertencias

- Recall muy bajo: 0,159 en validación y 0,031–0,200 según el conjunto de test, lo que implica que la mayoría de las personas presentes no se detectan.
- Sesgos de dominio: el modelo se entrenó con AFO y VisDrone y degrada notablemente en HERIDAL, SeaDronesSee y SARD.
- No validado en Bangladés ni en escenarios de personas atrapadas bajo escombros; no hay métrica específica para escombros.
- Puede fallar con personas bajo techos, en interiores, rodeadas de árboles, de noche o con lluvia intensa.
- Tasa de falsos positivos variable por dominio: hasta 1,155 por imagen en SeaDronesSee y 1,104 en agua.
- Licencia research-only: restringe el uso comercial y el despliegue operativo.
- El entrenamiento usó AFO bajo CC BY-NC-SA 3.0, con términos de redistribución restrictivos; las imágenes de ejemplo y las superposiciones de Bangladés se omiten del repositorio por ese motivo.
- El autor declara explícitamente que es un piloto de investigación y no debe usarse para decisiones operativas o críticas para la seguridad sin revisión humana.
- Riesgo de alucinación en el sentido de detecciones espurias: el modelo puede emitir cajas con score alto sobre regiones sin personas, como reflejan las tasas de falsos positivos por imagen.
- No se documentan sesgos demográficos, de género ni de tono de piel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asim-alam/ghurni-person-aerial
- AFO publisher release: https://www.kaggle.com/datasets/jangsienicajzkowy/afo-aerial-dataset-of-floating-objects
- VisDrone publisher: https://github.com/VisDrone/VisDrone-Dataset
- SARD authors' release: https://ieee-dataport.org/documents/search-and-rescue-image-dataset-person-detection-sard
