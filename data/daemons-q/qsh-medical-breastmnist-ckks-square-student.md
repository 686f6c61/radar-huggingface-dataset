# Daemons-Q/qsh-medical-breastmnist-ckks-square-student

## Resumen

`qsh-medical-breastmnist-ckks-square-student` es un modelo de clasificación de imágenes muy pequeño (CNN de 434 parámetros) desarrollado por Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demo de orquestación "quantum-safe". Concretamente, es un estudiante destilado de una red mayor (11,17 M de parámetros) entrenado sobre BreastMNIST, el subconjunto de imágenes de ecografía mamaria de MedMNIST v2 a 28x28 píxeles.

La particularidad del modelo es que su arquitectura está diseñada para poder evaluarse de extremo a extremo bajo cifrado homomórfico CKKS: la entrada se cifra en el cliente, el evaluador multiplica por los pesos de la convolución, eleva al cuadrado (activación cuadrática en lugar de ReLU), aplica un pooling promedio y una capa densa, y el cliente descifra dos logits. El modelo se distribuye en formato ONNX y safetensors, con tags de `onnxruntime-web`, `privacy-preserving` y `medical-fl`.

Es relevante en el nicho concreto de inferencia sobre datos médicos cifrados, no como modelo de producción general. Sus métricas son modestas (AUC 0,820; acuerdo con el profesor 0,75) y el autor advierte explícitamente de que deben leerse frente al profesor destilado, no frente a la literatura publicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN: 1 bloque convolucional (1→4 canales, 3x3, batch norm plegada), activación x², avg-pool, densa 196→2, entrada 14x14 |
| Parámetros totales | 434 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | other (cc-by-4.0-asserted-by-medmnist) |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

La red es una CNN mínima pensada para minimizar la profundidad multiplicativa bajo CKKS: un único bloque convolucional de 1 a 4 canales con kernel 3x3 y batch norm plegada, seguido de una activación cuadrática x², un average pooling y una capa densa de 196 a 2 salidas sobre entradas de 14x14. El propio autor indica que la profundidad multiplicativa resultante es 3, lo que exige un contexto CKKS propio (N=8192 con 48+34+34+34+52 bits, o N=16384 con 60+40+40+40+60), ambos dentro del límite post-cuántico de 128 bits del estándar de HomomorphicEncryption.org.

El modelo es un estudiante destilado (434 parámetros) de un profesor de 11.171.266 parámetros. Se entrenó sobre MedMNIST v2 BreastMNIST (780 imágenes a 28x28, derivadas de BUSI). El autor documenta mediciones de duplicados exactos y casi duplicados en el dataset, y reporta que la concordancia con el profesor se midió offline y en texto plano. No se detallan en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni si hubo RLHF o DPO (no aplica en este caso).

## Capacidades

- Clasificación binaria de imágenes de ecografía mamaria (benigno/maligno) a 28x28 píxeles.
- Evaluación de extremo a extremo bajo cifrado homomórfico CKKS sin descifrar capas intermedias.
- Inferencia en navegador mediante `onnxruntime-web` (tag declarado).
- Compatible con despliegues de aprendizaje federado médico (tag `medical-fl`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de ecografías mamarias en entornos con requisitos de privacidad: el modelo puede evaluarse sobre imágenes cifradas con CKKS, de modo que el servidor de inferencia nunca ve el dato en claro.
- Demostración de orquestación quantum-safe: sirve como pieza de una arquitectura de MPC/QKD/QHE híbrida para validar el flujo completo cliente-evaluador-cliente.
- Aprendizaje federado médico: por su tamaño (434 parámetros) y su compatibilidad con CKKS, es adecuado para escenarios donde varios hospitales agregan gradientes o predicciones sin compartir imágenes.
- Pruebas de concepto de inferencia en navegador: el formato ONNX y el tag `onnxruntime-web` permiten ejecutar el modelo en cliente web sin backend.
- Benchmark de referencia para estudiantes destilados: permite comparar el coste de evaluar un estudiante pequeño frente a un profesor de 11 M de parámetros bajo cifrado.
- Validación de pipelines CKKS: al tener profundidad multiplicativa 3, es útil para verificar parámetros de contexto (N, cadena de bits) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| agreement | 0,75 |
| auc | 0,819758 |
| disagreement_on_positives | 0,22807 |
| export_seed | 2 |
| majority_class_rate | 0,730769 |
| metric_delta | 0,160257 |
| metric_delta_pp | 16,0257 |
| n_classes_predicted | 2 |
| n_eval | 156 |
| student_metric | 0,705128 |
| student_params | 434 |
| teacher_metric | 0,865385 |
| teacher_params | 11171266 |

Baselines publicados citados por el autor: AUC objetivo 0,901 (ResNet-18 @28px, MedMNIST v2, Yang et al., Scientific Data 10:41, 2023; ACC 0,863) y techo publicado 0,919 (Google AutoML Vision, MedMNIST v2). El autor reporta además, con cinco semillas pre-registradas, un AUC de test de 0,8435 (sd 0,0198) frente a 0,8182 (sd 0,0045) para la arquitectura del estudiante publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 434 parámetros el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren; cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobrada. El cuello de botella real es el coste computacional de CKKS, no el modelo.
- Cabe en consumer GPU: sí, en todas.
- Opciones de despliegue: ONNX Runtime, `onnxruntime-web` (navegador), y evaluación CKKS con contextos N=8192 o N=16384 según el esquema descrito.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-medical-breastmnist-ckks-square-student | 434 | no aplica | AUC 0,820; agreement 0,75 | other (cc-by-4.0-asserted-by-medmnist) | Hugging Face (ONNX, safetensors) |
| Profesor destilado del mismo proyecto | 11.171.266 | no aplica | métrica 0,865 | no disponible | no disponible |
| ResNet-18 @28px (MedMNIST v2, Yang et al.) | no disponible en la información | no aplica | AUC 0,901; ACC 0,863 | no disponible | baseline publicado |
| Google AutoML Vision (MedMNIST v2) | no disponible en la información | no aplica | AUC 0,919 | no disponible | baseline publicado |

## Limitaciones y advertencias

- El autor advierte de que este modelo no es el profesor en texto plano y que sus números deben leerse frente al profesor destilado, no frente a la literatura publicada.
- La concordancia con el profesor se midió offline y en texto plano; no se garantiza el mismo comportamiento bajo cifrado.
- Contaminación del dataset documentada: el autor reporta un par de duplicados exactos a 28x28 (train[115] etiquetado como maligno y test[76] como benigno, 1 de 156 imágenes de test, 0,64%) y 52 de 156 imágenes de test con casi duplicados (r ≥ 0,98) en train/val; sin esas 52, los dos modelos publicados se mueven como máximo 0,0021 en AUC.
- Problema de licencia del dataset subyacente: MedMNIST se licencia como CC BY 4.0, pero BreastMNIST deriva de BUSI (Al-Dhabyani et al., Data in Brief 28:104863, 2020), cuyos autores no publican licencia; el autor lo documenta y decide mantener los repos públicos sobre esa base.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en un dominio clínico sensible; no debe usarse como herramienta diagnóstica.
- Restricciones de licencia para uso comercial: la licencia es "other" con nombre `cc-by-4.0-asserted-by-medmnist`; la cadena de atribución y los términos del dataset original deben revisarse antes de cualquier uso comercial.
- El modelo está pensado para el caso de uso `medical_fl` del proyecto QSMPC-QKD-QHE-AI-Hybrid; el autor indica que si la demo pública cifra este modelo concreto depende del caso de uso.
- No hay información sobre cuantización, idiomas ni benchmarks adicionales más allá de los reportados.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-medical-breastmnist-ckks-square-student
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- MedMNIST: https://medmnist.com/
- MedMNIST v2 (paper): Yang, Shi, Wei, Liu, Zhao, Ke, Pfister & Ni, Scientific Data 10:41 (2023)
- MedMNIST Classification Decathlon (paper): Yang, Shi & Ni, IEEE ISBI 2021
- BUSI (paper): Al-Dhabyani, Gomaa, Khaled & Fahmy, Data in Brief 28:104863 (2020)
- Carta sobre contaminación de BUSI: Pawlowska, Karwat & Zolek, Data in Brief 48:109247 (2023); PMC10293973
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
