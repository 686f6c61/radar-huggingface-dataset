# avict201/pii-redaction-proxy

## Resumen

`pii-redaction-proxy` es un repositorio publicado en Hugging Face por el usuario avict201 (tag `ml-intern`) que no contiene un modelo de lenguaje entrenado, sino un proxy local de redacción de datos personales (PII) orientado a datos de alumnos. Su función es interponerse entre una aplicación local y cualquier API en la nube (por ejemplo, un agente de Copilot Studio o un modelo frontera) para que las cadenas que salen del dispositivo pasen antes por un pipeline de anonimización; la correspondencia entre el sustituto y el dato real permanece solo en el equipo.

El proyecto se estructura en cuatro capas: reglas (capa 1), reconocimiento de entidades con GLiNER como NER opcional (capa 2), desacoplamiento o de-coupling (capa 3) y bóveda con auditoría (capa 4). Incluye una implementación de referencia en Python (`redact.py`), un módulo de middleware para PowerShell 7 (`RedactProxy.psm1`) con la función `Invoke-RedactedRequest`, documentación de modelo de amenazas (`DESIGN.md`) y ejemplos sintéticos para probar una puerta de k-anonimia sobre registros estructurados.

Su relevancia es de tipo práctico y de cumplimiento: propone un patrón de despliegue "local-only" para reducir la exposición de datos de menores a servicios en la nube. Es importante señalar que el propio autor lo marca como borrador no validado con datos reales y que no publica parámetros, pesos ni benchmarks; no es un modelo descargable en el sentido habitual, sino un conjunto de scripts y documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: pipeline de redacción en 4 capas (reglas, NER opcional con GLiNER, desacoplamiento, bóveda/auditoría) con middleware en PowerShell 7 |
| Parametros totales | No disponible (no se distribuyen pesos propios; la capa NER opcional depende de GLiNER) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible (la dependencia opcional `gliner[onnx]` sugiere ejecución ONNX, sin cuantizaciones documentadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene Python, PowerShell, Markdown y ejemplos sintéticos) |

## Arquitectura y entrenamiento

No hay entrenamiento de un modelo propio. El repositorio implementa un proxy que procesa cada cadena antes de enviarla a un servicio externo y que revierte la sustitución al recibir la respuesta. Las capas descritas en la model card son: capa 1 de reglas, capa 2 de reconocimiento de entidades nombradas con GLiNER (opcional; el demo funciona sin ella), capa 3 de de-coupling y capa 4 de bóveda y auditoría. El middleware `RedactProxy.psm1` expone `Invoke-RedactedRequest`, que redacta, realiza la llamada a la nube y desanonimiza en local, con fallo cerrado en ambos extremos.

Los componentes incluidos son `redact.py` (implementación de referencia, marcada como borrador no validada con datos reales), `DESIGN.md` (modelo de amenazas, arquitectura de cuatro capas, reconciliación con el blueprint de DeskDive en Rust, sección 8, y límites declarados), `requirements.txt` (dependencias opcionales de la capa NER), el directorio `examples/` con un listado y registros sintéticos para probar la puerta de k-anonimia y `RedactProxy.psm1`. La puerta de k-anonimia sobre registros estructurados está implementada y se invoca con `python redact.py records`; según el autor, la puerta de unicidad por frecuencia de corpus y el almacenamiento de claves en el llavero del sistema operativo no están implementados todavía.

## Capacidades

- Redacción de PII por reglas en cadenas de texto antes de enviarlas a un modelo en la nube.
- Detección de entidades nombradas con GLiNER como capa opcional (instalable con `pip install "gliner[onnx]"`).
- Sustitución por sustitutos y desanonimización local de la respuesta del servicio externo.
- Bóveda local y registro de auditoría de las operaciones de redacción.
- Puerta de k-anonimia para registros estructurados (`python redact.py records`).
- Middleware para PowerShell 7 (`Invoke-RedactedRequest`) con comportamiento de fallo cerrado.
- Demo autoejecutable sin dependencias: `python redact.py demo`.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente propias.

## Casos de uso

- Envío de consultas a un agente de Copilot Studio desde el portátil de un docente: el proxy intercepta cada cadena, sustituye nombres e identificadores de alumnos y solo entonces permite la llamada saliente, de modo que el dato real no abandona el dispositivo.
- Integración con APIs de modelos frontera en flujos de evaluación educativa: `Invoke-RedactedRequest` redacta la petición, llama a la API y desanonimiza la respuesta en local, útil cuando se quiere ayuda de un modelo grande sin subir expedientes identificables.
- Auditoría de cumplimiento: la capa 4 mantiene bóveda y registro, lo que permite reconstruir qué se redactó y cuándo, un requisito habitual en tratamientos de datos de menores.
- Pruebas de k-anonimia sobre registros estructurados: `python redact.py records` aplica la puerta sobre ficheros tipo listado o expediente para comprobar si una combinación de campos identifica de forma única a un alumno.
- Validación en entorno de desarrollo sin datos reales: el directorio `examples/` ofrece un listado sintético para probar el pipeline y la puerta de k-anonimia antes de tocar datos de producción.
- Prototipado de un proxy equivalente en otro lenguaje: `DESIGN.md` documenta el modelo de amenazas y la reconciliación con el blueprint en Rust de DeskDive, por lo que sirve como especificación de partida para una reimplementación.
- Evaluación adversaria de re-identificación: la model card enlaza un prompt de ML Intern para ejecutar dicha evaluación sobre el proyecto, útil para medir los límites del enfoque antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se distribuyen pesos propios, por lo que no hay requisitos de VRAM asociados al proyecto en sí.
- La capa NER opcional usa GLiNER con soporte ONNX: puede ejecutarse en CPU, sin GPU dedicada, aunque la model card no documenta latencias ni tamaño del modelo NER seleccionado.
- La demo base (`python redact.py demo`) no necesita dependencias adicionales y requiere Python 3.10 o superior.
- El middleware requiere PowerShell 7 en el equipo del usuario.
- No se documentan opciones de despliegue en servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) porque el proyecto no es un modelo servido, sino un proxy local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Enfoque | Licencia | Estado |
|---|---|---|---|---|
| pii-redaction-proxy (avict201) | Proxy de redacción local | 4 capas: reglas, GLiNER opcional, desacoplamiento, bóveda/auditoría; middleware PowerShell 7 | No disponible | Borrador, no validado con datos reales |
| Microsoft Presidio | Framework de redacción de PII | Analizadores y anonimizadores con NER y reglas, SDK en Python | MIT (según el proyecto original) | Proyecto establecido, no disponible en la información proporcionada |
| SpaCy + reglas personalizadas | Librería NLP con NER | Modelos NER entrenados y pipes de reglas | MIT (según el proyecto original) | Disponible, no disponible como comparación directa en la información proporcionada |

Las alternativas anteriores se citan como referencia de categoría; los datos concretos de las mismas no están en la información proporcionada y deben verificarse en sus respectivas fuentes.

## Limitaciones y advertencias

- El autor declara explícitamente que `redact.py` es un borrador no validado con datos reales.
- La puerta de unicidad por frecuencia de corpus no está implementada.
- El almacenamiento de claves en el llavero del sistema operativo no está implementado, lo que afecta al modelo de amenazas descrito en `DESIGN.md`.
- No hay licencia publicada: el uso comercial y la redistribución quedan sin autorización explícita.
- No se especifican idiomas soportados; el rendimiento de reglas y NER en castellano no está documentado.
- La capa NER es opcional y depende de GLiNER; sin ella, la cobertura se limita a las reglas de la capa 1.
- Riesgo de fuga por falsos negativos: cualquier entidad no detectada por reglas o NER se enviará a la nube sin sustituir, por lo que conviene combinarlo con un filtro de salida y con la evaluación adversaria enlazada en la model card.
- Riesgo de alucinación: no aplica al proxy en sí, pero el modelo en la nube que consume las cadenas redactadas puede generar contenido incorrecto sobre los sustitutos.
- El proyecto no publica pesos, métricas ni evaluación cuantitativa de precisión o exhaustividad de la redacción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avict201/pii-redaction-proxy
- Prompt de evaluación adversaria de ML Intern: https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20adversarial%20re-identification%20eval%20on%20pii-redaction-proxy
- ML Intern (contexto de creación): https://hf.co/chat?mode=ml-intern
