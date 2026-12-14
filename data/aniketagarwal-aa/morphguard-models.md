# AniketAgarwal-aa/MorphGuard-Models

## Resumen

MorphGuard-Models es un repositorio de artefactos de investigación para la detección de ataques de morphing facial (facial morphing attack detection, MAD). No se trata de un modelo de lenguaje generativo, sino de un conjunto de checkpoints de clasificadores binarios (estimadores scikit-learn y redes convolucionales) entrenados para distinguir entre imágenes faciales genuinas (bona fide) y rostros sintetizados mediante morphing, una amenaza relevante en sistemas de verificación de identidad y control de fronteras. Lo desarrolla AniketAgarwal-aa como parte de la plataforma de investigación MorphGuard V3.2.

El repositorio incluye modelos clásicos (SVM con kernel RBF, regresión logística, gradient boosting, random forest, extra trees) sobre características HOG y combinadas, además de backbones convolucionales (ResNet-18/34/50, EfficientNet-B0, MobileNetV3-Small, DenseNet-121) y ensembles de votación y stacking. El tamaño total del repositorio es de 0,3 GB y los pesos se distribuyen en formato joblib y PyTorch (.pt).

Su relevancia radica en la evaluación conforme a ISO/IEC 30107-3 sobre un protocolo con separación estricta de identidades y calibración de umbrales en validación independiente, lo que lo convierte en una referencia útil para replicación académica en biometría y detección de presentación attacks. La licencia es estrictamente no comercial y los artefactos se limitan a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores clásicos (SVM RBF/lineal, regresión logística, Hist Gradient Boosting, Random Forest, Extra Trees) sobre características HOG/combinadas; CNN (ResNet-18/34/50, EfficientNet-B0, MobileNetV3-Small, DenseNet-121, CNN custom); ensembles voting y stacking |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | non-commercial-research (other); datasets subyacentes CC BY-NC 4.0; backbones BSD 3-Clause; código de aplicación MIT |
| Formato de pesos | joblib (clásicos y ensembles), .pt (PyTorch, deep learning) |

## Arquitectura y entrenamiento

El sistema combina dos familias de detectores. Por un lado, clasificadores clásicos de scikit-learn entrenados sobre descriptores HOG y características combinadas, con umbrales de decisión calibrados en un split de validación independiente de 321 muestras minimizando el ACER. Por otro, redes convolucionales con backbones preentrenados de torchvision (ResNet, EfficientNet, MobileNetV3, DenseNet) y una CNN personalizada, adaptadas a la tarea binaria de detección de morphing. Se incluyen además ensembles de votación y stacking que agregan las salidas de varios modelos.

El entrenamiento y la evaluación se realizaron sobre dos corpus de referencia: MONOT (24.140 capturas faciales de recién nacidos, niños y adultos) y ONOT (22.652 capturas). La evaluación final se hizo sobre un conjunto de test de 285 muestras no vistas (228 ataques morfados y 57 genuinas), con separación estricta de identidades entre train, validación y test para evitar fuga de datos. No se mencionan fases de RLHF ni DPO, al no ser un modelo generativo.

## Capacidades

- Clasificación binaria de imágenes faciales en genuinas (bona fide) frente a morfadas.
- Detección de ataques de presentación biométrica conforme a ISO/IEC 30107-3.
- Extracción de características HOG y combinadas para pipelines clásicos de visión.
- Inferencia con backbones convolucionales preentrenados (ResNet, EfficientNet, MobileNetV3, DenseNet).
- Agregación mediante ensembles de votación y stacking para robustecer la decisión.
- Calibración de umbrales de decisión orientada a minimizar ACER.
- Evaluación con métricas biométricas estándar: accuracy, ACER, APCER, BPCER, ROC-AUC y PR-AUC.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Replicación académica de experimentos de detección de morphing: el repositorio incluye checkpoints y metadatos suficientes para reproducir la tabla de benchmarks sobre MONOT y ONOT con separación de identidades.
- Benchmarking de detectores de morphing: sirve como línea base para comparar nuevos métodos contra los clasificadores clásicos y las CNN incluidas, usando ACER y ROC-AUC como métricas de referencia.
- Docencia en biometría y seguridad: permite ilustrar el funcionamiento de ataques de presentación y las métricas APCER/BPCER en un entorno controlado con datos no comerciales.
- Estudio de la brecha entre métodos clásicos y deep learning: los resultados del repositorio muestran que los clasificadores clásicos superan a EfficientNet-B0 en este protocolo, un fenómeno útil para analizar en investigación.
- Auditoría de pipelines de verificación de identidad en laboratorio: los detectores pueden integrarse en prototipos de evaluación para medir la tasa de aceptación de morfos en sistemas de enrollment.
- Análisis de calibración de umbrales: el repositorio documenta umbrales óptimos por modelo, lo que permite estudiar el compromiso entre APCER y BPCER en distintos escenarios operativos.
- Investigación sobre ensembles en detección biométrica: los artefactos de voting y stacking permiten analizar cuándo la agregación mejora o degrada el rendimiento frente a modelos individuales.

## Benchmarks y rendimiento

Resultados sobre el split de test de 285 muestras (228 morfadas, 57 genuinas), con umbrales calibrados en validación independiente:

| Arquitectura | Test Acc | ACER | APCER | BPCER | ROC-AUC | Umbral óptimo |
|---|---|---|---|---|---|---|
| Combined SVM (RBF) | 96,49% | 0,0680 | 0,0132 | 0,1228 | 0,9878 | 0,0051 |
| HOG SVM (RBF) | 96,14% | 0,0899 | 0,0044 | 0,1754 | 0,9867 | 0,0040 |
| Logistic Regression | 96,14% | 0,0965 | 0,0000 | 0,1930 | 0,9769 | 0,0016 |
| Hist Gradient Boosting | 96,14% | 0,0965 | 0,0000 | 0,1930 | 0,9911 | 0,0006 |
| Extra Trees | 95,44% | 0,1140 | 0,0000 | 0,2281 | 0,9950 | 0,2526 |
| Random Forest | 95,09% | 0,1228 | 0,0000 | 0,2456 | 0,9879 | 0,2670 |
| Linear SVM | 95,09% | 0,1162 | 0,0044 | 0,2281 | 0,9675 | 0,0010 |
| EfficientNet-B0 | 91,58% | 0,0987 | 0,0746 | 0,1228 | 0,9631 | 0,0032 |
| Voting Ensemble | 89,12% | 0,1535 | 0,0789 | 0,2281 | 0,8688 | 0,1631 |
| Stacking Ensemble | 88,07% | 0,1338 | 0,1096 | 0,1579 | 0,9044 | 0,4435 |

No se han publicado resultados de benchmarks para el resto de backbones convolucionales ni para la CNN personalizada en la información disponible.

## Requisitos de hardware

- Los clasificadores clásicos (joblib) son ligeros y pueden ejecutarse en CPU sin GPU; el repositorio completo ocupa 0,3 GB.
- Las CNN (ResNet, EfficientNet-B0, MobileNetV3-Small, DenseNet-121) requieren GPU para inferencia por lotes eficiente; una GPU consumer tipo RTX 3060 o superior es suficiente para estos tamaños.
- MobileNetV3-Small y ResNet-18 caben holgadamente en cualquier GPU consumer con 4-8 GB de VRAM.
- EfficientNet-B0, DenseNet-121 y ResNet-50 requieren del orden de 4-8 GB de VRAM para lotes moderados.
- Despliegue posible con PyTorch nativo, TorchScript o exportación a ONNX; los artefactos joblib se sirven directamente con scikit-learn.
- No se dispone de datos de latencia ni throughput medidos en la información proporcionada.
- Para la aplicación de demostración se emplea Streamlit Community Cloud, lo que sugiere despliegue en CPU para los modelos clásicos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MorphGuard-Models | Clasificadores clásicos + CNN para MAD | no disponible | no aplica | ACER 0,068 (mejor modelo) | No comercial | Hugging Face |
| Alternativas MAD basadas en CNN (literatura MONOT/ONOT) | Redes convolucionales | no disponible | no aplica | no disponible en esta ficha | Variable | no disponible |
| Detectores de morphing comerciales | Propietarios | no disponible | no aplica | no disponible | Propietaria | no disponible |

No se dispone de datos verificables de modelos comparables en la información proporcionada; la comparativa con alternativas específicas queda como no disponible.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: los pesos derivan de datasets CC BY-NC 4.0 y el autor no concede derechos comerciales ni sublicencias.
- La clasificación legal de los pesos como material derivado es incierta; el uso en productos comerciales está expresamente no autorizado.
- Los artefactos son prototipos de investigación y no están certificados para verificación de identidad operativa ni control de fronteras no supervisado.
- El conjunto de test es pequeño (285 muestras), lo que limita la significación estadística de las métricas reportadas.
- Los ensembles de votación y stacking rinden peor que los mejores modelos individuales en este protocolo, por lo que no deben asumirse como mejora por defecto.
- El rendimiento puede degradarse ante morfos generados con técnicas no representadas en MONOT y ONOT.
- No se almacenan datos biométricos crudos, pero persisten riesgos teóricos de inversión de modelo, evaluados como mínimos por los autores.
- No apto para producción sin validación adicional en el dominio objetivo y sin revisión ética y legal (GDPR Art. 9).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AniketAgarwal-aa/MorphGuard-Models
- Código fuente en GitHub: https://github.com/AniketAgarwal-aa/MorphGuard
- Aplicación de demostración: https://morphguard.streamlit.app/
- Estándar de evaluación: ISO/IEC 30107-3 (Biometric Presentation Attack Detection)
- Dataset MONOT: no disponible enlace directo en la información proporcionada
- Dataset ONOT: no disponible enlace directo en la información proporcionada
