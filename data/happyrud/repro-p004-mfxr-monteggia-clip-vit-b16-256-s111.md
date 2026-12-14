# happyRud/repro-p004-mfxr-monteggia-clip-vit-b16-256-s111

## Resumen

Este repositorio contiene una reproducción independiente del benchmark MFXR para la clasificación de fracturas de Monteggia en radiografías, implementada sobre una arquitectura CLIP ViT-B/16 adaptada a resolución de entrada de 256 × 256 píxeles. Lo publica el usuario happyRud y no procede de los autores originales del benchmark, que no liberaron un checkpoint entrenado oficial. El modelo resuelve una tarea concreta de clasificación binaria de imagen médica, no una tarea generativa de propósito general.

La relevancia es acotada y de tipo metodológico: sirve como referencia reproducible de los resultados del artículo de Li et al. (Scientific Data, 2026) sobre diagnóstico asistido de fracturas de Monteggia. El repositorio incluye dos conjuntos de pesos, `model.safetensors` (protocolo "author") y `model-clean.safetensors` (protocolo "clean"), entrenados con 2985 y 2708 imágenes respectivamente del dataset Figshare v1.

Se trata de un CLIP ViT-B/16 con 149.666.816 parámetros totales, checkpoint de 1,2 GB en safetensors, entrenado durante 200 épocas con AdamW y learning rate 5e-5. No es un modelo de lenguaje: no genera texto, no soporta tool calling y no tiene ventana de contexto en el sentido habitual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 con clasificador MonteggiaClassifier (upstream), entrada 256 × 256 |
| Parámetros totales | 149.666.816 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos publicados en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible (pendiente de designación por el propietario del repositorio; el dataset es CC BY 4.0) |
| Formato de pesos | safetensors (`model.safetensors`, `model-clean.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es CLIP ViT-B/16, un transformer de visión con parcheado 16 × 16 y 12 capas, adaptado para clasificación binaria de fracturas mediante el `MonteggiaClassifier` del repositorio upstream. Para inferencia a 256 × 256 es necesario inicializar dicho clasificador y redimensionar el embedding posicional visual a 256 antes de cargar los pesos con `safetensors.torch.load_model(strict=True)`. Los pesos están en FP32.

El entrenamiento usó 2985 imágenes de Figshare v1 con el cargador JPG oficial, batch size 16, semilla 111, AdamW con learning rate 5e-5, betas (0.9, 0.999) y weight decay 0.01, durante 200 épocas. La ejecución se reanudó en la época 56 en Kaggle (Tesla T4, PyTorch 2.11.0+cu130, FP32) a partir de un checkpoint de Colab T4 verificado por SHA-256, preservando el orden de ficheros, el estado del optimizador y los estados aleatorios. El artículo original empleó una RTX 4090. La evaluación del autor ajustó el índice de Youden J sobre el conjunto de test cada 20 épocas; la evaluación "clean" usó un modelo entrenado por separado y ajustó Youden J sobre 99 pacientes de entrenamiento reservados, con umbral estricto mayor que. La variante clean se entrenó con 2708 imágenes y 277 de validación.

## Capacidades

- Clasificación binaria de imágenes de radiografía para detección de fractura de Monteggia.
- Extracción de características visuales mediante el backbone ViT-B/16 de CLIP.
- No genera texto ni mantiene conversaciones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la clasificación de imagen radiológica para la que fue entrenado.

## Casos de uso

- Investigación reproducible en imagen médica: permite replicar y auditar los resultados del benchmark MFXR sin depender de un checkpoint oficial inexistente, comparando los protocolos "author" y "clean" con intervalos de confianza documentados.
- Evaluación comparativa de clasificadores de fracturas: sirve como línea base CLIP ViT-B/16 frente a otros modelos sobre el dataset Figshare v1, con métricas AUC, ACC, precisión, recall y F1 ya publicadas.
- Estudio de protocolos de ajuste de umbral: el repositorio documenta explícitamente el uso del índice de Youden J sobre test frente a validación reservada, útil para analizar el impacto del leakage en métricas reportadas.
- Docencia y formación en visión por computador aplicada a radiología: ejemplo completo de fine-tuning de CLIP con particiones train/val/test y métricas con bootstrap por paciente.
- Auditoría de reproducibilidad: permite verificar la influencia de la semilla, el hardware (T4 frente a RTX 4090) y la reanudación de entrenamiento sobre los resultados finales.
- Prototipado de pipelines de clasificación radiológica en entornos de investigación: integrable como módulo de inferencia por imagen con `safetensors.torch.load_model`, siempre fuera de uso clínico.

## Benchmarks y rendimiento

Resultados en porcentaje sobre el conjunto de test, con intervalos de confianza al 95 % (Wilson para ACC, precisión y recall; bootstrap de 2000 extracciones por paciente para AUC y F1).

| Protocolo | Métrica | Reproducción (IC 95 %) | Pesos oficiales | Tabla 2 del artículo |
|---|---|---|---|---|
| author | AUC | 78,44 [75,70; 81,14] | no disponible | 73,19 |
| author | ACC | 74,33 [72,12; 76,41] | no disponible | 65,16 |
| author | Precision | 82,21 [79,60; 84,55] | no disponible | 83,13 |
| author | Recall | 75,38 [72,61; 77,95] | no disponible | 55,76 |
| author | F1 | 78,64 [76,21; 81,01] | no disponible | 66,75 |
| clean | AUC | 73,47 [70,60; 76,41] | no disponible | 73,19 |
| clean | ACC | 68,93 [66,61; 71,15] | no disponible | 65,16 |
| clean | Precision | 77,81 [74,99; 80,40] | no disponible | 83,13 |
| clean | Recall | 70,57 [67,67; 73,31] | no disponible | 55,76 |
| clean | F1 | 74,02 [71,04; 76,61] | no disponible | 66,75 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6-1 GB en FP32 para los 149,7 M de parámetros, más el coste de activaciones de una imagen de 256 × 256, muy inferior a 1 GB adicional en batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se ejecutó en Tesla T4 y el artículo original en RTX 4090.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para inferencia puntual.
- Opciones de despliegue: carga directa con PyTorch y `safetensors.torch.load_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (CLIP ViT-B/16 MFXR) | 149,7 M | 256 × 256 | Clasificación binaria de fractura de Monteggia | no disponible | Pesos en Hugging Face |
| CLIP ViT-B/16 original (OpenAI) | 149,7 M | 224 × 224 | Visión-lenguaje zero-shot | MIT (según release original) | Pesos públicos |
| Checkpoint oficial MFXR | no disponible | no disponible | Clasificación de fractura de Monteggia | no disponible | No liberado por los autores |

No se dispone de datos comparativos de rendimiento frente a otras arquitecturas específicas para esta tarea en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo clasifica fracturas de Monteggia en radiografías y no debe reutilizarse fuera de ese dominio sin reentrenamiento.
- No apto para uso clínico: es una reproducción de investigación, sin validación regulatoria ni externa.
- Sesgos potenciales derivados del dataset Figshare v1 (2985 imágenes, distribución demográfica y de equipos desconocida), no documentados en la información disponible.
- Riesgo de sobreajuste al split de test: el protocolo "author" ajusta el umbral con Youden J sobre test, lo que puede inflar las métricas frente a la variante "clean".
- Diferencia de hardware y software respecto al artículo original (Kaggle T4 frente a RTX 4090), con reanudación desde checkpoint, lo que puede introducir divergencias no cuantificadas.
- Licencia sin definir: los pesos no pueden asumirse utilizables comercialmente hasta que el propietario del repositorio designe una licencia; el repositorio upstream del benchmark tampoco especifica licencia de código.
- Requiere pasos manuales de preparación (redimensionar el embedding posicional a 256 e inicializar `MonteggiaClassifier`), lo que aumenta el riesgo de errores de integración.
- Idiomas y cuantizaciones no documentados; no hay soporte de tooling estándar de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/happyRud/repro-p004-mfxr-monteggia-clip-vit-b16-256-s111
- Repositorio del benchmark MFXR: https://github.com/ninglitony/Benchmark-for-MFXR/tree/d32525f0d592a6077ab3d3371c7b8849f43e6180
- Artículo: Li, N., Xiong, Z., Tang, S., Zhao, Z., Xue, S., Jiang, C., Liu, A., Liang, Y. "An X-ray Dataset and Benchmark for AI-Based Diagnosis of Monteggia Fractures". Scientific Data 13, 1494 (2026). https://doi.org/10.1038/s41597-026-07547-y
- Dataset Figshare v1: https://doi.org/10.6084/m9.figshare.30335941.v1
