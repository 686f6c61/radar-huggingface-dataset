# lakshyaaaa/wary-tiny

## Resumen

wary-tiny es un clasificador de texto en ingles que etiqueta mensajes (SMS, WhatsApp o cualquier chat) como `safe`, `spam` o `scam`, y anade una capa de verdicto que emite `suspicious` cuando la probabilidad de estafa supera un umbral calibrado. Lo desarrolla lakshyaaaa como parte del proyecto Wary, orientado a la deteccion de phishing y smishing en el propio dispositivo.

El modelo es un caso extremo de tiny-ML: regresion logistica multinomial sobre n-gramas de caracteres (2-5) y palabras (1-2) con hashing, almacenada como JSON comprimido de 145 KB (60.000 buckets de hash x 3 clases, int8). No usa red neuronal ni dependencias externas: hay implementaciones en Python puro y JavaScript plano verificadas para dar puntuaciones identicas, con unos 0,4 ms por mensaje en Python sobre un portatil.

Su relevancia radica en el compromiso entre coste y privacidad: al ejecutarse integramente en local, el texto del mensaje nunca sale del dispositivo del usuario, lo que lo hace apto como prefiltro offline en aplicaciones de mensajeria o como linea base de investigacion en deteccion de fraude textual. Existe un hermano mayor, wary-small, con mejor comportamiento en mensajes legitimos de formato poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial sobre n-gramas de caracteres (2-5) y palabras (1-2) de texto normalizado, con hashing de caracteristicas |
| Parametros totales | 60.000 buckets de hash x 3 clases, cuantizados a int8 (no se informa del numero de parametros en sentido estricto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (clasificador de mensajes cortos; no se especifica limite de tokens) |
| Tipos de cuantizacion | int8 sobre los pesos del modelo; el artefacto se distribuye como JSON comprimido con gzip (145 KB) |
| Idiomas soportados | Ingles (`en`); el texto no ingles recibe una nota de advertencia |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON gzip (`wary-tiny.json.gz`) |

## Arquitectura y entrenamiento

wary-tiny no es un transformer: es un clasificador lineal (regresion logistica multinomial) entrenado sobre caracteristicas dispersas obtenidas de n-gramas de caracteres de longitud 2 a 5 y n-gramas de palabras de longitud 1 a 2, proyectadas mediante hashing en 60.000 buckets. Los pesos se almacenan en int8 y se serializan en un unico JSON comprimido con gzip. La inferencia se implementa en Python sin dependencias y en JavaScript plano, con paridad de puntuaciones verificada entre ambos runtimes.

El entrenamiento utiliza 5.743 mensajes: el Mendeley SMS Phishing Dataset (CC BY 4.0), el UCI SMS Spam Collection (CC BY 4.0) y 951 mensajes sinteticos de estafa, spam y mensajes legitimos con dominios de aspecto similar. No se documenta uso de RLHF, DPO ni tecnicas de ajuste por preferencias. La salida incluye, ademas de las probabilidades por clase, una lista de `reasons` (por ejemplo, enlaces con terminaciones de dominio inusuales) y `notes`, lo que aporta explicabilidad basica propia de un modelo lineal con caracteristicas interpretables.

## Capacidades

- Clasificacion de texto en tres clases: `safe`, `spam` y `scam`, con una capa de verdicto que anade `suspicious` al superar un umbral calibrado de probabilidad de estafa.
- Generacion de explicaciones por mensaje mediante la lista de `reasons` (indicadores detectados como dominios sospechosos o patrones de phishing).
- Ejecucion integramente en el dispositivo en Python puro y JavaScript plano, sin dependencias externas y con puntuaciones identicas entre ambas implementaciones.
- Baja latencia: aproximadamente 0,4 ms por mensaje en Python sobre un portatil.
- Huella minima: 145 KB en disco, apta para aplicaciones moviles y web.
- Sin soporte de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Filtro previo en aplicaciones de mensajeria: clasificar cada mensaje entrante en local antes de mostrar un aviso al usuario, sin enviar el texto a servidores externos; el tamano de 145 KB y la ausencia de dependencias permiten integrarlo en clientes moviles o web.
- Aviso de phishing en SMS en el propio dispositivo: mostrar un banner de `scam` o `suspicious` cuando un mensaje contiene enlaces con dominios inusuales, aprovechando la lista de `reasons` para explicar al usuario por que se ha marcado.
- Prefiltro en pipelines de moderacion: reducir el volumen de mensajes que llegan a un clasificador mayor o a revision humana, descartando de forma rapida y privada los mensajes claramente seguros.
- Linea base de investigacion: comparar enfoques mas complejos (transformers pequenos, modelos de embeddings) contra un clasificador lineal de 145 KB con metricas publicadas y conjunto de evaluacion documentado.
- Prototipado offline en entornos sin red: al funcionar en Python puro sin instalacion de dependencias, permite desplegar deteccion de spam en dispositivos con recursos muy limitados o en entornos air-gapped.
- Integracion en extensiones de navegador o formularios web para marcar textos sospechosos introducidos por el usuario, usando la implementacion en JavaScript plano (`wary.js`).

## Benchmarks y rendimiento

| Metrica | Conjunto real de test (599) | Nuevos estilos de estafa, reservados (352) |
|---|---|---|
| Estafas avisadas (`scam` o `suspicious`) | 80,4 % (IC 95 %: 67-89 %) | 92,4 % (IC 95 %: 87-96 %) |
| Mensajes seguros mostrados como SCAM | 0,8 % (IC 95 %: 0,3-2,0 %) | 6,2 % (IC 95 %: 3,4-11,1 %) |
| Macro-F1 | 0,876 | 0,905 |

Los intervalos son de Wilson al 95 %. La model card tambien reporta que los mensajes con aperturas inofensivas (por ejemplo, "Is this Sarah?") se detectan solo en un 59 % de los casos, frente al 86 % de wary-small. En mensajes legitimos con formatos poco familiares, wary-tiny produce un 6,2 % de falsos positivos de SCAM frente al 1,9 % de wary-small.

## Requisitos de hardware

- VRAM estimada: no aplica; es un modelo lineal de 145 KB que se ejecuta en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU.
- Cabe en cualquier dispositivo consumer, incluidos moviles y navegadores; la implementacion en JavaScript corre en el cliente web.
- Opciones de despliegue: Python puro sin dependencias (`pip install git+https://github.com/lakshya-rohila/wary`), JavaScript plano (`wary.js`), o carga directa del archivo `wary-tiny.json.gz` con `Wary("wary-tiny.json.gz")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput: aproximadamente 0,4 ms por mensaje en Python sobre un portatil; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Macro-F1 (test real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wary-tiny | Regresion logistica con hashing de n-gramas | 145 KB (JSON gz) | No disponible | 0,876 | Apache-2.0 | Hugging Face y repo Wary |
| wary-small | Mismo proyecto, hermano mayor | No disponible en la informacion | No disponible | No disponible; la model card reporta 1,9 % de falsos positivos SCAM y 86 % de deteccion en aperturas inofensivas | Apache-2.0 (mismo proyecto) | Hugging Face (`lakshyaaaa/wary-small`) |
| Clasificadores de spam basados en transformers (p. ej. modelos de cientos de MB) | Transformer encoder | Orden de cientos de MB | No disponible en la informacion | No disponible en la informacion | Variables | No disponible en la informacion |

No se dispone de cifras publicadas de otros clasificadores directamente comparables en la informacion proporcionada; la unica comparacion con datos es con wary-small del mismo proyecto.

## Limitaciones y advertencias

- Solo ingles: el texto no ingles recibe una nota de advertencia y no debe confiarse en sus etiquetas.
- Falsos positivos en notificaciones legitimas de formato poco habitual: 6,2 % de mensajes seguros marcados como SCAM en el conjunto de nuevos estilos, frente al 1,9 % de wary-small.
- Baja deteccion de estafas con aperturas inofensivas ("Is this Sarah?"): 59 % de captura frente al 86 % de wary-small.
- Los estafadores adaptan sus patrones: el modelo necesita reentrenamiento periodico con reportes nuevos.
- Evasion factible: al ser un modelo lineal con pesos publicados, un atacante puede diseñar mensajes que evadan la deteccion; debe tratarse como una senal mas, nunca como un control unico.
- Datos de entrenamiento de 2011-2022, mayoritariamente SMS de Reino Unido, Singapur e India; puede no reflejar patrones de otras regiones o canales.
- Un verdicto `safe` no es una garantia: las aplicaciones de Wary anaden siempre consejos de seguridad.
- No apto para decisiones punitivas automaticas (bloqueo o reporte de personas) sin revision humana.
- No procesa correos largos ni textos extensos: esta diseñado para mensajes cortos.
- El repo figura con 0 descargas y 0 likes en el momento de la consulta, y la libreria `wary` es propia del proyecto, por lo que el ecosistema de herramientas alrededor es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/lakshyaaaa/wary-tiny
- Modelo hermano wary-small: https://huggingface.co/lakshyaaaa/wary-small
- Repositorio Wary: https://github.com/lakshya-rohila/wary
- Dataset card: https://github.com/lakshya-rohila/wary/blob/main/DATASET_CARD.md
- Informe de metricas: https://github.com/lakshya-rohila/wary/blob/main/reports/metrics.md
- Implementacion JavaScript: https://github.com/lakshya-rohila/wary/blob/main/web/wary.js
