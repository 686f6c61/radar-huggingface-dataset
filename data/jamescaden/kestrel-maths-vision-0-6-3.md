# jamescaden/Kestrel-Maths-Vision-0.6.3

## Resumen

Kestrel Maths Vision 0.6.3 es un paquete de inferencia local para reconocimiento de matematicas manuscritas y resolucion de problemas visuales, desarrollado por el autor independiente DudZ (jamescaden) sobre el modelo base LiquidAI/LFM3-VL-2B. No es un modelo entrenado desde cero: es un release derivado y empaquetado que combina pesos cuantizados del VLM de LiquidAI con una aplicacion de escritorio para Windows x64, un runtime nativo y una capa de seleccion automatica de "reader" segun la imagen y la pregunta del usuario.

El problema que resuelve es concreto: transcribir y leer lineas matematicas manuscritas, formulas complejas, diagramas de geometria y fotografias de cuadernos o pizarras en un entorno local sin depender de APIs en la nube. El paquete ocupa 1,244 GB de archivos de modelo (unos 1,30 GB de descarga completa sin contar dependencias de Python ni bibliotecas CUDA) y esta pensado para ejecutarse con CUDA en GPUs NVIDIA, con pruebas realizadas en una RTX 5090 de 32 GB.

Es relevante ahora porque demuestra un patron de distribucion distinto al habitual en Hugging Face: un bundle firmado, con verificacion de integridad, runtime empaquetado y evaluacion reproducible sobre conjuntos propios de worksheets manuscritas, en lugar de una model card con benchmarks estandar. Su alcance es limitado (solo ingles, solo Windows x64, licencia no estandar) y debe evaluarse como herramienta de nicho, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de LiquidAI/LFM3-VL-2B; el paquete declara 25 capas cargadas en GPU) |
| Parametros totales | No disponible (el autor advierte explicitamente que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos cuantizados derivados de LiquidAI/LFM3-VL-2B-GGUF; el formato concreto de cuantizacion no se detalla) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm-open-license-v1-and-component-terms (licencia "other" con terminos de componentes adicionales en NOTICE.txt) |
| Formato de pesos | GGUF (base LiquidAI/LFM3-VL-2B-GGUF); runtime nativo empaquetado basado en llama.cpp |
| Tamano del repositorio | 1,3 GB (127 archivos; 1,244 GB de archivos de modelo) |
| Pipeline | image-text-to-text |
| Libreria | dudz-kestrel |
| Modelo base | LiquidAI/LFM3-VL-2B y LiquidAI/LFM3-VL-2B-GGUF |
| Plataforma objetivo | Windows x64, CPython 3.13 con Tk, CUDA 13.5, runtime VC++ x64 |
| Inferencia | No disponible como API estandar (inference: false en la model card); se ejecuta mediante launcher propio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LiquidAI/LFM3-VL-2B, un modelo de vision-lenguaje de la familia LFM3 de LiquidAI, del que este paquete toma los pesos cuantizados en GGUF. La model card no documenta la arquitectura interna (tipo de backbone, mecanismo de atencion, numero de capas del modelo base) ni el proceso de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otra etapa de alineamiento. Lo unico verificable es que el runtime carga 25 capas en la GPU durante las pruebas del autor.

La innovacion tecnica del release no esta en el modelo sino en el envoltorio: un sistema de seleccion automatica de "reader" que elige el modo de lectura segun la imagen y la pregunta, una capa de deteccion de cajas (boxes) para hojas de ejercicios enmarcadas que se leen en orden, y un pipeline de firma y verificacion de integridad de los 127 archivos del repositorio. El autor declara que la firma del proyecto se verifica contra una clave autoemitida y que es independiente de los escaneos de seguridad de la plataforma. No se documenta decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia mas alla del uso de llama.cpp con CUDA.

## Capacidades

- Reconocimiento de texto manuscrito matematico: transcripcion exacta de lineas cortas y formulas complejas a partir de fotografias o capturas de pantalla.
- Lectura de diagramas de geometria y figuras dibujadas a mano.
- Respuesta a preguntas tipo problema de palabras (word problems) a partir de una imagen, con o sin texto tecleado por el usuario.
- Procesamiento de hojas de ejercicios con cajas detectadas, leidas en orden.
- Seleccion automatica de lector (modo "Auto") segun la imagen y la pregunta, con trazabilidad de que lector se ejecuto.
- Sugerencia de respuesta verificable por el usuario junto a la transcripcion.
- Entrada multimodal image-text-to-text (imagen mas texto).
- Capacidad de resolucion de expresiones: el autor la distingue explicitamente de la transcripcion exacta y la trata como una habilidad separada.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento extendido.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Digitalizacion de cuadernos de matematicas: el usuario fotografia una pagina manuscrita y el modelo transcribe las lineas en orden, con una tasa medida de 2.302 de 2.380 lineas exactas (96,72%) en el conjunto de prueba del autor. Es adecuado porque el pipeline esta optimizado para lineas cortas manuscritas y no requiere conexion a red.
- Correccion de hojas de ejercicios enmarcadas: la deteccion de cajas permite leer cada recuadro en secuencia y devolver valores por casilla (en la prueba del autor, dos cajas devolvieron 12 y 3). Util en flujos de evaluacion de deberes.
- Asistencia a estudiantes con problemas de palabras: el modelo acepta una foto del enunciado sin texto tecleado y sugiere una respuesta; en el conjunto de prueba de 64 preguntas de camara sin texto obtuvo 19 aciertos, por lo que sirve como apoyo, no como sustituto de un tutor.
- Lectura de formulas complejas en investigacion o docencia: sobre un conjunto reservado de formulas complejas obtuvo 187 de 320 transcripciones exactas, con un tiempo medio de 146,3 ms por elemento, lo que permite procesar lotes de formulas en local.
- Extraccion de geometria desde diagramas: sobre un conjunto de diagramas dificiles con pregunta tecleada obtuvo 52 de 120 aciertos, con 7,46 s de media; es util como preprocesado para pipelines que necesiten convertir figuras en descripciones textuales.
- Procesamiento offline en entornos con requisitos de privacidad: al ejecutarse con llama.cpp y CUDA en local, las imagenes de cuadernos o examenes no salen de la maquina, lo que encaja en centros educativos o entornos con datos sensibles.
- Evaluacion reproducible de un pipeline de OCR matematico: el repositorio incluye BENCHMARKS.md, evaluation.json y private-check.json, lo que permite auditar el comportamiento antes de integrarlo en un flujo mayor.

## Benchmarks y rendimiento

Los datos disponibles son pruebas locales del autor, no benchmarks estandar (no hay MMLU, HumanEval ni GSM8K). Se presentan tal cual, comparando 0.6.1 Auto con 0.6.3 Auto:

| Prueba local | 0.6.1 Auto | 0.6.3 Auto | Tiempo medio 0.6.3 |
|---|---:|---:|---:|
| Lineas manuscritas cortas en 100 paginas adicionales | 2.269 / 2.380 | 2.302 / 2.380 | 29,6 ms |
| Formulas complejas en conjunto reservado | 182 / 320 | 187 / 320 | 146,3 ms |
| Cadenas de formula no vistas en la coleccion local | 43 / 125 | 47 / 125 | 137,8 ms |
| Conjunto de diagramas anterior (replay) | 102 / 115 | 102 / 115 | 5,88 s |
| Diagramas dificiles con pregunta tecleada (replay) | 52 / 120 | 52 / 120 | 7,46 s |
| Preguntas de camara completas sin texto tecleado (replay) | 19 / 64 | 19 / 64 | 9,51 s |

Datos adicionales declarados: el tiempo total de lectura bajo de 88,26 s a 70,53 s (reduccion del 20,1%) en las 100 hojas adicionales; en la prueba de descarga privada, 64 de 64 imagenes en ocho grupos produjeron el mismo lector y la misma respuesta que la compilacion local; la aplicacion cargo 25 de 25 capas en la RTX 5090 y paso 9 de 9 comprobaciones de worksheet. El autor advierte que la transcripcion exacta mide fidelidad de copia de simbolos, no capacidad de resolver, y que estos resultados no establecen una clasificacion mundial.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor indica que no ha establecido la VRAM minima y que su GPU de prueba tenia 32 GB (NVIDIA GeForce RTX 5090).
- GPU recomendadas: solo hay evidencia empirica con RTX 5090; no se han probado otras GPU con este release.
- Cabe en GPU de consumo: si, al menos en RTX 5090; no hay datos para modelos inferiores.
- Espacio en disco: al menos 5 GB libres para descarga y setup, mas dependencias de Python y bibliotecas CUDA (el archivo CUDA fijado que se descarga aparte pesa 426 MB).
- Sistema operativo: Windows x64 con CPython 3.13 y Tk, runtime VC++ x64 y driver NVIDIA compatible con CUDA 13.5. Linux, Windows ARM, DGX Spark y macOS estan sin probar y requieren otro runtime.
- Despliegue: launcher propio (`launcher.py` con `--setup`, `--smoke`, `--verify`); el runtime nativo empaquetado usa llama.cpp con CUDA. No se documenta soporte de vLLM, TGI, Ollama ni servidor HTTP.
- Latencia y throughput: tiempos medios por elemento en las pruebas del autor (29,6 ms para lineas cortas, 146,3 ms para formulas complejas, 5,88-9,51 s para diagramas y preguntas de camara). No hay cifras de throughput agregado.
- Prueba de humo: el smoke test incluido usa un problema de palabras empaquetado y debe devolver 29.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Como referencia estructural, el propio autor menciona una edicion anterior, Kestrel Maths Vision 0.3 basada en Qwen, con pesos y runtime distintos y disponible por separado; no se ofrecen datos de rendimiento de esa edicion en esta ficha. El modelo base LiquidAI/LFM3-VL-2B y su variante GGUF son las unicas alternativas directamente identificables, pero no se dispone de sus resultados en las mismas pruebas.

| Modelo | Parametros | Contexto | Rendimiento en las pruebas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel Maths Vision 0.6.3 | no disponible | no disponible | 2.302/2.380 lineas; 187/320 formulas | lfm-open-license-v1-and-component-terms | Bundle Windows x64 |
| Kestrel Maths Vision 0.3 (Qwen) | no disponible | no disponible | no disponible | no disponible | Repositorio separado |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| LiquidAI/LFM3-VL-2B-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue declarado, lo que excluye su uso en castellano sin evaluacion previa.
- Solo Windows x64: Linux, macOS, Windows ARM y DGX Spark estan sin probar y requieren un runtime distinto.
- VRAM minima desconocida: el autor no la ha establecido; la unica GPU validada es una RTX 5090 de 32 GB.
- Riesgo de alucinacion y error de transcripcion: la tasa de lineas exactas es del 96,72%, lo que implica que aproximadamente 1 de cada 30 lineas manuscritas puede contener errores; en formulas complejas el acierto baja a 187/320 (58,4%).
- Resolucion debil en preguntas de camara sin texto: 19 de 64 aciertos, insuficiente para uso autonomo en ese escenario.
- La transcripcion exacta no equivale a resolucion correcta: el autor separa explicitamente ambas habilidades.
- Licencia no estandar: "lfm-open-license-v1-and-component-terms" con terminos de componentes en NOTICE.txt; es obligatorio revisarlos antes de cualquier uso comercial.
- Firma de integridad autoemitida: el proyecto verifica contra una clave propia, lo que no sustituye a un escaneo de seguridad de plataforma.
- Parametros y contexto no verificados: el propio autor advierte que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Descargas y likes nulos en el momento de la consulta: no hay evidencia de adopcion comunitaria ni de mantenimiento a largo plazo.
- El paquete requiere descargar un archivo CUDA de 426 MB desde GitHub durante el setup, lo que introduce una dependencia externa en el proceso de instalacion.
- No se documenta soporte de tool calling, agentes ni integracion como servidor, lo que limita su uso en pipelines automatizados mas alla del launcher incluido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jamescaden/Kestrel-Maths-Vision-0.6.3
- Terminos de licencia y componentes (NOTICE.txt): https://huggingface.co/jamescaden/Kestrel-Maths-Vision-0.6.3/blob/main/NOTICE.txt
- Metodologia de benchmarks (BENCHMARKS.md): https://huggingface.co/jamescaden/Kestrel-Maths-Vision-0.6.3/blob/main/BENCHMARKS.md
- Resultados registrados (evaluation.json): https://huggingface.co/jamescaden/Kestrel-Maths-Vision-0.6.3/blob/main/results/evaluation.json
- Registro de la prueba de descarga privada (private-check.json): https://huggingface.co/jamescaden/Kestrel-Maths-Vision-0.6.3/blob/main/results/private-check.json
- Guia de la aplicacion (Guide.html): https://huggingface.co/jamescaden/Kestrel-Maths-Vision-0.6.3/blob/main/Guide.html
- Edicion anterior basada en Qwen: https://huggingface.co/jamescaden/Kestrel-Maths-Vision
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo base en GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Archivo CUDA fijado (llama.cpp b13007): https://github.com/ggml-org/llama.cpp/releases/download/b13007/cudart-llama-bin-win-cuda-13.5-x64.zip
