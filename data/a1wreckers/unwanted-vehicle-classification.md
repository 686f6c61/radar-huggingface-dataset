# a1wreckers/unwanted-vehicle-classification

## Resumen

El repositorio `a1wreckers/unwanted-vehicle-classification` no contiene un modelo de aprendizaje automatico entrenado, sino un prototipo educativo escrito en Python que realiza extraccion de informacion de descripciones textuales de vehiculos. El autor, a1wreckers, lo publica en Hugging Face como material de demostracion para el sector de desguace y retirada de vehiculos en Queensland (Australia). El sistema emplea coincidencia de palabras clave y expresiones regulares para identificar marca, ano, tipo de vehiculo, condicion y una categoria de servicio sugerida.

El problema que aborda es la clasificacion basica de vehiculos no deseados o danados (accidentados, no arrancan, fin de vida util) a partir de texto libre, con el objetivo de organizar informacion automotriz antes de una evaluacion manual. No hay arquitectura de red neuronal, pesos entrenados ni inferencia con GPU: el "modelo" es un script de unas 60 lineas que devuelve un diccionario con cinco campos.

Es relevante unicamente como ejemplo didactico de procesamiento de texto con Python aplicado a un dominio concreto (automocion en Queensland). No debe confundirse con un modelo de lenguaje: la model card lo describe explicitamente como "an educational tool, not a trained AI model".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; script Python con coincidencia de palabras clave y expresiones regulares |
| Parametros totales | No disponible (no hay pesos entrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (procesa una unica cadena de descripcion) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (codigo fuente Python embebido en la model card) |

## Arquitectura y entrenamiento

No existe arquitectura neuronal ni proceso de entrenamiento. El prototipo define una funcion `analyse_vehicle(description)` que convierte la entrada a minusculas y aplica tres mecanismos: listas cerradas de fabricantes (Toyota, Ford, Mazda, Holden, Nissan, Honda, Hyundai, Mitsubishi, Subaru, Volkswagen), tipos de vehiculo (car, SUV, 4WD, van, truck, ute) y condiciones (accident damaged, non-running, mechanical issue, scrap condition, running). La extraccion del ano se realiza con la expresion regular `\b(19[89]\d|20[0-2]\d)\b`, que cubre anos entre 1980 y 2029.

La categoria de servicio se asigna por prioridad de palabras clave: primero "recycle/recycling" (Vehicle Recycling), despues "wreck/scrap/dismantle" (Vehicle Wrecking) y por ultimo "remove/pickup/tow" (Car Removal). No hay dataset de entrenamiento, RLHF, DPO ni innovacion tecnica alguna; toda la logica es determinista y basada en reglas.

## Capacidades

- Extraccion de marca de vehiculo a partir de una lista cerrada de diez fabricantes.
- Deteccion de ano de fabricacion mediante expresion regular (rango 1980-2029).
- Clasificacion del tipo de vehiculo entre car, SUV, 4WD, van, truck y ute.
- Identificacion de condicion: accident damaged, non-running, mechanical issue, scrap condition o running.
- Asignacion de categoria de servicio: car removal, vehicle recycling o vehicle wrecking.
- Salida estructurada en un diccionario con cinco campos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue inexistente: solo reconoce terminos en ingles.

## Casos de uso

- Clasificacion inicial de anuncios de vehiculos danados: el script puede procesar descripciones como "2015 Toyota Hilux 4WD, accident damaged" y devolver marca, ano y condicion, util para triaje previo a revision manual.
- Organizacion de inventario en desguaces: permite etiquetar lotes de vehiculos por tipo y condicion a partir de notas de texto, reduciendo el trabajo manual de catalogacion.
- Filtrado de solicitudes de retirada: detecta palabras como "tow", "pickup" o "remove" para enrutar la solicitud hacia la categoria de servicio Car Removal.
- Demostracion didactica de procesamiento de texto: sirve como ejemplo introductorio de expresiones regulares y coincidencia de palabras clave en un contexto automotriz real.
- Preprocesamiento para un futuro modelo entrenado: la salida estructurada (marca, ano, tipo, condicion) podria usarse como etiquetado debil para construir un dataset supervisado.
- Prototipado rapido en Jupyter Notebook: cualquier desarrollador puede copiar el codigo y adaptar las listas de fabricantes o condiciones a su region o mercado sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el script se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier ordenador consumer: basta con Python 3 y su biblioteca estandar (`re`).
- Opciones de despliegue: ejecucion local en Python, Jupyter Notebook o cualquier entorno con interprete de Python.
- Latencia y throughput: no medidos; al ser un script determinista sin inferencia neuronal, el coste es despreciable (microsegundos por cadena).

## Comparativa con modelos similares

| Aspecto | unwanted-vehicle-classification | Modelo NER generico (p. ej. spaCy) | LLM con tool calling (p. ej. Llama 3) |
|---|---|---|---|
| Tipo | Reglas y regex | Red neuronal entrenada | Modelo de lenguaje |
| Parametros | Ninguno | Millones | Miles de millones |
| Extraccion de entidades | Solo listas cerradas | Entidades generales configurables | Flexible con prompting |
| Requisitos de hardware | CPU | CPU | GPU con VRAM significativa |
| Licencia | No disponible | Variable segun modelo | Variable segun modelo |
| Disponibilidad | Codigo en model card | Amplia | Amplia |

No se dispone de datos de rendimiento comparativo al no haberse publicado benchmarks.

## Limitaciones y advertencias

- El propio autor advierte que es una herramienta educativa, no un modelo de IA entrenado ni un sistema profesional de valoracion de vehiculos.
- Solo reconoce las palabras y fabricantes incluidos en sus listas; cualquier variacion de redaccion o marca no listada devuelve "Not identified".
- No inspecciona vehiculos, no verifica fallos mecanicos, no calcula precios, no organiza remolque ni confirma disponibilidad de servicio.
- Idioma limitado al ingles; no procesa descripciones en castellano ni en otras lenguas.
- Riesgo de clasificacion erronea cuando varias condiciones aparecen en el texto: el bucle se detiene en la primera coincidencia segun el orden del diccionario.
- La licencia no esta declarada, por lo que el uso comercial queda en un limbo legal que conviene aclarar con el autor antes de integrarlo en produccion.
- La fecha de creacion indicada (2026-12-10) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/a1wreckers/unwanted-vehicle-classification
- Sitio del autor (A1 Wreckers): https://www.a1wreckers.com.au/
