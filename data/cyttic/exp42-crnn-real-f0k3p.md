# cyttic/exp42-crnn-real-f0k3p

## Resumen

exp42-crnn-real-f0k3p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) publicado por el usuario cyttic en Hugging Face bajo licencia MIT. Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, entrenado desde cero sobre líneas de texto de manuscritos hebreos del corpus Pinkas. El modelo forma parte de una serie de experimentos (exp42) orientada a la transcripción automática de documentos históricos manuscritos.

El modelo es deliberadamente pequeño: 5.329.926 parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPU de gama baja. Su cometido no es la generación de lenguaje, sino la transcripción línea a línea de escritura manuscrita, un problema clásico de visión por computador aplicada a documentos.

La relevancia de esta ficha es acotada: se trata de un checkpoint experimental con cero descargas y cero likes, sin pipeline declarado ni idiomas especificados, y con métricas de calidad todavía modestas (CER 0,3699 y WER 0,8361 en el conjunto de desarrollo). No obstante, documenta un flujo reproducible de fine-tuning de un lector CTC sobre datos reales del dataset Pinkas, lo que lo hace útil como referencia metodológica más que como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento en escritura manuscrita hebrea, segun el corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con salida CTC, la arquitectura canonica para reconocimiento de texto en imagen: un extractor convolucional que procesa la imagen de la linea, una capa recurrente que modela la secuencia temporal y una cabeza de clasificacion por caracteres decodificada mediante CTC (Connectionist Temporal Classification), que evita la necesidad de alineaciones caracter a caracter. Segun la model card, el entrenamiento se realizo "from scratch" con semilla 42 y sin aumento de datos en tiempo de entrenamiento.

El conjunto de entrenamiento consiste en 108 lineas reales del corpus Pinkas distribuidas en 3 paginas de adaptacion, con validacion cruzada de rotacion (A1 rotation fold 0) y paginas retenidas explicitamente listadas (Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1). El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El volumen de datos es muy reducido, lo que explica las metricas modestas y sugiere que el checkpoint es un experimento de viabilidad mas que un modelo final.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea sobre imagenes de documentos historicos.
- Decodificacion CTC con estrategia greedy (la reportada en la model card).
- Entrenamiento y evaluacion sobre el corpus Pinkas de manuscritos hebreos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision general, audio ni generacion de lenguaje.
- Capacidades multilingues: no documentadas; el entrenamiento se limita a la escritura del corpus Pinkas.

## Casos de uso

- Transcripcion asistida de manuscritos historicos: el modelo puede procesar lineas segmentadas de documentos del estilo Pinkas y generar una transcripcion preliminar que un paleografo revisa y corrige, reduciendo el coste de transcripcion manual.
- Investigacion en HTR (Handwritten Text Recognition): sirve como linea base reproducible para comparar arquitecturas CRNN y estrategias de aumento de datos sobre el corpus Pinkas.
- Prototipado de pipelines de digitalizacion de archivos: al tener solo 5,3 M de parametros, puede integrarse en un servicio de bajo coste que preprocese lotes de imagenes y marque las lineas con baja confianza para revision humana.
- Docencia y experimentacion: su tamano reducido permite entrenarlo y evaluarlo en una unica GPU consumer o incluso en CPU, lo que lo hace util en cursos de vision por computador aplicada a documentos.
- Generacion de datos sinteticos de entrenamiento: las predicciones del modelo sobre paginas retenidas pueden emplearse para estudiar errores tipicos (sustituciones, omisiones) y disenar aumentos de datos especificos.
- Evaluacion de tecnicas de preprocesado: la model card menciona "contrast-stretched" en el conjunto de desarrollo, por lo que el modelo puede usarse para medir el impacto de distintas normalizaciones de imagen en la tasa de error.
- Benchmark interno de decodificacion CTC: permite comparar decodificacion greedy frente a busqueda por haz o correccion con modelo de lenguaje en un entorno controlado.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3699 |
| WER (Word Error Rate) | 0,8361 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |
| Decodificacion | Greedy |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 M de parametros; en la practica, el cuello de botella es la memoria de las activaciones de las imagenes de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo de vision con pesos safetensors y sin pipeline declarado, requiere un script de inferencia propio (PyTorch); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-f0k3p | 5,3 M | no aplica | 0,3699 (dev) | MIT | Hugging Face |
| Otros lectores CRNN-CTC para HTR | no disponible | no aplica | no disponible | variable | no disponible |
| Modelos transformer para HTR (p. ej. TrOCR) | cientos de millones | no disponible | no disponible | variable | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; la comparativa anterior solo indica categorias, no resultados medidos.

## Limitaciones y advertencias

- Metricas de calidad modestas: CER de 0,3699 y WER de 0,8361 sobre el conjunto de desarrollo implican que aproximadamente un tercio de los caracteres se transcriben mal; no es apto para transcripcion sin revision humana.
- Entrenamiento con solo 108 lineas de 3 paginas: alto riesgo de sobreajuste y baja generalizacion a otros manuscritos, estilos o dominios.
- Sesgos conocidos: no documentados; el corpus Pinkas esta limitado a un tipo de escritura historica concreta, por lo que el modelo probablemente fallara en otras grafias.
- Riesgo de alucinacion: en el contexto de OCR, el equivalente son sustituciones y omisiones de caracteres; con decodificacion greedy y sin modelo de lenguaje, la salida puede contener secuencias plausibles pero incorrectas.
- Limitaciones de contexto e idioma: no hay idiomas declarados; no debe asumirse soporte multilingue.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento (Pinkas, CC-BY-4.0) imponen obligaciones de atribucion que conviene verificar antes de redistribuir derivados.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni documentacion de inferencia; requiere trabajo de integracion y validacion propios.
- El tamano del repo figura como 0,0 GB, lo que sugiere que los pesos pueden estar en un formato de almacenamiento eficiente o que el repo es minimo; conviene verificar la integridad de los ficheros antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k3p
- Dataset Pinkas (Zenodo, 2019): https://zenodo.org/records/3235751 (referencia citada en la model card como "The Pinkas Dataset", Rabaev, Kurar Barakat, El-Sana)
