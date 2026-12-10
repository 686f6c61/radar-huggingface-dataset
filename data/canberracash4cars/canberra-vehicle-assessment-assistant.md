# canberracash4cars/canberra-vehicle-assessment-assistant

## Resumen

El Canberra Vehicle Assessment Assistant es un prototipo educativo publicado en Hugging Face por el usuario canberracash4cars, vinculado al negocio de compra de coches y retirada de vehículos Canberra Cash 4 Cars (Canberra, Australia). A pesar de estar alojado en un repositorio de modelos, no se trata de un modelo de lenguaje entrenado: es un script de Python de aproximadamente 40 líneas que realiza extracción de información de descripciones textuales de vehículos mediante expresiones regulares y listas de palabras clave predefinidas.

El script identifica tres campos a partir de una frase libre: la marca del vehículo (limitada a diez fabricantes: Toyota, Holden, Ford, Mazda, Hyundai, Mitsubishi, Nissan, Honda, Subaru y Volkswagen), el año de fabricación (mediante una regex que captura años entre 1980 y 2029) y una categoría de estado (accident damaged, mechanical issue, non-running, scrap condition o running). Devuelve además la descripción original sin modificar.

Su relevancia es prácticamente nula desde el punto de vista de la IA: no hay pesos, no hay arquitectura neuronal, no hay entrenamiento ni evaluación con benchmarks. Resulta útil únicamente como ejemplo didáctico de procesamiento de texto basado en reglas aplicado al dominio automotriz, y como caso de estudio de cómo un repositorio de Hugging Face puede alojar artefactos que no son modelos en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; script de Python basado en reglas (regex y coincidencia de palabras clave) |
| Parametros totales | No disponible (no es un modelo neuronal; no hay pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (procesa una unica cadena de descripcion por llamada) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (no hay pesos; el artefacto es codigo Python embebido en la model card) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El funcionamiento se basa en tres mecanismos deterministas: una lista cerrada de diez marcas que se busca como subcadena en el texto en minusculas; una expresion regular `\b(19[89]\d|20[0-2]\d)\b` que captura el primer año de cuatro digitos entre 1980 y 2029; y un diccionario de cinco categorias de estado, cada una asociada a una lista de palabras clave, evaluado en orden hasta la primera coincidencia. No hay RLHF, DPO, ajuste fino ni dataset de entrenamiento.

La unica innovacion destacable es de tipo pedagogico: el codigo se incluye integramente en la model card para que cualquiera pueda copiarlo, ejecutarlo y modificarlo sin descargar artefactos. No hay tokenizador, no hay decodificacion especulativa ni atencion lineal; el "modelo" es esencialmente una funcion pura de Python.

## Capacidades

- Extraccion de marca de vehiculo limitada a diez fabricantes predefinidos (Toyota, Holden, Ford, Mazda, Hyundai, Mitsubishi, Nissan, Honda, Subaru, Volkswagen).
- Extraccion del año de fabricacion mediante regex, restringido al rango 1980-2029.
- Clasificacion de estado del vehiculo en cinco categorias: accident damaged, mechanical issue, non-running, scrap condition y running.
- Devolucion de la descripcion original junto a los campos extraidos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues: solo funciona razonablemente en ingles.
- No dispone de modo thinking, vision, audio ni ninguna capacidad generativa.

## Casos de uso

- Clasificacion preliminar de inventario en un desguace o negocio de retirada de vehiculos: el script permite etiquetar rapidamente descripciones recibidas por telefono o formulario web con marca, año y estado, siempre que el texto use el vocabulario predefinido.
- Filtrado de leads en un CRM automotriz: se puede ejecutar sobre el campo de notas libres para derivar los vehiculos con estado "accident damaged" o "non-running" a un flujo de tasacion especifico.
- Ejercicio docente de procesamiento de texto: sirve como primer ejemplo de extraccion de entidades por reglas antes de introducir modelos de NER o LLM, mostrando las limitaciones del enfoque.
- Prototipo de formulario web: integrar la funcion `assess_vehicle` en un endpoint ligero que precomplete campos estructurados a partir de la descripcion que escribe el usuario.
- Normalizacion de datos historicos: procesar un lote de descripciones antiguas para extraer años y marcas y poblar una base de datos, aceptando la tasa de fallos del enfoque por palabras clave.
- Prueba de concepto de pipeline: usar el script como baseline trivial contra el que comparar un modelo de lenguaje real en una tarea de extraccion de atributos automotrices.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; no requiere GPU.
- GPU recomendadas: ninguna; el script se ejecuta en CPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; el consumo de memoria es el de un interprete de Python (decenas de MB).
- Opciones de despliegue: ejecucion directa con Python 3 (unica dependencia: el modulo estandar `re`); puede envolverse en un endpoint Flask o FastAPI si se necesita servicio HTTP.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del codigo (busqueda en listas de diez elementos y una regex) la latencia por llamada es del orden de microsegundos y el throughput depende unicamente del interprete.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canberra Vehicle Assessment Assistant | Script de reglas en Python | No aplica | No aplica | MIT | Hugging Face (solo codigo en model card) |
| spaCy (NER generico) | Modelo NLP estadistico | Decenas de millones | Depende del pipeline | MIT | Hugging Face y pip |
| Un LLM pequeno tipo Llama 3.2 1B o Qwen2.5 1.5B | Transformer decoder | 1-1,5 mil millones | 8.000-128.000 tokens | Licencias comunitarias | Hugging Face y Ollama |

Frente a un modelo NER o a un LLM pequeno, este script no generaliza a marcas fuera de su lista ni a formulaciones no previstas, pero no requiere descarga de pesos, funciona sin GPU y su comportamiento es totalmente auditable. La comparativa en rendimiento cuantitativo no esta disponible porque el autor no publica evaluacion alguna.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un sistema de inspeccion o valoracion profesional; el propio autor lo califica de prototipo educativo.
- La deteccion de marca falla con cualquier fabricante fuera de la lista de diez, incluidas marcas habituales en Australia como Kia, Tesla, BMW o Mercedes-Benz.
- La regex de año puede capturar falsos positivos (por ejemplo, un precio o un numero de telefono con formato de año) y no valida que el año corresponda al vehiculo.
- La clasificacion de estado depende del orden del diccionario y de coincidencias de subcadena, lo que produce errores con negaciones ("no accident damage") y con sinonimos no listados.
- No calcula precios, no confirma averias mecanicas y no sustituye una evaluacion profesional.
- Solo funciona en ingles; no hay soporte multilingue.
- La licencia MIT permite uso comercial y modificacion, pero el contenido de la model card remite al sitio web del negocio, lo que conviene revisar antes de reutilizar el codigo en un producto propio.
- No hay tests, versionado semantico ni mantenimiento declarado; el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canberracash4cars/canberra-vehicle-assessment-assistant
- Sitio web del autor: https://canberracash4cars.com.au/
