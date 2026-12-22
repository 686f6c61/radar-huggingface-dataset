# felipedjrg3/fractal-v2

## Resumen

Fractal v2 es un modelo de extraccion de informacion sobre documentos mexicanos, desarrollado por el usuario felipedjrg3 y publicado en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-0.8B orientado a convertir texto procedente de OCR en JSON estructurado, con un enfoque especifico en seis tipos de documento mexicanos: credencial INE o pasaporte, identificacion de representante legal, constancia fiscal, recibo de servicios, escritura de constitucion y poder notarial.

El modelo se distribuye en formato GGUF con cuantizacion Q8_0 (812 MB, 752 millones de parametros) y esta pensado para ejecutarse en local con llama-server, con un coste por token nulo y un tiempo mediano de 0,8 segundos por documento en GPU sin incluir el OCR. La propuesta de valor es sustituir llamadas a LLM de mayor tamano en pipelines de extraccion documental, manteniendo una tasa de campos correctos del 87,4% frente al 93,0% de un LLM mediano que tarda 20,5 segundos por documento.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros, ajustado para una tarea acotada y con reglas de validacion externas, puede acercarse al rendimiento de modelos mucho mayores en extraccion estructurada, con una reduccion de latencia de mas de veinte veces. No obstante, es una release candidate con limitaciones importantes: el autor indica que los documentos de entrenamiento fueron generados sinteticamente y que las metricas provienen de un conjunto que tambien guio las reglas de la version 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (tambien conocida como Q8) |
| Idiomas soportados | es (espanol) |
| Licencia | other / to-be-defined (pesos de Fractal sin terminos definidos; modelo base Qwen3.5-0.8B bajo Apache 2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo es un ajuste del base Qwen/Qwen3.5-0.8B, un transformer de 752 millones de parametros. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que todos los documentos de entrenamiento fueron inventados por un generador y que ninguno era real, lo que implica un ajuste sobre datos sinteticos orientado a una tarea concreta de extraccion de campos.

La innovacion tecnica destacable no esta en la arquitectura del modelo sino en el flujo que lo rodea: prompts, gramatica JSON, enrutado por secciones y reglas de validacion que viven en un repositorio privado (CreAI-mx/fractal). Segun el autor, sin esas reglas de validacion el modelo puntua un 83,8% de campos correctos, frente al 87,4% con ellas. El modelo se sirve con llama-server usando la opcion --jinja, lo que sugiere el uso de plantillas de chat compatibles con Jinja para controlar el formato de salida.

## Capacidades

- Generacion de texto orientada a extraccion de informacion estructurada en JSON a partir de texto de OCR.
- Procesamiento de seis tipos de documento mexicanos: INE o pasaporte, identificacion de representante legal, constancia fiscal, recibo de servicios, escritura de constitucion y poder notarial.
- Soporte de conversacion multi-turno (tag conversational en el Hub).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidad multilingue limitada al espanol.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido; el autor indica explicitamente que la entrada es texto de OCR, no imagenes.

## Casos de uso

- Onboarding de clientes en servicios financieros: el modelo recibe el texto OCR de una INE o pasaporte y devuelve un JSON con los campos de identidad, con 0,8 segundos por documento en GPU, lo que permite procesar lotes de expedientes en una ventana de atencion sin depender de APIs externas.
- Verificacion de representantes legales en procesos de alta mercantil: a partir del OCR de la identificacion del representante y del poder notarial, el modelo extrae nombres, cargos y facultades, y las reglas de validacion del repositorio privado comprueban coherencia entre documentos.
- Gestion de recibos de servicios para conciliacion contable: el modelo extrae importes, fechas, numero de contrato y datos del emisor del texto OCR de un recibo, y el JSON resultante se carga en un ERP o en una hoja de calculo.
- Extraccion de datos de escrituras de constitucion para expedientes corporativos: el modelo estructura denominacion social, socios, capital social y objeto social, lo que reduce la revision manual de documentos notariales extensos.
- Tramitacion fiscal: a partir de la constancia de situacion fiscal en texto OCR, el modelo devuelve RFC, regimen fiscal y domicilio en JSON, util para validar proveedores en un flujo de compras.
- Procesamiento por lotes en local con coste cero por token: al ejecutarse con llama-server sobre GGUF Q8_0, el modelo cabe en una GPU de consumo y permite desplegar el pipeline en la infraestructura del cliente sin enviar documentos sensibles a terceros.
- Prototipado de pipelines de document AI: el modelo sirve como base para equipos que quieran construir su propia capa de validacion y enrutado, dado que el autor separa el modelo de las reglas de negocio.

## Benchmarks y rendimiento

El autor publica una comparativa sobre 61 documentos reales, con 3 pasadas y tiempo mediano en GPU sin OCR:

| Metrica | Fractal v1 | Fractal v2 | LLM medium |
|---|---|---|---|
| Campos correctos | 78,9% | 87,4% | 93,0% |
| Segundos por documento | 0,8 | 0,8 | 20,5 |

El propio autor advierte que estos documentos tambien guiaron las reglas de la version 2, por lo que cabe esperar un rendimiento menor en documentos nuevos. Sin las reglas de validacion, Fractal v2 obtiene un 83,8% de campos correctos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 812 MB, por lo que la inferencia cabe en menos de 2 GB de VRAM incluyendo cache de contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor reporta tiempos medianos de 0,8 segundos por documento en GPU sin especificar el modelo concreto.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y tambien en GPUs integradas con memoria unificada suficiente.
- Opciones de despliegue: llama-server con la opcion --jinja (comando documentado por el autor); al ser GGUF, es compatible con llama.cpp, Ollama y otros runners que soporten el formato.
- Latencia y throughput estimados: 0,8 segundos medianos por documento en GPU sin OCR, segun la medicion del autor sobre 61 documentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en extraccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fractal v2 | 752 M | no disponible | 87,4% campos correctos, 0,8 s/doc | other / to-be-defined | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | no disponible para esta tarea | Apache 2.0 | Hugging Face |
| LLM medium (referencia del autor) | no disponible | no disponible | 93,0% campos correctos, 20,5 s/doc | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de extraccion documental en espanol en la informacion proporcionada.

## Limitaciones y advertencias

- Release candidate: el autor la etiqueta como build v1-rc10 y advierte de que puede cambiar.
- Entrada limitada a texto de OCR: el modelo no procesa imagenes, por lo que el pipeline necesita un motor de OCR previo.
- Cobertura documental restringida a seis tipos de documento mexicanos; fuera de ese ambito el rendimiento no esta garantizado.
- Datos de entrenamiento sinteticos: todos los documentos fueron generados por un generador y ninguno era real, lo que puede provocar una brecha con documentos reales.
- Sesgo de evaluacion: los 61 documentos de la medicion guiaron las reglas de la version 2, por lo que el 87,4% es probablemente optimista en documentos nuevos.
- Dependencia de componentes privados: los prompts, la gramatica JSON, el enrutado por secciones y la validacion estan en un repositorio privado (CreAI-mx/fractal) con acceso restringido; sin ellos el rendimiento baja al 83,8%.
- Licencia sin definir: los terminos de los pesos de Fractal no estan establecidos y el autor pide consultarle antes de usarlos, lo que impide asumir uso comercial libre.
- Riesgo de alucinacion en campos ausentes o ilegibles del OCR: no se documentan mecanismos internos de abstención mas alla de las reglas de validacion externas.
- Idioma: solo espanol; no se garantiza el rendimiento en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felipedjrg3/fractal-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio privado del flujo completo (acceso restringido): CreAI-mx/fractal
