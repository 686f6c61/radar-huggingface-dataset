# GidoraCo/Gidora-model

## Resumen

Gidora (identificador Gidora-v03.01) es un modelo de lenguaje propietario desarrollado por GidoraCo, orientado principalmente al tratamiento del persa (farsi) y con soporte para otros idiomas mayoritarios, entre ellos el ingles. No se distribuyen pesos: el acceso se realiza exclusivamente a traves de una API gestionada por el propio proveedor, compatible con el formato de peticiones de OpenAI, con autenticacion por Bearer Token y respuestas en streaming.

El modelo cubre tareas de generacion de texto, respuesta a preguntas, resumen, traduccion, analisis de texto, extraccion de informacion y conversaciones multiturno. Su relevancia radica en que la oferta de modelos de calidad para persa es reducida en comparacion con el ingles, y Gidora publica evaluaciones propias en un benchmark llamado FarSense (1.470 muestras en siete categorias) ademas de un informe de resultados en GSM8K.

La informacion publica no detalla arquitectura interna, numero de parametros, longitud de contexto ni procesos de entrenamiento; la model card indica explicitamente que la arquitectura interna y la infraestructura de despliegue no se hacen publicas. La ficha recoge, por tanto, esos campos como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card indica que la arquitectura interna no se distribuye) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos publicos; solo API) |
| Idiomas soportados | Persa (principal) e ingles; la model card menciona "otros idiomas mayoritarios" sin detallarlos |
| Licencia | other (propietaria; sin derechos de redistribucion ni uso comercial cedidos por el repositorio) |
| Formato de pesos | no disponible (los pesos son propietarios y no se distribuyen) |

## Arquitectura y entrenamiento

No hay informacion publica sobre la arquitectura del modelo: la model card afirma que tanto los pesos como la arquitectura interna y la infraestructura de despliegue no se distribuyen. Tampoco se indica el tipo de transformer, el uso de mezcla de expertos, ni el numero de parametros o de tokens de entrenamiento.

Respecto al entrenamiento y ajuste, no se documenta si se emplearon tecnicas de RLHF, DPO u otros metodos de alineacion, ni la composicion del dataset. La unica informacion tecnica disponible es la relativa al despliegue: el modelo se sirve en infraestructura dedicada de GidoraCo detras de una API con formato compatible con OpenAI, autenticacion mediante Bearer Token y soporte de streaming. La evaluacion publicada se realizo a traves de esa API con scripts propios del autor, no con el pipeline estandar de Inspect-AI, lo que se indica en la propia model card.

## Capacidades

- Generacion de texto en persa y en otros idiomas, con foco declarado en persa.
- Respuesta a preguntas (question answering) en persa.
- Resumen de textos.
- Traduccion.
- Analisis de texto y extraccion de informacion.
- Conversaciones multiturno.
- Respuestas en streaming a traves de la API.
- Formato de peticiones compatible con OpenAI, lo que facilita la integracion con clientes y SDKs existentes.
- Autenticacion por Bearer Token.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento agente en la informacion disponible.

## Casos de uso

- Atencion al cliente en persa: el modelo puede gestionar conversaciones multiturno en farsi a traves de la API, con streaming para reducir la latencia percibida por el usuario. La longitud de contexto no esta publicada, por lo que el diseno de la ventana de historial debe validarse con el proveedor.
- Resumen de documentos en persa: integracion en pipelines que reciben articulos, informes o correos en farsi y generan resumenes mediante llamadas a la API compatible con OpenAI.
- Traduccion entre persa y otros idiomas: uso como paso intermedio en flujos de localizacion de contenido, con control de calidad humano posterior.
- Extraccion de informacion estructurada: analisis de textos en persa para extraer entidades o datos de contacto en procesos de back office.
- Evaluacion academica de modelos en persa: investigadores pueden solicitar acceso restringido a la evaluacion y comparar resultados con el conjunto FarSense publicado.
- Prototipado rapido con clientes OpenAI: al ser compatible con el formato de peticiones de OpenAI, el modelo se puede conectar cambiando la URL base y la credencial en aplicaciones ya existentes.
- Razonamiento aritmetico en texto: el informe de GSM8K reporta un 90,75 % de acierto sobre 1.319 preguntas, lo que sugiere uso viable en tareas de problemas matematicos narrados, aunque la evaluacion es del propio autor.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| GSM8K (split test, 1.319 preguntas) | Precision global | 90,75 % | 1.197 correctas, 107 incorrectas, 15 sin respuesta final extraible; las no extraibles cuentan como incorrectas |
| GSM8K (split test) | Precision sobre respuestas extraibles | 91,87 % | Evaluacion propia basada en API y script del autor, no con Inspect-AI |
| FarSense (1.470 muestras, siete categorias) | Accuracy, precision, recall, F1 (clasificacion); BLEU-4 y ROUGE-L (generacion) | No disponible en la model card | Los resultados numericos detallados estan en el repositorio de evaluacion enlazado; no se reproducen aqui |

Las tareas de FarSense incluidas en la evaluacion son True/False, Multiple Choice, Cloze, Cause-Effect, Counterfactual y Explanation. El autor advierte que los resultados corresponden a una ejecucion concreta y no deben interpretarse como una medida universal del rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no publicarse pesos ni parametros, no se puede calcular.
- GPU recomendadas: no disponible. El modelo se consume como servicio gestionado, por lo que el hardware es responsabilidad del proveedor.
- Ejecucion en GPU de consumo: no aplica, no hay pesos descargables.
- Opciones de despliegue local: no disponibles (vLLM, llama.cpp, Ollama o TGI no son aplicables sin pesos). El unico metodo de acceso es la API de GidoraCo.
- Latencia y throughput: no disponibles. La model card solo confirma soporte de streaming y la dependencia de la disponibilidad y los limites de uso segun el acuerdo de acceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Distribucion | Rendimiento en persa |
|---|---|---|---|---|---|
| Gidora-v03.01 | no disponible | no disponible | other (propietaria) | Solo API | Evaluacion propia en FarSense y GSM8K (90,75 %) |
| Alternativas abiertas para persa | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la informacion proporcionada para construir una comparativa con modelos de la misma categoria; los campos figuran como no disponibles.

## Limitaciones y advertencias

- Reproducibilidad limitada: no se publican pesos, arquitectura ni datos de entrenamiento, por lo que no es posible verificar ni reproducir los resultados de forma independiente.
- Evaluacion sesgada al autor: el informe de GSM8K es una evaluacion propia realizada con un script de extraccion custom sobre la API; la model card indica que no se uso el pipeline por defecto de Inspect-AI.
- El conjunto FarSense publico no incluye respuestas de referencia ni claves de respuesta, lo que impide recalculadas exactas por terceros.
- Rendimiento variable segun idioma, dominio y tipo de tarea, segun reconoce el propio autor.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera del persa e ingles.
- Restricciones de licencia: se trata de un modelo propietario; el repositorio no concede derechos de redistribucion ni de uso comercial. Cualquier uso queda supeditado a los permisos y terminos de GidoraCo.
- Dependencia de proveedor: la indisponibilidad de la API o de la infraestructura de GidoraCo interrumpe cualquier aplicacion que use el modelo; no existe ruta de despliegue alternativo.
- Limites de uso y de disponibilidad de la API definidos por el acuerdo de acceso, sin valores publicos.
- No se documenta la longitud maxima de contexto, dato critico para dimensionar conversaciones multiturno o documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GidoraCo/Gidora-model
- Repositorio de evaluacion FarSense: https://huggingface.co/datasets/GidoraCo/Gidora-FarSense-Evaluation
- Datos de GSM8K utilizados: https://huggingface.co/datasets/openai/gsm8k
- Sitio oficial de GidoraCo: https://ai.gidora.com
