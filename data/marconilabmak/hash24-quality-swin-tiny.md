# marconilabmak/hash24-quality-swin-tiny

## Resumen

HASH24 · quality · swin-tiny es un clasificador de imágenes de ecografía obstétrica desarrollado por el laboratorio Marconi (usuario `marconilabmak`) dentro del proyecto HASH. Su tarea concreta es asignar a cada fotograma 2-D de ecografía en modo B una probabilidad sobre tres grados de calidad: `good`, `moderate` y `bad`, excluyendo la clase `not_applicable`. Se obtiene mediante ajuste fino del backbone `microsoft/swin-tiny-patch4-window7-224` sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024.

El modelo es relevante porque aborda un problema poco cubierto: la evaluación automática de la calidad de imagen en ecografía point-of-care en entornos de recursos limitados, donde la variabilidad entre operadores y dispositivos degrada la utilidad clínica de los estudios. Con 27,55 millones de parámetros y una entrada fija de 224×224 píxeles, es lo bastante pequeño para ejecutarse en GPU de consumo, pero sus métricas publicadas (macro-F1 de 0,456 en el test interno y 0,375 en el conjunto externo hash_2025) indican un rendimiento moderado que lo sitúa como herramienta de investigación, no como componente clínico.

La licencia es `marconi-lab-restricted` (etiquetada como `other` en el Hub) y la model card declara explícitamente que es de uso exclusivamente investigador y que no es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (jerárquica con ventanas desplazadas), base `microsoft/swin-tiny-patch4-window7-224` |
| Parametros totales | 27.550.473 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224 píxeles) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | `marconi-lab-restricted` (campo `license: other`) |
| Formato de pesos | safetensors (librería `transformers`) |
| Pipeline | `image-classification` |
| Numero de clases | 3 (`good`, `moderate`, `bad`) |
| Tamano del repositorio | 0,1 GB |
| Dataset de entrenamiento | `marconilabmak/hash-kisenyi-2024-ultrasound-planes` |
| Hardware de entrenamiento | NVIDIA L4 |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `microsoft/swin-tiny-patch4-window7-224`, un Swin Transformer con parches de 4×4 y ventanas de atención de 7×7 que construye representaciones jerárquicas mediante atención local con desplazamiento de ventanas. Sobre ese backbone se sustituye la cabeza de clasificación para producir tres logits correspondientes a los grados de calidad. La entrada se preprocesa de forma específica: recorte al contenido no negro (píxel > 10), conversión a escala de grises replicada en tres canales, relleno a cuadrado con negro, redimensionado bilineal a 224×224 y normalización con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para reproducir exactamente ese pipeline en inferencia.

El ajuste fino se realizó con AdamW (lr 5e-05, weight decay 0,05), schedule coseno con warmup del 10 %, batch de 32, entropía cruzada con pesos inversos a la frecuencia de clase y aumentos de datos (rotación ±10°, random resized crop con escala 0,85–1, flip horizontal y variaciones de brillo/contraste ±15 %). Se ejecutaron 14 épocas de un máximo de 50, con parada temprana (paciencia 8) monitorizando macro-F1 en validación. Los splits son a nivel de paciente y estratificados por dispositivo. El conjunto de entrenamiento tiene 905 imágenes `good`, 211 `moderate` y 156 `bad`; el de validación, 308, 78 y 52 respectivamente. Los datos provienen de tres equipos: Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

## Capacidades

- Clasificación de imágenes de ecografía obstétrica en modo B en tres grados de calidad (`good`, `moderate`, `bad`), devolviendo probabilidades por clase.
- Evaluación de fotogramas individuales con entrada fija de 224×224 píxeles tras el preprocesado específico del proyecto.
- Inferencia directa con `AutoModelForImageClassification` de la librería `transformers`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general fuera del dominio ecográfico.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingüe ni procesa lenguaje natural: es un clasificador de imagen puro.
- No tiene modo de razonamiento ni etiquetas think.

## Casos de uso

- Control de calidad en estudios de ecografía point-of-care: el modelo puede filtrar fotogramas antes de que lleguen al especialista, descartando capturas con calidad `bad` y reduciendo el tiempo de revisión en entornos con gran volumen de imágenes.
- Investigación en benchmarking de IA para ecografía obstétrica: el proyecto HASH lo emplea como referencia para comparar clasificadores de calidad entre distintos centros y dispositivos, con métricas y particiones públicas.
- Selección de fotogramas para datasets de entrenamiento: al puntuar la calidad de cada imagen, permite construir subconjuntos curados con criterios reproducibles en lugar de selección manual.
- Monitorización de la formación de operadores: integrado en un sistema de adquisición, puede generar estadísticas de calidad por operador y por dispositivo a lo largo del tiempo.
- Auditoría retrospectiva de estudios almacenados: permite etiquetar automáticamente archivos históricos para identificar qué proporción de imágenes cumple umbrales de calidad y detectar sesgos por equipo.
- Detección temprana de degradación de equipos: cambios sistemáticos en la distribución de clases predichas pueden señalar fallos de sonda o problemas de calibración en un escáner concreto.
- Prototipado de pipelines de triaje en investigación: sirve como componente ligero (27,5 M de parámetros) para experimentar con arquitecturas de triaje antes de sustituirlo por un modelo validado.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los intervalos son IC del 95 % obtenidos por bootstrap a nivel de paciente (1.000 remuestreos).

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | interno | native | 425 | 0,649 (0,591–0,704) | 0,459 (0,408–0,510) | 0,456 (0,401–0,503) | 0,459 (0,408–0,510) | 0,741 (0,709–0,778) | 0,664 (0,601–0,737) | 0,209 (0,120–0,300) |
| hash_2025 | primario | native | 134 | 0,530 (0,451–0,612) | 0,410 (0,359–0,472) | 0,375 (0,289–0,462) | 0,410 (0,359–0,472) | 0,717 (0,686–0,751) | 0,665 (0,605–0,725) | 0,164 (0,056–0,280) |
| hash_2025 | secundario | native | 657 | 0,493 (0,456–0,531) | 0,380 (0,360–0,403) | 0,328 (0,295–0,364) | 0,380 (0,360–0,403) | 0,699 (0,686–0,713) | 0,627 (0,596–0,661) | 0,119 (0,080–0,163) |

Mejor validación durante el entrenamiento (split de validación HASH 2024): accuracy 0,632, balanced accuracy 0,470, macro-F1 0,475.

No se han publicado resultados de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5–1 GB en fp32 (27,55 M de parámetros × 4 bytes ≈ 110 MB de pesos más activaciones y buffers), y menos de 0,5 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA L4.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más (GTX 1050 Ti, RTX 3050, RTX 4090, etc.).
- También es viable en CPU para lotes pequeños, dado el reducido tamaño del modelo.
- Opciones de despliegue: `transformers` con `AutoModelForImageClassification` (método documentado en la model card); el formato safetensors permite exportación a ONNX u otros runtimes, aunque no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencias contextuales de la misma categoría (clasificadores de imagen basados en Swin), podrían considerarse `microsoft/swin-tiny-patch4-window7-224` (modelo base, 28 M de parámetros, licencia MIT, sin ajuste al dominio ecográfico) y otros clasificadores de calidad de imagen médica, pero no hay datos de rendimiento comparable publicados para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `marconilabmak/hash24-quality-swin-tiny` | 27,55 M | Imagen 224×224 | Calidad de ecografía obstétrica (3 clases) | `marconi-lab-restricted` | Hugging Face |
| `microsoft/swin-tiny-patch4-window7-224` | ~28 M | Imagen 224×224 | Clasificación genérica ImageNet-1k | MIT | Hugging Face |
| Otros clasificadores de calidad ecográfica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card declara explícitamente que no es un dispositivo médico y que no debe emplearse para decisiones clínicas.
- No ha sido validado prospectivamente.
- Todos los datos de entrenamiento provienen de un único centro (Kisenyi Health Centre IV) y de una única semana (julio de 2024), lo que limita la generalización.
- El dispositivo está confundido con la apariencia de la imagen: los conjuntos externos usan escáneres distintos (GE Voluson, Aloka, Siemens, EDAN) y el rendimiento cae de forma apreciable (macro-F1 de 0,456 en interno a 0,375 en hash_2025 primario).
- Las etiquetas no son homogéneas entre datasets: por ejemplo, la clase `other` de FETAL_PLANES_DB incluye vistas que este modelo etiqueta como spine, placenta o heart_rate.
- El acuerdo con el etiquetado de referencia es bajo: Kappa lineal ponderado de 0,209 en el test interno y 0,119 en el conjunto externo completo.
- El desequilibrio de clases es notable (905 `good` frente a 156 `bad` en entrenamiento), lo que se refleja en una balanced accuracy de 0,459 en interno.
- La licencia `marconi-lab-restricted` impone restricciones que no se detallan en la información disponible; es necesario consultar los términos completos antes de cualquier uso, especialmente comercial.
- El preprocesado es obligatorio y específico (recorte, escala de grises, relleno cuadrado, normalización con medias y desviaciones concretas); aplicarlo de forma distinta degrada las predicciones.
- El modelo no debe usarse con tipos de imagen o sitios distintos a los de los datos de entrenamiento.
- No se especifican sesgos demográficos ni de otro tipo más allá de los derivados del centro y los dispositivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-quality-swin-tiny
- Modelo base: https://huggingface.co/microsoft/swin-tiny-patch4-window7-224
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Directorio de evaluación del repositorio: ./eval (referenciado en la model card)
- Ficheros auxiliares incluidos: `hash_preprocessing.py`, `preprocessing.json`, `summary.csv`, `run_info.json`
