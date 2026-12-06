# 41yannik/air-writing-hmm

## Resumen

Air-Writing HMM (A-Z) es un sistema de reconocimiento de letras mayusculas escritas en el aire con el dedo indice, desarrollado por Yannik Huber y el equipo de percepcion automatica de la Hochschule Dusseldorf. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de 26 modelos ocultos de Markov gaussianos (HMM), uno por letra, entrenados con la libreria hmmlearn. Cada modelo puntua la trayectoria del dedo y se asigna la letra con mayor log-verosimilitud.

El sistema resuelve un problema concreto de interaccion humano-maquina: convertir gestos de escritura en el aire capturados por webcam en caracteres, sin necesidad de superficies tactiles ni hardware especializado. La captura de la punta del dedo se realiza con MediaPipe (landmark 8 de la mano), lo que permite ejecutar el pipeline completo en el navegador o en CPU convencional, sin GPU.

Su relevancia es la de una alternativa ligera y auditable a los clasificadores neuronales para reconocimiento de gestos: el modelo completo cabe en un JSON plano, la inferencia se implementa en NumPy puro y la licencia MIT permite uso comercial. El interes practico esta en su honestidad metodologica: el autor publica tanto la precision con personas vistas en entrenamiento como la precision leave-one-person-out, que es la expectativa realista ante un usuario nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 26 modelos ocultos de Markov gaussianos (uno por letra), 10 estados ocultos cada uno, covarianza diagonal |
| Parametros totales | No disponible (modelos generativos con matrices de transicion, medias y varianzas; no se reporta recuento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; cada gesto se remuestrea a 48 puntos (3 caracteristicas por punto) |
| Tipos de cuantizacion | No aplica; pesos almacenados como JSON en coma flotante |
| Idiomas soportados | No disponible (reconoce las 26 letras mayusculas del alfabeto latino A-Z) |
| Licencia | MIT |
| Formato de pesos | JSON plano (`gesture-model.json`) con `start`, `trans`, `means` y `vars` por letra, mas `resample` y `classes`; inferencia en NumPy (`inference.py`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador generativo basado en 26 HMM independientes, cada uno con 10 estados ocultos y emisiones gaussianas con covarianza diagonal (`covariance_type="diag"`, `min_covar=0.03`). El pipeline de caracteristicas consta de cuatro pasos: seguimiento de la punta del dedo indice (MediaPipe landmark 8) mientras la mano se mueve; remuestreo de la trayectoria a 48 puntos mediante interpolacion lineal; centrado en la media y normalizacion por la distancia maxima al centro; y extraccion por punto de las coordenadas normalizadas `x`, `y` y la longitud de paso al punto anterior (`xyv`, 3 dimensiones). La clasificacion se realiza mediante el algoritmo forward, eligiendo la letra con mayor log-verosimilitud.

El entrenamiento se realizo con 1.785 secuencias grabadas por 4 personas para las 26 letras, usando una division de test del 20 % (`test_size=0.2`, `random_state=42`). No se emplearon tecnicas de RLHF ni ajuste por preferencias, al no tratarse de un modelo de lenguaje. La innovacion tecnica destacable es la simplicidad del despliegue: la inferencia se reproduce en NumPy puro, sin dependencias adicionales, y el modelo completo se serializa como JSON legible, lo que facilita la auditoria y la portabilidad.

## Capacidades

- Reconocimiento de letras mayusculas A-Z escritas en el aire con un unico trazo continuo mediante el dedo indice.
- Clasificacion por maxima verosimilitud sobre 26 HMM, devolviendo la letra ganadora y las puntuaciones por clase.
- Captura de gestos en tiempo real con webcam o raton a traves de MediaPipe (landmark 8 de la mano).
- Inferencia en CPU sin GPU, con implementacion en NumPy puro (`inference.py`).
- Ejecucion en navegador mediante el Space de demostracion.
- Serializacion completa del modelo en JSON para inspeccion y reutilizacion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues, vision general, audio ni modo de razonamiento.

## Casos de uso

- Interaccion sin contacto en entornos sanitarios o industriales: el sistema permite introducir letras sin tocar superficies fisicas, usando solo una webcam y CPU, lo que encaja en quirofanos o lineas de produccion donde la higiene o el EPI limitan el uso de teclados.
- Demostraciones educativas de reconocimiento de gestos: al ser un modelo interpretable con pesos en JSON y codigo de inferencia minimo, sirve para ensenar HMM, extraccion de caracteristicas y evaluacion leave-one-person-out en cursos de vision por computador.
- Prototipado rapido de interfaces de escritura aerea: un equipo puede integrar `inference.py` y el JSON en una aplicacion de escritorio o web para validar la viabilidad de la escritura en el aire antes de invertir en un modelo neuronal.
- Control de presentaciones o sistemas embebidos: con inferencia en CPU y sin dependencias pesadas, el modelo puede desplegarse en dispositivos de bajos recursos para trazar comandos por letras.
- Investigacion en reconocimiento de gestos con pocos datos: el modelo sirve como linea base reproducible (configuracion y semilla documentadas) frente a la que comparar clasificadores mas complejos.
- Accesibilidad y entrada alternativa: como base para interfaces dirigidas a usuarios con movilidad reducida que puedan trazar letras en el aire frente a una camara.
- Filtrado y segmentacion de trazos: las puntuaciones por clase permiten detectar gestos ambiguos (letras redondas O/G/Q, confusion C/Z) y solicitar repeticion al usuario.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (ejecucion del 2026-07-14, `n_components=10`, `covariance_type="diag"`, `min_covar=0.03`, `test_size=0.2`, `random_state=42`). No verificados de forma independiente.

| Tarea | Conjunto de datos | Metrica | Valor |
|---|---|---|---|
| Reconocimiento de letras A-Z | GestureRecognitionMPT (4 personas, 26 letras) | Accuracy, split de test con personas vistas en entrenamiento | 0,916 (327 de 357) |
| Reconocimiento de letras A-Z | GestureRecognitionMPT (4 personas, 26 letras) | Accuracy, leave-one-person-out (media de 4) | 0,73 (rango 62-87 %) |

El autor senala que la segunda cifra es la expectativa honesta para una persona nueva sin datos propios de entrenamiento. Las confusiones mas frecuentes se dan entre letras redondas (O/G/Q) y entre C/Z; la letra O es la mas debil, con un 56 % de acierto.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no requiere GPU.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU.
- Cabe en cualquier GPU consumer y en CPU de gama baja: el modelo es un JSON plano y la inferencia es NumPy puro.
- Opciones de despliegue: script Python con `inference.py` y NumPy; navegador mediante el Space de Hugging Face; integracion con MediaPipe para la captura del dedo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de 26 HMM con 10 estados sobre 48 puntos, el coste computacional es bajo, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Air-Writing HMM (este) | 26 HMM gaussianos sobre trayectoria normalizada | No disponible | 48 puntos x 3 caracteristicas | 91,6 % test visto; 73 % leave-one-person-out | MIT |
| Clasificadores neuronales de escritura aerea (p. ej. CNN/LSTM sobre landmarks) | Red neuronal supervisada | Millones (tipico) | Secuencias de landmarks | No disponible en la informacion proporcionada | Variable |
| Clasificadores clasicos (SVM/kNN sobre caracteristicas de trayectoria) | Discriminativo sobre caracteristicas | No aplica | Vector de caracteristicas por gesto | No disponible en la informacion proporcionada | Variable |

No se dispone de resultados comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Generalizacion limitada a nuevas personas: la precision cae del 91,6 % al 73 % de media en leave-one-person-out, con un rango de 62 a 87 %; el autor indica que anadir mas escritores ayudaria mas que aumentar el modelo.
- Solo reconoce letras mayusculas A-Z, una por gesto y en un unico trazo continuo; no admite minusculas, digitos ni palabras compuestas.
- Confusiones sistematicas entre letras redondas (O/G/Q) y entre C/Z; la letra O alcanza solo el 56 % de acierto.
- Dataset de entrenamiento muy reducido (4 personas, 1.785 secuencias), lo que limita la robustez ante variaciones de estilo, mano dominante o condiciones de iluminacion.
- Dependencia de la calidad del seguimiento de MediaPipe: oclusiones, mala iluminacion o perdida del landmark 8 degradan la trayectoria y la clasificacion.
- Riesgo de clasificacion forzada: el modelo siempre devuelve una letra con mayor log-verosimilitud, sin umbral de rechazo documentado para gestos invalidos.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el rendimiento en produccion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/41yannik/air-writing-hmm
- Demo en el navegador (Space): https://huggingface.co/spaces/41yannik/air-writing-recognition
- Codigo, datos y entrenamiento: https://github.com/41yannik/GestureRecognitionMPT
- Web personal del autor: https://yannik-h-huber.de
