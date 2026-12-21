# deepaksingh2293/network-docs-qwen1.5b-lora

## Resumen

`deepaksingh2293/network-docs-qwen1.5b-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Su proposito es mejorar el uso de contexto documental recuperado (RAG) en un sistema local de documentacion de redes, orientado a automatizacion de red y resolucion de incidencias (troubleshooting). El autor lo publica como artefacto experimental, no como modelo de produccion.

El adaptador ocupa 8,4 MB y el modelo base permanece congelado durante el entrenamiento. Se entreno con 1.175 ejemplos filtrados (1.057 de entrenamiento y 118 de validacion) construidos a partir de fragmentos de documentacion local de Cisco y fuentes publicas de internet (RFC de IETF y documentacion publica de Juniper, Arista, Fortinet y Palo Alto), con un manifiesto de procedencia.

Su relevancia es limitada y acotada: sirve como ejemplo reproducible de un flujo completo de ajuste fino con LoRA sobre un modelo de 1.500 millones de parametros en CPU, pero la propia evaluacion del autor indica que no aprendio de forma fiable el formato de citas ni la honestidad ante preguntas fuera de alcance, por lo que el sistema RAG asociado mantiene como modelo por defecto a `Qwen2.5-3B` base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | Adaptador de 8,4 MB; parametros del adaptador no disponibles en detalle |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (el autor menciona conversion a GGUF para Ollama) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16, dropout 0,05, aplicado a las proyecciones q, k, v y o del modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Se entreno con semilla 42 durante 150 pasos en CPU con precision float32. La perdida paso de 3,0789 a 2,0959, con una media de los ultimos 10 pasos de 2,22333.

El conjunto de datos consta de 1.175 ejemplos filtrados (1.057 de entrenamiento y 118 de validacion) derivados de fragmentos de documentacion local de Cisco y de fuentes publicas (RFC de IETF y documentacion publica de Juniper, Arista, Fortinet y Palo Alto), acompanados de un manifiesto de procedencia. Se excluyeron documentos de muestra (SAMPLE). El JSONL del conjunto de datos no se publica porque contiene texto derivado de proveedores.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre documentacion de red usando contexto recuperado (RAG).
- Uso de contexto documental recuperado para tareas de automatizacion de red y resolucion de incidencias.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct (generacion de texto, razonamiento basico y codigo), aunque no se detallan en la ficha del adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Asistente de documentacion de red en local: el adaptador se carga sobre el modelo base para responder preguntas tecnicas usando fragmentos recuperados de documentacion de Cisco, Juniper, Arista, Fortinet y Palo Alto, sin salida a servicios en la nube.
- Resolucion de incidencias (troubleshooting) en entornos aislados: integrado en un sistema RAG local, permite consultar procedimientos y comandos de diagnostico sin exponer datos de red a terceros.
- Prototipado de ajuste fino con LoRA en CPU: el flujo de entrenamiento (150 pasos, r=8, alpha=16, float32) sirve como referencia reproducible para equipos que quieran adaptar modelos pequenos con recursos limitados.
- Evaluacion comparativa de adaptadores: el autor reporta una prueba A/B con 7 preguntas y contexto RAG identico, util como plantilla de evaluacion para comparar adaptadores de 0,5B, 1,5B y 3B.
- Despliegue en Ollama: el autor documenta comandos para fusionar el adaptador, convertirlo a GGUF y crear un modelo de Ollama, adecuado para pruebas locales en estaciones de trabajo.
- Generacion de respuestas sobre RFC de IETF: el conjunto de entrenamiento incluye RFC publicos, por lo que el adaptador puede usarse para consultas sobre estandares de protocolos dentro del alcance cubierto.
- Referencia educativa de trazabilidad de datos: el manifiesto de procedencia del dataset y la exclusion de documentos de muestra sirven como ejemplo de gestion de procedencia en proyectos de ajuste fino.

## Benchmarks y rendimiento

El autor publica una evaluacion A/B de 7 preguntas con contexto RAG identico:

| Metrica | Resultado |
|---|---|
| Aciertos esperados | 8 (el mejor de los adaptadores ajustados de 0,5B, 1,5B y 3B) |
| Contaminacion por proveedor incorrecto | 0 |
| Citas validas | 0 (el formato de citas no se aprendio de forma fiable) |
| Honestidad fuera de alcance | Fallida |
| Perdida de entrenamiento | 3,0789 -> 2,0959 (media ultimos 10 pasos: 2,22333) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 8,4 MB y el modelo base Qwen2.5-1.5B-Instruct requiere aproximadamente 3 GB en float16 o alrededor de 1 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: si, al tratarse de un modelo base de 1.500 millones de parametros; el entrenamiento se realizo en CPU con float32.
- Opciones de despliegue: PEFT sobre el modelo base, fusion del adaptador, conversion a GGUF y creacion de modelo de Ollama (comandos documentados en el repositorio de GitHub del autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| network-docs-qwen1.5b-lora (este adaptador) | Adaptador de 8,4 MB sobre Qwen2.5-1.5B-Instruct | No disponible | 8 aciertos esperados en A/B de 7 preguntas; 0 citas validas | Apache 2.0 | Hugging Face (41 descargas, 0 likes) |
| Qwen2.5-1.5B-Instruct (modelo base) | 1.500 millones | No disponible en la ficha | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Qwen2.5-3B (modelo por defecto del sistema RAG del autor) | 3.000 millones | No disponible en la ficha | Modelo por defecto del sistema RAG; supera al adaptador en la evaluacion del autor | Apache 2.0 | Hugging Face |
| Adaptadores ajustados de 0,5B y 3B del mismo autor | No disponible | No disponible | Inferiores al de 1,5B en la prueba A/B | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor lo describe como artefacto experimental y no como modelo de produccion; el sistema RAG asociado no lo usa como modelo por defecto.
- El formato de citas no se aprendio de forma fiable: 0 citas validas en la evaluacion A/B.
- La honestidad ante preguntas fuera de alcance fallo en la evaluacion.
- El conjunto de datos de entrenamiento no se publica porque contiene texto derivado de proveedores, lo que limita la reproducibilidad completa.
- El adaptador requiere el modelo base `Qwen/Qwen2.5-1.5B-Instruct` para funcionar.
- No se especifican sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos del adaptador.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero deben revisarse las condiciones de las fuentes de documentacion de proveedores empleadas en el entrenamiento.
- El alcance tematico esta limitado a documentacion de red y RFC incluidos en el conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/deepaksingh2293/network-docs-qwen1.5b-lora
- Repositorio de entrenamiento y guia: https://github.com/singhdeepaks2293/network-docs-llm
- Repositorio del sistema RAG: https://github.com/singhdeepaks2293/network-docs-rag
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
