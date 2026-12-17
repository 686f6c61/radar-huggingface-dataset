# ankitkpandey/eyeguard

## Resumen

EyeGuard es un sistema de deteccion de fatiga ocular en tiempo real compuesto por dos modelos: una CNN pequena (`eye_state.onnx`) que clasifica el estado de un ojo (abierto o cerrado) a partir de un recorte de 32x32 pixeles en escala de grises, y un modelo de regresion logistica multinomial (`fatigue_model.json`) que combina nueve caracteristicas oculares temporales para estimar tres niveles de fatiga (alerta, baja vigilancia y somnolencia). Lo desarrolla el autor de Hugging Face ankitkpandey y se distribuye bajo licencia MIT junto con una aplicacion de escritorio para Windows que reduce el brillo de la pantalla conforme aumenta la fatiga detectada por webcam.

La CNN cuenta con aproximadamente 168 000 parametros y se entrena sobre las 84 898 imagenes del MRL Eye Dataset con particion por persona, alcanzando un F1 de 0,986 y un ROC-AUC de 0,999 en el conjunto de test. El modelo de fatiga se entrena con el UTA Real-Life Drowsiness Dataset (16 personas, 1201 muestras) y obtiene una precision del 70,3% en la tarea binaria alerta frente a somnolencia.

Es relevante como ejemplo de pipeline de vision por computador ligero y desplegable en CPU mediante ONNX Runtime, orientado a investigacion y educacion mas que a uso medico o produccion critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (eye-state) + regresion logistica multinomial (fatigue) |
| Parametros totales | ~168 000 (CNN eye-state); no disponible para el modelo de fatiga |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; ventana temporal de 10-60 s en el modelo de fatiga) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (`eye_state.onnx`) y JSON (`eye_state.json`, `fatigue_model.json`) |

## Arquitectura y entrenamiento

La CNN de estado ocular presenta tres bloques, cada uno con dos convoluciones 3x3 seguidas de BatchNorm y ReLU, con 24, 48 y 96 filtros respectivamente, intercalados con MaxPool y dropout. Tras los bloques aplica global average pooling, una capa densa de 64 unidades y una salida sigmoide que devuelve P(closed). La entrada es un recorte ocular en escala de grises de 32x32 con ecualizacion de histograma y normalizacion a [0,1], con forma `[N, 1, 32, 32]` en float32. El umbral de decision es 0,54, seleccionado por mejor F1 en validacion.

El entrenamiento se realizo en PyTorch con AdamW, scheduler one-cycle, entropia cruzada binaria ponderada y early stopping sobre F1 de validacion (13 epocas, mejor en la 9), en una GPU T4 de Google Colab. Los datos provienen del MRL Eye Dataset completo (84 898 imagenes) con particion por persona: 65 770 de entrenamiento, 7325 de validacion y 11 803 de test, garantizando que las personas de test no aparecen en entrenamiento. El modelo de fatiga es una regresion logistica multinomial sobre nueve caracteristicas (PERCLOS, tasa de parpadeo, duracion del parpadeo, cierres largos mayores de 0,8 s, mirada mas larga, entrecerrado, movimiento de la mirada, variabilidad del iris y apertura ocular EAR relativa a la linea base del usuario), entrenado con el UTA-RLDD (48 videos de 16 personas, primeros 5 minutos a 10 fps, una muestra cada 10 s, 1201 muestras) y evaluado con validacion cruzada de 5 pliegues por persona.

## Capacidades

- Clasificacion binaria del estado de un ojo (abierto/cerrado) a partir de un recorte de 32x32 en escala de grises.
- Estimacion de fatiga en tres clases (alerta, baja vigilancia, somnolencia) a partir de caracteristicas temporales de 10 a 60 segundos.
- Calculo de una puntuacion continua de fatiga (`50 * P(low vigilant) + 100 * P(drowsy)`).
- Inferencia en CPU mediante ONNX Runtime, sin dependencias de GPU.
- Integracion con MediaPipe Face Landmarker en la aplicacion de escritorio para localizar ojos y extraer caracteristicas.
- Control adaptativo del brillo de pantalla en Windows como salida del sistema.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues.

## Casos de uso

- Monitorizacion de fatiga en puestos de trabajo de pantalla: la CNN clasifica cada fotograma del recorte ocular y el modelo de fatiga agrega caracteristicas en ventanas de 10-60 s para emitir un nivel de alerta cada 10 s, adecuado para pausas activas en tareas administrativas.
- Prototipos de sistemas de seguridad vial en simuladores: con la webcam del conductor, el pipeline detecta cierres largos (>0,8 s) y parpadeos lentos, las dos senales con mayor peso aprendido (+1,81 y +1,10), para activar avisos en un simulador de conduccion.
- Investigacion en vision por computador: la particion por persona del MRL Eye Dataset y los notebooks de Colab incluidos sirven como linea base reproducible para experimentos de clasificacion ocular.
- Educacion en machine learning: el repositorio incluye curvas de entrenamiento, matrices de confusion, pesos aprendidos y notebooks, lo que permite estudiar un pipeline completo de vision clasica mas CNN ligera.
- Control de brillo adaptativo en aplicaciones de escritorio: la app EyeGuard reduce el brillo conforme crece la puntuacion de fatiga, integrable como componente de bienestar en herramientas internas.
- Deteccion de somnolencia en entornos de investigacion con sujetos voluntarios: el modelo de fatiga, aunque limitado a 16 personas, permite validar hipotesis sobre PERCLOS y duracion de parpadeo en estudios piloto.
- Clasificacion de recortes oculares en datasets propios: la CNN ONNX de 168K parametros se puede reutilizar como extractor o clasificador en pipelines de analisis de mirada con ONNX Runtime en CPU.

## Benchmarks y rendimiento

CNN de estado ocular (conjunto de test de 11 803 imagenes, particion por persona):

| Metrica | Valor |
|---|---|
| Accuracy | 98,6% |
| Precision | 97,6% |
| Recall | 99,6% |
| F1-score | 0,986 |
| ROC-AUC | 0,999 |

Modelo de fatiga (validacion cruzada de 5 pliegues por persona sobre UTA-RLDD):

| Metrica | Valor |
|---|---|
| Accuracy alerta vs somnolencia | 70,3% |
| Accuracy 3 clases (ventanas de 10 s) | 42,6% (baseline mayoritaria 34,7%) |
| Macro F1 | 0,408 |
| Correlacion de Spearman con la etiqueta | +0,375 (puntuacion de pesos fijos: -0,179) |

## Requisitos de hardware

- VRAM estimada: la CNN de ~168K parametros en float32 ocupa menos de 1 MB de pesos; la inferencia puede ejecutarse integramente en CPU.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una NVIDIA T4 de Google Colab.
- Cabe en cualquier GPU consumer, e incluso en CPU de portatil, gracias al tamano de entrada de 32x32 y al formato ONNX.
- Opciones de despliegue: ONNX Runtime (Python), aplicacion de escritorio Windows empaquetada como `EyeGuard.exe`, y ejecucion desde codigo fuente con `run_from_source.bat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; el sistema procesa la webcam en tiempo real segun la model card, con muestreo del modelo de fatiga cada 10 s.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. EyeGuard es un pipeline especifico de clasificacion ocular y fatiga con pesos ONNX y JSON, sin alternativas de referencia documentadas en la model card.

## Limitaciones y advertencias

- El modelo de fatiga se entrena con solo 16 personas del UTA-RLDD, lo que limita la generalizacion a poblaciones distintas.
- Las etiquetas de RLDD describen somnolencia (una etiqueta por video) y se usan como proxy de fatiga ocular frente a pantalla, no como medida directa de fatiga visual.
- La precision cae en condiciones de poca luz, con reflejos fuertes en gafas y con la cabeza girada mas de unos 45 grados.
- El accuracy de 3 clases es bajo (42,6% frente a un baseline de 34,7%) y el macro F1 es 0,408; no es adecuado para decisiones criticas.
- El repositorio incluye una aplicacion de escritorio para Windows y codigo de ejemplo; no se documenta soporte para otros sistemas operativos.
- Uso previsto de investigacion y educacion, no medico.
- La licencia del codigo es MIT, pero los datasets MRL Eye Dataset y UTA-RLDD tienen sus propios terminos que deben revisarse antes de cualquier uso no academico.
- No se documentan sesgos demograficos especificos, pero el reducido numero de sujetos del modelo de fatiga implica riesgo de sesgo por edad, genero y tono de piel no cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ankitkpandey/eyeguard
- Aplicacion de escritorio (Windows): https://huggingface.co/ankitkpandey/eyeguard/resolve/main/EyeGuard.zip
- MRL Eye Dataset (Fusek, ISVC 2018): no disponible como enlace en la informacion proporcionada
- UTA Real-Life Drowsiness Dataset (Ghoddoosian et al., CVPR Workshops 2019): no disponible como enlace en la informacion proporcionada
