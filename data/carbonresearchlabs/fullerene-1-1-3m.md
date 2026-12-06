# CarbonResearchLabs/fullerene-1.1-3M

## Resumen

Fullerene 1.1 3M es un conjunto de modelos de OCR desarrollado por Carbon Research Labs para su motor Carbon-OCR, escrito en C++ y CUDA. No es un modelo generativo al uso, sino una coleccion de cuatro redes neuronales pequenas que cubren las etapas clasicas de un pipeline de lectura de documentos: orientacion de pagina, deteccion de lineas y figuras, reconocimiento de texto y orden de lectura con estructura de tablas. En total suman 2.774.014 parametros, lo que lo situa en un orden de magnitud muy por debajo de los modelos de vision-lenguaje que se usan hoy para tareas de document understanding.

La version 1.1 reentrena las mismas cuatro redes de fullerene-3M sobre una mezcla distinta de lineas y paginas renderizadas y reales, y anade dos modelos de lenguaje auxiliares que puntuan la salida del reconocedor: un modelo de caracteres de orden 7 con suavizado Kneser-Ney modificado interpolado y un pequeno transformer de caracteres. Un flag de Carbon-OCR permite elegir entre decodificacion voraz (sin modelo de lenguaje), n-gram, transformer o ambos. El modelo se distribuye con pesos en FP32, FP16 e INT8 para cada red.

La relevancia practica esta en su perfil de coste: lee 4,19 paginas por segundo en un solo nucleo de CPU y 114 paginas por segundo con 30 workers, con un rendimiento en olmOCR-Bench de 52,7 frente a 34,2 de Tesseract 5.5. Es una alternativa ligera y desplegable en CPU para digitalizacion masiva de documentos en alfabeto latino, cirilico y griego, sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de cuatro redes convolucionales especializadas (orientacion, deteccion, reconocimiento CTC y orden de lectura) mas dos modelos de lenguaje de caracteres opcionales |
| Parametros totales | 2.774.014 (338.669 orient + 442.564 det + 1.511.104 rec-latin + 481.677 order) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada por pagina (orient: 512x512; det: lado largo 1024; rec-latin: recorte de linea 32 x W) |
| Tipos de cuantizacion | FP32, FP16 e INT8 para cada red; los ficheros INT8 no superaron sus umbrales de validacion pero se distribuyen igualmente |
| Idiomas soportados | en, ru, el (alfabeto latino, cirilico y griego) |
| Licencia | carbon-ocr-openrail-ams (licencia propia basada en OpenRAIL, con restricciones de uso) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El sistema se compone de cuatro redes independientes que se ejecutan en cascada. `orient` (338.669 parametros) recibe una miniatura en escala de grises de 512x512 junto con un mapa de tinta y clasifica la orientacion en 13 clases: 12 bins de 30 grados mas una clase para CJK vertical. `det` (442.564 parametros) procesa la pagina completa en escala de grises con el lado largo a 1024 y dimensiones multiplos de 32, y emite cuatro mapas a stride 2: logit de banda central, distancia superior, distancia inferior y logit de figura. `rec-latin` (1.511.104 parametros) es un reconocedor CTC que toma recortes de linea de 32 x W (W multiplo de 8) con mapa de tinta y produce 800 puntuaciones de clase cada 4 pixeles, con la clase 0 reservada para el blank. `order` (481.677 parametros) trabaja sobre 16 caracteristicas por linea (geometria y senales de texto) y predice sucesor, misma-bloque, fila de tabla, columna y celda, ademas de 13 etiquetas de bloque.

El entrenamiento se realizo sobre una mezcla de lineas y paginas renderizadas y reales, distinta de la empleada en fullerene-3M. Los dos modelos de lenguaje no leen por si mismos: puntuan la salida de `rec-latin`. El primero es un modelo de caracteres de orden 7 con Kneser-Ney modificado interpolado, con 12,7 millones de n-gramas almacenados en un fichero compacto (etiqueta de 32 bits por slot y codebooks de 8 bits para los valores). El segundo es un transformer de caracteres de pequeno tamano. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Reconocimiento optico de texto sobre paginas escaneadas o renderizadas en alfabeto latino, cirilico y griego.
- Deteccion de orientacion de pagina con 13 clases (12 angulos de 30 grados mas CJK vertical).
- Deteccion de lineas de texto y de figuras dentro de la pagina.
- Reconocimiento de lineas mediante CTC con 800 clases por paso de 4 pixeles.
- Reconstruccion del orden de lectura y etiquetado de bloques (13 categorias).
- Deteccion de estructura de tablas: filas, columnas y celdas.
- Puntuacion de la salida mediante dos modelos de lenguaje de caracteres seleccionables por flag (ninguno, n-gram, transformer o ambos).
- Ejecucion en CPU con pesos INT8 por defecto y opcion de FP32 mediante `--precision fp32`.
- Exportacion a ONNX ademas de safetensors.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto libre: es un pipeline de vision especializado, no un modelo conversacional.

## Casos de uso

- Digitalizacion masiva de archivos administrativos: el modelo procesa paginas en CPU a 4,19 paginas por segundo por nucleo y 114 con 30 workers, lo que permite convertir lotes de decenas de miles de documentos sin depender de GPU.
- Extraccion de tablas de informes financieros: la red `order` predice filas, columnas y celdas, y el benchmark reporta un TEDS de 52,5 en las paginas inglesas de OmniDocBench, adecuado para poblar bases de datos a partir de estados contables escaneados.
- Procesamiento de documentos multilingues en circulo empresarial: al cubrir latin, cirilico y griego, sirve para digitalizar correspondencia y expedientes de paises de Europa del Este y Grecia con un unico pipeline.
- Integracion en sistemas de gestion documental on-premise: al ser C++ con pesos ONNX y safetensors, se puede embeber en servicios sin dependencias de frameworks de deep learning pesados, lo que simplifica el despliegue en entornos con restricciones de red.
- Preprocesado para pipelines de RAG: la salida estructurada (texto, orden de lectura, tablas) alimenta la fase de troceado e indexacion de documentos escaneados antes de pasarlos a un modelo de lenguaje mayor.
- Correccion de orientacion en escaneos por lotes: la red `orient` clasifica la rotacion en bins de 30 grados, util para normalizar alimentaciones de escaneres de produccion con paginas giradas.
- Digitalizacion de formularios y documentos con cabeceras y pies de pagina: el benchmark reporta un 83,2 por ciento de tests de cabeceras y pies superados en olmOCR-Bench, lo que ayuda a separar metadatos del cuerpo del texto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), con el modelo de lenguaje n-gram y la precision por defecto de Carbon-OCR (INT8 en CPU para orient, det y rec-latin; FP32 para order), leidos con Carbon-OCR desde el 28 de noviembre de 2026.

| Benchmark | Metrica | fullerene-1.1-3M | Tesseract 5.5 |
|---|---|---|---|
| OmniParseBench 1.8 (2.937 paginas) | Headline (media de texto, tablas y layout) | 63,7 | no ejecutado |
| OmniParseBench 1.8 | Tests de texto superados (%) | 40,8 | no ejecutado |
| OmniParseBench 1.8 | Tests de tabla superados (%) | 63,0 | no ejecutado |
| OmniParseBench 1.8 | Tests de layout superados (%) | 87,4 | no ejecutado |
| olmOCR-Bench (1.403 PDF como imagenes) | Headline (%) | 52,7 ± 0,9 | 34,2 ± 1,0 |
| olmOCR-Bench | Tests de tabla superados (%) | 57,0 | no disponible |
| olmOCR-Bench | Tests de cabeceras y pies superados (%) | 83,2 | no disponible |
| OmniDocBench (755 paginas en ingles) | Distancia de edicion de texto (menor es mejor) | 0,147 | 0,129 |
| OmniDocBench | TEDS de tablas | 52,5 | no soportado |
| OmniDocBench | Distancia de edicion del orden de lectura (menor es mejor) | 0,272 | no disponible |

Rendimiento medido en un nucleo de AMD Ryzen Threadripper 3970X: 4,19 paginas por segundo en modo voraz y 3,95 con n-gram; con 30 workers, 114,0 y 105,1 respectivamente. El autor no cronometro Tesseract en esa maquina, por lo que no se ofrece ratio de velocidad frente a el.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo por defecto, que corre en CPU; con 2,77 millones de parametros, la huella en memoria es de unos pocos megabytes en FP32 y aun menor en INT8.
- GPU recomendadas: no se especifican en la informacion disponible; el motor Carbon-OCR esta escrito en C++ y CUDA, por lo que puede acelerarse en GPU, pero la model card no detalla que tarjetas se han validado.
- Cabe en cualquier GPU consumer: el tamano del conjunto de pesos (repo de 1,3 GB, que incluye todas las precisiones y los modelos de lenguaje) es trivial para cualquier GPU moderna, e incluso para CPU sin aceleracion.
- Opciones de despliegue: Carbon-OCR (motor propio en C++/CUDA), pesos en ONNX y safetensors; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 4,19 paginas por segundo en un nucleo de Ryzen Threadripper 3970X en modo voraz y 3,95 con n-gram; 114,0 y 105,1 paginas por segundo con 30 workers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fullerene-1.1-3M | 2,77 M | Pagina completa, recortes de linea 32 x W | olmOCR-Bench 52,7; TEDS 52,5; OmniDocBench texto 0,147 | carbon-ocr-openrail-ams | Hugging Face, ONNX y safetensors |
| Tesseract 5.5 | No disponible (motor clasico, no neuronal extremo a extremo) | Imagen de pagina | olmOCR-Bench 34,2; OmniDocBench texto 0,129; sin TEDS | Apache 2.0 | Ampliamente distribuido |
| fullerene-3M | 2,77 M (mismas cuatro redes, entrenamiento anterior) | Igual que 1.1 | No disponible en esta ficha | carbon-ocr-openrail-ams | Hugging Face |

La comparacion con Tesseract muestra un intercambio claro: fullerene-1.1-3M gana en olmOCR-Bench y es el unico que produce estructura de tablas (TEDS 52,5), mientras que Tesseract obtiene mejor distancia de edicion en texto plano de OmniDocBench (0,129 frente a 0,147). No se dispone de datos de benchmarks de fullerene-3M en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados; no han pasado una evaluacion independiente.
- Los ficheros INT8 no superaron sus umbrales de validacion internos y se distribuyen igualmente; la precision por defecto en CPU los usa, lo que puede degradar la calidad frente a FP32.
- Cobertura limitada a alfabeto latino, cirilico y griego; no soporta CJK, arabe, hebreo ni otras escrituras mas alla de la clase de orientacion vertical CJK.
- No es un modelo generativo: no responde preguntas, no resume ni razona sobre el contenido; solo transcribe y estructura.
- Rendimiento inferior a Tesseract en texto plano de OmniDocBench (0,147 frente a 0,129), por lo que en documentos puramente textuales sin tablas puede no ser la mejor opcion.
- Licencia carbon-ocr-openrail-ams de tipo OpenRAIL con restricciones de uso; es necesario revisar el fichero LICENSE-WEIGHTS.md antes de un despliegue comercial.
- Riesgo de alucinacion bajo en el sentido generativo, pero el modelo de lenguaje n-gram puede introducir sustituciones de caracteres plausibles en textos ruidosos; conviene comparar modos con y sin modelo de lenguaje.
- La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar sesgos de dominio (por ejemplo, hacia cierto tipo de maquetacion o calidad de escaneo).
- Sin datos publicados sobre latencia en GPU ni sobre GPU validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarbonResearchLabs/fullerene-1.1-3M
- Licencia de pesos: https://huggingface.co/CarbonResearchLabs/fullerene-1.1-3M/blob/main/LICENSE-WEIGHTS.md
- Repositorio Carbon-OCR: https://github.com/CarbonResearchLabs/Carbon-OCR
- Modelo predecesor fullerene-3M: https://huggingface.co/CarbonResearchLabs/fullerene-3M
- Dataset OmniParseBench: https://huggingface.co/datasets/datalab-to/omni_parse_bench
- Dataset olmOCR-Bench: https://huggingface.co/datasets/allenai/olmOCR-bench
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
