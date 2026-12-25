# ANTRUhub/ANTRU-2-Pilot

## Resumen

ANTRU 2 Pilot v0.2 es un ajuste fino (fine-tune) del modelo vision-lenguaje Qwen3-VL-8B-Instruct, publicado por ANTRUhub como preview de una serie iterativa de modelos orientados a agentes de codigo locales. El modelo parte de aproximadamente 8.190 millones de parametros, mantiene la ventana de contexto y la arquitectura del modelo base, y anade capacidades de seleccion de herramientas (tool calling), edicion de repositorios y lectura de capturas de pantalla. Se distribuye unicamente en formato GGUF para llama.cpp y herramientas compatibles, y su licencia es Apache-2.0, la misma del modelo base.

La relevancia de este modelo reside en que el ajuste se ha realizado con QLoRA (cuantizacion de 4 bits, rango 32) sobre conjuntos de datos publicos de agentes y trayectorias de codigo —Nemotron-SFT-OpenCode-v1, SWE-Next-SFT-Trajectories, SWE-Hero-openhands-trajectories y GUI-360— y muestra mejoras cuantificadas sobre el modelo base en seleccion de herramientas (49,0 % frente a 30,6 %) y formato valido de llamadas a herramientas (87,8 % frente a 38,8 %). El modelo se presenta explicitamente como una version temprana y el propio autor documenta limitaciones significativas en la generacion exacta de argumentos (7,1 %) y en la interaccion con interfaces graficas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL) |
| Parametros totales | 8.190.735.360 (aproximadamente 8,2B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (solo se indica formato GGUF; el ajuste se hizo con QLoRA de 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, LM Studio y otras herramientas GGUF) |

## Arquitectura y entrenamiento

ANTRU 2 Pilot v0.2 se construye sobre Qwen3-VL-8B-Instruct, un transformer multimodal de aproximadamente 8,2 mil millones de parametros que procesa entradas de texto e imagen. El ajuste se realizo mediante QLoRA con cuantizacion de 4 bits y rango 32, entrenado en GPUs gratuitas de Kaggle en sesiones cortas que reanudan desde puntos de control. No se dispone de informacion sobre el numero total de tokens utilizados, la composicion exacta del dataset de ajuste ni si hubo tecnicas de RLHF o DPO adicionales.

El entrenamiento es incremental: v0.2 se entrena sobre v0.1, que a su vez se centro en el uso de la aplicacion de agente OpenCode, la edicion de repositorios y la recuperacion de errores. Los datos de v0.2 se orientan a correcciones de codigo verificadas por ejecucion y acciones GUI en Windows a partir de capturas de pantalla. Se han publicado varios "skills" (programas Python con instrucciones) para compensar debilidades detectadas, como name-magnet, guess-first, scent-trail, zoom-ladder, fact-notebook y web-scout; el autor indica que estos skills no modifican los pesos del modelo y que su eficacia se probo con Claude Haiku 5.5 como sustituto, no con ANTRU 2 Pilot.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa texto e imagenes (capturas de pantalla, disenos de interfaz, diagramas).
- Tool calling / function calling: entrenado especificamente para elegir la herramienta correcta y emitir llamadas validas en formato correcto (87,8 % de llamadas validas en las pruebas del autor).
- Uso como agente: pensado para integrarse en aplicaciones como OpenCode, con soporte para edicion de repositorio, recuperacion de errores y tareas multi-paso.
- Codigo: correccion y edicion de codigo en repositorios, entrenado con datos de trayectorias SWE (SWE-Next, SWE-Hero).
- Vision aplicada a GUI: lectura de capturas de pantalla para la interaccion con interfaces; el propio autor advierte de que el clic preciso es debil (4 % en su prueba).
- Multilingue limitado: solo ingles.
- Skills opcionales (no integrados en pesos): memoria entre sesiones, busqueda web, zoom iterativo sobre la pantalla, verificacion de comandos.

## Casos de uso

- Agente de codigo en terminal o editor: ANTRU 2 Pilot puede integrarse en OpenCode o en un pipeline local para editar archivos, proponer parches y seleccionar comandos; su tasa de 87,8 % de llamadas validas lo hace adecuado para flujos donde el formato de la llamada debe ser parseable.
- Revision de repositorios con verificacion de ejecucion: el modelo se ha ajustado con trayectorias SWE verificadas y puede participar en tareas donde cada paso del agente se comprueba ejecutando pruebas; su porcentaje de acierto en seleccion de herramienta (49 %) conviene combinarlo con bucles de validacion en CI.
- Asistente de resolucion de errores en sesiones largas: los skills scent-trail y guess-first (si se instalan) permiten retener fix correctos y descartar pasos repetidos en tareas largas de depuracion.
- Analisis de capturas de pantalla para tareas de documentacion: el modelo puede describir capturas de interfaces, disenos o diagramas para generar documentacion tecnica, aunque la interaccion click es limitada.
- Automatizacion parcial de tareas GUI en Windows: dado el bajo porcentaje en clic, es mas realista usar el modelo para localizar el elemento o redactar la secuencia de acciones, y delegar el clic a un script o a un sistema externo.
- Chatbot tecnico local con vision: gracias al formato GGUF y a 8,2B parametros, puede ejecutarse en equipos consumer con GPU modestas para responder preguntas sobre imagenes de productos, errores de consola o diagramas.
- Investigacion de bibliotecas y APIs: combinado con el skill web-scout, puede consultar paquetes npm, proyectos de GitHub y documentacion reciente antes de responder, mitigando el problema de conocimiento congelado.

## Benchmarks y rendimiento

El autor publica resultados comparativos sobre 49 turnos de agente en un conjunto de retencion, con el mismo conjunto para los tres modelos:

| Prueba | Qwen3-VL-8B (base) | ANTRU 2 Pilot v0.1 | ANTRU 2 Pilot v0.2 |
|---|---|---|---|
| Herramienta correcta elegida | 30,6 % | 28,6 % | 49,0 % |
| Llamada a herramienta valida (formato) | 38,8 % | 67,3 % | 87,8 % |
| Argumentos de herramienta exactos | 2,7 % | 6,0 % | 7,1 % |
| Clic GUI correcto | No disponible | No disponible | 4 % (mencionado en el texto del autor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantizacion de 4 bits (Q4) y 8-9 GB en 8 bits; el repo ocupa 12,9 GB en total, lo que corresponde a una o mas cuantizaciones GGUF.
- GPU recomendadas: por tamano (8,2B), puede ejecutarse en GPU consumer como RTX 3060 12 GB, RTX 4070/4080/4090 y en GPUs de datacenter como A100, H100 o L40S.
- Cabe en GPU consumer: si, en cualquiera con al menos 8 GB de VRAM en cuantizacion 4 bits; en 8 bits requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, LM Studio y otras herramientas GGUF compatibles; el autor no menciona vLLM, Ollama ni TGI en la documentacion disponible, aunque el formato GGUF es compatible con ecosistema llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en seleccion de herramienta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANTRU 2 Pilot v0.2 | 8,2B | No disponible | 49,0 % (49 turnos, prueba propia del autor) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-VL-8B-Instruct (base) | 8,2B | No disponible | 30,6 % (mismo conjunto) | Apache-2.0 | Hugging Face |
| Modelos de agentes de codigo de otros desarrolladores | No disponible | No disponible | No disponible | No disponible | No disponible |

No se tienen datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Generacion exacta de argumentos debil: solo el 7,1 % de los argumentos de herramienta coinciden exactamente, lo que puede provocar errores en llamadas reales a herramientas.
- Interaccion GUI limitada: el autor reporta solo un 4 % de acierto en clic sobre pantalla; el modelo es un preview y no esta listo para computer use autonomo.
- Solo ingles: no soporta espanol ni otros idiomas en la documentacion.
- Riesgo de alucinacion: el autor incluye el skill guess-first precisamente porque el modelo "se equivoca con confianza"; conviene validar todas las salidas en produccion.
- Preview, no version final: la serie preve v0.3 y v0.4 con datos de agentes y GUI; el propio autor advierte de que no es una version estable.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base Qwen3-VL-8B-Instruct debe verificarse y heredarse.
- Formato unico: solo se ofrece GGUF; no hay pesos en safetensors ni versiones de precision completa en la informacion disponible.
- Los "skills" no forman parte del modelo: se distribuyen como archivos separados y su eficacia no se ha medido con ANTRU 2 Pilot.

## Enlaces

- Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-2-Pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper relacionado (Iterative Narrowing): https://arxiv.org/abs/2411.13591
- Dataset nvidia/Nemotron-SFT-OpenCode-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
- Dataset TIGER-Lab/SWE-Next-SFT-Trajectories: https://huggingface.co/datasets/TIGER-Lab/SWE-Next-SFT-Trajectories
- Dataset nvidia/SWE-Hero-openhands-trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- Dataset vyokky/GUI-360: https://huggingface.co/datasets/vyokky/GUI-360
