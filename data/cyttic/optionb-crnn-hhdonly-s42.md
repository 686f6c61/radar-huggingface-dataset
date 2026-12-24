# cyttic/optionb-crnn-hhdonly-s42

## Resumen
`cyttic/optionb-crnn-hhdonly-s42` es un modelo de reconocimiento optico de caracteres (OCR) de lineas manuscritas basado en una red convolucional recurrente (CRNN) con capa CTC, de estilo PyLaia. Lo publica el usuario `cyttic` como una variante del modelo `crnn_hhdonly_s42`, entrenado desde cero con semilla 42 sobre el split `cyttic/hhd-optionb-split` del corpus HHD (escritura manuscrita hebrea).

El modelo resuelve la transcripcion linea a linea de imagenes de texto manuscrito, combinando extraccion de caracteristicas con 5 bloques convolucionales y una BiLSTM de 3 capas. Su interes radica en la reproducibilidad experimental: se documentan las dos fases de entrenamiento, la epoca de mejor checkpoint y una evaluacion sobre 955 lineas de test con CER 0.0761 y WER 0.3242.

Cuenta con 5.329.926 parametros, no tiene informacion publicada sobre idiomas, pipeline o cuantizaciones, y se distribuye bajo licencia CC BY-NC-SA 4.0, por lo que no permite uso comercial sin autorizacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas + CTC, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada por imagen de linea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es una CRNN clasica de reconocimiento de texto: cinco bloques convolucionales secuenciales para extraer caracteristicas de la imagen de linea, seguidos de una BiLSTM de tres capas que modela la secuencia y una cabecera CTC para decodificar la transcripcion. La entrada de test se preprocesa con un estirado de contraste (contrast-stretched input).

El entrenamiento se realizo desde cero, con semilla 42, sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) y consta de dos fases: en la fase 1 se entrenaron 80 % de los escritores del conjunto de entrenamiento, con mejor epoca en la epoca 18 evaluando sobre el 20 % restante de escritores; en la fase 2 se entrenaron 18 epocas adicionales usando las 4.821 lineas de entrenamiento completas. La evaluacion en test se hizo con decodificacion greedy sobre 955 lineas, obteniendo CER 0.0761 y WER 0.3242. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF/DPO, no aplicable a este tipo de modelo.

## Capacidades
- Reconocimiento de texto manuscrito linea a linea en imagenes (OCR/hTR).
- Segmentacion implicitamente alineada mediante CTC, sin necesidad de etiquetado a nivel de caracter.
- Decodificacion greedy sobre la salida de la cabecera CTC.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta capacidad multilingue ni multilingue documentada; los idiomas soportados figuran como no disponibles.
- No dispone de vision generalista, audio ni modo de razonamiento extendido: es un modelo especifico de OCR.

## Casos de uso
- Digitalizacion de archivos manuscritos: transcripcion automatica de lineas escaneadas procedentes de un fondo documental, usando el modelo como componente OCR dentro de un pipeline de preprocesado y postprocesado de imagenes.
- Evaluacion comparativa de modelos de OCR: su configuracion reproducible (semilla 42, dos fases y metricas documentadas) lo hace util como linea base para medir mejoras de arquitectura o de preprocesado sobre el mismo split.
- Investigacion en reconocimiento de escritura historica: analisis de errores a nivel de caracter y palabra (CER/WER) para estudiar el efecto de la variabilidad entre escritores, gracias al diseno de la fase 1 con particion por escritor.
- Prototipado academico de lectores de lineas: verificacion rapida de resultados de un modelo PyLaia-style antes de invertir en entrenamientos mayores.
- Extraccion de texto para busqueda en fondos digitalizados: integracion del modelo en un indice de recuperacion documental donde las lineas deben convertirse a texto plano.
- Validacion de pipelines de OCR en entornos de investigacion no comerciales, aprovechando los ficheros de predicciones de test publicados para reproducir metricas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la evaluacion propia sobre 955 lineas de test con decodificacion greedy y entrada con estirado de contraste:

| Conjunto | Metrica | Valor |
|---|---|---|
| Test HHD Option-B (955 lineas) | CER | 0.0761 |
| Test HHD Option-B (955 lineas) | WER | 0.3242 |

No hay comparaciones disponibles con MMLU, HumanEval, GSM8K ni otros benchmarks generales, al no ser un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de 5,3 millones de parametros, la huella de pesos es muy reducida (en torno a 21 MB en punto flotante de 32 bits); la VRAM real vendra dominada por el tamano del lote de imagenes y las activaciones intermedias, no por los pesos.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; GPU de datacenter como A100 o H100 resultan sobredimensionadas salvo para lotes muy grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 4090, RTX 3080, incluso integradas o CPU).
- Opciones de despliegue: inferencia via PyTorch o via PyLaia; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de OCR convolucional recurrente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No hay datos suficientes en la informacion proporcionada para comparar con alternativas concretas (parametros, contexto y metricas de modelos comparables no aparecen en la model card). Como referencia generica de la familia, podrian considerarse otros modelos CRNN/CTC como Kraken o lineas base de PyLaia, pero no se dispone de cifras comparables en esta ficha, por lo que la comparativa se deja como no disponible.

| Modelo | Parametros | Contexto | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-hhdonly-s42 | 5.329.926 | no disponible | 0.0761 | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas CRNN/CTC | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: entrenado sobre el corpus HHD y el split Option-B; el rendimiento puede degradarse en dominios, manos o estilos de escritura fuera de la distribucion de ese corpus.
- Riesgo de alucinacion: como todo OCR generativo con CTC, puede producir transcripciones plausibles pero incorrectas, especialmente con escritura degradada, solapamientos o ruido en la imagen.
- Limitaciones de contexto o idioma: no se declara cobertura de idiomas; la evaluacion se limita a 955 lineas de test del propio split, sin validacion externa.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial y exige compartir igual y atribucion, lo que restringe su uso en productos propietarios.
- Caveats de produccion: el repo ocupa 0,0 GB en el Hub, el numero de descargas y likes es 0 y no consta pipeline declarado; no dispone de cuantizaciones ni formatos de despliegue para servidores de alto rendimiento.
- La decodificacion evaluada es greedy con entrada preprocesada por estirado de contraste: emplear otra normalizacion puede alterar significativamente las metricas.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-s42
- Split de datos citado en la model card: `cyttic/hhd-optionb-split` (en Hugging Face, ruta no verificada en la informacion proporcionada)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
