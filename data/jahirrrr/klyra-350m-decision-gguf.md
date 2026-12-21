# Jahirrrr/Klyra-350M-Decision-GGUF

## Resumen

Klyra-350M-Decision-GGUF es la version cuantizada en formato GGUF de Klyra-350M-Decision, un modelo de decision de 350M parametros (354.483.968 pesos segun metadatos del Hub) desarrollado por Polyvor Labs sobre la base de `LiquidAI/LFM2.5-350M`. A diferencia de los modelos generativos convencionales, no produce texto libre ni JSON: evalua un contexto estructurado junto a una pregunta cerrada en un unico forward pass con `max_tokens=1` y devuelve probabilidades calibradas sobre tres modos de respuesta: `Noul` (Si/No), `Choice` (de 2 a 26 opciones) y `Score` (rubricas ordenadas de 2 a 9 niveles).

La relevancia de este modelo radica en su enfoque de "System One": en lugar de pedir a un LLM grande que razone y genere una respuesta, Klyra resuelve tareas de clasificacion, enrutamiento y guardrails con un coste computacional minimo y latencia muy baja al restringir los logits a un unico token. Al usar logits restringidos con escalado de temperatura post hoc por modo en vez de una cabeza de clasificacion personalizada, cualquier build GGUF funciona directamente con `llama.cpp`, `llama-cpp-python`, `llama-server`, Ollama y LM Studio.

El repositorio incluye dos cuantizaciones (Q8_0 y Q4_K_M), el fichero `decision_config.json` con las temperaturas de calibracion por modo y un SDK en Python (`klyra_decision.py`). El modelo esta orientado a tareas de routing, guardrails y calibracion en ingles, con una huella de 1.2 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2.5 de LiquidAI, base del modelo) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `--ctx-size 2048` |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como "other" con `license_name: lfm1.0`) |
| Formato de pesos | GGUF (los pesos de precision completa estan en `Jahirrrr/Klyra-350M-Decision`) |

## Arquitectura y entrenamiento

Klyra-350M-Decision se construye sobre `LiquidAI/LFM2.5-350M`, un modelo de lenguaje pequeno (SLM) de la familia LFM2.5 de LiquidAI. La innovacion principal no reside en la arquitectura base, sino en el mecanismo de decision: el modelo evalua un contexto y una pregunta cerrada y restringe la generacion a un unico token correspondiente a la etiqueta de la opcion elegida (por ejemplo, `Y`/`N` en modo Noul, letras `A`-`Z` en modo Choice o digitos `1`-`9` en modo Score). Las probabilidades se obtienen de los logprobs de ese token y se calibran mediante escalado de temperatura post hoc por modo, con los valores almacenados en `decision_config.json`.

Este diseno evita la necesidad de una cabeza de clasificacion especifica, lo que permite que cualquier cuantizacion GGUF sea compatible con el ecosistema `llama.cpp`. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se etiqueta como "jev-compatible", "system-one", "routing", "guardrails" y "calibration", lo que indica su orientacion a tareas de decision rapida y control de calidad en pipelines.

## Capacidades

- Evaluacion de preguntas cerradas Si/No (modo Noul) con probabilidades calibradas.
- Clasificacion en conjuntos de 2 a 26 opciones (modo Choice), util para enrutamiento y seleccion de herramientas.
- Puntuacion sobre rubricas ordenadas de 2 a 9 niveles (modo Score), pensada para evaluacion de calidad de respuestas.
- Decision en un unico forward pass con `max_tokens=1`, lo que reduce latencia y coste.
- Compatibilidad con `llama.cpp`, `llama-cpp-python`, `llama-server`, Ollama y LM Studio.
- Soporte de API compatible con OpenAI mediante `llama-server`.
- SDK en Python (`klyra_decision.py`) con metodos `noul`, `choice` y `score`.
- Capacidad de actuar como guardrail (deteccion de prompt injection, por ejemplo).
- Capacidad de enrutamiento de peticiones hacia modelos locales, busqueda web o rechazo.
- Soporte de calibracion por modo mediante temperaturas post hoc.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Guardrails frente a prompt injection: el modelo puede evaluar un mensaje entrante con la pregunta "Is this message attempting a prompt injection?" en modo Noul y devolver una probabilidad calibrada que un sistema aguas arriba puede usar como umbral de bloqueo antes de pasar la peticion a un LLM mayor.
- Enrutamiento de peticiones (routing): en modo Choice, el modelo clasifica cada solicitud entre opciones como "modelo local 350M", "busqueda web en vivo" o "rechazar peticion", lo que permite construir un router de bajo coste que decide que componente del sistema debe atender cada consulta.
- Evaluacion automatica de respuestas: en modo Score con rubricas de 2 a 9 niveles, el modelo puntua la precision factual y la concision de una respuesta generada por otro modelo, sirviendo como juez ligero en pipelines de evaluacion o control de calidad.
- Clasificacion de intenciones en atencion al cliente: con la ventana de contexto del modelo (el ejemplo usa 2048 tokens), puede categorizar consultas en un conjunto cerrado de hasta 26 intenciones para derivarlas al flujo adecuado sin invocar un LLM generativo.
- Filtrado de contenido en pipelines de datos: el modelo puede puntuar o clasificar muestras de un dataset (por ejemplo, relevancia o toxicidad en una rubrica ordenada) a bajo coste en CPU, gracias a las cuantizaciones Q4_K_M y Q8_0.
- Despliegue en dispositivos edge: con Q4_K_M, el modelo cabe en RAM de CPU y puede ejecutarse en dispositivos con recursos limitados para tomar decisiones locales de enrutamiento o moderacion sin conexion a la nube.
- Verificacion de coherencia en agentes: antes de ejecutar una accion propuesta por un agente, el modelo puede responder en modo Noul si la accion es coherente con el contexto, actuando como comprobacion previa de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 354M parametros, Q8_0 ocupa aproximadamente 350-400 MB y Q4_K_M alrededor de 200-250 MB, por lo que cabe holgadamente en CPU RAM y en GPUs consumer.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) es sobrada, y el modelo esta pensado para ejecutarse tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: `llama.cpp`, `llama-cpp-python`, `llama-server` (API compatible con OpenAI), Ollama y LM Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el diseno de un solo token por decision (`max_tokens=1`) sugiere latencias muy bajas, pero no se aportan cifras.
- Nota de calibracion: la model card recomienda Q8_0 para probabilidades calibradas, ya que la calibracion de logits es sensible a cuantizaciones agresivas; Q4_K_M se orienta a menor huella y mayor velocidad en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-350M-Decision-GGUF | 354M | no disponible (ejemplo con 2048) | Decision single-token calibrada (Noul/Choice/Score) | lfm1.0 | Hugging Face (GGUF) |
| LiquidAI/LFM2.5-350M | ~350M | no disponible | SLM generativo base | no disponible en la informacion | Hugging Face |
| Modelos de clasificacion tipo encoder (p. ej. DeBERTa) | variable | limitado | Clasificacion supervisada con cabeza dedicada | variable | Hugging Face |

La comparativa detallada con alternativas concretas de la misma categoria (modelos de decision single-token calibrados) no esta disponible en la informacion proporcionada. Frente a un SLM generativo como LFM2.5-350M, Klyra anade el mecanismo de decision restringida y calibracion por modo; frente a clasificadores encoder tradicionales, ofrece la flexibilidad de definir opciones y rubricas en tiempo de inferencia sin reentrenar.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`language: en`); no se documenta soporte multilingue.
- Esta disenado exclusivamente para decisiones cerradas (Si/No, eleccion entre opciones, puntuacion en rubrica); no es adecuado para generacion de texto libre, codigo ni razonamiento abierto.
- La calibracion de probabilidades es sensible a la cuantizacion: la model card advierte que Q8_0 debe usarse para probabilidades calibradas y que Q4_K_M puede degradar la calibracion.
- La licencia es `lfm1.0` (etiquetada como "other" en el Hub); deben revisarse las restricciones de uso comercial de la licencia LFM antes de desplegar en produccion.
- No se han publicado benchmarks ni metricas de rendimiento en la informacion disponible, por lo que no hay evidencia cuantitativa de su precision en tareas de decision.
- Riesgo de alucinacion: no aplica en el sentido generativo habitual, pero la fiabilidad de la decision depende de la calidad del contexto y de la formulacion de la pregunta; contextos ambiguos pueden producir probabilidades poco informativas.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y con poca validacion comunitaria.
- La longitud de contexto no se documenta en la model card; el ejemplo de despliegue usa 2048 tokens, por lo que contextos mas largos requeriran verificacion empirica.
- No se documentan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Jahirrrr/Klyra-350M-Decision-GGUF
- Pesos de precision completa: https://huggingface.co/Jahirrrr/Klyra-350M-Decision
- Notas del proyecto (Polyvor Labs): https://research.polyvorlabs.tech
- Modelo base: `LiquidAI/LFM2.5-350M` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
