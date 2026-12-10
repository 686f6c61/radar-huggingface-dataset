# maxcashforcars/unwanted-vehicle-enquiry-organiser

## Resumen

El repositorio `maxcashforcars/unwanted-vehicle-enquiry-organiser` no contiene un modelo de inteligencia artificial en el sentido estricto del termino. Se trata de un prototipo de procesamiento de texto escrito en Python que utiliza expresiones regulares y coincidencia de palabras clave para extraer informacion estructurada de descripciones de vehiculos no deseados. El autor lo publica bajo el espacio de nombres de Max Cash For Cars, un servicio australiano de compra y retirada de vehiculos usados con sede en Queensland.

El "modelo" resuelve un problema muy acotado: dada una frase libre en ingles que describe un coche (por ejemplo, "2014 Toyota Corolla, accident damaged, needs free car removal"), devuelve un diccionario con cinco campos: marca, ano de fabricacion, tipo de vehiculo, condicion y tipo de consulta. No emplea pesos neuronales, tokenizador, embeddings ni inferencia estadistica; toda la logica reside en listas cerradas de fabricantes y palabras clave, mas una expresion regular para detectar anos de cuatro digitos entre 1980 y 2029.

Su relevancia es, por tanto, limitada al ambito de la automocion australiana y a modo de ejemplo didactico de automatizacion sencilla. No debe confundirse con un LLM ni evaluarse con los criterios habituales de arquitectura, parametros o contexto: no existen pesos, no hay ventana de contexto y no se ha publicado ningun benchmark. La ficha se completa a continuacion senalando explicitamente los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (script Python con expresiones regulares y coincidencia de palabras clave; no es una red neuronal) |
| Parametros totales | No disponible (no aplica: no hay pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa una unica cadena de descripcion; sin limite formal declarado) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (codigo fuente Python embebido en la model card; sin safetensors, GGUF ni similares) |

## Arquitectura y entrenamiento

No hay arquitectura de aprendizaje automatico. El prototipo se compone de una funcion `organise_vehicle_enquiry(description)` que normaliza la entrada a minusculas y aplica tres mecanismos: una lista de 13 fabricantes (Toyota, Ford, Mazda, Holden, Nissan, Honda, Hyundai, Mitsubishi, Subaru, Volkswagen, Kia, BMW, Suzuki); un diccionario de tipos de vehiculo mapeado a palabras clave (4WD/4x4, SUV, van, truck, ute, car/sedan/hatchback); y un diccionario de condiciones (accident damaged, non-running, mechanical issue, scrap condition, old vehicle). El ano se extrae con la expresion regular `\b(19[89]\d|20[0-2]\d)\b`, que cubre el rango 1980-2029. El tipo de consulta se decide por orden de prioridad: recycling, wrecking/dismantle, removal/pickup/collection y, en su defecto, "General Vehicle Enquiry".

No existe fase de entrenamiento, ajuste fino, RLHF ni DPO. Tampoco hay dataset: las listas de palabras clave estan codificadas a mano por el autor. La unica dependencia es el modulo `re` de la biblioteca estandar de Python, por lo que no requiere instalacion de paquetes externos. La innovacion tecnica, si puede llamarse asi, es la simplicidad y la ausencia de dependencias, no un avance en modelado.

## Capacidades

- Extraccion de marca de vehiculo limitada a 13 fabricantes predefinidos; cualquier otra marca devuelve "Not identified".
- Deteccion de ano de fabricacion mediante regex en el rango 1980-2029.
- Clasificacion de tipo de vehiculo en seis categorias: 4WD, SUV, Van, Truck, Ute y Car.
- Clasificacion de condicion en cinco categorias: Accident Damaged, Non-Running, Mechanical Issue, Scrap Condition y Old Vehicle.
- Clasificacion del tipo de consulta en cuatro categorias: Vehicle Recycling, Vehicle Wrecking, Car Removal y General Vehicle Enquiry.
- Procesamiento exclusivamente en ingles y sobre una unica descripcion por llamada.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento. No genera texto libre: solo devuelve un diccionario de cinco claves.

## Casos de uso

- Triaje inicial de consultas web: el script puede ejecutarse como paso previo a un formulario de contacto para etiquetar automaticamente las solicitudes entrantes de retirada de coches y derivarlas al equipo adecuado en funcion del tipo de consulta detectado.
- Enrutamiento por tipo de servicio: al distinguir entre "Car Removal", "Vehicle Recycling" y "Vehicle Wrecking", permite separar colas de atencion en un CRM de desguace o compraventa de vehiculos siniestrados.
- Filtrado por antiguedad: la extraccion del ano facilita descartar o priorizar vehiculos por debajo o por encima de umbrales definidos por la empresa (por ejemplo, anteriores a 2005 para programas de achatarramiento).
- Segmentacion por marca y tipo: util para generar informes agregados de demanda por fabricante (Toyota, Holden, Ford) y por carroceria (ute, 4WD), tipicos del mercado de Queensland.
- Preprocesamiento para evaluacion manual: el diccionario resultante puede volcarse a una hoja de calculo y servir de base para que un tasador humano revise condicion y datos antes de emitir una oferta.
- Prototipo docente: sirve como ejemplo introductorio de extraccion de entidades mediante regex y diccionarios en Python, sin dependencias externas, para cursos de automatizacion de flujos en automocion.
- Normalizacion de datos historicos: aplicable a lotes de descripciones de texto libre almacenadas en bases de datos de desguaces para poblar campos estructurados de marca, ano y condicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de precision, recall ni exactitud sobre un conjunto de evaluacion, y al no tratarse de un modelo estadistico no existen referencias comparables tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no requiere GPU; se ejecuta en CPU con el interprete de Python 3.
- GPU recomendadas: ninguna. Cualquier CPU moderna es suficiente; el coste computacional es despreciable (una pasada sobre una cadena corta).
- Cabe en cualquier equipo, incluidos Raspberry Pi y entornos serverless de baja capacidad.
- Opciones de despliegue: ejecucion directa con `python`, Jupyter Notebook, AWS Lambda, Cloud Functions o como paso en un pipeline de ingesta. No aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos que servir.
- Latencia y throughput: no publicados; por la naturaleza del codigo (busquedas en listas y una regex) la latencia por llamada es del orden de microsegundos a milisegundos y el throughput depende unicamente de la CPU y del volumen de peticiones.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en el sentido habitual porque el artefacto no es un modelo de lenguaje. Como referencias funcionales podrian citarse bibliotecas de extraccion de entidades por reglas (spaCy con `EntityRuler`, Stanford RegexNER) o APIs de extraccion de entidades de proveedores cloud, pero no se dispone de datos de rendimiento del prototipo para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de IA: no generaliza, no aprende y no infiere; solo reconoce cadenas literales de sus listas.
- Cobertura de marcas muy reducida (13 fabricantes): cualquier otra marca devuelve "Not identified".
- La regex de ano acepta cualquier numero de cuatro digitos entre 1980 y 2029, lo que puede producir falsos positivos (por ejemplo, un codigo postal o una cilindrada).
- Sensible a variaciones ortograficas: "won't start" con apostrofo tipografico, "four wheel drive" en lugar de "4wd" o "utility" en lugar de "ute" no se detectan.
- Unicamente ingles; no procesa descripciones en otros idiomas.
- No calcula precios, no verifica propiedad, no confirma el estado real del vehiculo ni organiza la recogida; el propio autor lo advierte en la model card.
- Licencia no declarada: la ausencia de terminos explicitos impide asumir permisos de uso comercial, modificacion o redistribucion. Conviene contactar con el autor antes de integrarlo en produccion.
- Sin pruebas automatizadas, sin versionado semantico y sin mantenimiento documentado; el repositorio registra cero descargas y cero likes en el momento de la consulta.
- Riesgo de alucinacion no aplica en sentido estricto, pero si de falsos positivos y negativos por la naturaleza determinista y cerrada de las reglas.

## Enlaces

- Hugging Face: https://huggingface.co/maxcashforcars/unwanted-vehicle-enquiry-organiser
- Sitio del autor (Max Cash For Cars): https://www.maxcashforcars.com.au/
- Documentacion del modulo `re` de Python: https://docs.python.org/3/library/re.html
