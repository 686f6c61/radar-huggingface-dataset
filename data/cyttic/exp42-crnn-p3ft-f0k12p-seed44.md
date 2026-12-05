# cyttic/exp42-crnn-p3ft-f0k12p-seed44

## Resumen

exp42-crnn-p3ft-f0k12p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic en el marco de su proyecto experimental "exp42" (pilot Pinkas). No es un modelo de lenguaje generativo, sino un lector de líneas de texto manuscrito entrenado específicamente para transcribir manuscritos hebreos históricos del corpus Pinkas.

El modelo parte de un ajuste fino (fine-tuning) sobre el checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k` y se ha entrenado con 428 líneas reales del dataset Pinkas procedentes de 12 páginas adaptadas, con la semilla 44. Su tamaño es muy reducido (5.329.926 parámetros), lo que lo hace desplegable en hardware modesto.

Su relevancia radica en el nicho: la transcripción automática de manuscritos históricos en hebreo, una tarea con escasez de modelos públicos y con gran valor para proyectos de humanidades digitales. El modelo reporta un CER de 0,1413 y un WER de 0,4642 sobre un conjunto de desarrollo de 3 páginas (108 líneas), lo que indica un rendimiento funcional pero con margen de mejora, especialmente en la métrica de palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de linea, no de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto en imagen: capas convolucionales que extraen rasgos visuales de la linea de texto, seguidas de capas recurrentes que modelan la secuencia de caracteres y una cabeza CTC que evita la necesidad de alineacion caracter a caracter. El modelo es un ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k`, con semilla 44.

El entrenamiento utiliza 428 lineas reales del corpus Pinkas procedentes de 12 paginas adaptadas, sin aumento de datos en tiempo de entrenamiento (train-time augmentation: off). Se emplea una validacion con pliegue de rotacion A1 y se reservan como held-out las paginas pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo consta de 3 paginas (108 lineas) con contraste estirado y decodificacion greedy, sobre el que se reportan las metricas. No se documentan detalles sobre volumen total de tokens, composicion del dataset ni uso de RLHF/DPO (no aplicable a un modelo OCR).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR de linea completa) mediante decodificacion CTC.
- Transcripcion de manuscritos hebreos historicos del corpus Pinkas.
- Salida de secuencia de caracteres alineada de forma implicita (CTC), sin necesidad de segmentacion previa por caracteres.
- Entrenado sobre un subconjunto pequeno y especifico (428 lineas), por lo que su capacidad de generalizacion fuera del dominio Pinkas es limitada.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No es un modelo multilingue de proposito general; su ambito es el corpus de entrenamiento.
- No dispone de modo thinking, vision general, audio ni capacidades generativas mas alla de la transcripcion.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo transcribe lineas de los documentos del corpus Pinkas, adecuado para proyectos de humanidades digitales que necesiten texto plano a partir de imagenes de pagina.
- Investigacion en reconocimiento de escritura manuscrita (HTR): sirve como linea base reproducible (semilla 44, checkpoint publico) para comparar arquitecturas CRNN+CTC en dominios de bajos recursos.
- Ajuste fino sobre nuevos corpus: al ser un modelo pequeno (5,3 M de parametros) y con licencia MIT, puede reentrenarse o afinarse sobre otros manuscritos con requisitos de hardware minimos.
- Preprocesado en pipelines de archivado: integrable como etapa de transcripcion en flujos que digitalizan colecciones documentales, con validacion humana posterior dado el CER de 0,14.
- Experimentacion academica: util para estudiar el efecto de la aumentacion de datos y la seleccion de paginas held-out en HTR de bajo recursos.
- Prototipado rapido en entornos sin GPU: su tamano permite inferencia en CPU, lo que facilita demos y pruebas de concepto en entornos docentes o de investigacion con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1413 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,4642 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB dado el tamano del modelo (5,3 M de parametros en safetensors); no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, sin restricciones practicas por memoria.
- Opciones de despliegue: no se documentan opciones especificas (vLLM, llama.cpp, Ollama, TGI); al ser un modelo CRNN+CTC, requeriria un runtime compatible con la arquitectura del repo, no disponible en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion suministrada, y el modelo pertenece a un nicho (HTR sobre corpus Pinkas) sin alternativas publicas documentadas en esta ficha.

## Limitaciones y advertencias

- Entrenado sobre solo 428 lineas reales de 12 paginas, lo que limita severamente su generalizacion a otros manuscritos, estilos o dominios.
- WER elevado (0,4642) en el conjunto de desarrollo: casi la mitad de las palabras presentan errores, lo que exige revision humana en produccion.
- El CER de 0,1413 se obtiene con contraste estirado y decodificacion greedy; el rendimiento puede degradarse con otras condiciones de imagen.
- Riesgo de alucinacion de caracteres: como todo modelo CTC, puede emitir secuencias plausibles pero incorrectas en zonas de imagen degradadas.
- Sesgos conocidos: no documentados, pero el corpus Pinkas tiene una distribucion historica y geografica concreta que puede sesgar las transcripciones.
- Limitaciones de idioma: no se declaran idiomas soportados; el ambito es el hebreo de los manuscritos Pinkas.
- Licencia MIT: permite uso comercial, pero el dataset de origen (Pinkas Dataset, Zenodo 2019) esta bajo CC-BY-4.0, por lo que debe respetarse la atribucion correspondiente.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, razonamiento ni tareas de chat.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, The Pinkas Dataset, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
