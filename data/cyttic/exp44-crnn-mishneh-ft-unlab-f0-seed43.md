# cyttic/exp44-crnn-mishneh-ft-unlab-f0-seed43

## Resumen
`exp44-crnn-mishneh-ft-unlab-f0-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por el usuario cyttic, consistente en un lector CRNN con decodificacion CTC afinado sobre transcripciones de un manuscrito hebreo medieval. Forma parte del experimento exp44 ("metodo de paginas no etiquetadas") y corresponde a la ejecucion concreto `c_f0_ft_s43`: finetune del checkpoint `cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed43`, con semilla 43 y fold 0.

El modelo esta entrenado sobre 154 lineas transcritas de 2 paginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardi). Su proposito es servir como lector OCR/HTR especializado en este tipo de escritura hebrea historica, con un rendimiento reportado en desarrollo de CER 0.0328 y WER 0.1481 mediante decodificacion greedy.

Su relevancia es acotada pero clara: es un checkpoint de investigacion reproducible (semilla y fold documentados, licencia MIT, pesos en safetensors) que ejemplifica una metodologia de finetune sobre paginas no etiquetadas en HTR, aunque sus limitaciones de dominio, idioma y datos lo restringen a un nicho muy especifico.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector HTR) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/linea, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los datos de entrenamiento son hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura CRNN (red convolucional recurrente) con cabeza de salida CTC, el esquema estandar para reconocimiento de lineas manuscritas en HTR. La entrada son imagenes de linea; la salida es una secuencia de caracteres decodificada mediante CTC. No se dispone en la informacion proporcionada de detalles sobre el numero de capas convolucionales, capas recurrentes, dimension de los estados ocultos ni funciones de activacion.

El entrenamiento parte del checkpoint `cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed43` y se finetunea sobre 154 lineas transcritas de 2 paginas del *Mishneh Torah* (British Library, Or. 10037), con semilla 43 y fold 0. Las transcripciones proceden del HTR Winter School 2025 (grupo de hebreo, liderado por Bianca Plattner), con licencia CC BY-SA 4.0, y las imagenes pertenecen a The British Library / The National Library of Israel (proyecto Ktiv). No se documenta en la informacion disponible si hubo aumentacion de datos, dato sinteticos, RLHF/DPO ni otros procesos de refinamiento.

## Capacidades
- Reconocimiento de texto manuscrito (HTR) linea a linea mediante CRNN + CTC.
- Especializacion en escritura sefardi del siglo XV en hebreo (manuscrito *Mishneh Torah*, Or. 10037).
- Decodificacion greedy de salidas CTC con metricas reportadas en desarrollo.
- Procesamiento de imagenes de linea de manuscrito; no se documentan capacidades de generacion de texto, codigo, matematicas, razonamiento, vision general ni tool calling.
- El modelo es de investigacion, reproducido con semilla y fold conocidos, lo que facilita la replicacion experimental.
- No se documentan capacidades multilingues ni de agentes.

## Casos de uso
- Transcripcion de paginas del *Mishneh Torah* Or. 10037 en proyectos de edicion digital: el modelo esta afinado especificamente sobre este manuscrito, por lo que puede aplicarse para obtener transcripciones automaticas iniciales que luego se revisan manualmente, partiendo de los valores reportados en desarrollo (CER 0.0328, WER 0.1481).
- Investigacion en metodologias HTR sobre paginas no etiquetadas: sirve como checkpoint de referencia para reproducir el experimento exp44 con semilla 43 y fold 0 y comparar contra el checkpoint pre-entrenado.
- Generacion de transcripciones para corpus historicos hebreos: util en pipelines donde se necesita pre-anotar lineas manuscritas y reducir el esfuerzo manual de transcripcion posterior.
- Validacion de pipelines OCR/HTR en proyectos academicos: el modelo puede integrarse como lector de lineas en un sistema mayor (segmentacion -> reconocimiento -> correccion) para estudiar el impacto de cada etapa.
- Estudio de finetune con datos reducidos: al estar entrenado con solo 154 lineas, sirve como caso de estudio de cuanta calidad se obtiene con pocos datos etiquetados combinados con paginas no etiquetadas.
- Reproduccion de experimentos de HTR en la Winter School y cursos: el identificador del modelo (semilla, fold) permite usarlo como ejemplo didactico de trazabilidad y reproducibilidad en investigacion.

## Benchmarks y rendimiento
Los unicos valores publicados en la informacion disponible son metricas de desarrollo con decodificacion greedy:

| Metrica | Valor |
|---|---|
| CER (desarrollo, 2 paginas, 152 lineas, greedy) | 0.0328 |
| WER (desarrollo, 2 paginas, 152 lineas, greedy) | 0.1481 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas numericas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Con 5.329.926 parametros totales, la huella de pesos en float32 ronda los 21 MB, aunque no se especifica la arquitectura completa ni el coste de activaciones por resize de imagenes.
- GPU recomendadas: no disponibles. Por tamano, el modelo puede ejecutarse en CPU de forma viable.
- Cabe en consumer GPU: si, en principio, al ser un modelo de ~5,3 millones de parametros; no hay datos de pruebas concretas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un CRNN+CTC puede servirse con frameworks de inferencia de vision/OCR como PyTorch o ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. No se han proporcionado modelos comparables en la informacion disponible. Podria compararse con el checkpoint del que parte (`cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed43`) y con otros lectores HTR de la literatura, pero no se aportan datos de esos modelos.

## Limitaciones y advertencias
- Dominio muy restringido: solo se ha entrenado sobre 154 lineas de 2 paginas de un manuscrito concreto (*Mishneh Torah*, Or. 10037); es probable un mal rendimiento fuera de ese documento y escritura.
- Metricas de evaluacion muy reducidas: CER y WER provienen de 152 lineas de desarrollo con decodificacion greedy, sin conjunto de test independiente documentado.
- Riesgo de alucinacion en HTR: como cualquier lector CTC, puede producir transcripciones plausibles pero incorrectas; se recomienda revision humana.
- Las transcripciones de origen tienen licencia CC BY-SA 4.0 y las imagenes pertenecen a The British Library / The National Library of Israel (Ktiv), por lo que el uso debe respetar esas condiciones aunque los pesos sean MIT.
- No se documentan idiomas adicionales ni comportamiento multilingue; el modelo esta orientado a hebreo.
- No se incluyen en el repositorio las imagenes de linea ni lasuttas sinteticas, lo que dificulta la reproducion completa del pipeline de datos.
- No se especifican cuantizaciones, formato de despliegue en produccion ni latencias; no apto como sustituto de un OCR generalista sin validacion previa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-unlab-f0-seed43
- Checkpoint de partida: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed43
- Repositorio de transcripciones HTR Winter School 2025 (hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
