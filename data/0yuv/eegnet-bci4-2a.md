# 0yuv/eegnet-bci4-2a

## Resumen

`eegnet-bci4-2a` es un modelo EEGNet para decodificacion de imagenes motoras de cuatro clases sobre el conjunto de datos 2a de la BCI Competition IV. Lo publica el usuario 0yuv como demostracion de investigacion reproducible, con codigo de entrenamiento y resultados por sujeto disponibles en un repositorio publico de GitHub. No es un modelo de lenguaje: es un clasificador convolucional compacto de senales EEG.

La arquitectura sigue el diseno EEGNet de Lawhern et al. (2018), reimplementado desde cero en PyTorch con aproximadamente 3.444 parametros. Las clases son mano izquierda, mano derecha, ambos pies y lengua, con un nivel de azar del 25 %. El modelo se distribuye bajo licencia MIT y esta pensado exclusivamente para investigacion, no para uso clinico ni diagnostico.

Su relevancia radica en que sirve como referencia reproducible y ligera para tareas de interfaz cerebro-computadora, con una comparativa honesta frente a la linea base clasica CSP+LDA en dos protocolos (dentro del sujeto y leave-one-subject-out), incluyendo resultados que muestran las limitaciones reales de la transferencia entre sujetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EEGNet (Lawhern et al., 2018), reimplementado en PyTorch |
| Parametros totales | 3.444 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion, no secuencial generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificador de senales EEG) |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria pytorch; no se detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

EEGNet es una red convolucional disenada especificamente para EEG que combina convoluciones temporales, convoluciones espaciales tipo depthwise y convoluciones separables en profundidad, con normalizacion por lotes y dropout. En esta implementacion se reescribe desde cero en PyTorch con unos 3.444 parametros, lo que la hace extremadamente ligera y apta para entrenamiento rapido en CPU o GPU de consumo.

El preprocesado aplicado a las senales es: filtro paso banda de 4 a 40 Hz (Butterworth de fase cero), diezmado a 125 Hz, z-scoring por canal calculado solo con estadisticas del conjunto de entrenamiento y una ventana de epoca desde cue + 2,0 s hasta cue + 6,0 s. Los datos provienen de la BCI Competition IV, dataset 2a (distribucion oficial TU Graz / BBCI), con 9 sujetos y 22 canales EEG. El entrenamiento usa semillas fijas y un entorno fijado para reproducibilidad; no se menciona uso de RLHF ni tecnicas de ajuste por preferencias, ya que es un clasificador supervisado.

## Capacidades

- Clasificacion de imagenes motoras en cuatro clases: mano izquierda, mano derecha, ambos pies y lengua.
- Decodificacion de senales EEG multicanal (22 canales) con ventanas temporales de 4 segundos (cue + 2,0 s a cue + 6,0 s).
- Evaluacion en dos protocolos: dentro del sujeto (sesion 1 a sesion 2) y leave-one-subject-out.
- Inferencia ligera: modelo de 3.444 parametros, adecuado para prototipado y despliegue en entornos con recursos limitados.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: es un clasificador de senales, no un modelo generativo.

## Casos de uso

- Investigacion en interfaces cerebro-computadora: el modelo sirve como linea base reproducible para comparar nuevos metodos de decodificacion de imagenes motoras, gracias a su codigo abierto y a la fijacion de semillas y entorno.
- Prototipado de sistemas BCI en entornos academicos: su tamano minimo permite entrenar y evaluar rapidamente en una GPU de consumo o incluso en CPU, facilitando iteraciones sobre preprocesado y arquitectura.
- Evaluacion de tecnicas de transferencia entre sujetos: el protocolo leave-one-subject-out incluido permite medir directamente la capacidad de generalizacion entre sujetos, un problema central en BCI.
- Docencia y aprendizaje sobre EEGNet: la reimplementacion desde cero en PyTorch, con pruebas y comparativas frente a CSP+LDA, es un material didactico util para cursos de aprendizaje profundo aplicado a senales biomedicas.
- Benchmarking de preprocesado: al documentar el pipeline (filtro 4-40 Hz, diezmado a 125 Hz, z-scoring por canal), el modelo sirve para comparar el impacto de distintas tecnicas de acondicionamiento de senal.
- Base para sistemas de control asistido en laboratorio: en un entorno de investigacion controlado, la salida de cuatro clases podria alimentar prototipos de control de cursor o de dispositivos, siempre sin uso clinico ni diagnostico.

## Benchmarks y rendimiento

Resultados publicados en la model card, con 9 sujetos, 22 canales y 4 clases (nivel de azar 25 %). Precision media +/- desviacion estandar entre sujetos:

| Protocolo | CSP+LDA (linea base) | EEGNet (este modelo) |
|---|---|---|
| Dentro del sujeto (sesion 1 a sesion 2) | 0,563 +/- 0,134 | 0,586 +/- 0,159 |
| Leave-one-subject-out | 0,391 +/- 0,103 | 0,457 +/- 0,146 |

Notas de presupuesto de entrenamiento: el resultado cross-subject corresponde a una ejecucion completa de 100 epocas con early stopping sobre una porcion reservada de los sujetos de entrenamiento (paciencia 15). Una ejecucion previa de 15 epocas obtuvo 0,466, ligeramente superior a 0,457, lo que apunta a sobreajuste mas que a falta de entrenamiento. El resultado dentro del sujeto usa un presupuesto de 80 epocas. Los sujetos 2, 5 y 6 quedan cerca del azar en ambos metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo, del orden de decenas de MB dado el tamano de 3.444 parametros y ventanas de 22 canales x 4 s a 125 Hz; no se proporciona una cifra oficial.
- GPU recomendadas: no disponible; por su tamano, cualquier GPU de consumo moderna (RTX 3060 o superior) es mas que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU; tambien en CPU.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LOSO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eegnet-bci4-2a | 3.444 | no aplica | 0,457 +/- 0,146 | MIT | Hugging Face, GitHub |
| CSP+LDA (linea base clasica) | no aplica (metodo no neuronal) | no aplica | 0,391 +/- 0,103 | no disponible | Implementacion en el repositorio |
| Otros modelos EEGNet publicos | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo conjunto de datos (BCI Competition IV 2a) con nueve sujetos y gran varianza entre sujetos.
- La precision cross-subject es modesta (45,7 %) y no mejoro con mas entrenamiento; el cuello de botella es la transferencia entre sujetos, no el computo.
- Los sujetos 2, 5 y 6 se mantienen cerca del azar en ambos metodos.
- Solo para investigacion: no es un dispositivo medico ni una herramienta de diagnostico; no debe usarse en contextos clinicos.
- No se redistribuye el EEG en bruto; los datos deben obtenerse de la distribucion oficial TU Graz / BBCI.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero el autor restringe explicitamente el uso clinico o medico.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma por no tratarse de un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/0yuv/eegnet-bci4-2a
- Repositorio de codigo y resultados por sujeto: https://github.com/0yuv/eeg-motor-imagery
- Paper de referencia EEGNet (Lawhern et al., 2018): no disponible como enlace en la informacion proporcionada
- BCI Competition IV, dataset 2a (TU Graz / BBCI): no disponible como enlace en la informacion proporcionada
