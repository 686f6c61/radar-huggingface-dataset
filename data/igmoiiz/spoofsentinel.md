# igmoiiz/SpoofSentinel

## Resumen

SpoofSentinel es un modelo de clasificación de audio orientado a la detección de deepfakes de voz (anti-spoofing), desarrollado por el usuario igmoiiz como proyecto del curso CS455 Deep Learning (otoño de 2026). El modelo trata de distinguir entre audio genuino y audio sintético generado por ataques de síntesis de voz no vistos durante el entrenamiento, un problema central en la verificación automática de hablante (ASV) y en la lucha contra el fraude por voz.

Se distribuye como un checkpoint de PyTorch basado en una ResNet-18 que opera sobre espectrogramas logarítmicos (logspec), exportado a una API FastAPI de demostración. El repositorio ocupa 0,1 GB y el checkpoint desplegado corresponde a la ejecución `FINAL_s7_resnet18_logspec_20261206-0513`. El autor advierte explícitamente en la model card de que el modelo generaliza mal a audio del mundo real.

La relevancia del proyecto es fundamentalmente académica y de investigación: sirve como referencia reproducible de un pipeline completo (manifiestos, EDA, caché de formas de onda, entrenamiento, exportación y API), pero no está pensado para producción. Los resultados publicados muestran una brecha severa entre el conjunto de desarrollo y los conjuntos de evaluación externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 sobre espectrogramas logarítmicos (logspec) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de audio, no modelo generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint de PyTorch (librería pytorch) |

## Arquitectura y entrenamiento

El modelo emplea una ResNet-18 adaptada a clasificación binaria de audio, tomando como entrada espectrogramas logarítmicos extraídos de las formas de onda. El pipeline del repositorio incluye construcción de manifiestos, análisis exploratorio de datos (EDA), caché de formas de onda y entrenamiento configurable mediante ficheros YAML (`configs/experiments/E01.yaml` y sucesivos). La métrica de evaluación declarada es EER (Equal Error Rate).

El entrenamiento se realizó sobre ASVspoof 2019 LA (Wang et al., 2020, licencia ODC-By) y se evaluó también sobre In-the-Wild (Müller et al., 2022, CC-BY-SA-4.0). No se especifican en la información disponible el número de tokens ni la composición detallada del dataset, ni si hubo técnicas de aumento de datos, RLHF o ajuste fino específico. La innovación declarada es la búsqueda de generalización frente a ataques de síntesis no vistos, aunque los resultados publicados indican que ese objetivo no se alcanzó de forma satisfactoria.

## Capacidades

- Clasificación binaria de audio: distingue entre voz genuina y voz sintética (spoof).
- Detección de deepfakes de audio orientada a anti-spoofing en verificación de hablante.
- Exposición mediante API REST con endpoints `GET /health`, `GET /model-info`, `POST /predict` (multipart `file`, umbral opcional `?threshold=`) y página de demostración en `/`.
- Salida estructurada en JSON con `p_spoof`, `label` y campos adicionales.
- Empaquetado en imagen Docker de CPU para despliegue sencillo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni capacidades multilingües en el sentido de generación de texto.

## Casos de uso

- Evaluación académica de pipelines de anti-spoofing: sirve como base reproducible para comparar arquitecturas (ResNet-18 frente a otras) sobre ASVspoof 2019 LA, con manifiestos y scripts versionados.
- Detección de intentos de fraude por voz en entornos controlados: el endpoint `/predict` permite clasificar un clip subido y devolver `p_spoof`, útil para prototipos de verificación de identidad por voz.
- Investigación sobre generalización a dominio real: los resultados en In-the-Wild (45,19 % EER) permiten estudiar la brecha entre datos de laboratorio y audio real, un problema abierto en la literatura.
- Docencia y formación: el repositorio incluye documentación (`CLAUDE.md`, carpeta `docs/`) y scripts de verificación de entorno, adecuado para cursos de deep learning aplicado a audio.
- Integración en demos de seguridad: la API FastAPI con Docker permite desplegar rápidamente un servicio de demostración para auditar clips sospechosos.
- Punto de partida para ajuste fino: al ser un checkpoint PyTorch, puede reentrenarse o adaptarse a nuevos conjuntos de ataques de síntesis con los scripts incluidos.

## Benchmarks y rendimiento

| Conjunto de evaluación | EER |
|---|---|
| Dev | 0,00 % |
| Eval | 14,80 % |
| In-the-Wild | 45,19 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de clasificación de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) y la arquitectura ResNet-18, la inferencia cabe holgadamente en GPUs de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte PyTorch; una RTX 4090 o superior es sobredimensionada para este modelo. Para entrenamiento se recomienda al menos una GPU con memoria suficiente para lotes de espectrogramas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna (GTX 1060 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: API FastAPI incluida (`uvicorn api.main:app`), imagen Docker de CPU (`docker build -f api/Dockerfile`), y el propio script de exportación (`scripts/export_model.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, el ecosistema de anti-spoofing incluye enfoques como AASIST, RawNet2 y sistemas basados en wav2vec2, pero no se han facilitado sus métricas en esta ficha, por lo que no se incluye comparación numérica.

## Limitaciones y advertencias

- Generalización deficiente a audio real: el propio autor indica que el modelo generaliza mal, con un EER del 45,19 % en In-the-Wild frente al 0,00 % en dev, lo que sugiere sobreajuste al dominio de entrenamiento.
- Brecha dev/eval: el salto del 0,00 % al 14,80 % en eval indica que el rendimiento en desarrollo no es representativo.
- Licencia no disponible: no se especifica licencia para los pesos ni para el código, lo que impide un uso comercial seguro sin consultar al autor.
- Sin autenticación en la API: el autor indica explícitamente que es una demo de curso y no debe exponerse públicamente.
- Modelo académico: no está validado para producción ni para decisiones de seguridad reales.
- Idiomas no documentados: se desconoce el comportamiento en lenguas distintas a las del dataset de entrenamiento.
- Riesgo de falsos positivos y negativos en audio con ruido, códecs o condiciones acústicas no vistas.
- No se documentan sesgos demográficos ni de acento, pero al entrenarse sobre ASVspoof 2019 LA es probable que herede sus limitaciones de cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igmoiiz/SpoofSentinel
- Repositorio GitHub: https://github.com/igmoiiz/SpoofSentinel
- Dataset ASVspoof 2019 LA: https://datashare.ed.ac.uk/handle/10283/3336
- Dataset In-the-Wild: https://huggingface.co/datasets/mueller91/In-The-Wild
