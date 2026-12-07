# kaopanboonyuen/KaoOCR-General-1.0c

## Resumen

KaoOCR-General-1.0c es un motor de reconocimiento optico de caracteres (OCR) para tailandes e ingles desarrollado por GSB AI Lab, el laboratorio de inteligencia artificial del Government Savings Bank de Tailandia. Se trata de la tercera iteracion de la rama "General" de la familia KaoOCR, una linea de modelos ligeros disenados especificamente para ejecutarse en CPU sin necesidad de GPU ni de infraestructura de serving compleja. El modelo es un fine-tune de KaoOCR-General-1.0a, que a su vez parte de un reconocedor CTC preentrenado.

La propuesta de valor del modelo es su extrema ligereza: el reconocedor CTC tiene aproximadamente 0,6 millones de parametros y se distribuye en formato ONNX para ejecutarse con ONNX Runtime sobre el proveedor de ejecucion de CPU. El pipeline completo detecta lineas de texto en una pagina escaneada o fotografiada, recorta cada linea, la reconoce y devuelve el texto en orden de lectura, gestionando orientacion y correccion de inclinacion.

Es relevante para desarrolladores que necesitan OCR de tailandes en entornos con recursos limitados, como aplicaciones de escritorio, dispositivos embebidos o servicios sin aceleracion hardware. La version 1.0c obtiene la mejor puntuacion de la rama General hasta la fecha en el benchmark propio ThaiOCRBench, con un 39,8 en NLS (normalised edit similarity), superando en 2,5 puntos a la referencia OpenThai2.1-OCR-Text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC de lineas sobre pipeline de deteccion de texto (detector + recogniser CTC + orden de lectura) |
| Parametros totales | Aproximadamente 0,6 M en el reconocedor CTC (total del pipeline no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo OCR por lineas, no generativo) |
| Tipos de cuantizacion | No disponible (distribucion en ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (runtime ONNX Runtime, CPUExecutionProvider) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline clasico de OCR en dos etapas: un detector de texto localiza las lineas en la pagina, cada recorte se procesa con un reconocedor CTC de aproximadamente 0,6 millones de parametros y finalmente se reordena la salida en orden de lectura. El reconocedor CTC parte de un modelo ONNX preentrenado (referenciado en los agradecimientos de la model card) y la rama General se ha afinado sucesivamente: 1.0a es un modelo afinado para escritura manuscrita con mezcla de pesos mediante WiSE-FT; 1.0b y 1.0c se obtienen cada uno por fine-tune directo desde los pesos de 1.0a, no de forma encadenada.

La version 1.0c mantiene sin cambios el paquete `runtime/` y los ficheros de licencia respecto a sus predecesores. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, algo esperable en un modelo discriminativo de OCR y no generativo. La innovacion principal es el diseno CPU-first: el modelo renuncia a la generacion autoregresiva y al soporte de tablas o Markdown para mantener un coste computacional minimo.

## Capacidades

- Reconocimiento de texto impreso y manuscrito en tailandes e ingles.
- Deteccion automatica de lineas de texto con gestion de orientacion y correccion de inclinacion (deskew).
- Devolucion del texto en orden de lectura, en texto plano o como JSON con lineas y cajas delimitadoras.
- Entrada flexible: ruta de fichero, bytes, array de NumPy o imagen PIL.
- Procesamiento por lotes de carpetas completas con salida a ficheros de texto.
- Ejecucion en CPU pura mediante ONNX Runtime, sin GPU ni stack de serving.
- Paralelizacion recomendada mediante multiples procesos con un hilo cada uno.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de Markdown (es un OCR, no un LLM generativo).

## Casos de uso

- Digitalizacion de documentos bancarios en oficinas: el modelo puede procesar escaneos de formularios y extractos en tailandes sobre el hardware de sobremesa existente, sin necesidad de GPU, integrandose en el flujo interno del banco.
- Extraccion de texto en aplicaciones de escritorio: al distribuirse como ONNX de ~0,6 M de parametros, puede empaquetarse dentro de una aplicacion nativa que corra en portatiles de oficina sin aceleracion hardware.
- Procesamiento por lotes de archivos historicos: el script de inferencia acepta una carpeta completa y genera un fichero `.txt` por pagina, lo que facilita la conversion masiva de digitalizaciones con multiples procesos en paralelo.
- Lectura de notas manuscritas: aunque la escritura manual sigue siendo mas dificil que la impresa para un modelo tan pequeno, la rama General esta afinada especificamente para caligrafia, lo que la hace util para digitalizar formularios rellenados a mano.
- Servicios de OCR en dispositivos embebidos o edge: el runtime CPU-only permite desplegar el modelo en entornos sin GPU, como terminales de autoservicio o quioscos de atencion al cliente.
- Pipeline de preprocesamiento para modelos mayores: la salida JSON con lineas y cajas puede alimentar etapas posteriores (clasificacion, extraccion de entidades) en un sistema documental mas amplio.
- Indexacion de archivos para busqueda: la extraccion de texto plano en orden de lectura permite alimentar un motor de busqueda o un sistema de recuperacion sobre documentos tailandeses.

## Benchmarks y rendimiento

Resultados en ThaiOCRBench (puntuacion 0-100, mayor es mejor; NLS = 1 - distancia de edicion normalizada). Datos de la ejecucion propia del autor, no de un leaderboard oficial.

| Modelo | OCR (NLS) | vs referencia |
|---|---:|---:|
| KaoOCR-General-1.0a | 39,2 | +1,9 |
| KaoOCR-General-1.0b | 38,8 | +1,5 |
| **KaoOCR-General-1.0c** | **39,8** | **+2,5** |
| OpenThai2.1-OCR-Text (referencia) | 37,3 | n/a |

La version 1.0c mejora en 0,6 puntos a 1.0a y en 1,0 puntos a 1.0b. Las tareas de parsing (tablas, Markdown) aparecen como no aplicables porque la rama General es solo OCR y no genera Markdown; para ello el autor remite a KaoOCR-Ledger. No se han publicado resultados de latencia ni throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime con `CPUExecutionProvider`.
- GPU recomendadas: ninguna necesaria. La rama General es CPU-only; para GPU y Markdown el autor remite a la rama Ledger.
- Cabe en cualquier CPU de proposito general: con ~0,6 M de parametros en el reconocedor, el consumo de memoria es minimo (el tamano del repo es de 0,0 GB).
- Opciones de despliegue: ONNX Runtime (via el paquete `runtime/` incluido en el repo), con scripts `inference.py` para ficheros individuales, carpetas y salida JSON. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, logicamente por no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda, para lotes, usar N procesos con 1 hilo cada uno en lugar de 1 proceso con N hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Entorno | OCR (NLS) | Licencia |
|---|---|---:|---|---:|---|
| **KaoOCR-General-1.0c** | ~0,6 M (recogniser) | th, en | CPU (ONNX) | 39,8 | Apache-2.0 |
| KaoOCR-General-1.0a | ~0,6 M (recogniser) | th, en | CPU (ONNX) | 39,2 | Apache-2.0 |
| KaoOCR-General-1.0b | ~0,6 M (recogniser) | th, en | CPU (ONNX) | 38,8 | Apache-2.0 |
| OpenThai2.1-OCR-Text | no disponible | th (principalmente) | no disponible | 37,3 | no disponible |

La comparativa se limita a los modelos de la propia familia y a la referencia citada por el autor en ThaiOCRBench, ya que no se dispone de datos de otros OCR tailandeses en la informacion proporcionada. La rama Ledger (KaoOCR-Ledger-1.0c) es la alternativa del mismo autor para escenarios con GPU que requieran Markdown y tablas.

## Limitaciones y advertencias

- Solo OCR: no procesa tablas ni genera Markdown; para esos casos hay que usar la rama Ledger.
- La escritura manuscrita sigue siendo mucho mas dificil que la impresa para un modelo de este tamano, pese al ajuste especifico de la rama General.
- Si el detector falla y no localiza una linea, el reconocedor nunca la ve; los errores de deteccion se propagan directamente a la salida.
- La puntuacion de 39,8 en NLS procede de una ejecucion propia del autor con sus propios scorers, no de un leaderboard oficial; el propio autor recomienda probar sobre documentos propios.
- Cobertura linguistica limitada a tailandes e ingles; no se documenta soporte de otros idiomas.
- Es una version experimental de laboratorio (el autor la etiqueta como tal en la model card), lo que desaconseja asumir estabilidad de API o de resultados en produccion sin validacion previa.
- Licencia Apache-2.0, que permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repo por las condiciones del modelo upstream del que desciende.
- No se documentan sesgos especificos, pero al ser un OCR entrenado sobre documentos bancarios tailandeses, el rendimiento puede degradarse en dominios visualmente distintos (fuentes, ruido, baja resolucion).
- Riesgo de alucinacion bajo en el sentido generativo, pero el reconocedor CTC puede producir sustituciones de caracteres en textos ambiguos o de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaopanboonyuen/KaoOCR-General-1.0c
- Modelo base (1.0a): https://huggingface.co/kaopanboonyuen/KaoOCR-General-1.0a
- Version anterior de la rama General (1.0b): https://huggingface.co/kaopanboonyuen/KaoOCR-General-1.0b
- Rama Ledger 1.0c (Markdown, GPU): https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0c
- Rama Ledger 1.0a: https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0a
- Rama Ledger 1.0b: https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0b
