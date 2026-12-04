# Ahus-AIM/LiteEnsam

## Resumen

LiteEnsam es un modelo de segmentación de imágenes médicas desarrollado por Ahus-AIM para la tarea de segmentación pan-cáncer del reto FLARE 2025 (Task 1, Subtask 2). Dado un volumen de tomografía computarizada (CT) y los dos puntos extremos de un diámetro RECIST sobre una lesión anotada, el modelo predice una máscara 3D para esa lesión concreta. Se distribuye como checkpoint de PyTorch (fichero `lite_ensam_flare25.pth`) acompañado de un repositorio oficial en GitHub que contiene la implementación, las instrucciones de instalación y el comando de inferencia en CPU.

El modelo se enmarca en la línea de trabajo de segmentación interactiva guiada por prompts geométricos: en lugar de segmentar todas las lesiones de forma automática, aprovecha la información de un diámetro RECIST ya anotado (práctica estándar en oncología radiológica) para delimitar el volumen completo de la lesión. Esta formulación resulta relevante porque conecta la medición clínica habitual con la cuantificación volumétrica automática, reduciendo la carga de anotación manual en estudios de respuesta tumoral.

La información pública disponible es limitada: el repositorio ocupa 0,1 GB, no se declaran parámetros totales, longitud de contexto ni idiomas, y no se han publicado descargas ni valoraciones en Hugging Face. La arquitectura se infiere únicamente del nombre de configuración citado en la model card (`ahus_model_rope_mixed`), que sugiere el uso de codificación posicional rotatoria (RoPE) en un diseño mixto, aunque no se detalla su estructura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card remite a la configuración `ahus_model_rope_mixed`, sin detallar la estructura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precisión nativa) |
| Idiomas soportados | No disponible (modelo de imagen, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

No se detalla en la información proporcionada la arquitectura interna del modelo más allá de la referencia a la configuración `ahus_model_rope_mixed`, que apunta al uso de codificación posicional rotatoria en un esquema mixto. El modelo opera sobre volúmenes CT 3D y utiliza como prompt los dos puntos extremos de un diámetro RECIST para condicionar la predicción de la máscara de la lesión correspondiente, lo que lo sitúa en la familia de modelos de segmentación interactiva guiada por prompts.

El entrenamiento se realizó en el marco del reto FLARE 2025, empleando el dataset `FLARE-MedFM/FLARE-Task1-PancancerRECIST-to-3D`. No se especifican en la model card el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino con refuerzo (RLHF/DPO), algo por otra parte poco habitual en segmentación médica. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación 3D de lesiones tumorales en volúmenes de tomografía computarizada a partir de un diámetro RECIST anotado.
- Predicción de máscara volumétrica por lesión individual, no segmentación pan-cáncer automática sin prompt.
- Inferencia en CPU documentada en el repositorio oficial, además de la vía GPU estándar de PyTorch.
- Integración con el formato de datos del reto FLARE (ficheros NPZ con imagen CT y anotaciones RECIST).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Cuantificación volumétrica de lesiones en ensayos clínicos: a partir de los diámetros RECIST ya anotados por el radiólogo, el modelo genera la máscara 3D completa de cada lesión, permitiendo calcular volumen tumoral y variaciones longitudinales sin anotación adicional.
- Evaluación de respuesta tumoral: al disponer de volúmenes segmentados por visita, se pueden calcular cambios volumétricos entre estudios y complementar los criterios RECIST basados en diámetro unidimensional.
- Asistencia a la anotación en investigación oncológica: el modelo actúa como preanotador que el especialista revisa y corrige, reduciendo el tiempo de delineación manual en cohortes grandes.
- Reproducción de resultados del reto FLARE 2025: el checkpoint permite replicar la submisión del equipo Ahus-AIM en la Subtask 2 del Task 1, útil para comparaciones metodológicas.
- Desarrollo de pipelines de análisis de imagen médica: el modelo puede integrarse como módulo de segmentación en flujos que ya dispongan de anotaciones RECIST estructuradas.
- Validación de herramientas de medición: sirve como referencia para comparar la segmentación asistida por prompt frente a la segmentación manual en estudios de concordancia.
- Despliegue en entornos sin GPU: la inferencia en CPU documentada facilita pruebas en estaciones de trabajo clínicas sin acelerador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un checkpoint de tamaño reducido, pero no se confirma el consumo en memoria durante la inferencia 3D.
- GPU recomendadas: no disponible. El repositorio documenta explícitamente un comando de inferencia en CPU, lo que indica que el modelo puede ejecutarse sin GPU.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del checkpoint (0,1 GB) es plausible que quepa en GPUs de consumo, pero no se aporta dato oficial.
- Opciones de despliegue: PyTorch nativo mediante el repositorio `Ahus-AIM/FLARE25`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación interactiva guiada por RECIST ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo requiere como entrada un diámetro RECIST ya anotado; no realiza detección ni segmentación automática de lesiones sin prompt.
- No se documentan sesgos conocidos ni evaluación de equidad entre poblaciones, equipos o protocolos de adquisición.
- Riesgo de alucinación entendido como segmentaciones espurias fuera de la lesión indicada: no se aportan métricas de falsos positivos ni estudios de robustez.
- No se especifican limitaciones de resolución, tamaño de vóxel ni rango de volúmenes CT soportados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrece garantía ni soporte por parte del autor.
- Uso clínico: no se declara validación regulatoria; cualquier aplicación en diagnóstico o decisión terapéutica requiere validación independiente y supervisión profesional.
- Documentación escasa: sin parámetros, contexto, datos de entrenamiento ni benchmarks publicados, la evaluación previa a producción exige pruebas propias sobre datos representativos.
- El repositorio en Hugging Face no registra descargas ni valoraciones, por lo que no hay evidencia comunitaria de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ahus-AIM/LiteEnsam
- Repositorio oficial en GitHub: https://github.com/Ahus-AIM/FLARE25
- Instrucciones de inferencia: https://github.com/Ahus-AIM/FLARE25#inference
- Paper (OpenReview): https://openreview.net/forum?id=Ev0c6zrp9N
- Dataset de entrenamiento: https://huggingface.co/datasets/FLARE-MedFM/FLARE-Task1-PancancerRECIST-to-3D
