# MHkhan50/ptbxl-ecg-resnet

## Resumen

PTB-XL ECG ResNet es una red residual unidimensional compacta (aproximadamente 0,19 M de parámetros) desarrollada por Muzammal Hussain (MHkhan50) para clasificar electrocardiogramas de 10 segundos y 12 derivaciones, muestreados a 100 Hz, en las cinco superclases diagnósticas del conjunto de datos PTB-XL: NORM (ECG normal), MI (infarto de miocardio), STTC (alteración del segmento ST/T), CD (trastorno de conducción) e HYP (hipertrofia). El modelo resuelve un problema de clasificación multietiqueta sobre señal biomédica, no de generación de texto: recibe una matriz de 12 × 1000 muestras en milivoltios y emite cinco logits independientes a los que se aplica una sigmoide.

La relevancia del modelo reside en su tamaño reducido y en el enfoque metodológico: se entrenaron cinco semillas y se publica la semilla 23, seleccionada por menor pérdida de validación (0,2662), con un AUROC macro en el pliegue de test de 0,925 ± 0,003, prácticamente idéntico a la media de las cinco semillas. Incorpora además un mecanismo de predicción selectiva: con un umbral de confianza de 0,8, el modelo etiqueta el 84,5 % de los registros y deja el resto para revisión experta.

El modelo se distribuye con pesos en PyTorch y una exportación equivalente a ONNX (opset 17), lo que permite ejecución en navegador mediante ONNX Runtime Web, como demuestra el Space asociado. Está marcado explícitamente como de uso exclusivo en investigación y no constituye un dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red residual 1D (ECGResNet) con canales (32, 64, 128) y dropout 0,2 |
| Parámetros totales | ~0,19 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 12 derivaciones × 1000 muestras (10 s a 100 Hz) |
| Tipos de cuantización | no disponible (se distribuyen pesos PyTorch y ONNX en precisión original) |
| Idiomas soportados | no aplica (modelo sobre señal, no textual) |
| Licencia | CC BY 4.0 (pesos); código MIT |
| Formato de pesos | PyTorch (`resnet_s23_best.pt`) y ONNX (`resnet_s23.onnx`, opset 17) |

## Arquitectura y entrenamiento

La red es una CNN residual unidimensional con tres bloques de canales 32, 64 y 128 y dropout de 0,2, que produce cinco logits (uno por superclase). La entrada es una matriz de 12 × 1000 en milivoltios, normalizada por derivación con la media y desviación típica calculadas sobre el pliegue de entrenamiento, tal como se especifica en `config.json`. La salida es multietiqueta: cada superclase se evalúa de forma independiente mediante sigmoide y umbral específico por etiqueta.

El entrenamiento utilizó PTB-XL 1.0.3 a 100 Hz, con 21 388 registros que tienen al menos una superclase diagnóstica, y los pliegues oficiales por paciente: 1–8 para entrenamiento (17 084), 9 para validación (2 146) y 10 para test (2 158), sin solapamiento de pacientes entre particiones. Se empleó AdamW con tasa de aprendizaje 1e-3, weight decay 1e-4, tamaño de lote 32, entropía cruzada binaria y parada temprana sobre la pérdida de validación (paciencia 5, máximo 40 épocas; esta semilla se detuvo en la época 14). Los umbrales por etiqueta se eligieron en validación y se congelaron. El entrenamiento se ejecutó en una GPU T4 de Kaggle.

## Capacidades

- Clasificación multietiqueta de ECG de 12 derivaciones en las cinco superclases de PTB-XL (NORM, MI, STTC, CD, HYP).
- Predicción selectiva: regla de abstención basada en confianza (umbral 0,8) que aparta registros para revisión.
- Exportación a ONNX con diferencia máxima de ~1e-6 respecto a los logits de PyTorch, lo que habilita inferencia en navegador.
- Umbrales por etiqueta precalibrados y congelados, incluidos en `config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- No procesa modalidades distintas de señal ECG (sin visión, audio ni texto).

## Casos de uso

- Investigación en clasificación automática de ECG: reproducción del benchmark sobre PTB-XL con particiones por paciente y comparación con otras arquitecturas pequeñas (CNN 1D, ResNet 1D), usando los pesos y el código publicados.
- Prototipado de herramientas de apoyo a la lectura de ECG en entornos de investigación: el modelo puntúa las cinco superclases y permite explorar umbrales por etiqueta sin reentrenar.
- Demostraciones educativas en navegador: la exportación ONNX y el Space asociado permiten ilustrar el flujo completo de normalización por derivación, inferencia y umbralización sin infraestructura de servidor.
- Estudio de predicción selectiva: la regla de abstención al 0,8 de confianza (84,5 % de cobertura) sirve como caso de análisis de compromiso entre cobertura y precisión en triaje automatizado.
- Evaluación de robustez ante cambios de dispositivo, población o condiciones de registro: al no existir validación externa, el modelo es un punto de partida para medir la degradación fuera del centro original.
- Integración en pipelines de investigación con requisitos de cómputo mínimos: con ~0,19 M de parámetros y entrada de 12 × 1000, la inferencia es viable en CPU y en dispositivos de borde para experimentación.

## Benchmarks y rendimiento

Resultados sobre el pliegue de test oficial (fold 10, 2158 registros):

| Métrica | NORM | MI | STTC | CD | HYP | Macro |
|---|---|---|---|---|---|---|
| AUROC | 0,941 | 0,927 | 0,931 | 0,920 | 0,904 | 0,925 |

- F1 macro con umbrales elegidos en validación: 0,745.
- Cobertura al umbral de confianza 0,8: 84,5 % de los registros etiquetados.
- Comparación interna del repositorio (ensembles de semillas con 1000 remuestreos bootstrap a nivel de paciente): ResNet 1D 0,932 [0,924, 0,939] frente a CNN 1D 0,923 [0,915, 0,930]; diferencia +0,009 [+0,007, +0,011].
- Precisión media (average precision) de HYP: 0,68 (la etiqueta más débil).

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con ~0,19 M de parámetros y entrada de 12 × 1000, el modelo ocupa unos pocos megabytes en memoria.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (T4, RTX 4090, A100, H100) ejecuta la inferencia sin cuello de botella. El entrenamiento original se realizó en una T4.
- Cabe en cualquier GPU de consumo e incluso en CPU; también en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (incluida la variante Web), y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | AUROC macro (PTB-XL test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTB-XL ECG ResNet (este) | ~0,19 M | 12 × 1000, 100 Hz | 0,925 | CC BY 4.0 (pesos), MIT (código) | Hugging Face, ONNX |
| CNN 1D (referencia interna del repositorio) | no disponible | 12 × 1000, 100 Hz | 0,923 [0,915, 0,930] | no disponible | Repositorio del autor |
| Ensembles de semillas ResNet 1D | no disponible | 12 × 1000, 100 Hz | 0,932 [0,924, 0,939] | no disponible | Repositorio del autor |

No se dispone de datos comparativos con otros modelos públicos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Un único conjunto de datos públicos de un solo centro alemán (registros de 1989–1996); sin validación externa. El rendimiento en otros dispositivos, poblaciones o condiciones de registro es desconocido.
- Solo etiquetas de superclase; no proporciona ritmo ni enunciados finos. Las etiquetas son las del conjunto de datos y no fueron releídas por cardiólogos para este trabajo.
- Entrada restringida a 100 Hz, 10 segundos y 12 derivaciones. Derivaciones ausentes o intercambiadas y unidades distintas alteran la salida de forma silenciosa.
- HYP es la etiqueta más débil (precisión media 0,68).
- Riesgo de sesgo por la población y el periodo del dataset original; no se documentan análisis de subgrupos.
- Uso exclusivo en investigación: no es un dispositivo médico y las salidas no son diagnósticos, triaje ni consejo terapéutico; no deben usarse para atención al paciente.
- Licencia CC BY 4.0 en los pesos (atribución obligatoria); el código es MIT. Verificar las obligaciones de atribución antes de cualquier uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/ptbxl-ecg-resnet
- Demo (Space): https://huggingface.co/spaces/MHkhan50/ecg-superclass-check
- Repositorio de código y benchmark: https://github.com/MHKhan50/ptbxl-ecg-superclass-benchmark
- Artículo (Zenodo): https://doi.org/10.5281/zenodo.24467013
- Software y resultados (Zenodo): https://doi.org/10.5281/zenodo.24407647
- Dataset PTB-XL (Wagner et al., 2020): https://doi.org/10.1038/s41597-020-0495-6
