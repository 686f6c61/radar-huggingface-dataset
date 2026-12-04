# cyttic/exp42-crnn-real-k6p

## Resumen

exp42-crnn-real-k6p es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, entrenada desde cero para leer líneas de texto de manuscritos hebreos del corpus Pinkas. El modelo forma parte de un experimento denominado "Pinkas pilot (exp42)", con la ejecución concreta `crnn_real_k6_s42`.

El modelo es extremadamente pequeño: 5.329.926 parámetros totales según los pesos en safetensors, lo que lo sitúa en el rango de unos 5 millones de parámetros, muy por debajo de los modelos de lenguaje contemporáneos. No es un modelo generativo ni un LLM, sino un transcriptor de imagen de línea de texto a secuencia de caracteres, especializado en un dominio muy concreto: 136 líneas reales de manuscritos Pinkas correspondientes a 6 páginas adaptadas.

Su relevancia es acotada y experimental: se publica como artefacto de investigación reproducible (incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento) con licencia MIT. Los resultados reportados en el conjunto de desarrollo son modestos: CER de 0,2853 y WER de 0,7513 sobre 3 páginas (108 líneas) con decodificación greedy y contraste estirado. No hay información sobre idiomas soportados ni pipeline declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae rasgos visuales de la linea de texto, una capa recurrente modela la secuencia temporal y una cabeza de salida con CTC permite alinear sin segmentacion explicita a nivel de caracter. El modelo se entrena desde cero (*finetune from scratch*), sin partir de pesos preentrenados, con semilla 42 y sobre 136 lineas reales de 6 paginas adaptadas del corpus Pinkas.

Los datos de entrenamiento proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El conjunto de desarrollo empleado para la evaluacion consta de 3 paginas (108 lineas) con contraste estirado y decodificacion greedy. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion mas alla de lo indicado.

## Capacidades

- Transcripcion de lineas de texto manuscrito hebreo del corpus Pinkas a secuencia de caracteres.
- Reconocimiento de texto en imagen (HTR) sin segmentacion previa a nivel de caracter, gracias a la alineacion CTC.
- Funcionamiento sobre imagenes de linea con contraste estirado, segun la configuracion de evaluacion reportada.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas.
- No dispone de modo de razonamiento (*thinking*), vision general, audio ni generacion de texto libre.

## Casos de uso

- Digitalizacion de manuscritos historicos: el modelo transcribe lineas de texto de documentos Pinkas, lo que permite convertir imagenes de pagina en texto editable para archivos y bibliotecas.
- Investigacion en HTR: sirve como punto de partida reproducible (semilla 42, log y predicciones publicadas) para comparar arquitecturas CRNN-CTC en corpus historicos.
- Creacion de conjuntos de datos anotados: las predicciones del modelo pueden usarse como preanotacion para revision humana en proyectos de transcripcion masiva.
- Docencia y experimentacion: su tamano de 5,3 millones de parametros permite entrenarlo y ejecutarlo en hardware modesto, lo que lo hace util para practicas de vision por computador.
- Analisis paleografico asistido: la salida del modelo puede alimentar estudios sobre variabilidad de escritura en documentos historicos.
- Prototipado de pipelines OCR especializados: integrable como componente de transcripcion en flujos que segmenten paginas en lineas antes de la inferencia.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2853 |
| WER (Word Error Rate) | 0,7513 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con precision completa, dado el tamano de 5,3 millones de parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una RTX 3060 o superior es mas que suficiente.
- Cabe ampliamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y modelos integrados con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo CRNN-CTC en safetensors, requiere un entorno de inferencia propio (PyTorch, ONNX Runtime) o un wrapper especifico; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (CRNN-CTC para manuscritos Pinkas) con los que establecer una comparacion de parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El CER de 0,2853 y el WER de 0,7513 indican una tasa de error elevada; el modelo no es apto para transcripcion sin revision humana.
- Entrenado desde cero con solo 136 lineas reales de 6 paginas, lo que limita severamente su generalizacion a otros documentos o estilos de escritura.
- El rendimiento reportado se obtuvo con contraste estirado y decodificacion greedy; otros preprocesados pueden degradar los resultados.
- No hay informacion sobre sesgos, pero al estar especializado en un corpus historico concreto, su comportamiento fuera de ese dominio es incierto.
- La licencia MIT permite uso comercial, pero el corpus de entrenamiento Pinkas se distribuye bajo CC-BY-4.0, lo que puede imponer obligaciones de atribucion sobre los datos derivados.
- No se declaran idiomas soportados ni pipeline en la ficha de Hugging Face, lo que dificulta su integracion automatica en plataformas estandar.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB declarado, por lo que la trazabilidad y el soporte de la comunidad son practicamente nulos.
- No se han publicado resultados de benchmarks comparativos ni validacion en conjuntos de test independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k6p
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3234353 (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)
