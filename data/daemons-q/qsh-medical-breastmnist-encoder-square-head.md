# Daemons-Q/qsh-medical-breastmnist-encoder-square-head

## Resumen

`qsh-medical-breastmnist-encoder-square-head` es un modelo de clasificación de imágenes médicas publicado por el usuario Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación "quantum-safe" con cifrado homomórfico CKKS. El modelo se distribuye como un clasificador binario de ultrasonidos de mama (BreastMNIST, 28x28 píxeles) dividido en dos piezas: un encoder CNN que el cliente ejecuta en claro sobre su propia imagen y una cabeza clasificadora que se evalúa cifrada bajo CKKS sobre los 128 latentes del encoder.

La arquitectura es una CNN pequeña de seis convoluciones 3x3 (64, 128 y 256 canales, con batch norm y ReLU), pooling global promedio y una capa densa a 128 dimensiones; la cabeza aplica estandarización, una densa 128→16, elevación al cuadrado y una densa 16→2. El encoder se entrenó por ajuste de funciones (function matching) a las características pooled de un ResNet-18 docente, y la cabeza con las etiquetas suaves del docente, de modo que el estudiante (1.179.250 parámetros) replica la representación del docente (11.171.266 parámetros).

Es relevante por su enfoque de privacidad: demuestra un flujo de inferencia médica federada donde el cliente no comparte la imagen en claro y el servidor solo evalúa la cabeza sobre latentes cifrados. El repositorio no contiene pesos en safetensors ni GGUF, sino ONNX y un `weights.json`, y el modelo no registra descargas ni likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (6 convoluciones 3x3: 64, 128, 256 canales con batch norm y ReLU; global average pool; densa a 128) + cabeza cifrada (estandarizacion, densa 128→16, x^2, densa 16→2) |
| Parametros totales | 1.179.250 (estudiante); docente ResNet-18 de referencia con 11.171.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes de 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | other (`cc-by-4.0-asserted-by-medmnist`, enlace a CC BY 4.0) |
| Formato de pesos | ONNX (`onnx/encoder.onnx`, `onnx/model.onnx`) y `weights.json` para la cabeza |

## Arquitectura y entrenamiento

El modelo es una CNN dividida en dos componentes. El encoder (`onnx/encoder.onnx`) procesa la imagen de 28x28 en claro y produce un vector de 128 latentes; la cabeza (`weights.json`) se evalúa bajo CKKS sobre esos latentes cifrados y devuelve dos logits. `onnx/model.onnx` es la versión unida en texto plano para re-puntuación. El encoder se ajustó por function matching a las características pooled de un ResNet-18 docente y la cabeza se entrenó con las etiquetas suaves del docente, lo que transfiere la representación del docente a una red mucho menor.

Los datos de entrenamiento son MedMNIST v2 BreastMNIST: 780 imágenes de 28x28 (546 de entrenamiento y 156 de evaluación), derivadas de BUSI (Al-Dhabyani et al., 2020). El autor documenta que el encoder se ajustó además a imágenes adicionales sin etiquetas, convertidas a escala de grises y redimensionadas a 28x28, descartando las que tuvieran correlación de Pearson r ≥ 0.98 con imágenes de validación o test de BreastMNIST. No se menciona RLHF, DPO ni entrenamiento por refuerzo; el procedimiento es destilación supervisada por etiquetas suaves.

## Capacidades

- Clasificación binaria de imágenes de ultrasonidos de mama a 28x28 píxeles (benigno/maligno).
- Inferencia dividida: encoder en claro en el cliente y cabeza evaluable bajo cifrado homomórfico CKKS.
- Exportación a ONNX y ejecución en navegador mediante `onnxruntime-web` (etiqueta del repositorio).
- Re-puntuación en texto plano mediante el modelo unido `onnx/model.onnx`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Clasificación de ecografías mamarias en un flujo federado: el cliente ejecuta el encoder localmente sobre la imagen y envía solo los 128 latentes cifrados; el servidor evalúa la cabeza sin ver la imagen original.
- Demostración de privacidad en IA médica: el proyecto QSMPC-QKD-QHE-AI-Hybrid usa este modelo como pieza de una orquestación quantum-safe, útil para prototipos de cumplimiento y auditoría de privacidad.
- Inferencia en navegador: al estar exportado a ONNX y etiquetado para `onnxruntime-web`, permite ejecutar el encoder en el cliente web sin backend de GPU.
- Re-puntuación y validación de pipelines: `onnx/model.onnx` permite reproducir la decisión en claro y comparar contra la ruta cifrada para detectar errores de implementación del esquema CKKS.
- Investigación sobre destilación docente-estudiante: el par ResNet-18 (11,17 M parámetros) y estudiante (1,18 M) sirve para estudiar cuánta representación se conserva al reducir el tamaño en casi un orden de magnitud.
- Benchmark de referencia en MedMNIST: con AUC 0,922932 frente al baseline publicado de 0,901 (ResNet-18 @28px) y el techo de 0,919 (Google AutoML Vision), es un punto de comparación para métodos ligeros sobre BreastMNIST.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| agreement | 0.948718 |
| auc | 0.922932 |
| auc_judging | 0.917075 |
| disagreement_on_positives | 0.095238 |
| export_seed | 2 |
| majority_class_rate | 0.730769 |
| n_classes_predicted | 2 |
| n_eval | 156 |
| student_metric | 0.865385 |
| student_params | 1179250 |
| teacher_metric | 0.865385 |
| teacher_params | 11171266 |

Baselines publicados citados por el autor: AUC objetivo 0,901 (ResNet-18 @28px, MedMNIST v2, Yang et al., Scientific Data 10:41, 2023; AUC 0,901 / ACC 0,863) y techo publicado 0,919 (Google AutoML Vision, MedMNIST v2).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (1,18 M parámetros y entrada 28x28), el modelo es muy pequeño y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, y también CPU.
- Cabe en GPU consumer: sí, con margen amplio (el tamaño del repo es 0,0 GB).
- Opciones de despliegue: ONNX Runtime, `onnxruntime-web` (navegador), y evaluación de la cabeza bajo CKKS en el servidor según el proyecto del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-medical-breastmnist-encoder-square-head (estudiante) | 1.179.250 | imagen 28x28 | 0,922932 | other (CC BY 4.0 asserted by MedMNIST) | Hugging Face, ONNX |
| ResNet-18 @28px (docente / baseline) | 11.171.266 | imagen 28x28 | 0,901 publicado (0,865385 docente medido aquí) | no disponible | baseline MedMNIST v2 |
| Google AutoML Vision (techo publicado) | no disponible | imagen 28x28 | 0,919 | no disponible | servicio propietario |

## Limitaciones y advertencias

- Licencia: el autor declara `cc-by-4.0-asserted-by-medmnist`; MedMNIST licencia su conjunto derivado bajo CC BY 4.0, pero BUSI (origen de BreastMNIST) no publica licencia, solo solicita cita. El autor documenta esta ambigüedad y asume la publicación de los repos bajo esa base.
- Contaminación del dataset: el autor cita a Pawlowska et al. (2023) sobre 155 imágenes duplicadas (19 % de 780), ocho lesiones en ambos conjuntos y 70 imágenes con estructuras ajenas a la mama; mide un par exacto duplicado entre train y test (train[115] maligno, test[76] benigno) y 216 pares casi duplicados con RMSE ≤ 0,05.
- Fuga train/test medida: 52 de las 156 imágenes de test tienen un casi duplicado (r ≥ 0,98) en train o validación; 145 de las 546 de entrenamiento tienen otro. El autor indica que sin esas 52 imágenes los dos modelos publicados se mueven como máximo 0,0021 en AUC.
- Sesgo de clase: `majority_class_rate` de 0,730769 indica un desequilibrio marcado hacia la clase mayoritaria; `disagreement_on_positives` de 0,095238 señala un 9,5 % de desacuerdo en positivos.
- Tamaño de evaluación reducido: `n_eval` = 156, por lo que las métricas tienen alta varianza.
- Riesgo de alucinación y uso clínico: es un modelo de investigación sobre un dataset pequeño; no está validado para diagnóstico clínico y no debe usarse en producción médica sin validación externa.
- Dependencia del esquema CKKS: la ruta cifrada requiere implementar correctamente la cabeza sobre latentes cifrados; la ruta en claro (`onnx/model.onnx`) está disponible porque los pesos son públicos, lo que anula la garantía de privacidad si el cliente la usa.
- Idiomas: no disponible; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-medical-breastmnist-encoder-square-head
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- MedMNIST: https://medmnist.com/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia MedMNIST v2: Yang, Shi, Wei, Liu, Zhao, Ke, Pfister & Ni, Scientific Data 10:41 (2023)
- Referencia BUSI: Al-Dhabyani, Gomaa, Khaled & Fahmy, Data in Brief 28:104863 (2020)
- Carta sobre duplicados: Pawlowska, Karwat & Zolek, Data in Brief 48:109247 (2023), PMC10293973
