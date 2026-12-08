# Micrinf/Qwen4-35B-A3B-Trellis-4bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-4bit-Mac es una cuantizacion del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario Micrinf y aplica una compresion de aproximadamente 4,5 bits de media mediante su propia tecnica de cuantizacion llamada Trellis, con el objetivo declarado de que el modelo quepa y funcione en un Mac de 32 GB de memoria. El modelo base tiene 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, lo que explica el sufijo A3B.

La relevancia de esta ficha esta en que demuestra una via practica para ejecutar un MoE de 35B en hardware de consumo Apple Silicon, algo que el modelo original en precision completa no permite. El autor afirma que el modelo usa como maximo unos 26 GB de RAM, cargando solo las partes necesarias y leyendo el resto desde el SSD, y que mantiene una divergencia respecto al original (KL) de 0,024.

La propuesta esta muy acotada: solo texto, solo coreano e ingles, y solo ejecutable con la aplicacion propietaria Micrinf, que expone una API compatible con OpenAI y Anthropic. No funciona en LM Studio, Ollama ni llama.cpp. La licencia se hereda del modelo base, que no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 128K tokens (segun el autor) |
| Tipos de cuantizacion | Trellis, ~4,5 bits de media |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | La misma que el modelo base Qwen/Qwen4-35B-A3B (no detallada) |
| Formato de pesos | Formato propio de Micrinf (libreria trellis); no compatible con GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token a costa de un mayor uso de memoria. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento de aproximadamente 4,5 bits de media mediante la tecnica Trellis, desarrollada por Micrinf, y empaqueta los pesos en un formato propio que solo interpreta su aplicacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, mas alla de lo que pueda publicar la model card oficial de Qwen/Qwen4-35B-A3B, que no forma parte de la informacion proporcionada. El autor reporta una divergencia KL de 0,024 respecto al modelo original, lo que sugiere que la cuantizacion preserva razonablemente el comportamiento del base, aunque sin datos detallados por tarea.

La innovacion principal es el esquema de carga bajo demanda: el repositorio ocupa 48,8 GB, pero solo se mantienen en RAM las partes necesarias (hasta unos 26 GB), leyendo el resto desde SSD. El autor describe un modo de "pensamiento" activable con el comando `/effort high`, aunque no detalla su implementacion interna ni si usa etiquetas think.

## Capacidades

- Generacion de texto en coreano e ingles, con enfasis declarado en codigo.
- Razonamiento y conocimiento experto, medido con KMMLU-Pro y MMLU-Pro.
- Seguimiento de instrucciones, medido con IFEval.
- Modo de pensamiento opcional (`/effort high`) para preguntas dificiles; por defecto opera en modo rapido sin pensamiento.
- Servidor local compatible con las APIs de OpenAI y Anthropic, lo que permite conectarlo a herramientas como Zed, OpenCode o Claude Code.
- Interfaz de terminal (`micrinf`, `micrinf -p`, `micrinf download`) y aplicacion de escritorio con icono en la barra de menu.
- Sin soporte de vision, audio ni imagen: solo texto.
- Sin soporte de otros idiomas distintos del coreano y el ingles.

## Casos de uso

- Asistencia de programacion en local: el modelo esta orientado a codigo y expone una API compatible con OpenAI/Anthropic, por lo que puede conectarse a editores como Zed u OpenCode y usarse sin enviar codigo a la nube, siempre en un Mac con M5 y 32 GB.
- Chat de conocimiento en ingles y coreano: con 81,0% en MMLU-Pro y 68,4% en KMMLU-Pro en modo sin pensamiento, es adecuado para consultas generales y profesionales en esos dos idiomas en un entorno de escritorio.
- Procesamiento de documentos largos: la ventana de 128K tokens y una velocidad de lectura de prompts de unos 1.200 tokens/s permiten resumir o consultar documentos extensos sin salir del equipo.
- Automatizacion de tareas con agentes: el servidor local compatible con OpenAI permite integrarlo en flujos multi-paso y pipelines de herramientas que ya hablan ese protocolo.
- Prototipado y evaluacion de modelos MoE en Apple Silicon: sirve para investigadores que quieran medir el comportamiento de un MoE de 35B/3B activos en hardware de consumo antes de invertir en GPU.
- Uso offline y con privacidad: al ejecutarse integramente en local, encaja en escenarios donde no se permite enviar datos a servicios externos, como borradores internos o analisis de texto confidencial en ingles o coreano.
- Educacion y demostraciones: la instalacion via DMG y la descarga guiada del modelo facilitan talleres o demos sobre cuantizacion y despliegue local de MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en modo sin pensamiento (thinking off):

| Benchmark | Resultado |
|---|---|
| KMMLU-Pro (conocimiento experto en coreano) | 68,4% |
| MMLU-Pro (conocimiento en ingles) | 81,0% |
| IFEval (seguimiento de instrucciones) | 77,6% |
| Divergencia KL respecto al modelo original | 0,024 |

No se han publicado resultados de benchmarks en modo pensamiento ("thinking-mode scores are being measured"). No hay comparaciones con otros modelos en la informacion disponible.

Rendimiento medido en un M5 MacBook Air de 32 GB:

| Metrica | Valor |
|---|---|
| Velocidad de generacion | ~50 tokens/s (~30-34 en sesiones largas por calor) |
| Velocidad de lectura de prompt | ~1.200 tokens/s |
| Tiempo de arranque | ~4-8 s |
| RAM maxima | ~26 GB |
| Tamano del repositorio | 48,8 GB |

## Requisitos de hardware

- Mac con Apple M5 o posterior; en la informacion no se garantiza funcionamiento en M1, M2, M3 o M4.
- Memoria unificada de 32 GB o mas.
- macOS 26 o posterior.
- Unos 45 GB de disco libre (el repositorio ocupa 48,8 GB).
- Uso de RAM estimado en un maximo de ~26 GB gracias a la carga bajo demanda desde SSD.
- No cabe en GPUs de consumo tipo RTX 4090 en su formato actual: los pesos estan en formato propietario y solo los lee la aplicacion Micrinf.
- Opciones de despliegue: exclusivamente la aplicacion Micrinf (DMG desde GitHub) y su CLI; no es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Servidor local compatible con OpenAI y Anthropic mediante `micrinf start`.
- Latencia y throughput: ~50 tokens/s de generacion y ~1.200 tokens/s de lectura de prompt en M5 MacBook Air de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-4bit-Mac | 35B totales / 3B activos | 128K | ko, en | La del modelo base (no detallada) | Solo Micrinf en Apple Silicon M5+ |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Ecosistema estandar (segun el modelo base) |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo texto: no admite imagenes, video ni audio.
- Solo coreano e ingles; el autor indica explicitamente que no responde en chino, japones u otros idiomas.
- Dependencia total de la aplicacion Micrinf: los pesos no se abren en LM Studio, Ollama, llama.cpp ni otras herramientas estandar, lo que limita la portabilidad y la integracion en infraestructura existente.
- Requiere hardware muy reciente (M5 o posterior) y macOS 26, lo que excluye la mayoria del parque actual de Macs.
- El modo sin pensamiento es mas rapido pero puede fallar en preguntas de conocimiento, como historia; el autor recomienda activar el modo pensamiento cuando la precision importa.
- Riesgo de alucinacion en preguntas factuales, reconocido implicitamente por el autor al advertir sobre el modo rapido.
- La cuantizacion a ~4,5 bits introduce una divergencia respecto al original (KL 0,024); no se detalla el impacto por tarea.
- La licencia hereda la del modelo base, que no se especifica en la informacion disponible; conviene verificar las condiciones de uso comercial en la model card de Qwen/Qwen4-35B-A3B antes de desplegarlo en produccion.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente de los resultados reportados.
- El rendimiento termico degrada la velocidad en sesiones largas (de ~50 a ~30-34 tokens/s).
- No se han publicado resultados del modo pensamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-4bit-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub de Micrinf: https://github.com/Micrinf/micrinf
- Descargas de la aplicacion Micrinf: https://github.com/Micrinf/micrinf/releases
