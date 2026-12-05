# cyttic/exp42-crnn-p0augft-aug-k6p-seed44

## Resumen

`cyttic/exp42-crnn-p0augft-aug-k6p-seed44` es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) publicado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenada especificamente para leer lineas de texto manuscrito del corpus Pinkas, un conjunto de manuscritos hebreos historicos procedentes del proyecto Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). No es un modelo de lenguaje generativo ni un transformer: es un sistema de transcripcion de imagen a texto.

El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 44 y aumentacion de datos activada durante el entrenamiento. El conjunto de ajuste consta de 136 lineas reales extraidas de 6 paginas del corpus Pinkas. Con 5.329.926 parametros, es un modelo muy pequeno orientado a una tarea concreta y a un dominio muy especifico.

Su relevancia es limitada fuera del ambito de investigacion en HWR historico: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues generales. Es un artefacto de experimentacion reproducible (prefijo `exp42`) cuyo interes principal reside en la evaluacion sobre el corpus Pinkas y en la reproducibilidad del pipeline de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura hebrea historica del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico CRNN: un extractor convolucional que procesa la imagen de la linea de texto, seguido de capas recurrentes que modelan la secuencia de caracteres y una capa de salida con funcion de perdida CTC para alinear la secuencia de caracteres sin segmentacion explicita. El checkpoint parte de `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajusta con la semilla 44 sobre 136 lineas reales de 6 paginas del corpus Pinkas.

Durante el entrenamiento se aplico aumentacion de datos mediante el script `exp42_pinkas/pinkas_augment.py`. El conjunto de desarrollo consta de 3 paginas (108 lineas) con contraste estirado y decodificacion greedy. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni sobre el uso de tecnicas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito (HWR) sobre imagenes de lineas de texto del corpus Pinkas.
- Transcripcion linea a linea mediante decodificacion CTC greedy.
- Entrenamiento con aumentacion de datos para mejorar la robustez frente a variaciones de escritura.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingues generales declaradas.
- No dispone de modo de razonamiento (thinking), vision general, audio ni otras capacidades multimodales mas alla del OCR de lineas.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo transcribe lineas del corpus Pinkas y puede integrarse en un pipeline de digitalizacion de archivos historicos, siempre que el dominio de entrada coincida con el de entrenamiento.
- Investigacion en reconocimiento de escritura manuscrita: sirve como linea base reproducible (semilla 44, aumentacion activa) para comparar variantes de arquitectura CRNN y estrategias de aumentacion en HWR historico.
- Evaluacion de estrategias de aumentacion: al estar entrenado con `pinkas_augment.py`, permite medir el efecto de la aumentacion sobre CER/WER en el conjunto de desarrollo de 3 paginas.
- Reproduccion de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita replicar y auditar los resultados.
- Preprocesado para pipelines de transcripcion asistida: las predicciones pueden servir como borrador inicial que un revisor humano corrija, dado el CER de 0,1581 en desarrollo.
- Analisis de errores en HWR historico: el fichero `dev_predictions.tsv` permite estudiar patrones de error por linea y por pagina para guiar futuras mejoras del modelo.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados en la model card sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,1581 |
| WER (dev) | 0,5119 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,33 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer (incluso en CPU para inferencia por lineas).
- GPU recomendadas: no se especifican; cualquier GPU con soporte para PyTorch es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: no se documentan en la model card; al ser un CRNN con pesos safetensors, requeriria un script de inferencia propio en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo es un checkpoint de investigacion especifico del corpus Pinkas y no se han publicado comparaciones con otras arquitecturas CRNN ni con modelos OCR genericos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-k6p-seed44 | 5.329.926 | no aplica | CER 0,1581 / WER 0,5119 (dev) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado sobre lineas del corpus Pinkas; el rendimiento fuera de ese dominio no esta documentado y previsiblemente sera pobre.
- CER de 0,1581 y WER de 0,5119 en desarrollo indican una tasa de error elevada, especialmente a nivel de palabra; no es adecuado para transcripcion automatica sin revision humana.
- El conjunto de desarrollo es muy pequeno (3 paginas, 108 lineas), por lo que las metricas tienen alta varianza y no deben extrapolarse.
- No hay informacion sobre sesgos; al tratarse de un modelo OCR, los sesgos se manifestarian como errores sistematicos en determinados estilos de escritura o paginas.
- Riesgo de alucinacion en el sentido de sustituciones o inserciones de caracteres plausibles pero incorrectos, inherente a la decodificacion CTC.
- No se declaran idiomas soportados; la model card vincula el modelo al corpus Pinkas, de escritura hebrea historica.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente es CC-BY-4.0, lo que puede imponer obligaciones de atribucion sobre los datos de entrenamiento.
- No se documentan cuantizaciones ni formatos de despliegue listos para produccion (GGUF, ONNX, etc.); solo se distribuyen pesos safetensors.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k6p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible (la model card cita el dataset sin enlace directo)
