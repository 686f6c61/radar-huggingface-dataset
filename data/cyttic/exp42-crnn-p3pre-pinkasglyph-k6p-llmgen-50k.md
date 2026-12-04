# cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k` es un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor `cyttic` en el marco de su proyecto "Pinkas pilot" (experimento 42, run `crnn_p3pre_k6`). No se trata de un modelo de lenguaje generativo pese a que el identificador incluya el sufijo "llmgen": el propio autor lo describe como un "crnn CTC reader" entrenado desde cero para reconocimiento de texto manuscrito hebreo sobre el conjunto sintético `cyttic/heb-pinkasglyph-k6p-llmgen-50k`.

El modelo resuelve la tarea de reconocimiento óptico de caracteres manuscritos (HTR) sobre documentos históricos del tipo *pinkas* (registros comunitarios judíos), un dominio con escritura cursiva hebrea, deterioro documental y variabilidad caligráfica elevada. Con 5.329.926 parámetros totales, es un modelo muy compacto, orientado a experimentación e investigación más que a producción, y su rendimiento actual es bajo: CER de 0,5297 y WER de 0,9981 sobre las tres páginas de desarrollo.

Es relevante ahora como pieza de un pipeline de investigación reproducible (semilla 42, datos sintéticos generados por el propio autor) para explorar la viabilidad de lectores CRNN-CTC en hebreo histórico antes de escalar a arquitecturas mayores o a datos reales del *Pinkas Dataset*. Su licencia MIT y su tamaño reducido lo hacen fácil de inspeccionar, aunque su utilidad práctica directa es limitada por la calidad actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito historico, inferido del dataset Pinkas y del glifo "heb-" del set sintetico); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae rasgos visuales de la linea de texto, una capa recurrente modela la secuencia y la cabeza CTC alinea caracteres sin segmentacion previa. El autor indica "pretrain from scratch", es decir, sin inicializacion desde pesos preentrenados, y semilla fija 42 para reproducibilidad.

El entrenamiento se realizo sobre el conjunto sintetico `cyttic/heb-pinkasglyph-k6p-llmgen-50k`, generado por el propio autor a partir de glifos de estilo *pinkas* (sufijo "k6p") y presumiblemente renderizado con un generador de lineas ("llmgen", 50k muestras). El run se denomina `p3pre`, lo que sugiere una fase de preentrenamiento previa a un ajuste posterior. No se detalla en la model card el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC). Los datos reales de referencia proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito hebreo (HTR) sobre lineas o paginas de documentos historicos tipo *pinkas*.
- Transcripcion a nivel de caracter con decodificacion CTC (greedy en la evaluacion reportada).
- Procesamiento de imagenes con contraste estirado ("contrast-stretched"), segun la configuracion de evaluacion del autor.
- Entrenamiento y evaluacion reproducibles (semilla 42, log de entrenamiento incluido en el repo).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto: no produce respuestas conversacionales.
- No dispone de modo thinking, vision general, audio ni capacidades multimodales fuera del OCR.

## Casos de uso

- Investigacion en HTR historico: servir como linea base reproducible (semilla y dataset publicos) para comparar futuras arquitecturas CRNN o transformer sobre hebreo cursivo.
- Digitalizacion asistida de archivos comunitarios judios: el modelo puede pretranscribir lineas de *pinkas* para que un revisor humano corrija, dado su bajo coste computacional y su entrenamiento en el dominio.
- Generacion de datos sinteticos y aumento: el pipeline del autor (glifos + generador de lineas) puede reutilizarse para producir corpus de entrenamiento etiquetados para otros lectores OCR.
- Pruebas de concepto en dispositivos de bajos recursos: con 5,3 M de parametros, el modelo cabe en CPU y en GPUs de gama baja, lo que permite experimentar en portatiles o entornos sin acelerador.
- Evaluacion de robustez frente a contraste y ruido: el uso de imagenes con contraste estirado permite estudiar el impacto de preprocesados en la tasa de error de caracteres.
- Docencia y formacion: ejemplo compacto y completo de un pipeline CRNN-CTC (entrenamiento, predicciones en TSV, log) para cursos de vision por computador y OCR.
- Integracion en pipelines de catalogacion: como etapa de sugerencia de transcripcion previa a la indexacion manual de registros historicos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,5297 | Dev, 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,9981 | Dev, 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,3 M de parametros, unos 21 MB de pesos); en la practica, el cuello de botella es la memoria de las activaciones de imagen, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060 o superior es mas que suficiente. Para entrenamiento, una RTX 4090 o A100 acelera la generacion de lotes, pero el modelo es viable en GPU de gama media.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para inferencia por lineas.
- Opciones de despliegue: al ser un CRNN-CTC, no es compatible con vLLM, TGI ni llama.cpp (no es un transformer autoregresivo). Requiere un runtime de PyTorch o ONNX propio; se puede exportar a ONNX o TorchScript para servir con Triton o FastAPI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera del orden de milisegundos por linea en GPU de consumo, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k | 5,3 M | no aplica | HTR hebreo (CRNN-CTC) | MIT | Hugging Face |
| Modelos HTR tipo Kraken (segmentacion + reconocimiento) | variable (millones) | no aplica | HTR multiidioma | MIT/GPL segun modelo | Repos publicos |
| TrOCR (Microsoft) | 334 M (base) / 558 M (large) | 512 tokens de imagen | OCR/HTR impreso y manuscrito | MIT | Hugging Face |
| Lectores CTC academicos sobre *Pinkas Dataset* (Rabaev et al.) | variable | no aplica | HTR hebreo historico | segun publicacion | articulos y repos |

No se dispone de resultados comparativos directos publicados en la informacion proporcionada; la comparativa es cualitativa por categoria y tamano.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,5297 y WER de 0,9981 implican que mas de la mitad de los caracteres se reconocen mal y practicamente ninguna palabra completa es correcta; no es apto para produccion sin un ajuste sustancial.
- Evaluacion sobre solo 3 paginas y 108 lineas: muestra demasiado pequena para conclusiones robustas; la varianza es alta.
- Entrenado sobre datos sinteticos: puede no generalizar al *Pinkas Dataset* real ni a otros manuscritos, caligrafias o soportes.
- Dominio estrecho: solo hebreo manuscrito historico; no soporta otros idiomas ni texto impreso.
- Riesgo de alucinacion de caracteres: la decodificacion CTC greedy puede producir secuencias plausibles pero incorrectas, especialmente en lineas deterioradas.
- Sesgos: no documentados por el autor; al derivarse de glifos sinteticos, puede heredar sesgos de la fuente tipografica o del generador.
- Licencia MIT: permite uso comercial, pero los datos de referencia (*Pinkas Dataset*) estan bajo CC-BY-4.0 y exigen atribucion; verificar la procedencia de los datos sinteticos antes de redistribuir.
- Sin model card extendida: no hay informacion sobre composicion del dataset, hiperparametros ni curvas de entrenamiento mas alla del log incluido.
- No es un modelo de lenguaje: el sufijo "llmgen" del identificador puede inducir a error; no debe usarse para generacion de texto, chat ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k
- Dataset sintetico: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k6p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3235228 (referencia citada en la model card; verificar URL exacta)
- Repositorio del autor: https://huggingface.co/cyttic (perfil)
