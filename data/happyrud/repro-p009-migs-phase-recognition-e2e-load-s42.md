# happyRud/repro-p009-migs-phase-recognition-e2e-load-s42

## Resumen

Este repositorio contiene un artefacto de investigación reproducible para la clasificación de fases quirúrgicas en vídeo, aplicado a cirugía de glaucoma mínimamente invasiva (MIGS). Lo publica el usuario independiente happyRud como reproducción del trabajo de Wang et al. (Scientific Data, 2026) sobre un conjunto de datos multicéntrico de vídeo quirúrgico. No es un modelo listo para producción, sino una reproducción de investigación con inicialización desde cero (scratch) y una única semilla.

La arquitectura de origen es STMViT, tomada de la revisión beddae33d57b30393ccb2145be377ce3953183bf del proyecto E2E-LOAD, bajo licencia Apache-2.0. El entrenamiento se realizó en una GPU V100 en FP32 durante 12 épocas con AdamW (learning rate 8e-5) y batch size 2, usando solo 3 vídeos de entrenamiento, 2 de validación y 2 de test. El resultado es un modelo de demostración con rendimiento muy inferior al del artículo original (cAP 49,70 % frente a 97,3 %), lo que refleja las limitaciones del protocolo reducido.

El interés del artefacto es metodológico: documenta de forma transparente una reproducción parcial con intervalos de confianza bootstrap y advierte explícitamente de que carece de validación clínica. Es relevante para quienes investigan reproducibilidad en visión por computador aplicada a vídeo quirúrgico, no como base para despliegues reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | STMViT (variante de ViT para vídeo con memoria temporal, procedente de E2E-LOAD) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana corta: 4 ventanas de 4 chunks de 6 fotogramas) |
| Tipos de cuantización | no disponible (entrenado y evaluado en FP32) |
| Idiomas soportados | no disponible (tarea de clasificación de vídeo, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; formato no especificado en la model card) |

## Arquitectura y entrenamiento

El modelo se basa en STMViT, una arquitectura transformer para clasificación de vídeo con mecanismo de memoria temporal, extraída del proyecto E2E-LOAD. En esta reproducción se desactiva la memoria larga ("long memory disabled") y se trabaja con ventanas cortas: 4 ventanas por vídeo y 8 chunks por ventana, con chunks de 6 fotogramas. Los fotogramas se redimensionan a 96 × 96 píxeles y se muestrean nominalmente a 24 fps. La salida es multilabel con activación sigmoide sobre las fases quirúrgicas.

El entrenamiento parte de inicialización scratch (sin pesos preentrenados), semilla 42, 12 épocas en V100 con FP32, optimizador AdamW con learning rate 8e-5 y batch size 2. El conjunto de datos es mínimo: 3 vídeos de entrenamiento, 2 de validación y 2 de test. La selección de época se hizo por BCE de validación, eligiendo la época 3. No se documenta uso de RLHF, DPO ni aumentos de datos adicionales. Los datos de origen proceden de Zenodo 19438128 (CC BY 4.0) y del artículo de Wang et al. (DOI 10.1038/s41597-026-07535-2).

## Capacidades

- Clasificación multilabel de fases quirúrgicas en vídeo de cirugía MIGS.
- Procesamiento de vídeo de ventana corta con chunks de 6 fotogramas a 96 × 96 píxeles.
- Predicción con activación sigmoide sobre múltiples etiquetas de fase simultáneas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Sin capacidades multilingües (no procesa texto).
- Sin modo thinking, visión general, audio ni otras modalidades fuera del vídeo quirúrgico.

## Casos de uso

- Reproducción académica de resultados: sirve como punto de partida documentado para replicar el experimento de Wang et al. con semilla fija y protocolo explícito, permitiendo comparar variaciones de hiperparámetros.
- Auditoría de reproducibilidad: el artefacto incluye intervalos de confianza bootstrap y una comparación explícita con el artículo original, útil para estudiar la brecha entre reproducciones parciales y resultados publicados.
- Docencia en visión por computador médica: ejemplo realista de un pipeline de clasificación de vídeo quirúrgico con dataset pequeño, útil para ilustrar sobreajuste y selección de época.
- Desarrollo de protocolos de evaluación: la estructura de ventanas cortas y chunks de 6 fotogramas puede reutilizarse como plantilla para experimentos controlados con STMViT.
- Pruebas de infraestructura de entrenamiento: al caber en una V100 y usar batch size 2, sirve para validar pipelines de entrenamiento en FP32 antes de escalar a datasets mayores.
- Investigación sobre calibración y métricas: los resultados cAP/mAP con intervalos bootstrap permiten estudiar la variabilidad estadística con conjuntos de test muy reducidos (2 vídeos).

## Benchmarks y rendimiento

| Test | Reproducción | IC bootstrap 95 % (vídeo) | Artículo | Evaluación con pesos oficiales |
|---|---:|---|---:|---|
| cAP | 49,70 % | 43,36–54,72 % | 97,3 % | no disponible |
| mAP | 23,24 % | 23,24–44,11 % | 95,1 % | no disponible |

La model card advierte de que el resultado con ventana corta y 2 vídeos de test usa un protocolo y un soporte de clases distintos del test externo completo del artículo. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,1 GB y el entrenamiento se hizo en V100 en FP32, lo que sugiere un modelo pequeño que cabría en GPUs consumer, pero no se documenta la cifra exacta.
- GPU recomendadas: V100 (usada en el entrenamiento); cualquier GPU con soporte FP32 y suficiente memoria para vídeo a 96 × 96 debería bastar.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo y la resolución de entrada, aunque no se confirma en la model card.
- Opciones de despliegue: no documentadas (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de vídeo, estos frameworks no aplican directamente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | cAP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este artefacto (happyRud) | STMViT, ventana corta | no disponible | ventana corta (4×8 chunks) | 49,70 % | Apache-2.0 | Hugging Face |
| Wang et al. (artículo original) | STMViT (protocolo completo) | no disponible | test externo completo | 97,3 % | no disponible | Pesos no encontrados |
| E2E-LOAD (revisión beddae33) | STMViT | no disponible | no disponible | no disponible | Apache-2.0 | Repositorio de origen |

No se dispone de datos suficientes para comparar con otros modelos de clasificación de vídeo quirúrgico de la misma categoría.

## Limitaciones y advertencias

- Sin validación clínica: la model card lo declara explícitamente como artefacto de investigación.
- Rendimiento muy inferior al artículo original (cAP 49,70 % frente a 97,3 %), atribuible al protocolo reducido y al entrenamiento scratch.
- Conjunto de datos mínimo (3/2/2 vídeos) que provoca alta varianza; los intervalos bootstrap son amplios (mAP entre 23,24 % y 44,11 %).
- Protocolo distinto al del artículo: ventana corta, memoria larga desactivada y soporte de clases diferente, por lo que la comparación directa no es válida.
- Riesgo de sobreajuste elevado con solo 3 vídeos de entrenamiento y 12 épocas.
- Sin información sobre sesgos demográficos, de centro hospitalario o de equipamiento quirúrgico.
- Licencia Apache-2.0 permite uso comercial del código y pesos, pero los datos de origen (Zenodo 19438128) son CC BY 4.0 y deben atribuirse.
- No apto para producción ni para asistencia clínica en ningún caso.

## Enlaces

- Hugging Face: https://huggingface.co/happyRud/repro-p009-migs-phase-recognition-e2e-load-s42
- Artículo de referencia: DOI 10.1038/s41597-026-07535-2 (Wang et al., Scientific Data 13, 1257, 2026)
- Datos de origen: Zenodo 19438128 (CC BY 4.0)
- Repositorio de arquitectura: E2E-LOAD, revisión beddae33d57b30393ccb2145be377ce3953183bf (Apache-2.0)
