# cyttic/exp44-crnn-mishneh-ft-unlab-f2

## Resumen

exp44-crnn-mishneh-ft-unlab-f2 es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) basado en una arquitectura CRNN con decodificador CTC, desarrollado por el usuario cyttic como parte de la serie de experimentos `exp44` sobre el método de «paginas sin etiquetar» (*unlabelled-pages method*). El modelo se ha afinado (*finetune*) a partir del checkpoint `cyttic/exp44-crnn-mishneh-pre-unlab-f2`, con semilla 42 y pliegue (*fold*) 2, y esta especializado en escritura sefardi del siglo XV.

El corpus de trabajo es el manuscrito *Mishneh Torah* conservado en la British Library con signatura Or. 10037, en escritura sefardi del siglo XV. El ajuste fino se realizo sobre 153 lineas transcritas procedentes de 2 paginas, y el conjunto de desarrollo informado (2 paginas, 152 lineas, decodificacion greedy) alcanza un CER de 0,0315 y un WER de 0,1316.

El interes del modelo es metodologico y de nicho: evalua la viabilidad de afinar un lector CRNN-CTC con muy pocas lineas transcritas y paginas sin etiquetar en un dominio historico concreto, lo que lo hace relevante para proyectos de humanidades digitales que trabajan con manuscritos hebreos medievales de baja disponibilidad de transcripciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura hebrea sefardi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN (red convolucional recurrente) seguido de un decodificador CTC. No emplea mecanismos de atencion ni transformer: procesa lineas de imagen manuscrita y emite directamente la secuencia de caracteres mediante CTC. Cuenta con 5.329.926 parametros totales y se distribuye en safetensors.

El entrenamiento corresponde a la ejecucion `c_f2_ft_s42`: un ajuste fino desde `cyttic/exp44-crnn-mishneh-pre-unlab-f2`, con semilla 42 y pliegue 2, sobre 153 lineas transcritas de 2 paginas del *Mishneh Torah* (London, The British Library, Or. 10037, siglo XV, escritura sefardi). Las transcripciones provienen de la HTR Winter School 2025, grupo de hebreo (coordinado por Bianca Plattner), y las imagenes del proyecto Ktiv de la British Library y la National Library of Israel. Forma parte del método de «paginas sin etiquetar» (*unlabelled-pages*), si bien la model card no detalla la composicion exacta de los datos sinteticos ni el regimen de aumento de datos. No se informa de RLHF, DPO ni de otras etapas de alineacion.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea en escritura hebrea sefardi del siglo XV (emisor CTC sobre imagenes de linea).
- Transcripcion de caracteres y palabras con un error de referencia bajo: CER 0,0315 y WER 0,1316 en el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion greedy).
- Especializacion en un manuscrito concreto (*Mishneh Torah*, Or. 10037), no un lector multilingue generico.
- Ajuste fino con conjuntos muy reducidos de transcripciones (153 lineas), como demuestra el experimento.
- No dispone de tool calling, function calling, capacidades de agente, vision generativa ni modo de razonamiento (*thinking*).

## Casos de uso

- Digitalizacion de manuscritos hebreos medievales en proyectos de humanidades digitales: el modelo puede transcribir lineas del Or. 10037 para acelerar la creacion de transcripciones iniciales que despues se revisan manualmente, gracias al bajo CER (0,0315) en el conjunto de desarrollo.
- Etiquetado asistido en corpus HTR: usar el lector para predecir transcripciones sobre paginas sin etiquetar y revisar las salidas, reduciendo el coste de produccion de nuevas anotaciones en escritura sefardi.
- Experimentos de transferencia con pocos datos: sirve como punto de partida para evaluar el metodo de paginas sin etiquetar en otros manuscritos hebreos, con una base preentrenada y un ajuste fino sobre 150-200 lineas.
- Control de calidad en pipelines de HTR: comparar salidas greedy frente a transcripciones de referencia y calcular CER/WER como metrica de regresion en proyectos de digitalizacion.
- Investigacion en modelos CRNN-CTC para escrituras historicas: referencia reproducible (semilla 42, pliegue 2) para estudios comparativos de arquitecturas de reconocimiento de texto manuscrito.
- Prototipado de buscadores sobre colecciones historicas: transcribir lineas para permitir la indexacion y busqueda por texto de manuscritos que hasta ahora solo estan disponibles como imagen.

## Benchmarks y rendimiento

El unico dato publicado en la informacion disponible es el del conjunto de desarrollo:

| Conjunto | Metrica | Valor | Detalles |
|---|---|---|---|
| Desarrollo (develop/val) | CER | 0,0315 | 2 paginas, 152 lineas, decodificacion greedy |
| Desarrollo (develop/val) | WER | 0,1316 | 2 paginas, 152 lineas, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo HTR de dominio especifico. Tampoco se aportan comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 millones de parametros y pesos en safetensors, el modelo es muy pequeno y cabe con holgura en cualquier GPU de consumo (la VRAM dominante sera la del modulo convolucional y el procesamiento de imagenes de linea, no los pesos).
- GPU recomendadas: cualquiera con CUDA (RTX 3060 o superior) es suficiente; tambien puede ejecutarse en CPU para inferencia por lotes sin requisitos de latencia estrictos.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna dado el tamano de 5,3 M de parametros.
- Opciones de despliegue: no se documentan en la model card; al estar en safetensors, puede cargarse con PyTorch o frameworks compatibles (p. ej. Hugging Face Transformers o un script CRNN personalizado). No se confirma soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan indicados para este tipo de arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-unlab-f2 | CRNN + CTC | 5.329.926 | no aplica | CER 0,0315 / WER 0,1316 (dev) | MIT | Hugging Face (0 descargas) |
| exp44-crnn-mishneh-pre-unlab-f2 | CRNN + CTC (preentrenado) | no disponible | no aplica | no disponible | no disponible | Hugging Face (`cyttic`) |
| Otros lectores HTR hebreo | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una muestra muy pequena: 153 lineas transcritas de 2 paginas, y evaluado en 2 paginas (152 lineas). El CER/WER puede degradarse sustancialmente en otras paginas, manos o manuscritos.
- Especializacion extrema: escritura sefardi del siglo XV del Or. 10037; no se ha validado su comportamiento en otras escrituras hebreas ni en otros manuscritos.
- No se publican las imagenes de linea ni los conjuntos sinteticos, por lo que la reproducibilidad completa del entrenamiento y de la evaluacion esta limitada.
- Los idiomas soportados no estan declarados en los metadatos (campo vacio); la model card solo indica el ambito hebreo sefardi.
- No se documentan sesgos, tasas de alucinacion ni riesgos de licencia comercial; la licencia es MIT, permisiva, pero las transcripciones de origen son CC BY-SA 4.0, lo que puede afectar a la distribucion derivada.
- El pipeline no esta declarado en el Hub y el modelo no cuenta con descargas ni *likes*, por lo que no hay evidencia externa de uso en produccion.
- La decodificacion empleada en la evaluacion es greedy; no se informa de resultados con busqueda de haz (*beam search*) ni de modelos de lenguaje externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-unlab-f2
- Modelo base (preentrenado): https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f2
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes): The British Library / The National Library of Israel (no se proporciona URL directa)
