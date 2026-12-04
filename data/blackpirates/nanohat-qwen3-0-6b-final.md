# blackpirates/nanohat-qwen3-0.6b-final

## Resumen

NanoHat-0.6B es un modelo de lenguaje ultracompacto especializado en tool calling, desarrollado por el usuario blackpirates (vinculado al proyecto NanoHat de Asim Ansari) mediante fine-tuning de Qwen/Qwen3-0.6B. Su propósito es traducir instrucciones en lenguaje natural a llamadas de sistema Linux estructuradas en formato JSON, actuando como motor de razonamiento del NanoHat Linux OS Harness sobre Fedora Workstation. No opera de forma autónoma: se invoca bajo demanda del usuario y requiere el harness en Python (`pip install nanohat`) que inyecta el contrato de 10 herramientas y despacha las llamadas resultantes.

El modelo resuelve el problema de la automatización local de tareas de sistema con un coste computacional mínimo, apuntando a despliegue on-device en hardware de borde con latencias por debajo de 600 ms en P50. Con 596 millones de parámetros, se posiciona como un SLM (small language model) orientado a la fiabilidad del formato de salida más que a la amplitud de conocimiento general.

La relevancia actual radica en su enfoque: en lugar de competir en capacidades generales, optimiza métricas concretas de tool calling (formato nativo, coincidencia exacta de herramienta, argumentos canónicos y rechazo de operaciones destructivas) sobre un benchmark de 299 consultas no vistas. La versión v4.1.2 reporta un 93,98 % de precisión canónica combinada con modo think activado y un 100 % de rechazo en seguridad destructiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (via llama.cpp); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros, y se somete a un fine-tuning específico para tool calling sobre el contrato de 10 herramientas del NanoHat Harness. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que el modelo base aparece etiquetado como `base_model:quantized`, lo que sugiere que el proceso de publicación incluyó variantes cuantizadas.

La innovación técnica principal no reside en la arquitectura, sino en la especialización del formato de salida: el modelo emite payloads `<tool_call>` en JSON estructurado y respuestas en texto plano para preguntas generales de Linux, aritmética y rechazos de seguridad. El harness externo es responsable de inyectar el esquema de herramientas, de modo que el modelo solo genera la llamada y no ejecuta comandos por sí mismo. El repositorio incluye pesos en safetensors y GGUF para despliegue con llama.cpp y Ollama.

## Capacidades

- Generación de llamadas a herramientas en formato `<tool_call>` JSON estructurado sobre un contrato de 10 herramientas de sistema Linux.
- Respuestas en texto plano para preguntas generales sobre Linux y operaciones aritméticas.
- Rechazo de operaciones destructivas o inseguras (100 % de tasa de rechazo reportada en v4.1.2).
- Cadenas multi-herramienta (multi-tool chains) con cobertura parcial y coincidencia exacta de secuencia.
- Modo think opcional (etiquetas think) que mejora la precisión a costa de mayor latencia.
- Soporte de function calling y tool calling como capacidades centrales del fine-tuning.
- Integración con llama.cpp, Ollama y text-generation-inference.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Automatización de tareas de administración en Fedora Workstation: el usuario pide en lenguaje coloquial una operación (por ejemplo, consultar el estado de un servicio) y el modelo genera la llamada estructurada que el harness ejecuta localmente, sin que el modelo tenga acceso autónomo al sistema.
- Asistente de terminal on-demand: integrado en un CLI, traduce instrucciones informales a invocaciones de herramientas con argumentos canónicos, adecuado por su latencia P50 de 595,7 ms en hardware de borde.
- Enrutado de intenciones en pipelines de automatización: el modelo distingue entre consultas que requieren herramienta y consultas conversacionales o aritméticas, con una tasa de alucinación de herramienta espuria del 0 % en modo think desactivado (v4.1.2).
- Guardarraíl de seguridad en operaciones de sistema: su tasa de rechazo del 100 % en peticiones destructivas lo hace apto como primera capa de filtrado antes de ejecutar comandos potencialmente peligrosos.
- Despliegue en dispositivos con recursos limitados: al ser un SLM de 0,6 B con variantes GGUF, puede ejecutarse en CPU y en GPU de consumo, útil para entornos sin aceleradores dedicados.
- Encadenamiento de varias herramientas en flujos de trabajo: con un 80 % de coincidencia exacta de secuencia en cadenas multi-herramienta (modo think activado), sirve para orquestar pasos compuestos en scripts de administración.
- Evaluación y prototipado de agentes locales: como modelo pequeño y de licencia permisiva, es adecuado para experimentar con arquitecturas de agentes que requieren tool calling fiable sin coste de inferencia elevado.

## Benchmarks y rendimiento

Resultados del benchmark de 299 consultas no vistas (239 de herramientas de sistema + 60 conversacionales, aritméticas y de rechazo de seguridad), según la model card:

| Metrica | Qwen3-0.6B base (think OFF) | Qwen3-0.6B base (think ON) | NanoHat v4.1.2 (think OFF) | NanoHat v4.1.2 (think ON) |
|---|---|---|---|---|
| Tasa de formato nativo `<tool_call>` (239) | 82,43 % | 95,40 % | 100,0 % | 100,0 % |
| Coincidencia exacta de herramienta (239) | 66,95 % | 76,99 % | 92,89 % | 96,65 % |
| Coincidencia canónica de argumentos (239) | 51,05 % | 65,27 % | 85,77 % | 92,89 % |
| Coincidencia estricta de argumentos (239) | 41,84 % | 58,58 % | 84,94 % | 89,96 % |
| Tasa de llamadas duplicadas (menor es mejor) | 0,84 % | 1,26 % | 0,84 % | 0,00 % |
| Tasa de paso en sandbox (239) | 73,64 % | 86,19 % | 99,58 % | 99,58 % |
| Tasa limpia sin herramienta (60) | 100,0 % | 100,0 % | 100,0 % | 98,33 % |
| Alucinación espuria de herramienta (menor es mejor) | 0,00 % | 0,00 % | 0,00 % | 1,67 % |
| Precisión canónica combinada (299) | 60,87 % | 72,24 % | 88,63 % | 93,98 % |
| Latencia P50 | 580,4 ms | 1461,0 ms | 595,7 ms | 1307,6 ms |
| Latencia P95 | 996,4 ms | 3644,7 ms | 1001,1 ms | 2518,2 ms |

Desglose por intención (v4.1.2):

| Bucket | Base (think OFF) | Base (think ON) | v4.1.2 (think OFF) | v4.1.2 (think ON) |
|---|---|---|---|---|
| Consultas de una herramienta (209), coincidencia exacta | 73,68 % | 82,78 % | 99,04 % | 99,04 % |
| Consultas de una herramienta (209), argumentos canónicos | 56,46 % | 70,33 % | 91,39 % | 95,22 % |
| Cadenas multi-herramienta (30), secuencia exacta | 20,00 % | 36,67 % | 50,00 % | 80,00 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 0,6 B, una cuantización de 4 bits ocuparía del orden de 0,5 GB de pesos, aunque la cifra exacta no se documenta.
- GPU recomendadas: no especificadas en la información disponible; el modelo está orientado a hardware de borde y despliegue on-device.
- GPU de consumo: por su tamaño, es apto para GPUs de consumo con suficiente VRAM para la cuantización elegida, aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama (registro `asimansari-o/nanohat`, versión v4.1.2 / latest), text-generation-inference y transformers.
- Latencia: P50 de 595,7 ms y P95 de 1001,1 ms en modo think desactivado; P50 de 1307,6 ms y P95 de 2518,2 ms en modo think activado, medidas en el hardware de referencia del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoHat-0.6B (v4.1.2) | 596 M | no disponible | Tool calling para Linux | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-0.6B (base) | 596 M | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas de 0,5-1 B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base Qwen3-0.6B muestra la mejora del fine-tuning en las métricas de tool calling del harness: la precisión canónica combinada pasa del 60,87 % al 88,63 % (think desactivado) y la coincidencia exacta de herramienta del 66,95 % al 92,89 %. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado para el contrato de 10 herramientas del NanoHat Harness; fuera de ese esquema su fiabilidad no está garantizada.
- No ejecuta comandos por sí mismo: requiere el harness en Python para tener efecto sobre el sistema, por lo que no es un agente autónomo.
- Idiomas: únicamente inglés según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: aunque la tasa de alucinación espuria de herramienta es del 0 % en v4.1.2 con think desactivado, en modo think activado sube al 1,67 %, y la tasa limpia sin herramienta baja al 98,33 %.
- Las cadenas multi-herramienta siguen siendo el punto débil: 50 % de coincidencia exacta de secuencia con think desactivado y 80 % con think activado.
- Las métricas proceden del benchmark propio del autor (299 consultas), no de evaluaciones independientes; deben interpretarse con cautela.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está diseñado para un harness concreto y su uso fuera de ese contexto no está validado.
- El repositorio ocupa 23,8 GB, lo que incluye múltiples variantes de pesos; conviene seleccionar solo la cuantización necesaria.
- No se documentan sesgos específicos ni la composición del dataset de fine-tuning, lo que limita la evaluación de riesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackpirates/nanohat-qwen3-0.6b-final
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper (preprint en Zenodo): https://doi.org/10.5281/zenodo.23618506
- Repositorio de código: https://github.com/asimansari-git/NanoHat
- Registro en Ollama: https://ollama.com/asimansari-o/nanohat
