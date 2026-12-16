# buuuuulat/muwave-models

## Resumen

MuWave PhysioNet-MI checkpoints es una coleccion de checkpoints de investigacion publicados por el usuario buuuuulat para clasificacion de imagenes motoras (motor imagery) a partir de senales EEG. El modelo parte de la arquitectura REVE-Base, desarrollada por el equipo BRAIN de IMT Atlantique y colaboradores, y se ha adaptado mediante fine-tuning y linear probing sobre el dataset PhysioNet EEGMMIDB. La tarea concreta es clasificar cuatro movimientos imaginados (punos izquierdo y derecho, ambos punos y ambos pies) a partir de una ventana EEG de 0 a 4 segundos con 64 canales muestreados a 200 Hz.

El repositorio, de 5,0 GB, contiene tres bloques diferenciados: 42 checkpoints de estudiantes (EEGNet y MiniREVE) seleccionados por validacion, tres clasificadores REVE-Base profesores ajustados sobre el split completo de entrenamiento, y quince clasificadores REVE para validacion cruzada por sujeto en cinco folds. No es un modelo de lenguaje: es un modelo de senales biomedicas orientado a interfaces cerebro-computador (BCI).

Su relevancia radica en que publica simultaneamente profesores y estudiantes destilados, con configuraciones de entrenamiento y metricas de evaluacion, lo que permite reproducir experimentos de destilacion de conocimiento en EEG. El estudiante EEGNet-17k alcanza un 63,6 % de balanced accuracy en el conjunto de test de 0 a 4 s con solo 16.228 parametros, lo que ilustra el compromiso entre precision y coste computacional en BCI embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | REVE-Base (profesores y cross-fit); EEGNet y MiniREVE (estudiantes) |
| Parametros totales | No disponible para REVE-Base; 16.228 para EEGNet-17k; ~4.000 para EEGNet-4k |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de entrada fija de 0 a 4 s, 64 canales a 200 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de senales EEG, no de texto) |
| Licencia | terms-by-component: MIT para estudiantes y software; condiciones historicas de REVE sin confirmar para profesores y cross-fit |
| Formato de pesos | No disponible (checkpoints de PyTorch presumiblemente; no se explicita) |

## Arquitectura y entrenamiento

Los profesores y checkpoints de validacion cruzada se basan en REVE-Base, un modelo de representacion para senales EEG. MuWave lo adapta de dos formas: linear probing (congelando el backbone y entrenando una cabeza lineal) y fine-tuning completo sobre PhysioNet EEGMMIDB. Los estudiantes son arquitecturas ligeras entrenadas desde cero: EEGNet (variantes de ~4k y ~17k parametros) y MiniREVE. De los 42 estudiantes, doce se entrenaron solo con etiquetas de imagenes motoras y treinta usaron predicciones del profesor REVE durante el entrenamiento (destilacion de conocimiento, con coeficientes etiquetados como `kd0.5`).

El dataset es PhysioNet EEGMMIDB, con ventanas de 0 a 4 s, 64 canales a 200 Hz y cuatro clases (0: puno izquierdo, 1: puno derecho, 2: ambos punos, 3: ambos pies). El repositorio incluye manifiestos de folds por sujeto para construir etiquetas suaves out-of-fold en el bloque `crossfit/`. La model card advierte de que los movimientos oculares asociados a las senales de cue pueden influir en la precision, un caveat metodologico importante en tareas de imagenes motoras.

## Capacidades

- Clasificacion de imagenes motoras en cuatro clases a partir de ventanas EEG de 0 a 4 s.
- Extraccion de representaciones EEG mediante REVE-Base (profesores) y modelos ligeros (estudiantes).
- Destilacion de conocimiento: los estudiantes aprovechan predicciones del profesor para mejorar con muy pocos parametros.
- Evaluacion reproducible con manifiestos de folds por sujeto y configuraciones de entrenamiento incluidas.
- No soporta generacion de texto, codigo, vision, tool calling ni agentes: es un clasificador de senales.
- No dispone de modo de razonamiento, capacidades multilingues ni procesamiento de audio.

## Casos de uso

- Interfaces cerebro-computador en tiempo real: el EEGNet-17k (16.228 parametros) puede ejecutarse en CPU o microcontroladores para decodificar imagenes motoras en un BCI de bajo consumo, gracias a su coste minimo de inferencia.
- Prototipado de pipelines BCI: los profesores REVE-Base permiten generar etiquetas suaves y evaluar tecnicas de linear probing o fine-tuning antes de desplegar un estudiante ligero.
- Investigacion en destilacion de conocimiento: la comparacion entre los doce estudiantes entrenados solo con etiquetas y los treinta con destilacion permite medir la ganancia de la supervision del profesor.
- Validacion cruzada por sujeto: el bloque `crossfit/` con cinco folds por sujeto sirve para estimar la generalizacion entre individuos, un requisito habitual en estudios BCI.
- Benchmark de arquitecturas EEG: la figura principal compara balanced accuracy frente a numero de parametros entre EEGNet y MiniREVE con tres semillas, util para seleccionar arquitectura segun presupuesto.
- Reproduccion de experimentos academicos: las configuraciones de entrenamiento y metricas incluidas permiten replicar los resultados en CPU con el comando `one-shot` documentado.
- Evaluacion de sesgos por artefactos oculares: la advertencia sobre movimientos oculares asociados al cue permite disenar controles experimentales para separar senal neuronal de artefacto.

## Benchmarks y rendimiento

| Modelo | Balanced accuracy (test 0-4 s) | Parametros | Semillas |
|---|---|---|---|
| EEGNet-17k (destilado, kd0.5) | 63,6 % (media) | 16.228 | 3 |
| EEGNet-4k | No disponible en la informacion | ~4.000 | No disponible |
| MiniREVE | No disponible en la informacion | No disponible | 3 |
| REVE-Base (profesor) | No disponible en la informacion | No disponible | No disponible |

La model card indica que cada punto de la figura principal representa la media de tres semillas de entrenamiento con barras de error de una desviacion estandar. No se han publicado en la informacion disponible resultados numericos detallados para MiniREVE ni para los profesores REVE-Base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los estudiantes EEGNet (~4k y ~17k parametros) son ejecutables en CPU, segun el ejemplo `--device cpu` de la model card.
- GPU recomendadas: no disponibles. Los profesores REVE-Base, al ser modelos de mayor tamano, requeriran GPU para fine-tuning, pero no se especifica cual.
- Cabe en GPU consumer: los estudiantes si, con margen amplio; los profesores no se confirma.
- Opciones de despliegue: el repositorio usa el CLI `muwave` (con extra `hub`) y `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El ejemplo de evaluacion one-shot se ejecuta en CPU, lo que sugiere latencias bajas para los estudiantes, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuWave EEGNet-17k | Estudiante EEG | 16.228 | Ventana EEG 0-4 s, 64 canales, 200 Hz | MIT | Hugging Face |
| MuWave MiniREVE | Estudiante EEG | No disponible | Ventana EEG 0-4 s | MIT | Hugging Face |
| REVE-Base (brain-bzh) | Modelo base EEG | No disponible | No disponible | Condiciones historicas de REVE | Hugging Face |
| EEGNet original | Arquitectura EEG | ~2k-17k segun variante | Ventana EEG configurable | MIT (referencia) | Repositorio publico |

No se dispone de datos de rendimiento de REVE-Base ni de otras alternativas en la informacion proporcionada para establecer una comparativa cuantitativa completa.

## Limitaciones y advertencias

- Sesgos conocidos: los movimientos oculares asociados al cue pueden influir en la precision, segun advierte la model card; parte del rendimiento podria provenir de artefactos y no solo de imagenes motoras.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de sobreajuste a sujetos o sesiones concretas del dataset PhysioNet.
- Limitaciones de contexto o idioma: la entrada esta fija a ventanas de 0 a 4 s con 64 canales a 200 Hz; no hay soporte multilingue porque no procesa texto.
- Restricciones de licencia: los profesores y checkpoints cross-fit derivan de REVE-Base, cuyos terminos historicos exigen permiso para redistribuir pesos o derivados, y MuWave no ha confirmado que condiciones aplican; solo los estudiantes (MIT) son de redistribucion clara.
- Caveat de produccion: las configuraciones de entrenamiento pueden contener rutas de la maquina original; el repositorio es de investigacion, no un producto listo para despliegue clinico.
- El modelo base REVE-Base no identifica la revision exacta del Hub usada en el entrenamiento, lo que dificulta la reproducibilidad exacta.
- No se han publicado resultados de benchmarks completos para todas las variantes, lo que limita la seleccion informada entre estudiantes y profesores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/buuuuulat/muwave-models
- Modelo base REVE-Base: https://huggingface.co/brain-bzh/reve-base
- Codigo MuWave en GitHub: https://github.com/buuuuulat/muwave
- Dataset PhysioNet-MI en Hugging Face: https://huggingface.co/datasets/buuuuulat/muwave-physionet-mi
- Galeria de resultados: https://github.com/buuuuulat/muwave/blob/main/docs/results/README.md
- Licencia de estudiantes: https://huggingface.co/buuuuulat/muwave-models/blob/main/students/LICENSE
- Terminos historicos de REVE: https://huggingface.co/buuuuulat/muwave-models/blob/main/notices/REVE-historical-model-card.md
- Licencia responsable de REVE: https://huggingface.co/buuuuulat/muwave-models/blob/main/notices/REVE-LICENSE.md
- Licencia del software MuWave: https://github.com/buuuuulat/muwave/blob/main/LICENSE
- Dataset PhysioNet EEGMMIDB: https://physionet.org/content/eegmmidb/1.0.0/
