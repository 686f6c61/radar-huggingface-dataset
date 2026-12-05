# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s44

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s44` es un reconocedor de texto manuscrito (line reader) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, publicado por el usuario cyttic en Hugging Face. Se trata de un experimento de curva de aprendizaje (learning curve) sobre el conjunto de datos de escritura manuscrita HHD (Option-B split), entrenado con solo 2000 lineas de entrenamiento procedentes de 177 escritores. Con 5.329.926 parametros, es un modelo compacto orientado a transcripcion de lineas de texto manuscrito, no un modelo de lenguaje generativo pese a la presencia de "llmgen" en el identificador.

El modelo parte de un checkpoint preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se afina sobre un subconjunto reducido de escritores, con aumento de datos activado durante el entrenamiento. Su relevancia es metodologica: sirve para estudiar como escala la precision de un CRNN de reconocimiento de escritura a mano cuando se reduce drasticamente el volumen de datos de entrenamiento, manteniendo fijo el conjunto de validacion (20% de escritores) y midiendo sobre un test de 955 lineas.

La arquitectura sigue el estilo PyLaia: bloques convolucionales para extraccion de caracteristicas seguidas de una BiLSTM de 3 capas y decodificacion CTC con estrategia greedy. El mejor epoch fue el 53, sin fase 2 de entrenamiento, y el resultado en test es CER 0,0721 y WER 0,3108 sobre entrada con contraste estirado (contrast-stretched).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es una CRNN de estilo PyLaia: cinco bloques convolucionales que extraen mapas de caracteristicas de la imagen de la linea de texto, seguidos de una BiLSTM de 3 capas que modela la secuencia y una capa de salida con decodificacion CTC. El modelo se inicializa desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se afina sobre el split Option-B del dataset HHD (`cyttic/hhd-optionb-split`), en la ejecucion `lc_wgsaug_n2000_s44` con semilla 44.

El entrenamiento usa 2000 lineas de 177 escritores seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42), con un 20% de escritores reservados como dev fijo. Se activa aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. El mejor epoch fue el 53 y no se ejecuto una segunda fase de entrenamiento. El conjunto de test consta de 955 lineas evaluadas con decodificacion greedy sobre entrada con contraste estirado.

## Capacidades

- Reconocimiento optico de escritura manuscrita (HTR) a nivel de linea: transcribe imagenes de lineas de texto manuscrito a secuencia de caracteres.
- Decodificacion CTC greedy sobre la salida de la BiLSTM.
- Robustez parcial a variaciones de contraste gracias al preprocesado de contraste estirado usado en evaluacion.
- Entrenado con aumento de datos, lo que mejora la generalizacion frente a variaciones de estilo de escritura.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo card no declara idiomas.
- No dispone de modo thinking, vision general ni audio; su unica modalidad de entrada es imagen de linea manuscrita.

## Casos de uso

- Digitalizacion de archivos historicos manuscritos: el modelo transcribe lineas de documentos escaneados, adecuado para proyectos de preservacion documental con recursos limitados gracias a sus 5,3 millones de parametros.
- Reconocimiento de formularios manuscritos: integrado en un pipeline de preprocesado (binarizacion, estirado de contraste) y segmentacion de lineas, permite extraer campos manuscritos de formularios escaneados.
- Investigacion en curvas de aprendizaje de HTR: sirve como punto de referencia para estudiar el efecto del volumen de datos de entrenamiento en CRNN, al estar entrenado con solo 2000 lineas y un split de escritores controlado.
- Prototipado rapido en entornos con pocos recursos: su tamano reducido permite desplegarlo en CPU o GPU de gama baja para pruebas de concepto de transcripcion.
- Baseline para comparativas de aumento de datos: al usar `pinkas_augment.py`, es util para medir la ganancia de tecnicas de data augmentation frente a modelos sin aumento.
- Transcripcion de notas manuscritas en entornos educativos o de investigacion: con CER de 0,0721 en test, es viable para tareas donde se toleran errores moderados y se requiere revision humana posterior.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0721 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |
| WER | 0,3108 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,3 millones de parametros, aproximadamente 21 MB en fp32); el cuello de botella es la imagen de entrada y el estado de la BiLSTM, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) e incluso en Raspberry Pi para inferencia individual.
- Opciones de despliegue: al ser un CRNN CTC y no un modelo de lenguaje, no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere un runtime de inferencia PyTorch propio con el codigo de la arquitectura PyLaia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s44 | 5,3 M | no aplica | 0,0721 | MIT | Hugging Face |
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros CRNN PyLaia de HTR | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 2000 lineas de 177 escritores: la cobertura de estilos de escritura es limitada y el rendimiento puede degradarse en escritores fuera de la distribucion de entrenamiento.
- WER de 0,3108 en test indica una tasa de error por palabra elevada; no es adecuado para transcripcion sin revision humana en produccion.
- No se declaran idiomas soportados en la model card; se desconoce si funciona con alfabetos distintos al del dataset HHD.
- Riesgo de alucinacion: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en lineas ruidosas o mal segmentadas.
- Sesgos conocidos: no documentados en la informacion disponible; probablemente refleja los sesgos de escritura del dataset HHD.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generacion de texto libre; cualquier uso fuera de HTR requiere reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s44
- Checkpoint preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split del dataset: https://huggingface.co/cyttic/hhd-optionb-split
- Repositorio PyLaia: no disponible en la informacion proporcionada
- Paper de referencia: no disponible en la informacion proporcionada
