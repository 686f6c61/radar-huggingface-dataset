# blackpirates/nanohat-0.6b

## Resumen

NanoHat-0.6B es un modelo de lenguaje compacto (596.049.920 parámetros) especializado en tool calling, desarrollado por el usuario blackpirates como motor de razonamiento del arnés NanoHat Linux OS Harness sobre Fedora Workstation. Se trata de un ajuste fino de Qwen/Qwen3-0.6B orientado a traducir instrucciones en lenguaje natural a llamadas de sistema Linux estructuradas en JSON, emitiendo etiquetas tool_call cuando corresponde o respuestas en texto plano para preguntas generales, aritmética y rechazos de seguridad.

El modelo no opera de forma autónoma en segundo plano: funciona bajo demanda, cuando el usuario lo invoca. Por sí solo genera los payloads JSON de tool call, pero para ejecutar comandos en la máquina debe emparejarse con el CLI Python NanoHat (`pip install nanohat`), que inyecta el contrato de esquema de 10 herramientas y despacha las llamadas localmente. Su relevancia radica en que demuestra que un SLM de menos de 1.000 millones de parámetros, cuantizado y ejecutable en CPU, puede alcanzar tasas de acierto en tool calling muy superiores a su modelo base.

La versión de referencia es la v4.1.2, publicada como `nanohat:latest` en el registro de Ollama, con licencia Apache 2.0, soporte de inglés y pesos en safetensors y GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (disponible en el repositorio); niveles concretos no disponibles |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 0,6 mil millones de parámetros, y se ajusta mediante fine-tuning supervisado para la tarea específica de generación de tool calls. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se especifican innovaciones arquitectónicas propias más allá de la herencia del modelo base.

El rasgo técnico distintivo es la especialización en un contrato cerrado de 10 herramientas del arnés NanoHat, con emisión de payloads JSON dentro de etiquetas tool_call y soporte de un modo de razonamiento opcional controlado por etiquetas think. El autor reporta que el ajuste fino eleva la tasa de formato nativo de tool_call del 82,43% (base, think desactivado) al 100% en todas las versiones de NanoHat, y que la v4.1.2 corrige regresiones de seguridad y de cadenas multi-herramienta de iteraciones anteriores.

## Capacidades

- Generación de tool calls y function calls estructurados en JSON para un esquema de 10 herramientas de sistema Linux.
- Respuestas en texto plano para preguntas generales sobre Linux y aritmética.
- Rechazos de seguridad ante peticiones destructivas (100% de tasa de rechazo reportada en la versión v4.1.2).
- Cadenas multi-herramienta (secuencias de varias llamadas para una sola petición).
- Modo de razonamiento opcional mediante etiquetas think, activable o desactivable.
- Ejecución local en dispositivo (on-device) mediante llama.cpp y Ollama.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni agentes autónomos en segundo plano.

## Casos de uso

- Automatización de tareas de administración en Fedora: el usuario pide en lenguaje coloquial una operación (por ejemplo, consultar el estado de un servicio) y el modelo emite el tool call JSON que el arnés NanoHat ejecuta localmente, sin necesidad de recordar la sintaxis exacta del comando.
- Asistentes de terminal integrados: al ser un SLM de 0,6B con latencia P50 de 595,7 ms en hardware de borde, puede incorporarse en un CLI interactivo que responda en menos de un segundo por consulta.
- Despliegue en equipos sin GPU: su tamaño permite inferencia en CPU vía llama.cpp u Ollama, adecuado para estaciones de trabajo modestas o entornos de escritorio.
- Enseñanza y demostración de tool calling: sirve como ejemplo reproducible de ajuste fino de un modelo base pequeño para una tarea estructurada, con benchmarks publicados y código abierto.
- Filtrado y validación de seguridad en pipelines de automatización: su tasa de rechazo del 100% ante peticiones destructivas permite usarlo como primera capa de comprobación antes de ejecutar comandos sensibles.
- Pruebas de integración de arneses de agentes: el par modelo más CLI permite validar contratos de esquema de herramientas y flujos multi-paso en un entorno controlado y de bajo coste.

## Benchmarks y rendimiento

Evaluación sobre 299 consultas no vistas (239 de herramientas de sistema y 60 conversacionales, aritméticas y de rechazo de seguridad), ejecutada a través del arnés NanoHat:

| Métrica | Qwen3-0.6B base (think OFF) | Qwen3-0.6B base (think ON) | NanoHat v4.1.2 (think OFF) | NanoHat v4.1.2 (think ON) |
|---|---|---|---|---|
| Tasa de formato nativo tool_call (239) | 82,43% | 95,40% | 100,0% | 100,0% |
| Coincidencia exacta de herramienta (239) | 66,95% | 76,99% | 92,89% | 96,65% |
| Coincidencia canónica de argumentos (239) | 51,05% | 65,27% | 85,77% | 92,89% |
| Coincidencia estricta de argumentos (239) | 41,84% | 58,58% | 84,94% | 89,96% |
| Tasa de llamadas duplicadas (menor es mejor) | 0,84% | 1,26% | 0,84% | 0,00% |
| Tasa de paso en sandbox (239) | 73,64% | 86,19% | 99,58% | 99,58% |
| Tasa limpia sin herramientas, cero alucinaciones (60) | 100,0% | 100,0% | 100,0% | 98,33% |
| Tasa de alucinación de herramienta espuria (menor es mejor) | 0,00% | 0,00% | 0,00% | 1,67% |
| Precisión canónica combinada (299) | 60,87% | 72,24% | 88,63% | 93,98% |
| Latencia P50 | 580,4 ms | 1461,0 ms | 595,7 ms | 1307,6 ms |
| Latencia P95 | 996,4 ms | 3644,7 ms | 1001,1 ms | 2518,2 ms |

Desglose por tipo de consulta (v4.1.2, think OFF / think ON): coincidencia exacta de herramienta en consultas de herramienta única (209) del 99,04% en ambos modos; coincidencia canónica de argumentos del 91,39% / 95,22%; coincidencia exacta de secuencia en cadenas multi-herramienta (30) del 50,00% / 80,00%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 596 millones de parámetros, una cuantización de 4 bits ocupa aproximadamente 0,4 GB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecución en CPU (on-device) y las latencias reportadas (P50 de 595,7 ms) corresponden a hardware de borde.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de memoria libre según cuantización; también en CPU.
- Opciones de despliegue: llama.cpp, Ollama (registro `asimansari-o/nanohat`), transformers y text-generation-inference (según los tags del repositorio).
- Latencia y throughput: P50 de 595,7 ms y P95 de 1001,1 ms con think desactivado; P50 de 1307,6 ms y P95 de 2518,2 ms con think activado, medidos a través del arnés NanoHat. Throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoHat-0.6B (v4.1.2) | 596 M | No disponible | Tool calling para Linux | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-0.6B (base) | 596 M | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base muestra la ganancia del ajuste fino: la precisión canónica combinada pasa del 60,87% al 88,63% con think desactivado, y la coincidencia exacta de herramienta del 66,95% al 92,89%. No se dispone de datos de otros SLM especializados en tool calling para una comparativa adicional.

## Limitaciones y advertencias

- El modelo solo emite los payloads de tool call; sin el arnés NanoHat no ejecuta comandos en el sistema.
- El contrato está cerrado a 10 herramientas del arnés; fuera de ese esquema su utilidad es limitada.
- Soporte exclusivo del inglés; no se documentan otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar conversaciones largas.
- Riesgo de alucinación de herramienta espuria: 0% con think desactivado, pero 1,67% con think activado en las 60 consultas no relacionadas con herramientas.
- La tasa de coincidencia exacta en cadenas multi-herramienta cae al 50% con think desactivado (80% con think activado), por lo que las secuencias complejas requieren verificación.
- El modo think incrementa la latencia P50 de 595,7 ms a 1307,6 ms y la P95 a 2518,2 ms.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- Los benchmarks proceden del propio autor y del arnés asociado; no hay validación independiente disponible.
- El repositorio ocupa 23,8 GB, lo que sugiere múltiples artefactos de cuantización; conviene descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/blackpirates/nanohat-0.6b
- Paper (preprint en Zenodo): https://doi.org/10.5281/zenodo.23618506
- Repositorio de código NanoHat: https://github.com/asimansari-git/NanoHat
- Registro de Ollama: https://ollama.com/asimansari-o/nanohat
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
