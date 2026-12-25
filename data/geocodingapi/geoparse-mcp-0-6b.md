# geocodingapi/geoparse-mcp-0.6b

## Resumen

geoparse-mcp-0.6b es un modelo de lenguaje compacto de 0,6 mil millones de parámetros, desarrollado por GeocodingAPI.dev como un ajuste fino (*fine-tuning*) sobre Qwen/Qwen3-0.6B. Su tarea es la extracción de ubicaciones a partir de texto no estructurado (tickets, notas de envío, registros de viaje, coordenadas decimales o DMS) y la emisión de un array JSON estricto de llamadas a herramientas del Protocolo de Contexto de Modelo (MCP) de GeocodingAPI.dev, o `[]` cuando no existe una ubicación accionable.

El modelo está orientado a un uso muy concreto: convertir lenguaje natural en llamadas estructuradas a herramientas de geocodificación (`geocode_address`, `reverse_geocode`, `find_nearby_places`, `search_places`) con inferencia de pistas de país en ISO 3166-1 alpha-2. Por su tamaño reducido (596.049.920 parámetros), puede ejecutarse en GPU de consumo y en entornos de servidor modestos, lo que lo hace relevante para pipelines de enrutamiento, normalización de direcciones y agentes MCP ligeros.

La relevancia actual reside en que los MCP se han convertido en el mecanismo estándar para conectar modelos con herramientas externas, y este modelo cubre la capa de parsing de ubicaciones con latencia baja y salida determinista (decodificación greedy, sin texto libre). Soporta siete idiomas (en, de, fr, es, it, pt, ja) y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 596.049.920 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; inferencia recomendada en bfloat16) |
| Idiomas soportados | en, de, fr, es, it, pt, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

geoparse-mcp-0.6b es un ajuste fino de Qwen/Qwen3-0.6B, un transformer de tipo decoder-only con 596.049.920 parámetros totales. No es un modelo MoE, por lo que no hay parámetros activos distintos de los totales. El modelo conserva la arquitectura base de Qwen3 y añade un ajuste supervisado específico para la tarea de extracción de entidades geográficas y la generación de llamadas a herramientas MCP en formato JSON.

El entrenamiento se realizó específicamente para que, dado un texto no estructurado, el modelo emita únicamente un array JSON de llamadas a herramientas permitidas (`geocode_address`, `reverse_geocode`, `find_nearby_places`, `search_places`), infiera una pista de país ISO-2 cuando el contexto lo permita y devuelva `[]` ante negativos duros sin ubicación. La model card reporta una evaluación sobre un conjunto de test ciego retenido (`n = 500`, disjunto en entidades y plantillas) con 100,0 % de JSON válido, 96,2 % de exact match, 96,0 % de desambiguación ISO-2 y 100,0 % de abstención en negativos duros. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon métodos de RLHF o DPO.

## Capacidades

- Extracción de ubicaciones a partir de texto no estructurado: tickets, notas de envío, registros de viaje y textos generales.
- Parsing de coordenadas en formato decimal y DMS y emisión de llamadas a `reverse_geocode`.
- Generación de llamadas a herramientas MCP en formato JSON estricto: `geocode_address`, `reverse_geocode`, `find_nearby_places` y `search_places`.
- Inferencia de pistas de país en ISO 3166-1 alpha-2 cuando el contexto desambigua la ubicación.
- Abstención controlada: devuelve `[]` cuando el texto no contiene una ubicación accionable (100,0 % en negativos duros del test ciego).
- Soporte multilingüe en siete idiomas: inglés, alemán, francés, español, italiano, portugués y japonés.
- Modo de razonamiento desactivable: la model card indica pasar `enable_thinking=False` a `apply_chat_template` para emitir directamente el array JSON sin etiquetas think.
- Conversacional y text-generation, con pipe de generación de texto en Hugging Face.

## Casos de uso

- Normalización de direcciones en un pipeline de enrutamiento de pedidos: el modelo convierte descripciones libres (por ejemplo, "oficina del cliente en Cambridge (CB2 1ST) cerca de King's College") en una llamada `geocode_address` con `q` y `country` inferido, lista para alimentar un geocodificador.
- Procesamiento de tickets de soporte con ubicaciones embebidas: el modelo extrae coordenadas o direcciones de texto libre y emite el array JSON de herramientas, lo que permite a un agente MCP ejecutar la geocodificación sin parsing manual.
- Análisis de notas de envío y logística: detección de direcciones y coordenadas en campos de texto no estructurados para enrutar a `reverse_geocode` o `find_nearby_places` según el caso.
- Agente MCP ligero en un servidor de bajo coste: con 0,6B parámetros y salida JSON determinista, puede desplegarse como microservicio de parsing de ubicaciones en CPU o GPU de consumo.
- Extracción de ubicaciones de registros de viaje: detección de lugares mencionados en diarios o itinerarios y generación de llamadas a `search_places` con pista de país.
- Moderación y filtrado de consultas geográficas: el 100,0 % de abstención en negativos duros permite descartar consultas sin ubicación antes de llamar a APIs de geocodificación, reduciendo costes.
- Enriquecimiento de bases de datos con coordenadas: ejecución batch sobre registros textuales para inferir llamadas `geocode_address` y completar campos de país y ubicación.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto de test ciego retenido (`n = 500`, disjunto en entidades y plantillas):

| Metrica | Resultado |
|---|---|
| JSON válido | 100,0 % |
| Exact Match | 96,2 % |
| Desambiguacion ISO-2 | 96,0 % |
| Abstencion en negativos duros (`[]`) | 100,0 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 1,2 GB de pesos más overhead de activaciones y KV cache; el tamaño del repo es de 1,2 GB. En cuantizaciones de 8 o 4 bits el consumo sería inferior, aunque no se proporcionan archivos GGUF en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre, como RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es muy pequeño y no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en GPU de gama media y baja con 4 GB o más de VRAM; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: Transformers (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer`), vLLM y TGI para servir en producción; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoparse-mcp-0.6b | 596.049.920 | no disponible | Extraccion de ubicaciones y tool calling MCP | apache-2.0 | Hugging Face (geocodingapi/geoparse-mcp-0.6b) |
| Qwen/Qwen3-0.6B (modelo base) | 0,6B | no disponible | Generacion de texto general | apache-2.0 | Hugging Face |
| Alternativas de parsing geografico especializado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de parsing geoespacial con tool calling MCP en la información proporcionada. El modelo base Qwen/Qwen3-0.6B es la referencia directa por arquitectura y tamaño, pero no está especializado en extracción de ubicaciones ni en formato JSON de herramientas MCP.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al heredar el entrenamiento de Qwen3-0.6B, puede reflejar los sesgos del corpus base.
- Riesgo de alucinación: el modelo está entrenado para emitir JSON estricto y abstenerse con `[]`, pero no se garantiza que las coordenadas o direcciones inferidas sean correctas; la validación debe hacerse en el geocodificador posterior.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas soportados son en, de, fr, es, it, pt y ja, sin datos sobre rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la Sección 4(d) exige preservar el archivo `NOTICE` en redistribuciones.
- Caveat de producción: es obligatorio pasar `enable_thinking=False` a `apply_chat_template` para evitar que el modelo emita etiquetas think y rompa el parsing JSON; la salida debe validarse con `json.loads` antes de consumirla.
- El modelo está diseñado exclusivamente para la tarea de extracción de ubicaciones y llamadas a herramientas MCP; no debe usarse como modelo de propósito general.
- No se proporcionan archivos GGUF ni cuantizaciones listas para usar; el despliegue en llama.cpp u Ollama requeriría conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/geocodingapi/geoparse-mcp-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Sitio del desarrollador: https://www.geocodingapi.dev
- Archivo NOTICE (requerido por Apache 2.0): https://huggingface.co/geocodingapi/geoparse-mcp-0.6b/blob/main/NOTICE
