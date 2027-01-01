# FengXi520/Educg-CAPTCHA-CNN-R2

## Resumen

Educg-CAPTCHA-CNN-R2 es una red neuronal convolucional (CNN) entrenada por FengXi520 para resolver CAPTCHAs del tipo "Educg" mediante reconocimiento óptico de caracteres (OCR). El modelo recibe imágenes RGB de 130 × 48 píxeles y produce cinco posiciones de salida, cada una con 31 clases posibles (los caracteres definidos en `config.json`). Cuenta con 379.719 parámetros entrenables y se entrenó durante 8 épocas sobre un conjunto de 3.000 imágenes.

El repositorio incluye los pesos en PyTorch (`final.pt`), la definición de la red (`train.py`), la configuración de entrenamiento (`config.json`) y una conversión a Core ML en precisión FP32 (`EducgCaptchaR2.mlpackage`) con tamaño de lote 1. La relevancia del modelo es limitada y muy específica: se trata de una herramienta de OCR para un formato concreto de CAPTCHA, orientada a investigación y verificación offline autorizada, no a un modelo de propósito general.

El autor advierte explícitamente en la model card que el resultado de evaluación (500 de 500 coincidencias exactas en un conjunto de test de 500 imágenes) sirve para verificar la consistencia de la conversión entre PyTorch y Core ML, y no permite inferir la precisión sobre datos nuevos, ya que el conjunto de test se empleó previamente para revisar predicciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (definida en `train.py`) |
| Parametros totales | 379.719 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 (PyTorch y Core ML); no se documentan otras |
| Idiomas soportados | no disponible (reconocimiento de caracteres, no texto libre) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`final.pt`) y Core ML (`EducgCaptchaR2.mlpackage`, FP32) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional cuyo diseño exacto se encuentra en `train.py`, con 379.719 parámetros. La entrada es una imagen RGB de 130 × 48 en formato NCHW, `float32`, normalizada una sola vez con la operación `(255 - x) / 255`. La salida son cinco posiciones independientes, cada una con 31 clases de puntuación, lo que corresponde a un esquema de clasificación por posición para secuencias de cinco caracteres.

El entrenamiento se realizó durante 8 épocas sobre 3.000 imágenes. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de optimización específicas más allá del entrenamiento supervisado. La conversión a Core ML utiliza precisión FP32 con tamaño de lote 1, lo que sugiere un objetivo de despliegue local en dispositivos Apple.

## Capacidades

- Reconocimiento de CAPTCHAs del tipo Educg: decodifica imágenes de 130 × 48 en cinco posiciones de carácter con 31 clases por posición.
- Clasificación multi-salida por posición (cinco cabezas de clasificación concomitantemente).
- Inferencia offline en PyTorch y en Core ML (lote 1).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo de razonamiento (thinking), audio ni otras modalidades.

## Casos de uso

- Investigación sobre robustez de CAPTCHAs: el modelo puede emplearse como referencia para medir la resistencia de un esquema concreto de CAPTCHA frente a ataques de OCR automatizados, comparando su tasa de acierto con variantes de diseño.
- Verificación de pipelines de conversión PyTorch a Core ML: el par de artefactos `final.pt` y `EducgCaptchaR2.mlpackage` permite comprobar que una conversión mantiene las predicciones, tal como documenta el autor con los ficheros `test.json` y `verification.json`.
- Evaluación de modelos OCR ligeros en dispositivos Apple: con 379.719 parámetros y lote 1 en Core ML FP32, es adecuado para experimentar con inferencia local en macOS o iOS sin GPU dedicada.
- Docencia y prácticas de visión por computador: la simplicidad del modelo (CNN pequeña, 3.000 imágenes, 8 épocas) lo hace útil como ejemplo de un pipeline completo de clasificación multi-salida.
- Auditoría de sistemas propios: si una organización opera un CAPTCHA del tipo Educg, puede usar este modelo para estimar su vulnerabilidad antes de migrar a un esquema alternativo.
- Replicación de experimentos: la presencia de `config.json` y `train.py` permite reproducir el entrenamiento y analizar el efecto del número de épocas o del tamaño del conjunto.

## Benchmarks y rendimiento

| Evaluacion | PyTorch | Core ML |
|---|---|---|
| Coincidencia exacta sobre 500 imágenes de test | 500/500 | 500/500 |

El autor indica que este resultado se obtuvo sobre un conjunto de test que se había utilizado previamente para revisar predicciones, por lo que sirve para verificar la consistencia de la conversión y no como estimación de precisión sobre datos nuevos. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 para los pesos (379.719 parámetros × 4 bytes ≈ 1,5 MB), más las activaciones de una imagen de 130 × 48.
- GPU recomendadas: no aplica; el modelo es lo suficientemente pequeño para ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y también en CPU sin GPU dedicada.
- Opciones de despliegue: PyTorch (carga de `final.pt` con la definición de `train.py`), Core ML (lote 1, FP32) en macOS/iOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Las alternativas habituales para OCR de CAPTCHA (por ejemplo, redes CNN de clasificación de caracteres o modelos OCR generalistas como CRNN o TrOCR) no aparecen referenciadas en la documentación del repositorio, por lo que no se incluye una comparativa con datos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero el entrenamiento con 3.000 imágenes de una fuente concreta implica una distribución de datos muy estrecha y un riesgo alto de sobreajuste a ese formato.
- Riesgo de alucinación: no aplica en sentido estricto, pero el modelo puede producir predicciones erróneas con alta confianza en imágenes fuera de la distribución de entrenamiento.
- Limitación de contexto e idioma: el modelo solo reconoce 31 clases por posición y cinco posiciones; no es extensible a otras longitudes o alfabetos sin reentrenar.
- Restricción de licencia: AGPL-3.0, lo que impone obligaciones de copyleft en caso de distribución o de ofrecer el modelo como servicio en red.
- El autor restringe el uso a "investigación offline y verificación autorizada"; el uso del modelo para resolver CAPTCHAs de terceros sin autorización puede infringir legislación aplicable y los términos de servicio de los sitios afectados.
- La métrica 500/500 no debe interpretarse como precisión esperada en producción, según el propio autor.
- No se documentan resultados sobre conjuntos independientes ni sobre variantes del CAPTCHA.

## Enlaces

- Hugging Face: https://huggingface.co/FengXi520/Educg-CAPTCHA-CNN-R2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
