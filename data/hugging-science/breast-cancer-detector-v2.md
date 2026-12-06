# hugging-science/Breast-Cancer-Detector-v2

## Resumen

Breast Cancer Detector v2 es un clasificador binario de imágenes de ecografía mamaria (lesión benigna frente a maligna) desarrollado por el autor independiente Parveshiiii y reempaquetado por hugging-science. Se construye sobre un backbone DINOv2 con register tokens y una cabeza de clasificación deliberadamente mínima (LayerNorm, dropout y una única capa lineal de 768 a 2), lo que da un total de 86.586.626 parámetros. El modelo aborda un problema recurrente en IA médica: la pérdida de rendimiento al salir del dominio de entrenamiento por culpa de atajos específicos de cada hospital o escáner.

La versión 2 nace como respuesta a una validación externa independiente (Badamosi et al., 2026) que evaluó la v1 en una cohorte española no vista y detectó una sensibilidad a malignidad del 43,3% con un ECE de 0,3386, es decir, una fuerte infraconfianza clínica y sobreconfianza probabilística. Frente a ello, la v2 se entrena con una función de pérdida que combina entropía cruzada ponderada, pérdida de Brier, penalización de logits y dos términos de atención sobre la región de interés y sobre el padding artificial.

El resultado es un modelo de investigación orientado a clasificación benigno/maligno con probabilidades calibradas y mapas de atención más centrados en la lesión, evaluado en cuatro cohortes de España y China. No es un dispositivo médico y su licencia no está declarada, lo que limita su uso comercial sin aclaración previa por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 con register tokens + cabeza lineal (LayerNorm, dropout, Linear 768 a 2) |
| Parametros totales | 86.586.626 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer de visión basado en DINOv2 con register tokens. La imagen se procesa preservando la relación de aspecto de la ecografía: las imágenes apaisadas se limitan a 720x480 y las verticales a 480x720, se redimensionan solo cuando es necesario y se rellenan con padding centrado hasta múltiplos del tamaño de parche, aplicando normalización ImageNet. La clasificación se realiza únicamente sobre el token de clase, que pasa por LayerNorm, dropout y una capa lineal de 768 a 2, manteniendo la cabeza muy pequeña para forzar que la representación del backbone cargue con la mayor parte del trabajo.

El entrenamiento no usa solo entropía cruzada. La función de pérdida completa, aplicada en lotes sin mixup, es: entropía cruzada ponderada con etiqueta suavizada a 0,10 y peso de clase maligna 1,35, más 0,50 de pérdida de Brier (que penaliza directamente la mala calibración), más 0,005 de la media del cuadrado de los logits, más 0,02 de pérdida de atención sobre la región de interés y más 0,05 de pérdida de atención sobre el padding artificial. Además, se rastrea y suprime la atención depositada sobre el padding, de modo que el modelo no aprenda a apoyarse en los bordes artificiales de la imagen. El dataset de entrenamiento declarado es Parveshiiii/Breast-Cancer-Detection y el modelo base es Parveshiiii/Breast-Cancer-Detector-v2.

## Capacidades

- Clasificación binaria de imágenes de ecografía mamaria en benigno frente a maligno.
- Producción de probabilidades calibradas gracias al término de pérdida de Brier, pensadas para umbrales ajustables (el autor reporta resultados con umbral 0,25).
- Generación de mapas de atención orientados a la región de la lesión, con supresión de la atención sobre el padding.
- Robustez a variaciones de relación de aspecto y de resolución mediante preprocesamiento adaptativo.
- Evaluación cross-hospital en cohortes de España y China, lo que indica cierta capacidad de transferencia entre dominios.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo thinking ni de procesamiento de audio o vídeo.

## Casos de uso

- Triaje asistido en programas de cribado: el modelo puede priorizar ecografías con alta probabilidad de malignidad para revisión radiológica temprana, usando el umbral de 0,25 reportado por el autor para favorecer la sensibilidad.
- Segunda lectura en entornos con escasez de radiólogos: sirve como señal complementaria que marca casos dudosos, siempre con revisión humana obligatoria.
- Investigación en transferencia entre dominios: su evaluación en BUS-UCLM, GDPH, UDIAT y SYSUCC lo hace útil para estudiar cómo se comporta un clasificador entre hospitales y países distintos.
- Auditoría de calibración: al haberse entrenado con pérdida de Brier, es un caso de estudio para comparar curvas de fiabilidad y ECE frente a modelos entrenados solo con entropía cruzada.
- Análisis de atención explicable: los mapas de atención con supresión de padding permiten inspeccionar si el modelo mira la lesión o artefactos, útil en docencia y validación cualitativa.
- Prototipado de pipelines de imagen médica: al ser un modelo transformers con safetensors de 0,3 GB, se integra fácilmente en entornos de experimentación con la librería transformers y código personalizado.
- Generación de datasets etiquetados de forma asistida: puede preetiquetar grandes volúmenes de ecografías para revisión posterior por especialistas, acelerando la anotación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en clasificación de lesiones en ecografía mamaria, con umbral 0,25:

| Dataset | n (test) | Accuracy | Sensibilidad | Especificidad | ROC-AUC |
|---|---|---|---|---|---|
| BUS-UCLM (España) | 264 | 0,7992 | 0,8000 | 0,7989 | 0,8688 |
| GDPH (China) | 846 | 0,8144 | 0,7469 | 0,8758 | 0,8901 |
| UDIAT (España) | 163 | 0,8344 | 0,6481 | 0,9266 | 0,8559 |
| SYSUCC (China) | 1559 | 0,7479 | 0,7814 | 0,6637 | 0,7999 |

Como referencia contextual, la model card cita que la v1 obtuvo un ROC-AUC de 0,7855 y una sensibilidad a malignidad del 43,3% con ECE de 0,3386 en la validación externa de Badamosi et al. (2026) sobre BUS-UCLM. No se han publicado en la información disponible resultados comparativos con otros modelos en las mismas cohortes.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,35 GB para los pesos (86,6 M de parámetros); en fp16, alrededor de 0,17 GB. El consumo real vendrá dominado por las activaciones de imagen, no por los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para lotes grandes conviene una GPU de datacenter.
- Cabe holgadamente en GPU de consumo: sí, en cualquier tarjeta moderna con 4 GB o más, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers con custom_code (requerido por el tag del repositorio), exportación a ONNX o TorchScript para servir en producción; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables evaluados en las mismas cohortes (BUS-UCLM, GDPH, UDIAT, SYSUCC). Como referencias de la misma familia, la propia model card menciona:

| Modelo | Base | Parámetros | Contexto | ROC-AUC (BUS-UCLM) | Licencia |
|---|---|---|---|---|---|
| Breast Cancer Detector v2 | DINOv2 con registers | 86,6 M | no aplica | 0,8688 (declarado) | no disponible |
| Breast Cancer Detector v1 | no disponible | no disponible | no aplica | 0,7855 (estudio externo) | no disponible |

Para el resto de alternativas del mismo tipo (clasificadores de ecografía mamaria basados en CNN o ViT) no hay datos en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no es un dispositivo médico y no debe sustituir la revisión de un profesional cualificado, tal como advierte el propio autor.
- Sesgo de clase benigna documentado en la v1: la v2 mejora la sensibilidad, pero en UDIAT cae al 0,6481 y en SYSUCC la especificidad baja al 0,6637, lo que indica comportamiento desigual entre cohortes.
- Riesgo de alucinación trasladado al dominio visual: puede producir clasificaciones confiadas pero incorrectas en imágenes fuera de distribución (otros escáneres, otras poblaciones, otras técnicas de adquisición).
- Dependencia del umbral: los resultados reportados usan umbral 0,25, más bajo que el 0,5 habitual; cambiar el umbral altera sustancialmente sensibilidad y especificidad.
- Restricciones de licencia: la licencia no está declarada, por lo que el uso comercial no está autorizado de forma explícita y requiere consulta con el autor.
- Idiomas no disponibles: al ser un modelo de imagen, no aplica soporte lingüístico, pero tampoco hay información sobre el idioma de la documentación o de las anotaciones.
- Requiere custom_code en transformers, lo que complica la portabilidad a otros runtimes sin exportación previa.
- Los benchmarks están declarados por el autor y marcados como no verificados; no han pasado por una auditoría independiente como la que recibió la v1.
- El modelo se centra en ecografía mamaria; no se ha validado en mamografía, resonancia ni otras modalidades de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugging-science/Breast-Cancer-Detector-v2
- Modelo original del autor: https://huggingface.co/Parveshiiii/Breast-Cancer-Detector-v2
- Modelo v1: https://huggingface.co/Parveshiiii/breast-cancer-detector
- Blog de lanzamiento: https://parveshiiii.github.io/blogs/breast-cancer-detector-v2/
- Estudio de validación externa de la v1 (Badamosi et al., 2026): https://doi.org/10.30574/gjeta.2026.28.3.0265
- Dataset de entrenamiento: https://huggingface.co/datasets/Parveshiiii/Breast-Cancer-Detection
