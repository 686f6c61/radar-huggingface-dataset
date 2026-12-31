# dodle/noesis

## Resumen

Noesis es un agente software escrito en Python que selecciona acciones mediante reglas, objetivos y memoria, y que incluye un formato de modelo propio (`.dodl`) del que se puede exportar una variante en GGUF. Lo desarrolla el usuario «dodle» y se publica en Hugging Face con licencia MIT. No es un modelo de lenguaje entrenado a gran escala, sino un motor de política de acciones («stateful-agent») que puede entrenarse para imitar reglas y al que se le puede conectar opcionalmente un modelo de lenguaje externo para generar respuestas.

El interés del proyecto radica en su naturaleza autocontenida: funciona con Python 3.11+ con NumPy opcional, arranca con un modelo ya incluido (`noe-model.dodl`) y expone una API mínima (`AIEngine`, `step()`, `export_model()`, `load_model_file()`). Además plantea una arquitectura poco habitual de proveedores externos para biocómputo y computación cuántica, con lista blanca de operaciones, clave bearer y aprobación humana obligatoria por ejecución.

Los metadatos del Hub declaran 676 parámetros de pesos completos y un repositorio de 0.0 GB de tamaño, lo que confirma que se trata de un artefacto ligero orientado a demostraciones de agentes con estado más que a inferencia de lenguaje general. Sus acciones son exclusivamente pasos de simulación dentro del proceso Python.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de agentes con estado: política de acciones entrenable combinada con reglas, objetivos y memoria; formato de pesos propio (`.dodl`) con exportación a GGUF |
| Parámetros totales | 676 (según metadatos del Hub); no hay desglose por capas |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; la memoria es una lista de estado/memoria sin ventana de contexto definida, con recuperación por solapamiento de palabras |
| Tipos de cuantización | El nombre de fichero `noe-model.F32.gguf` indica exportación en F32 a GGUF; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible; el emparejamiento de memoria se basa en solapamiento de palabras, sin datos de idiomas evaluados |
| Licencia | MIT |
| Formato de pesos | `.dodl` (formato propietario con estado persistido) y `.F32.gguf` |

## Arquitectura y entrenamiento

Cada llamada a `step()` lee la entrada y el estado actual, elige una acción (las reglas y los objetivos elegibles pueden sobrescribir la política entrenada), y actualiza estado, memoria, reglas y el registro de resultados de acciones. Los pesos de la red no se entrenan durante un step. La instantánea de trabajo (`workspace snapshot`) registra qué decidió, predijo y observó el agente, e incluye el bloque `workspace.presentSelf` con los campos `here` (la entrada, no una ubicación física), `now` (marca temporal y ciclo de step) y `self` (estado previo a la acción, acción anterior y señales bio simuladas). Este bloque es consecuencia del marco Present Self Theory, se guarda con el modelo y se difunde en la instantánea, pero no influye en la selección de acciones.

El entrenamiento se activa con `python3 me.py --train-actions --seed 123`, que sobrescribe `noe-action-model.dodl` y su GGUF en el directorio de trabajo. La model card advierte explícitamente de que las etiquetas de entrenamiento provienen de los mismos umbrales que usan las reglas, de modo que la política resultante imita a las reglas; para aprender desde recompensas existe la vía de «recorded outcomes». También hay un entrenamiento independiente para la demo de píxel en navegador (`python3 me.py --train-pixel`), que reescribe `noe-pixel-model.dodl` y `noe-pixel-model.F32.gguf` sin tocar el modelo `noe-model.dodl`. No se documentan número de tokens, tamaño ni composición de dataset, ni fases de RLHF o DPO.

La parte de cómputo externo define `BiocomputationProvider` y `QuantumProvider` sobre un cliente común con transporte HTTPS (o localhost), clave bearer, lista blanca de operaciones con esquemas de entrada, un ID de aprobación humana en cada ejecución y un ciclo de vida asíncrono de trabajos (`submit_task`, `get_job`, `cancel_job`). Las llamadas `compute_biological()` y `compute_quantum()` no modifican el estado del modelo, y las acciones del modelo nunca disparan estas llamadas por sí mismas. Existe una cola de revisión con `propose_compute()`, `run_proposal()` (con ID de aprobación) y `discard_proposal()`, cuyas propuestas viven solo en memoria. Se incluyen pasarelas de referencia en `gateway/src/compute/`: un simulador cuántico de vectores de estado (con backend opcional Qiskit Aer) y una simulación de circuitos genéticos in silico.

## Capacidades

- Selección de acciones con estado a partir de reglas, objetivos y memoria, devolviendo en cada `step()` la acción elegida, el nuevo estado y datos relacionados.
- Persistencia y reanudación del estado del agente: `export_model()` devuelve bytes que se pueden guardar en un `.dodl` y recargar con `load_model_file()`.
- Política de acciones entrenable, por imitación de las reglas o a partir de resultados registrados.
- Recuperación de memoria por solapamiento de palabras, no por significado.
- Estimaciones de incertidumbre internas, descritas por el autor como aproximadas y no calibradas.
- Objetivos no satisfechos que pueden reorientar la siguiente acción según efectos pasados, con precedencia explícita para reglas distintas de `observe`.
- Conexión a proveedores externos de biocomputación y computación cuántica con lista blanca y aprobación humana; el propio modelo no ejecuta ese cómputo.
- Integración opcional de un modelo de lenguaje externo para generar respuestas, según se indica en la model card.
- Demo de píxel en navegador con red independiente y respuesta ante fichero ausente o inválido.
- No se documenta soporte de tool calling, agentes multi-paso generales, visión, audio, matemáticas ni capacidades multilingües.

## Casos de uso

- Simulación de agentes con estado en entornos controlados: el agente decide pasos de simulación dentro del proceso Python con reglas y objetivos explícitos, sin efectos externos, lo que lo hace adecuado para pruebas académicas de toma de decisiones con estado.
- Prototipado de una pila de percepción-decisión-acción: se conecta un modelo de lenguaje como generador de texto de salida y se deja que Noesis gestione la acción mediante `step()`, reduciendo la lógica a integrar a una sola llamada.
- Laboratorio educativo de políticas entrenables: `--train-actions` permite mostrar cómo una política aprende a imitar umbrales de reglas y cómo comparar reglas frente a política entrenada.
- Puerta de integración con computación cuántica simulada: con `QuantumProvider` y la pasarela de vectores de estado local, permite practicar un flujo realista de lista blanca de operaciones, aprobación humana y ciclo de trabajos asíncrono.
- Orquestación de experimentos de biocómputo in silico: `gateway/run.py bio_gateway` ofrece un simulador de circuitos genéticos para validar el contrato del proveedor sin infraestructura real.
- Demostraciones web interactivas: la demo de píxel se sirve con `python3 -m http.server 8000` en `core/model` y cae a un control integrado si el fichero del modelo falta o está corrupto, lo que simplifica las demos en vivo.
- Auditoría de decisiones: la instantánea registra decisión, predicción y observación, y el bloque `presentSelf` añade marca temporal y ciclo de step, útil para trazar el historial de un agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Además, el propio author indica que las etiquetas de entrenamiento se derivan de los umbrales de las reglas, por lo que cualquier medida de imitación de reglas no debe interpretarse como capacidad general de razonamiento.

## Requisitos de hardware

- Con 676 parámetros de pesos y un repositorio de 0.0 GB, la inferencia cabe en CPU; no se requiere GPU.
- Requisitos software: Python 3.11 o superior; NumPy es opcional y solo acelera redes grandes.
- GPU recomendadas: no aplica. No se documenta ningún requisito de VRAM.
- Cabe sobradamente en GPU de consumo y en hardware sin GPU (ordenador de sobremesa, portátil, Raspberry Pi), aunque no hay mediciones publicadas.
- Despliegue: ejecución directa con Python desde `core/model` (`me.py`), servidor HTTP estático para la demo de píxel (`python3 -m http.server 8000`) y, para trabajo cliente-servidor de cómputo externo, el gateway de `gateway/run.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El GGUF exportado en F32 existe como artefacto, pero la model card no describe un runtime GGUF para este formato.
- Para cómputo cuántico y biológico simulados se puede gastar memoria en el simulador de vectores de estado, pero no se aportan cifras.

## Comparativa con modelos similares

No hay en la información proporcionada modelos directamente comparables: Noesis no es un modelo de lenguaje con pesos y contexto documentados, sino un motor de agente en Python con un formato propio. Se comparan a continuación alternativas paradigmáticas de agente ligero, marcando como «no disponible» los campos en los que no hay datos de terceros verificables en el material suministrado.

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad | Comparación con Noesis |
|---|---|---|---|---|---|---|
| Noesis (dodle/noesis) | Agente con estado, reglas + política, formato propio `.dodl` | 676 parámetros | No disponible | MIT | 166 descargas, 0 likes en el Hub | Referencia |
| LangChain / LangGraph | Framework de orquestación de agentes con estado | No aplica | Limitado por el LLM | MIT (componentes) | Muy extendido | Noesis es un motor cerrado y autocontenido en un solo proceso; LangChain depende de un LLM y de numerosas dependencias |
| Motor de reglas en Python (por ejemplo, motor propio de producción) | Sistema de reglas | No aplica | No aplica | Variable | Genérico | Noesis añade política entrenable y persistencia de estado; un motor de reglas puro no tiene pesos ni persistencia binaria |
| Autómata/agente con máquina de estados y memoria (implementación ad hoc) | Software | No aplica | No aplica | Variable | Genérico | Noesis formaliza el formato `.dodl`, el bloque `presentSelf` y el flujo de proveedores de cómputo; no hay más prestaciones sobre la máquina de estados |
| LLM pequeño (tipo 0.5B–1.5B) para agentes | Transformer con decodificación | Miles de millones | Miles de tokens | Variable | Muy extendido | No comparable en escala ni capacidades: Noesis no genera texto por sí mismo y necesita un LLM externo para responder |

## Limitaciones y advertencias

- No es un modelo de lenguaje entrenado: no genera texto ni razona de forma general; la respuesta lingüística depende de un modelo de lenguaje conectado de forma externa.
- El emparejamiento de memoria es por solapamiento de palabras, no semántico, por lo que falla ante paráfrasis y sinónimos.
- La incertidumbre devuelta es una estimación aproximada, sin calibración probabilística.
- Las etiquetas de entrenamiento de la política provienen de los mismos umbrales de las reglas: el modelo imita las reglas y no debe evaluarse como capacidad emergente.
- Las acciones son, por diseño, pasos de simulación dentro del proceso Python; el autor indica que nunca realizan operaciones fuera del proceso.
- El bloque `presentSelf` y las señales bio simuladas son contabilidad de software: no son médicas ni biológicas, no constituyen simulación cuántica ni evidencia de conciencia.
- Las llamadas a proveedores de cómputo externo se ejecutan solo cuando se invocan explícitamente y nunca por acción del modelo; el proveedor debe ser HTTPS (o localhost) con clave bearer y aprobación humana obligatoria. Esa aprobación debe emitirla un sistema de revisión propio y no el propio agente.
- Los resultados de biocomputación y cuánticos provienen exclusivamente del gateway externo configurado; sin gateway, no hay tales resultados.
- Las propuestas de la cola de revisión viven solo en memoria y no se guardan con el modelo.
- Riesgo de sesgo y de alucinación: el sesgo depende de las reglas y los objetivos introducidos por el usuario; no se documenta un estudio de sesgos. La alucinación es responsabilidad del LLM externo conectado.
- No se documenta idiomas soportados ni limitación de contexto, porque no hay ventana de contexto ni corpus de idiomas publicado.
- Licencia MIT: uso comercial y redistribución permitidos con aviso de copyright y de licencia, sin garantía.
- Los comandos `python3 me.py`, `--train-actions` y `--train-pixel` sobrescriben ficheros por defecto; conviene pasar `--output` para no destruir el modelo incluido.
- Solo hay 166 descargas y 0 likes en el Hub, y no se publican resultados de benchmarks proba

## Enlaces

- Hugging Face: https://huggingface.co/dodle/noesis
- Repositorio GitHub: https://github.com/dodle-link/noesis
- Documentación de proveedores: https://github.com/dodle-link/noesis/blob/main/core/docs/model-providers.md
- Guía de entrenamiento: https://github.com/dodle-link/noesis/blob/main/core/docs/model-training.md
- Guía de evaluación: https://github.com/dodle-link/noesis/blob/main/core/docs/model-evaluation.md
- Demo en vivo: https://noesis.dodle.link/model/
