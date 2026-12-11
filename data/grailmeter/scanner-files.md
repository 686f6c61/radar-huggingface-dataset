# Grailmeter/scanner-files

## Resumen

Grailmeter/scanner-files es un repositorio de artefactos de inferencia (no un modelo entrenado de forma nativa) publicado por Grailmeter para alimentar el escáner de cartas en el navegador de grailmeter.com. El paquete agrupa tres componentes: un modelo de visión DINOv2-small de Meta (licencia Apache 2.0), los modelos de reconocimiento de texto PP-OCR de PaddlePaddle (también Apache 2.0) y una biblioteca propia de imágenes de cartas junto con una base de hechos sobre dichas cartas.

El repositorio pesa aproximadamente 0,1 GB y se distribuye en formato ONNX, lo que permite ejecutar la inferencia en el dispositivo (on-phone) sin depender de servidores. El sitio referencia un commit fijo del repositorio, de modo que los artefactos cargados por la aplicación no cambian bajo sus pies.

Es relevante como ejemplo de empaquetado de modelos de terceros para una aplicación vertical de nicho (identificación de cartas coleccionables), pero no aporta pesos de un modelo de lenguaje ni una arquitectura propia. No se dispone de información sobre pipeline, idiomas soportados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-small (vision transformer) para imagen + PP-OCR (deteccion y reconocimiento de texto) + datos propios de cartas; no disponible el detalle de cada submodelo |
| Parametros totales | no disponible (DINOv2-small ronda los 22 M en su variante estandar, dato no confirmado en este repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (junto con ficheros de datos e imagenes propios) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: reutiliza DINOv2-small de Meta como extractor de características visuales (auto-supervisado, sin etiquetas, orientado a representaciones densas de imagen) y los modelos PP-OCR de PaddlePaddle para detección y reconocimiento de texto sobre la imagen capturada. A ello se suman una biblioteca de imágenes de cartas y una base de hechos mantenida por Grailmeter, que actúan como referencia para el emparejamiento.

No se documentan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si hubo ajuste fino, RLHF o DPO. La innovación práctica del paquete es la distribución en ONNX de modelos de terceros junto con datos propios para ejecución local en el dispositivo, con versionado por commit fijo.

## Capacidades

- Extracción de características visuales de imágenes de cartas mediante DINOv2-small.
- Detección y reconocimiento de texto sobre la imagen mediante PP-OCR.
- Emparejamiento de la carta capturada contra la biblioteca de imágenes y la base de hechos propia de Grailmeter.
- Ejecución en el dispositivo (on-phone) gracias al formato ONNX.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Escáner de cartas en el navegador: la aplicación carga los artefactos ONNX desde un commit fijo y ejecuta la identificación de la carta en el dispositivo, evitando enviar imágenes a un servidor.
- Identificación de cartas coleccionables: DINOv2-small extrae la representación visual y se compara contra la biblioteca de imágenes del repositorio para determinar qué carta es.
- Lectura de texto de la carta: PP-OCR extrae nombre, número o texto impreso para complementar o verificar la coincidencia visual.
- Enriquecimiento con datos: una vez identificada la carta, la base de hechos propia permite mostrar información asociada al usuario.
- Aplicaciones de catalogación offline: al ejecutarse en local, el paquete sirve para inventariar colecciones sin conexión.
- Prototipos de visión + OCR: el repositorio puede reutilizarse como punto de partida para pipelines de identificación visual con lectura de texto en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ejecutarse en ONNX sobre el dispositivo, el consumo depende del runtime y del hardware móvil.
- GPU recomendadas: no aplica un requisito de GPU de servidor; el diseño apunta a ejecución en el dispositivo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en el navegador o en la aplicación; no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Grailmeter/scanner-files | Paquete de artefactos (DINOv2-small + PP-OCR + datos) | no disponible | no aplica | Apache 2.0 | ONNX |
| DINOv2-small (Meta) | Vision transformer | ~22 M (variante estandar) | no aplica | Apache 2.0 | safetensors / otros |
| PP-OCR (PaddlePaddle) | Deteccion + reconocimiento de texto | no disponible | no aplica | Apache 2.0 | Paddle / ONNX |

No se dispone de datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; su utilidad se limita a visión, OCR y emparejamiento con datos propios.
- Los artefactos se cargan desde un commit fijo, por lo que no reciben actualizaciones automáticas; cualquier mejora exige cambiar la referencia.
- No se documentan sesgos, tasas de alucinación ni evaluación de precisión del emparejamiento.
- No se especifican idiomas soportados por el OCR ni cobertura de la base de hechos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes de terceros (DINOv2 y PP-OCR) y los términos de los datos propios de Grailmeter.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; su madurez y soporte no están contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/Grailmeter/scanner-files
- Sitio del proyecto: https://grailmeter.com
- DINOv2 (Meta): no disponible en la informacion proporcionada
- PP-OCR (PaddlePaddle): no disponible en la informacion proporcionada
