# LawrenceBai/chesttag

## Resumen

ChestTag es un clasificador multi-etiqueta de 14 patologías torácicas sobre radiografías de tórax (dataset NIH ChestX-ray14), desarrollado por LawrenceBai. No es un modelo completo: se distribuyen únicamente los adaptadores LoRA (rango 16 sobre todas las capas lineales) y la cabeza de clasificación con attention pooling, que se montan sobre el backbone congelado `microsoft/rad-dino` (ViT-B/14), un codificador visual médico preentrenado a gran escala. El repositorio pesa 0,1 GB porque no incluye los pesos del backbone.

El interés del artefacto es metodológico: el autor publica una evaluación reproducida de forma independiente sobre el split de test oficial (25.596 imágenes), con macro AUROC de 0,8462 y micro AUROC de 0,8845, y documenta explícitamente el ruido de etiquetas del dataset y el desfase de distribución en validación externa (caída de AUROC de 0,0973). Es un ejemplo de ficha honesta sobre las limitaciones de un clasificador médico entrenado con supervisión débil.

La licencia es de solo uso en investigación: el backbone declara MIT en Hugging Face pero Microsoft lo describe como research-only en su catálogo de Azure ML, y el autor adopta la lectura más estricta. No es un dispositivo médico y no debe usarse para diagnóstico, triaje ni ninguna decisión clínica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-B/14 congelado (rad-dino) + LoRA rango 16 en capas lineales + attention-pooling head + 14 cabezas de clasificación |
| Parámetros totales | no disponible (solo se publican adaptadores; el backbone se carga aparte) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 518 px) |
| Tipos de cuantización | no disponible (pesos en torch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | en, zh (etiquetas de la ficha; el modelo procesa imágenes, no texto) |
| Licencia | research-use-only-derivatives (código MIT; backbone con declaraciones contradictorias, se adopta la más estricta) |
| Formato de pesos | `best.pt` (torch zip, 55,44 MB, 642 miembros); sin backbone incluido |

## Arquitectura y entrenamiento

El modelo congela el backbone `microsoft/rad-dino` (ViT-B/14, parche 14, resolución de entrada 518 px) e inserta adaptadores LoRA de rango 16 con alpha 16 en todas las capas lineales. Sobre las representaciones del backbone aplica una cabeza de attention pooling seguida de 14 salidas independientes (clasificación multi-etiqueta). La configuración del run ganador es `r16_all_aug_g37`: LoRA r16/alpha16, todas las lineales, aumento de datos, attention pooling, scheduler coseno, learning rate 1e-4, batch 16, grid de búsqueda 37 y 5 épocas.

El entrenamiento se realizó sobre NIH ChestX-ray14, un dataset de etiquetas extraídas por NLP de informes de texto libre, lo que introduce ruido de supervisión considerable. El autor documenta una correlación de −0,697 entre la tasa de ruido por clase en entrenamiento y el AUROC por clase; corrigiendo ese ruido, la media estimada alcanza 0,9445. No se menciona RLHF, DPO ni ajuste por preferencias (no aplica a clasificación). La innovación destacable no es arquitectónica sino de evaluación: la puntuación publicada se regenera ejecutando de nuevo la inferencia sobre el checkpoint liberado, no se copia del log de entrenamiento.

## Capacidades

- Clasificación multi-etiqueta de 14 patologías torácicas: Atelectasis, Cardiomegaly, Effusion, Infiltration, Mass, Nodule, Pneumonia, Pneumothorax, Consolidation, Edema, Emphysema, Fibrosis, Pleural Thickening y Hernia (orden exacto en el repositorio de código).
- Salida de probabilidades por clase, apta para umbralizado con punto de Youden.
- Procesamiento de imágenes de radiografía de tórax en resolución 518 px mediante el procesador `BitImageProcessor`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de visión puro.
- No genera texto ni informes; solo puntuaciones por patología.
- Capacidades multilingües no aplican al modelo en sí (solo metadatos en inglés y chino).

## Casos de uso

- Investigación en clasificación médica con supervisión débil: punto de partida reproducible para estudiar el impacto del ruido de etiquetas en ChestX-ray14, con código de evaluación y tests incluidos.
- Benchmark de adaptadores LoRA sobre codificadores médicos: comparar r16/all-linear frente a otras configuraciones usando el mismo backbone congelado y el mismo split oficial.
- Docencia y experimentación en visión artificial médica: el repositorio de código incluye 42 tests (9 core + 33 de inferencia) y CI en Python 3.12, útil para aprender el flujo completo de evaluación.
- Detección de desfase de distribución: el pack externo de 4.313 imágenes permite reproducir el análisis de generalización y medir la caída de AUROC fuera del dominio de entrenamiento.
- Estudio de calibración y umbrales: la tabla de umbrales por clase y los F1 a punto de Youden sirven para analizar el compromiso sensibilidad/especificidad en cada patología.
- Prototipado de pipelines de clasificación torácica en entornos de investigación, siempre con revisión humana y sin uso clínico.

## Benchmarks y rendimiento

Evaluación sobre el split de test oficial de NIH ChestX-ray14 (25.596 imágenes), reproducida de forma independiente:

| Métrica | Valor |
|---|---|
| Macro AUROC medio | 0,8461682051163447 (citado como 0,8462) |
| Micro AUROC | 0,8845131377751853 (0,8845) |
| Imágenes evaluadas | 25.596 |
| Checkpoint | `r16_all_aug_g37` |
| Rango AUROC por clase | 0,7148 (Infiltration) a 0,9548 (Emphysema) |
| Rango F1 a umbral de Youden | 0,0852 (Pneumonia) a 0,5558 (Effusion); Hernia 0,1043 |
| AUROC corregido por ruido de etiquetas | 0,9445 |
| Caída de AUROC en pack externo | 0,0973 (4.313 imágenes) |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone ViT-B/14 a 518 px requiere típicamente entre 2 y 4 GB en fp16 para inferencia por lotes pequeños, pero no se confirma en la ficha.
- GPU recomendadas: no especificadas; cualquier GPU con suficiente memoria para ViT-B/14 a 518 px (por ejemplo, RTX 3090, RTX 4090, A100) debería bastar.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más, aunque no está verificado en la documentación.
- Opciones de despliegue: PyTorch + `transformers` (`Dinov2Model`, `BitImageProcessor`) y `peft` para fusionar los adaptadores; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChestTag (este) | Adaptadores LoRA sobre ViT-B/14 | Imagen 518 px | Macro AUROC 0,8462; micro 0,8845 en ChestX-ray14 | Research-only | Hugging Face + GitHub |
| microsoft/rad-dino | ViT-B/14 | Imagen 518 px | No disponible en esta ficha | MIT en HF / research-only en Azure ML | Hugging Face |
| Alternativas de clasificación torácica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: prohibido su uso en diagnóstico, triaje o cualquier decisión clínica.
- Ruido de etiquetas severo en NIH ChestX-ray14 (etiquetas extraídas por NLP); F1 muy bajos en clases como Pneumonia (0,0852) y Hernia (0,1043).
- Desfase de distribución real: caída de AUROC de 0,0973 en un pack externo de 4.313 imágenes; el 0,846 no debe interpretarse como rendimiento en el mundo real.
- Licencia restrictiva (research-use-only-derivatives) por la ambigüedad del backbone; el uso comercial no está permitido.
- Solo se publican adaptadores; es necesario descargar el backbone `microsoft/rad-dino` por separado, lo que añade dependencia y posibles conflictos de licencia.
- El modelo no genera texto ni informes; no sustituye a un radiólogo ni a un sistema de dictado.
- Idiomas declarados (en, zh) se refieren a metadatos, no a capacidades lingüísticas del modelo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos/negativos con umbrales mal calibrados.

## Enlaces

- Hugging Face: https://huggingface.co/LawrenceBai/chesttag
- Repositorio de código: https://github.com/NextBai/chesttag
- Backbone: https://huggingface.co/microsoft/rad-dino
- Paper del backbone (arXiv): https://arxiv.org/abs/2401.10815
- Paper del dataset (ChestX-ray8, CVPR 2017): no disponible como enlace directo en la información proporcionada
