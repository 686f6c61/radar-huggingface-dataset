# carremovalsydney/sydney-scrap-car-valuation-estimator

## Resumen

`sydney-scrap-car-valuation-estimator` es un repositorio publicado en Hugging Face por el usuario `carremovalsydney` que, pese a su nombre y a su etiqueta de modelo, no contiene pesos de un modelo de lenguaje entrenado. La model card describe un tutorial para construir una herramienta ligera de valoracion de vehiculos siniestrados o al final de su vida util en Sidney (Australia), combinando extraccion de entidades mediante prompts y reglas heuristicas sobre tarifas del mercado local.

El enfoque tecnico propuesto consiste en reutilizar un modelo instruction-tuned externo (el ejemplo de la model card emplea `google/flan-t5-base` mediante `transformers`) para extraer marca, modelo, ano y severidad del dano a partir de texto libre en ingles, y despues aplicar una clasificacion en tres niveles de valor de salvamento (Low, Medium, High) calibrada con precios de chatarreros de Nueva Gales del Sur.

Su relevancia es limitada desde el punto de vista de IA: no aporta arquitectura propia, pesos ni evaluacion reproducible, y su interes se reduce al ambito de ejemplo aplicado de extraccion de informacion y automatizacion de presupuestos en el sector de retirada de vehiculos. No hay datos de parametros, contexto ni entrenamiento porque el repositorio no es un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo entrenado; la model card propone usar un modelo externo instruction-tuned como `google/flan-t5-base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los ejemplos de la model card estan en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos en el repositorio) |

## Arquitectura y entrenamiento

No hay arquitectura propia ni proceso de entrenamiento documentado. La model card describe un flujo de tipo prompt-and-rule: se construye un prompt en el que se pide al modelo extraer marca, modelo, ano y condicion del vehiculo y clasificar el valor de salvamento en tres rangos (Low: 150-400 AUD; Medium: 400-1.200 AUD; High: mas de 1.200 AUD). El modelo sugerido en el ejemplo de codigo es `google/flan-t5-base`, cargado con la pipeline `text2text-generation` de `transformers`, con `max_length=100`.

Las reglas de calibracion mencionadas en la model card son heuristicas de dominio: los vehiculos tipo ute y 4x4 (Hilux, Ranger, Triton) conservan un valor alto de desguace aunque no arranquen, por la demanda de piezas de transmision, y la recogida gratuita en el area metropolitana de Sidney evita que los costes de grúa reduzcan el pago neto. No se documenta ningun ajuste fino, RLHF, DPO ni dataset de entrenamiento.

## Capacidades

- Extraccion de entidades a partir de texto libre en ingles: marca, modelo, ano y condicion del vehiculo.
- Clasificacion de severidad del estado del vehiculo en categorias predefinidas (Running, Mechanical Fault, Accident Damaged, Scrap Only).
- Clasificacion del valor de salvamento en tres niveles (Low, Medium, High) segun reglas calibradas con precios del mercado australiano.
- Generacion de una salida estructurada con el formato `Make | Model | Year | Condition | Tier`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue no disponible: los ejemplos y las reglas estan planteados para descripciones en ingles.

## Casos de uso

- Presupuesto instantaneo en un sitio web de retirada de vehiculos: el flujo toma la descripcion del usuario, extrae marca, modelo, ano y dano, y devuelve un rango de pago en AUD para que el cliente vea una estimacion antes de la llamada comercial.
- Triaje de solicitudes entrantes: clasificar automaticamente los mensajes de clientes en niveles de valor permite priorizar las recogidas con mayor margen y descartar consultas fuera de zona.
- Normalizacion de inventario para desguaces: convertir descripciones heterogeneas de vehiculos en campos estructurados (marca, modelo, ano, condicion) para alimentar una base de datos o un CRM.
- Calibracion de precios por tipo de vehiculo: aplicar reglas especificas a utes y 4x4 para ajustar al alza el rango cuando la demanda de piezas de transmision es alta.
- Filtrado de vehiculos no aptos: detectar descripciones que indiquen vehiculos en estado Running o con fallos mecanicos leves, que no corresponden al servicio de retirada de chatarra.
- Prototipo educativo de extraccion de informacion: servir como ejemplo minimo de pipeline `transformers` con prompt y post-procesado por reglas para desarrolladores que quieran montar un sistema similar en otro dominio.
- Estimacion de costes de grua: usar la ubicacion mencionada en el texto (por ejemplo, Parramatta o Western Sydney) para decidir si la recogida entra en el radio metropolitano gratuito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No hay pesos publicados en el repositorio, por lo que no se puede estimar VRAM para este "modelo" en concreto.
- El ejemplo de la model card utiliza `google/flan-t5-base`, un modelo de aproximadamente 250 millones de parametros que puede ejecutarse en CPU con decenas de milisegundos a pocos segundos por peticion, o en cualquier GPU consumer con 4 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060).
- Opciones de despliegue sugeridas en la model card: `transformers` en local o la Hugging Face Inference API.
- No se documentan latencias ni throughput medidos.
- Para produccion con el modelo de ejemplo, `google/flan-t5-base` cabe en GPU consumer y tambien en entornos sin GPU; el cuello de botella real sera el post-procesado de reglas y la integracion con el sistema de precios.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo entrenado, por lo que no hay una comparativa tecnica directa con alternativas de la misma categoria. Como referencia del componente que la model card propone usar, se podria comparar `google/flan-t5-base` con otros modelos instruction-tuned pequenos (por ejemplo, `google/flan-t5-large` o `microsoft/phi-2`), pero esa comparativa corresponde a esos modelos y no a este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni un modelo entrenado: es un tutorial y un ejemplo de codigo, no un artefacto listo para desplegar.
- Los rangos de valor (150-400, 400-1.200 y mas de 1.200 AUD) son heuristicas fijas y no se actualizan con las tarifas del mercado; pueden quedar obsoletos rapidamente.
- La extraccion depende del modelo externo elegido; con `flan-t5-base` es esperable una precision limitada en descripciones ambiguas o con jerga local.
- No hay evaluacion cuantitativa ni conjunto de validacion, por lo que no se puede afirmar una tasa de acierto.
- El sistema esta pensado para vehiculos y mercado australianos; las reglas de peso, tipos de vehiculo y towing no son trasladables sin recalibracion.
- La salida es una estimacion orientativa, no una tasacion vinculante; en un uso comercial conviene marcar explicitamente que el precio final se confirma tras inspeccion.
- La licencia MIT permite uso comercial, pero el modelo externo que se utilice (por ejemplo `flan-t5-base`) tiene su propia licencia que debe revisarse por separado.
- Riesgo de alucinacion en la extraccion de marca, modelo o ano cuando el texto de entrada es incompleto o contiene abreviaturas no reconocidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/carremovalsydney/sydney-scrap-car-valuation-estimator
- Sitio del autor citado en la model card: https://www.carremovalsydney.com.au/
- Modelo de ejemplo usado en el codigo de la model card: https://huggingface.co/google/flan-t5-base
