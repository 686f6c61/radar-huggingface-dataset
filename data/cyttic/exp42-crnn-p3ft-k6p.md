# cyttic/exp42-crnn-p3ft-k6p

## Resumen

`cyttic/exp42-crnn-p3ft-k6p` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. Lo publica el usuario `cyttic` como parte de una serie de experimentos denominada "exp42", orientada al reconocimiento de texto en documentos históricos hebreos del corpus Pinkas. No es un modelo de lenguaje generativo: su función es transcribir imágenes de líneas de manuscrito a secuencias de caracteres.

El modelo es un *finetune* del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, entrenado con semilla 42 sobre 136 líneas reales del corpus Pinkas correspondientes a 6 páginas adaptadas. Es un modelo muy pequeño (5.329.926 parámetros) y su relevancia es acotada: sirve como pieza experimental dentro de una línea de trabajo sobre HTR de manuscritos hebreos, no como componente de propósito general.

La información pública disponible es mínima: la model card solo documenta el origen del *finetune*, el conjunto de datos y unas métricas de validación (CER 0,2203 y WER 0,6388 sobre 3 páginas de desarrollo con 108 líneas). No se detallan la arquitectura interna, los hiperparámetros de entrenamiento ni los idiomas soportados más allá de la referencia al corpus Pinkas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el corpus de entrenamiento es hebreo, segun la referencia al Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Entrada | imagen de linea de texto manuscrito (no disponible el preprocesado exacto) |
| Salida | secuencia de caracteres (decodificacion CTC greedy) |
| Semilla de entrenamiento | 42 |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con CTC, el esquema clasico para HTR: una pila de capas convolucionales extrae rasgos de la imagen de la linea, una capa recurrente modela la secuencia temporal y una cabeza de clasificacion con CTC produce la transcripcion sin necesidad de alineacion caracter a caracter. La model card no especifica el numero de capas, el tamano de los filtros, el tipo de celda recurrente (LSTM/GRU) ni la dimension del *embedding*; todos esos datos figuran como no disponibles.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k` y se afina con 136 lineas reales del corpus Pinkas repartidas en 6 paginas adaptadas. Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). La validacion se realiza sobre 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion greedy. No se documentan el numero de epocas, la tasa de aprendizaje, el regimen de aumento de datos ni si hubo alguna fase de RLHF o ajuste preferencial (no aplicable en un modelo HTR).

## Capacidades

- Transcripcion de lineas de manuscrito hebreo del corpus Pinkas a secuencia de caracteres.
- Decodificacion CTC greedy sobre la salida de la red.
- Funciona sobre imagenes con contraste estirado, segun el protocolo de evaluacion descrito.
- No soporta *tool calling* ni *function calling*.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues documentadas; el unico dominio declarado es el corpus Pinkas.
- No dispone de modo *thinking*, vision general, audio ni generacion de texto libre.

## Casos de uso

- Transcripcion asistida de documentos historicos hebreos: el modelo puede procesar lineas segmentadas de paginas tipo Pinkas y devolver una hipotesis de transcripcion que un revisor humano corrige despues; es adecuado por su especializacion en ese dominio concreto.
- Investigacion en HTR de manuscritos: sirve como punto de partida reproducible (semilla 42, checkpoint base identificado) para experimentos de *finetune* sobre nuevos lotes de lineas del mismo corpus.
- Generacion de transcripciones preliminares para indexacion: las salidas pueden alimentar un indice de busqueda sobre el corpus, aceptando el ruido del CER 0,22 y corrigiendo a posteriori.
- Evaluacion comparativa de pipelines HTR: al ser un modelo pequeno y con metricas publicadas (CER/WER en dev), permite contrastar variantes de preprocesado (por ejemplo, contraste estirado frente a original) en un entorno controlado.
- Prototipado de bajo coste: con 5,3 M de parametros se puede ejecutar en CPU para pruebas de integracion sin infraestructura GPU dedicada.
- Docencia y demostraciones de CTC: el modelo ilustra el flujo completo imagen-linea a texto en un caso real, util para materiales formativos sobre reconocimiento de escritura.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| CER | 0,2203 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0,6388 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos de referencia del corpus Pinkas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano de 5,3 M de parametros; no disponible el desglose exacto por cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; una RTX 4090 o A100 estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: al ser un CRNN con CTC y pesos safetensors, requiere un *runner* compatible con la arquitectura original del autor (no disponible en la informacion); no es desplegable directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos transformer de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3ft-k6p | 5,3 M | no aplica | CER 0,2203 / WER 0,6388 en dev | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k | no disponible | no aplica | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos HTR del corpus Pinkas | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos publicos suficientes para comparar con alternativas de la misma categoria mas alla del checkpoint base declarado por el autor.

## Limitaciones y advertencias

- El CER de 0,2203 y el WER de 0,6388 indican un error elevado: el WER supera el 60 %, por lo que la transcripcion requiere revision humana en cualquier uso real.
- El modelo esta especializado en el corpus Pinkas y en lineas ya segmentadas; no se ha evaluado su generalizacion a otras fuentes, tipografias o idiomas.
- Entrenado con solo 136 lineas reales de 6 paginas: riesgo alto de sobreajuste y de baja robustez ante variaciones de escritura, iluminacion o soporte.
- No hay informacion sobre sesgos, pero al derivar de un corpus historico concreto puede reflejar las peculiaridades ortograficas y de estilo de ese material.
- Riesgo de alucinacion en sentido estricto no aplica (no genera lenguaje libre), pero si de sustituciones y omisiones de caracteres propias de CTC.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, lo que exige atribucion si se redistribuye el modelo o sus derivados.
- No se documentan el preprocesado exacto, la tokenizacion de caracteres ni el vocabulario de salida, lo que dificulta la reproduccion.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo, matematicas ni tareas conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k6p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3235750 (referencia citada en la model card; URL exacta no disponible)
