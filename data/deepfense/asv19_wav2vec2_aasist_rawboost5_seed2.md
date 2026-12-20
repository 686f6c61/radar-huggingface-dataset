# DeepFense/ASV19_Wav2Vec2_AASIST_RawBoost5_Seed2

## Resumen

ASV19_Wav2Vec2_AASIST_RawBoost5_Seed2 es un detector de deepfakes de voz (audio spoofing) desarrollado por DeepFense, entrenado sobre la partición Logical Access de ASVspoof 2019. El sistema combina un frontend XLS-R-300M de wav2vec2 completamente entrenable (no congelado) con un backend AASIST, y aplica el algoritmo RawBoost 5 sobre la forma de onda completa como aumento de datos antes del recorte a 64.600 muestras a 16 kHz. La tarea es clasificación binaria audio (0 = spoof, 1 = bonafide) mediante logits y puntuaciones LLR.

El modelo corresponde a una ejecución independiente (seed 2) de una serie de tres semillas (2, 42 y 240); no es un ensemble. Se seleccionó en la época 45 (paso 81.540) por mínima pérdida de desarrollo con RawBoost 5. El checkpoint pesa 3,9 GB y se distribuye en formato PyTorch (.pth) junto con configuraciones YAML de inferencia y ficheros de resultados por grabación.

Su relevancia radica en que documenta una línea base auditable de detección de voz sintética con métricas completas sobre dos objetivos (ITW y ASV5) y trazabilidad de selección de checkpoint, algo poco habitual en modelos de esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec2) como frontend + AASIST como backend |
| Parametros totales | no disponible (XLS-R-300M: ~300 M en el frontend; backend no cuantificado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio limitada a 64.600 muestras a 16 kHz (~4,04 s) durante entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre ASVspoof 2019 Logical Access, principalmente inglés) |
| Licencia | no disponible (el código DeepFense es Apache-2.0; la model card indica que no se infiere una licencia de pesos separada) |
| Formato de pesos | PyTorch (.pth, `best_model.pth`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas: un frontend de auto-supervisión de voz XLS-R-300M (wav2vec2) cuyos pesos se descongelan y entrenan de extremo a extremo, seguido de un backend AASIST para clasificación anti-spoofing. El preprocesado aplica RawBoost algoritmo 5 sobre la forma de onda completa antes de recortar un prefijo de 64.600 muestras o rellenar por repetición a 16 kHz. El entrenamiento utilizó 25.380 grabaciones de entrenamiento y 24.844 de desarrollo, batch size 14 descartando el lote incompleto, Adam con learning rate 1e-6 y weight decay 1e-4, y pesos de entropía cruzada [0,1; 0,9] (0 = spoof, 1 = bonafide).

Se completaron 100 épocas en una NVIDIA H100 de 80 GB con PyTorch 2.4.1+cu121 y CUDA 12.1. El checkpoint seleccionado corresponde a la época 45 (paso 81.540), elegido por mínima pérdida de desarrollo fija con RawBoost 5 (0,0010087767). La semilla de vista de validación fue 20261206 y compartida entre ejecuciones. Los objetivos de test no se usaron para seleccionar checkpoints ni ajustar hiperparámetros. La model card explicita que este experimento es un control auditable con solo RawBoost y no reclama reproducir exactamente el checkpoint o el EER del artículo original.

## Capacidades

- Clasificación binaria de audio para detección de voz sintética (spoof frente a bonafide).
- Generación de dos logits (`logit_spoof`, `logit_bonafide`) y puntuación LLR (`logit_bonafide - logit_spoof`).
- Evaluación sobre grabaciones completas sin recorte ni padding, con batch size 1 y sin aumento de datos en inferencia.
- Soporte de inferencia con configuraciones portables para los objetivos ITW y ASV5.
- Integración con el framework DeepFense (basado en fairseq para dependencias XLS-R).
- No dispone de capacidades de generación de texto, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Verificación antifraude en centros de atención telefónica: el modelo puntúa llamadas completas (sin recorte) para detectar audio sintético antes de validar identidad o autorizar operaciones, aprovechando la evaluación sobre grabaciones íntegras.
- Moderación de contenido en plataformas de audio: filtrado de muestras generadas por TTS o clonación de voz en subidas de usuarios, usando el score LLR como señal de prioridad para revisión humana.
- Investigación en detección de deepfakes: línea base reproducible con métricas por grabación (`predictions.csv`) y trazabilidad de selección de checkpoint para comparar nuevos métodos.
- Evaluación de robustez frente a aumentos: el modelo está entrenado con RawBoost 5, por lo que sirve para estudiar el efecto de perturbaciones de canal y ruido en la detección.
- Auditoría de sistemas de verificación de locutor (ASV): el objetivo ASV5 evalúa el detector frente a ataques de suplantación en pipelines ASV, útil para validar contramedidas.
- Conjuntos de datos de control en producción: generar puntuaciones de referencia sobre corpus ITW para calibrar umbrales EER en un sistema de decisión.

## Benchmarks y rendimiento

Resultados de grabación completa (sin recorte, sin padding, batch size 1, sin aumento de evaluación) para esta semilla (seed 2):

| Objetivo | Grabaciones | EER LLR (%) | EER project score (%) |
|---|---:|---:|---:|
| ITW | 31.779 | 8,2761 | 8,1063 |
| ASV5 | 680.774 | 17,7333 | 17,3057 |

Media ± desviación estándar muestral de tres semillas (2, 42, 240), separada de esta semilla:

| Objetivo | EER LLR (%) | EER project score (%) |
|---|---:|---:|
| ITW | 8,4154 ± 1,0530 | 8,5507 ± 0,9039 |
| ASV5 | 18,2871 ± 2,2643 | 19,7369 ± 4,1765 |

EER significa equal error rate (menor es mejor). LLR = `logit_bonafide - logit_spoof`; el project score es el logit bonafide sin transformar. Las puntuaciones no se agrupan entre semillas; los valores individuales están en `summary.full.json`.

## Requisitos de hardware

- Entrenamiento documentado: una NVIDIA H100 de 80 GB por ejecución, PyTorch 2.4.1+cu121 y CUDA 12.1.
- VRAM estimada para inferencia: no disponible explícitamente; el checkpoint pesa 3,9 GB, por lo que en fp32 se requiere aproximadamente esa cifra más el estado de activaciones (el XLS-R-300M añade overhead). No se documentan cuantizaciones.
- GPU recomendadas: H100 para entrenamiento; para inferencia se espera que quepa en GPUs de 16-24 GB en fp32/fp16, aunque no está verificado en la model card.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 24 GB (RTX 3090/4090) con batch size 1, pero no confirmado por el autor.
- Opciones de despliegue: framework DeepFense (commit 3f2fe1146c48ea4bacc480dd96d806b6c72c09cf) con dependencias fairseq XLS-R; comando `python test.py --config ... --checkpoint ...`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la evaluación se hizo con batch size 1 sobre grabaciones completas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. La model card indica explícitamente que este experimento no reclama reproducir el checkpoint ni el EER del artículo original, y no incluye referencias a otros detectores (por ejemplo, variantes AASIST o wav2vec2 con frontend congelado) con métricas comparables.

## Limitaciones y advertencias

- Licencia de pesos no disponible: el código DeepFense es Apache-2.0, pero la model card advierte que no se infiere una licencia de pesos separada; el uso comercial queda sin aclarar.
- Uso previsto exclusivamente de investigación en detección de deepfakes de voz.
- EER en ASV5 superior al 17 % en esta semilla (hasta 19,7 % en project score en la media de tres semillas), con desviación estándar de hasta 4,18 puntos, lo que indica variabilidad notable entre semillas.
- Selección de checkpoint basada en pérdida de desarrollo con RawBoost 5; no se usaron objetivos de test para ajuste, pero el rendimiento en dominios distintos a ASVspoof 2019 Logical Access no está caracterizado.
- El entrenamiento usa ventanas de 64.600 muestras (~4,04 s), mientras que la evaluación es sobre grabaciones completas; la model card señala esta discrepancia.
- Los ficheros `predictions.csv` contienen rutas del clúster de entrenamiento y no incluyen el audio.
- Los scripts en `source/` requieren el layout original del clúster y Slurm, lo que dificulta su reproducción fuera de ese entorno.
- No se documentan sesgos específicos ni comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos/negativos en la clasificación, cuantificado por los EER reportados.

## Enlaces

- Hugging Face: https://huggingface.co/DeepFense/ASV19_Wav2Vec2_AASIST_RawBoost5_Seed2
- Repositorio DeepFense: https://github.com/Yaselley/deepfense-framework
- Dataset ASVspoof 2019 Logical Access (referenciado): https://huggingface.co/datasets/DeepFense/ASVSpoof19
