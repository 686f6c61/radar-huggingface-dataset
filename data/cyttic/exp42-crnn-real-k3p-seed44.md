# cyttic/exp42-crnn-real-k3p-seed44

## Resumen

exp42-crnn-real-k3p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) desarrollado por el usuario cyttic dentro de una serie de experimentos denominada "Pinkas pilot (exp42)". Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC entrenada desde cero sobre líneas reales del Pinkas Dataset, un corpus de manuscritos hebreos históricos publicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana bajo licencia CC-BY-4.0.

El modelo no es un modelo de lenguaje generativo ni un asistente conversacional: es un lector de líneas de texto manuscrito cuyo objetivo es transcribir imágenes de líneas a secuencias de caracteres. Con 5.329.926 parámetros, es un modelo muy pequeño y especializado, pensado para experimentación académica y para servir de línea base reproducible en tareas de HTR sobre documentos históricos.

Su relevancia es acotada pero concreta: documenta un experimento reproducible (semilla 44, tres páginas de adaptación, 83 líneas reales de entrenamiento) con métricas publicadas de CER 0.4609 y WER 1.0050 en el conjunto de desarrollo, lo que lo convierte en una referencia útil para investigar el comportamiento de arquitecturas CRNN+CTC en regímenes de datos muy escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae caracteristicas de la imagen de la linea, una capa recurrente modela la secuencia temporal de esas caracteristicas y una cabecera lineal con perdida CTC produce la transcripcion sin necesidad de alineamiento caracter a caracter. El autor indica un finetune "from scratch", es decir, un entrenamiento desde cero de la red sobre el subconjunto descrito.

Los datos de entrenamiento son 83 lineas reales del Pinkas Dataset provenientes de 3 paginas de adaptacion, con un conjunto de desarrollo de 3 paginas (108 lineas) preprocesadas con estiramiento de contraste y decodificacion greedy. No se especifica el numero de tokens, la composicion completa del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en este tipo de modelo). La innovacion tecnica destacable es precisamente la del regimen experimental: adaptacion con muy pocas lineas reales y evaluacion reproducible con semilla fija.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (HTR) sobre documentos historicos.
- Transcripcion a nivel de caracter mediante decodificacion CTC greedy.
- Especializacion en escritura hebrea manuscrita del corpus Pinkas.
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo esta entrenado sobre un unico corpus.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la lectura de lineas.

## Casos de uso

- Linea base reproducible en investigacion HTR: sirve para comparar nuevas arquitecturas o estrategias de aumento de datos contra un resultado publicado con CER 0.4609 y WER 1.0050 sobre el mismo split de desarrollo.
- Estudio de aprendizaje con pocos datos: con solo 83 lineas reales de entrenamiento, el modelo permite analizar como se degrada una CRNN+CTC cuando el corpus es minimo y como afecta el preprocesado (estiramiento de contraste).
- Preprocesado de corpus historicos hebreos: puede emplearse como primer paso de transcripcion asistida de lineas del Pinkas Dataset, con revision humana posterior dado el alto CER.
- Experimentacion con semillas y reproducibilidad: al fijar seed 44 y publicar log de entrenamiento y predicciones de desarrollo, facilita auditorias de variabilidad entre ejecuciones.
- Docencia en vision por computador: ejemplo compacto (5,3 M de parametros) de pipeline imagen-a-secuencia con CTC para practicas de laboratorio.
- Prototipado de pipelines de digitalizacion: permite validar el formato de entrada/salida (imagen de linea a transcripcion) antes de invertir en modelos mayores o en anotacion adicional.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.4609 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 1.0050 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 M de parametros (unos 21 MB en fp32).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 sobran para inferencia.
- Cabe en GPU de consumo y tambien en CPU para inferencia por lineas.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k3p-seed44 | 5.329.926 | no aplica | CER 0.4609 / WER 1.0050 (dev propio) | MIT | Hugging Face (0 descargas) |
| Otros modelos HTR sobre Pinkas | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en terminos absolutos: un CER de 0.4609 implica que cerca de la mitad de los caracteres se transcriben mal; no es apto para produccion sin revision humana.
- Entrenado con solo 83 lineas reales de 3 paginas, lo que limita gravemente su generalizacion a otras paginas, autores o estilos de escritura.
- Especifico del dominio Pinkas y de escritura hebrea manuscrita; no se garantiza su comportamiento en otros alfabetos o idiomas.
- Riesgo elevado de errores sistematicos y de sobreajuste al split de desarrollo reportado.
- No es un modelo de lenguaje: no admite prompts, tool calling ni conversacion; usarlo fuera de la tarea de HTR no tiene sentido.
- Licencia MIT permite uso comercial del codigo y pesos, pero el corpus de origen (Pinkas Dataset) esta bajo CC-BY-4.0 y exige atribucion a Rabaev, Kurar Barakat y El-Sana.
- No se documentan sesgos especificos, pero al derivar de un unico corpus historico puede heredar sesgos de estilo y de epoca del material.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k3p-seed44
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/record/3235205 (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)
