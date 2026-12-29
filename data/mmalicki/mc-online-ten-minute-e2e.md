# mmalicki/mc-online-ten-minute-e2e

## Resumen

`mmalicki/mc-online-ten-minute-e2e` es un experimento de ablation de extremo a extremo sobre un sistema de síntesis de voz (TTS) en polaco entrenado con solo diez minutos de audio. Lo publica el autor mmalicki en Hugging Face y deriva del estudio previo "ten-minute Polish TTS", reutilizando el conjunto MC Speech de Mateusz Czyżnikiewicz junto con etiquetas Kanade y MFA. El propósito no es ofrecer un modelo de producción, sino medir cómo degrada cada etapa de la cadena (etiquetado de fonemas, alineamiento temporal y transcripción) la inteligibilidad final.

El modelo emplea una arquitectura de 23.688 parámetros con inicialización articulatoria, un decodificador FiLM full128 fijo y un vocoder Opus FARGAN compartido. Se ejecutan tres semillas (73, 74 y 75) con 500 actualizaciones cada una, reutilizando exactamente 197, 191 y 201 enunciados en el mismo orden que el estudio original. La evaluación se realiza con TinyASR sobre 32 y 48 frases por semilla usando CER, y se complementa con una métrica secundaria de DTW acústico.

La relevancia de este repositorio es metodológica: sus resultados muestran que sustituir los alineamientos MFA por marcas temporales de TinyASR dispara el CER del 20,24 % al 99,38 %, lo que convierte al trabajo en una referencia útil para quienes diseñan pipelines de TTS de bajo recurso y necesitan saber qué componente de la cadena es el cuello de botella. El repositorio ocupa 0,0 GB y no contiene los ficheros de onda crudos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo SD con inicializacion articulatoria, decodificador FiLM full128 y vocoder Opus FARGAN |
| Parametros totales | 23.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de sintesis, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el tokenizador usa frontend FP32 con activaciones FP16 |
| Idiomas soportados | Polaco (pl) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de PyTorch (pytorch); los checkpoints adicionales a 15, 30, 60, 120 y 300 segundos estan en ficheros ZIP |

## Arquitectura y entrenamiento

El sistema se compone de un modelo SD de 23.688 parámetros que parte de inicialización articulatoria, un decodificador FiLM full128 fijo y un vocoder Opus FARGAN compartido en todas las etapas. El tokenizador utiliza un frontend congelado en FP32 con activaciones FP16, entrenado por separado sobre el mismo hablante de MC; la voz se aplica únicamente en la fase de síntesis. Cada ejecución realiza 500 actualizaciones usando el último enunciado completado más 15 muestras extraídas con reemplazo del conjunto total disponible. Se ejecutan tres semillas (73, 74 y 75) sobre 197, 191 y 201 enunciados respectivamente.

El experimento se organiza en nueve etapas incrementales etiquetadas de A a H. La etapa O condiciona el checkpoint original con vectores Kanade de profesor promedio de los cinco primeros clips de entrenamiento de cada semilla. La etapa T predice FSQ y pre-FSQ desde audio de 16 kHz con un frontend TinyASR y BiParaGRU, manteniendo los tiempos MFA. Las etapas W, M, P y U sustituyen progresivamente los límites de palabra y teléfono por reparto uniforme, por marcas temporales de TinyASR alineadas por distancia de edición, por eSpeak NG 1.50 en polaco y por palabras crudas de TinyASR incluyendo errores. Las etapas G y H son controles de voz (voz de estudiante BFCC promediada y control separado de condicionamiento frente a fallos de temporización). Las etapas U y G no tienen fronteras de teléfono supervisadas ni transcripciones en la función de pérdida. No se aplica RLHF ni DPO: el entrenamiento es supervisado con etiquetas derivadas de los propios reconocedores.

## Capacidades

- Sintesis de voz (text-to-speech) en polaco a partir de texto normalizado.
- Condicionamiento por voz de hablante (voice conditioning) aplicado en la sintesis mediante vectores Kanade.
- Generacion de audio con decodificador FiLM y vocoder Opus FARGAN.
- Prediccion de FSQ y pre-FSQ a partir de audio de 16 kHz mediante TinyASR y BiParaGRU.
- Alineamiento temporal de palabras y telefonos con marcas de TinyASR o MFA.
- Generacion de paginas HTML de escucha offline con `makee2.py` tras la evaluacion.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No dispone de capacidades de vision, audio a texto ni modo thinking.

## Casos de uso

- Estudio de ablacion de pipelines TTS: replicar las etapas O, T, W, M, P, U, G y H permite aislar el impacto de cada fuente de etiquetado (MFA, TinyASR, eSpeak NG) sobre el CER final, util para decidir que anotador usar en proyectos de bajo recurso.
- Diagnostico de fallos en alineamiento temporal: las cifras de error absoluto medio de inicio y fin (77,5 y 95,4 ms con TinyASR) y la tasa de cambio de telefono por marco (61,4 % frente a 22,2 %) sirven para calibrar sistemas de alineacion forzada.
- Investigacion en TTS de muy bajo recurso: el modelo demuestra que 23.688 parametros entrenados con 500 actualizaciones y diez minutos de audio son suficientes para sintetizar voz inteligible en polaco cuando el etiquetado es correcto (CER 16,17 % en la etapa O).
- Benchmarking de reconocedores ASR sobre voz sintetica: TinyASR se emplea como evaluador sobre 32 y 48 frases por semilla con CER inclusivo de espacios, lo que permite comparar sistemas ASR o TTS con la misma vara de medir.
- Docencia y reproducibilidad experimental: los scripts numerados (`e2raw.py`, `e2asr.py`, `e2features.py`, `e2voice.py`, `e2train.py`, `auditlabels.py`, `e2eval.py`, `e2control.py`, `e2stats.py`, `e2clips.py`) permiten reproducir el flujo completo en un entorno Linux con CUDA y PyTorch 2.8.
- Evaluacion de vocoders ligeros: al mantener fijo el decodificador FiLM full128 y el vocoder Opus FARGAN, las metricas de DTW acustico permiten aislar diferencias de timbre atribuibles al condicionamiento de voz.
- Analisis de control de condicionamiento: comparar las etapas T frente a H (CER 20,24 % frente a 18,31 %) y U frente a G (99,81 % frente a 99,80 %) ayuda a separar el efecto de la voz del de la temporizacion.
- Validacion de tokenizadores de voz: el tokenizador congelado FP32/FP16, entrenado sobre el mismo hablante y con las 80 frases de test excluidas, sirve como linea base para evaluar otros tokenizadores de hablante.

## Benchmarks y rendimiento

Resultados publicados en la model card (CER en porcentaje, hipotesis vacias sobre 240 y DTW acustico):

| Etapa | CER % | Empty / 240 | Acoustic DTW |
|---|---:|---:|---:|
| O | 16,17 | 13 | 0,2651 |
| T | 20,24 | 17 | 0,2662 |
| W | 67,36 | 109 | 0,2965 |
| M | 99,38 | 227 | 0,3826 |
| P | 99,78 | 236 | 0,4038 |
| U | 99,81 | 234 | 0,4046 |
| G | 99,80 | 234 | 0,4176 |
| H | 18,31 | 16 | 0,2890 |

Metricas adicionales de alineamiento:

| Metrica | Valor |
|---|---|
| Ediciones de palabra de TinyASR sobre 586 grabaciones | 120 sobre 4.415 palabras |
| Error absoluto medio de inicio (tras alinear a transcripcion) | 77,5 ms |
| Error absoluto medio de fin (tras alinear a transcripcion) | 95,4 ms |
| Cambio de telefono o indice de frontera (reparto uniforme en MFA) | 22,2 % de los marcos |
| Cambio de telefono o indice de frontera (temporizacion TinyASR) | 61,4 % de los marcos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El CER se evalua con TinyASR, el mismo reconocedor usado aguas arriba, por lo que no constituye una valoracion humana independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 23.688 parametros el modelo cabe con holgura en cualquier GPU consumer, pero la model card no publica cifras de VRAM.
- GPU recomendadas: el script de reproduccion exige Linux con CUDA y PyTorch 2.8, sin especificar modelos de GPU. Dada la escala del modelo, cualquier GPU con soporte CUDA deberia ser suficiente.
- Cabe en GPU consumer: si, practicamente todas con CUDA, aunque no se documenta el minimo exacto.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El despliegue es mediante scripts de Python con PyTorch 2.8 y Triton; la sintesis usa un decodificador FiLM full128 y el vocoder Opus FARGAN, que puede requerir acceso separado.
- Latencia y throughput estimados: no disponibles. Se conoce el coste de entrenamiento (500 actualizaciones por semilla) y el numero de frases de evaluacion (32 y 48 por semilla), pero no se publican tiempos de inferencia.
- Entorno de reproduccion: Linux, CUDA, PyTorch 2.8, Triton, Python 3.11, git, curl, compilador de C, make y espeak-ng 1.50. Los ficheros de onda crudos no estan incluidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmalicki/mc-online-ten-minute-e2e | 23.688 | No aplica | CER 16,17 % (etapa O) | No disponible | Hugging Face (0 descargas, 0 likes) |
| mmalicki/mc-online-ten-minute-tts | No disponible | No aplica | Estudio base de diez minutos | No disponible | Hugging Face |
| mmalicki/tinyasr-kanade-biparagru | No disponible | No aplica | Reconocedor usado como evaluador | No disponible | Hugging Face |
| mmalicki/kanade-global-bfcc | No disponible | No aplica | Voz de estudiante BFCC | No disponible | Hugging Face |

No se dispone de comparativas con modelos TTS polacos de terceros en la informacion proporcionada. Las alternativas listadas son componentes del mismo autor y flujo de trabajo, no modelos externos independientes.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, pero el modelo se entrena sobre un unico hablante y un corpus de diez minutos, por lo que la voz sintetizada se limita a la identidad de ese hablante.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo relevante es la produccion de audio ininteligible, con CER de hasta el 99,81 % en la etapa U y 234 hipotesis vacias de 240.
- Limitaciones de contexto o idioma: solo polaco; el vocabulario y los prompts de test normalizados proceden del estudio original. El tokenizador vio la mayoria de los clips de entrenamiento durante su destilacion, aunque las 80 frases de test quedaron excluidas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin contacto con el autor.
- Caveat de evaluacion: TinyASR es el mismo reconocedor usado aguas arriba, asi que las cifras de CER no son una valoracion humana independiente; una alta proporcion de hipotesis vacias hace poco fiables las diferencias pequenas a CER elevado.
- Caveat de alineamiento: los diagnosticos de alineamiento comparan asignaciones de centro de token con MFA, que es a su vez una aproximacion; el DTW acustico es una metrica secundaria que captura diferencias de timbre y no mide directamente la inteligibilidad.
- Caveat de simulacion: el proceso procesa grabaciones completas en orden, no ASR incremental en streaming ni audio de microfono.
- Caveat de reproduccion: los ficheros de onda crudos no estan incluidos; el decodificador auxiliar fijo puede requerir acceso separado; hay que usar un espacio de trabajo limpio para reentrenar.
- Caveat de uso: es un experimento de ablacion con 0 descargas y 0 likes, no un modelo listo para produccion; su utilidad es metodologica.

## Enlaces

- Repositorio del modelo: https://huggingface.co/mmalicki/mc-online-ten-minute-e2e
- Estudio base de diez minutos: https://huggingface.co/mmalicki/mc-online-ten-minute-tts
- Dataset MC Speech: https://huggingface.co/datasets/czyzi0/the-mc-speech-dataset
- Etiquetas Kanade y MFA: https://huggingface.co/datasets/mmalicki/mc-speech-kanade
- Reconocedor TinyASR con BiParaGRU: https://huggingface.co/mmalicki/tinyasr-kanade-biparagru
- Voz de estudiante BFCC: https://huggingface.co/mmalicki/kanade-global-bfcc
