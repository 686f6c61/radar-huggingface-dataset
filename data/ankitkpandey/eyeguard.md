# ankitkpandey/eyeguard

## Resumen

EyeGuard es un conjunto de dos modelos de visión por computador publicados por el usuario ankitkpandey bajo el identificador `ankitkpandey/eyeguard` en Hugging Face. No se trata de un modelo de lenguaje, sino de un sistema de detección de fatiga ocular pensado para una aplicación de escritorio Windows que ajusta el brillo de la pantalla según el cansancio del usuario. El repositorio contiene una red neuronal convolucional (CNN) pequeña que clasifica el estado de un ojo (abierto o cerrado) y un modelo de regresión logística que, a partir de nueve métricas oculares agregadas en ventanas de 10 a 60 segundos, estima el nivel de fatiga en tres clases: alerta, vigilancia baja y somnolencia.

La CNN, exportada a ONNX, tiene aproximadamente 168K parámetros y procesa recortes de ojo en escala de grises de 32×32 píxeles. Se entrenó sobre las 84.898 imágenes del MRL Eye Dataset con una partición por persona, lo que evita la fuga de identidad entre entrenamiento y test. El modelo de fatiga se entrena con el UTA Real-Life Drowsiness Dataset (16 personas, 48 vídeos) y alcanza una precisión de 70,3% en la discriminación binaria alerta-somnolencia, con un rendimiento más modesto en la clasificación de tres clases.

El interés del proyecto es su carácter práctico y ligero: ambos modelos caben en un repositorio de tamaño despreciable, se ejecutan en CPU con ONNX Runtime y demuestran un pipeline completo de visión aplicada a la interacción persona-ordenador. No obstante, la información disponible es limitada (cero descargas, cero likes, sin paper asociado) y el propio autor reconoce que el sistema es de investigación y educación, no de uso médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN para clasificación de ojo (3 bloques de 2×(Conv 3×3 + BatchNorm + ReLU), MaxPool, dropout, GAP, Dense 64, sigmoide) + regresión logística multinomial para fatiga |
| Parametros totales | Aproximadamente 168K en la CNN; regresión logística con 9 features × 3 clases (no disponible el número exacto de coeficientes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX float32; no se documentan otras precisiones) |
| Idiomas soportados | No aplica (modelo de visión); la app de escritorio está en inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (`eye_state.onnx`) + JSON (`eye_state.json`, `fatigue_model.json`) |

## Arquitectura y entrenamiento

La CNN de estado ocular es una red convolucional compacta con tres bloques, cada uno compuesto por dos convoluciones de 3×3 con BatchNorm y ReLU, seguidas de MaxPool y dropout. Los filtros son 24, 48 y 96 respectivamente. Tras un global average pooling, una capa densa de 64 unidades alimenta una salida sigmoide que produce P(cerrado). La entrada es un recorte de ojo en escala de grises de 32×32 píxeles, ecualizado por histograma y normalizado dividiendo entre 255. El umbral de decisión se fijó en 0,54, optimizando el F1 en validación.

El entrenamiento se realizó en PyTorch con AdamW, scheduler one-cycle, entropía cruzada binaria ponderada y early stopping sobre el F1 de validación. Se usaron 13 épocas (mejor en la 9) en una GPU T4 de Google Colab. Los datos provienen del MRL Eye Dataset completo (84.898 imágenes) con partición por persona: 65.770 para entrenamiento, 7.325 para validación y 11.803 para test, garantizando que las personas de test no aparecen en entrenamiento.

El modelo de fatiga es una regresión logística multinomial sobre nueve características: PERCLOS, tasa de parpadeo, duración del parpadeo, cierres largos (>0,8 s), mirada más larga, entrecerrado, movimiento de la mirada, variabilidad del iris y apertura ocular (EAR) relativa a la línea base del usuario. Se entrena con el UTA-RLDD (16 personas, 48 vídeos, primeros 5 minutos a 10 fps, una muestra cada 10 s, 1.201 muestras) y se evalúa con validación cruzada de 5 folds por persona. El score final combina las probabilidades: 50×P(vigilancia baja) + 100×P(somnolencia).

## Capacidades

- Clasificación binaria del estado de un ojo (abierto/cerrado) a partir de un recorte de 32×32 en escala de grises, con umbral configurable.
- Estimación de fatiga ocular en tres niveles (alerta, vigilancia baja, somnolencia) a partir de nueve features agregadas en ventanas de 10 a 60 segundos.
- Cálculo de un score continuo de fatiga (0-100) para modular el brillo de pantalla en la aplicación de escritorio.
- Integración con MediaPipe Face Landmarker para la detección de puntos faciales y extracción de recortes oculares.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Capacidades multilingües: no aplica (modelo de visión).
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Modo thinking, visión general, audio: no soportado (solo clasificación de ojo y fatiga).

## Casos de uso

- **Detección de somnolencia en puestos de trabajo con pantalla:** el modelo de fatiga puede integrarse en una aplicación de escritorio que monitorice al usuario mediante webcam y reduzca el brillo o emita avisos cuando el score supere un umbral, usando las features de PERCLOS y cierres largos que el modelo identifica como más predictivas.
- **Ajuste adaptativo de brillo en entornos de oficina:** la app EyeGuard original usa el score continuo (0-100) para modular el brillo de la pantalla de forma gradual, lo que puede replicarse en herramientas de accesibilidad o ergonomía informática.
- **Investigación en interacción persona-ordenador:** el pipeline completo (MediaPipe + CNN + regresión logística) sirve como base reproducible para experimentos de fatiga visual, con la ventaja de que todos los componentes son ligeros y ejecutables en CPU.
- **Prototipos de sistemas de seguridad en conducción:** aunque el modelo se entrenó con datos de escritorio, la CNN de estado ocular puede reutilizarse para detectar microsueños en cabinas de vehículos, siempre que se valide con datos del dominio objetivo.
- **Educación y docencia en visión por computador:** el repositorio incluye curvas de entrenamiento, matrices de confusión y pesos aprendidos, lo que lo convierte en un ejemplo didáctico de clasificación de imágenes con CNN y de regresión logística sobre features de series temporales.
- **Telemedicina y seguimiento de fatiga (con cautela):** el modelo podría emplearse como señal complementaria en estudios de fatiga ocular, pero el autor advierte explícitamente que no es apto para uso médico.
- **Integración en aplicaciones de bienestar digital:** el score de fatiga puede alimentar recordatorios de descanso o pausas activas en herramientas de productividad, usando la ventana de 10-60 segundos para evitar falsos positivos por parpadeos puntuales.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Métrica (CNN de estado ocular) | Valor |
|---|---|
| Accuracy | 98,6% |
| Precision | 97,6% |
| Recall | 99,6% |
| F1-score | 0,986 |
| ROC-AUC | 0,999 |

| Métrica (modelo de fatiga) | Valor |
|---|---|
| Accuracy alerta vs somnolencia | 70,3% |
| Accuracy 3 clases (ventanas 10 s) | 42,6% (baseline mayoritaria 34,7%) |
| Macro F1 | 0,408 |
| Correlación de Spearman con la etiqueta | +0,375 (score de pesos fijos: −0,179) |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** no aplica; ambos modelos se ejecutan en CPU. La CNN de 168K parámetros ocupa menos de 1 MB en float32.
- **GPU recomendadas:** no necesarias. El entrenamiento se realizó en una T4 de Colab, pero la inferencia funciona en CPU.
- **Consumer GPU:** sí, cabe en cualquier GPU consumer e incluso en CPU de gama baja.
- **Opciones de despliegue:** ONNX Runtime (recomendado por el autor), integración con OpenCV para preprocesado y MediaPipe Face Landmarker para detección facial. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- **Latencia y throughput:** no disponibles en la información proporcionada. Dado el tamaño del modelo, se espera latencia de milisegundos por inferencia en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras CNN de estado ocular ni con modelos de detección de fatiga. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo de fatiga se entrenó con solo 16 personas del UTA-RLDD, lo que limita su generalización a otras poblaciones y condiciones.
- Las etiquetas de RLDD describen somnolencia (una etiqueta por vídeo), usada aquí como proxy de fatiga ocular frente a pantallas; no es una medida directa de fatiga visual.
- La precisión cae en condiciones de poca luz, con reflejos fuertes en gafas y cuando la cabeza está girada más de unos 45 grados.
- El modelo está destinado a investigación y educación; no es apto para uso médico ni para diagnóstico.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos/negativos en la clasificación de fatiga (macro F1 de 0,408 en tres clases).
- La licencia MIT permite uso comercial del código y los pesos, pero el autor recomienda revisar las licencias de los datasets MRL Eye y UTA-RLDD antes de cualquier uso no académico.
- El repositorio tiene cero descargas y cero likes, sin paper asociado ni validación externa, lo que reduce la confianza en los resultados reportados.
- No se documentan sesgos demográficos, pero la partición por persona y el tamaño reducido de la muestra de fatiga sugieren posibles sesgos hacia los participantes del dataset.
- La aplicación de escritorio solo está disponible para Windows y requiere MediaPipe Face Landmarker, lo que añade dependencias externas.

## Enlaces

- Hugging Face: https://huggingface.co/ankitkpandey/eyeguard
- Dataset MRL Eye: R. Fusek, "Pupil localization using geodesic distance," ISVC 2018 (referencia citada en la model card, sin URL directa)
- Dataset UTA-RLDD: R. Ghoddoosian, M. Galib, V. Athitsos, "A Realistic Dataset and Baseline Temporal Model for Early Drowsiness Detection," CVPR Workshops 2019 (referencia citada, sin URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
