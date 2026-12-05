# dragonlimited/Dragon-Finance-7B

## Resumen

Dragon Finance 7B es un modelo de lenguaje de 7.615.616.512 parámetros desarrollado por el usuario dragonlimited, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino mediante LoRA del modelo Qwen2.5-Coder-7B-Instruct, orientado especificamente a tareas de analisis financiero, uso de herramientas (tool calling) y generacion aumentada por recuperacion (RAG) sobre corpus de la SEC EDGAR. El modelo esta disenado para ejecutarse integramente en local sobre hardware de consumo, concretamente una GPU de 8 GB de VRAM en una placa mini-ITX, sin necesidad de cuenta en la nube, clave de API ni conexion a internet durante la inferencia.

El objetivo declarado del autor es servir como nucleo de razonamiento de un agente autonomo capaz de leer ficheros, editar codigo, ejecutar comandos de shell y responder preguntas fundamentadas en un corpus financiero local de varios terabytes. La arquitectura es un transformer denso (no MoE) de 7B, heredado del modelo base, con un contexto que el autor situa en 32k tokens para la configuracion de referencia. El modelo se distribuye principalmente como cuantizacion GGUF Q4_K_M (4.683.073.696 bytes) para su uso con llama.cpp.

Es relevante ahora porque ejemplifica una tendencia de modelos pequenos, especializados y local-first que priorizan la privacidad y el coste marginal cero frente a los modelos frontier basados en API. No obstante, el propio autor advierte de que el artefacto de despliegue esta construido y verificado, pero el agente final no esta terminado, y que aun no se ha validado en el hardware objetivo de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32k tokens (configuracion de referencia declarada por el autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (publicada); f16 de control usada en la puerta de cuantizacion |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Dragon-Finance-7B-Q4_K_M.gguf); safetensors segun metadatos de parametros |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer denso de 7B con buenas capacidades de tool calling y priors de codigo, que el autor considera dificiles de adquirir a posteriori mediante ajuste. Sobre esa base se entrena un adaptador LoRA (version dragon-lora-v7 segun las rutas de artefactos citadas) orientado a tareas financieras, uso de herramientas y RAG sobre documentos SEC EDGAR. El autor descarta explicitamente el preentrenamiento desde cero (estima ~17 GPU-anos en hardware de la clase objetivo) y el uso de arquitecturas MoE (los expertos deben residir en memoria, lo que rompe el envelope de 8 GB).

La estrategia de conocimiento es deliberada: en lugar de intentar almacenar conocimiento financiero en los pesos, el modelo se apoya en recuperacion sobre un indice local que reside en RAM, no en VRAM, de modo que el coste en memoria de GPU es cero. Se publica una cuantizacion Q4_K_M que supero una "puerta de cuantizacion": identica al control f16 dentro de una pregunta de 60 en un conjunto congelado de evaluacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento orientado a dominio financiero.
- Tool calling / function calling: el autor reporta mejora en metricas de uso de herramientas frente al modelo base (herramienta correcta 0,750 → 1,000; argumentos correctos 0,117 → 0,900).
- Razonamiento multi-paso y soporte de agentes: disenado como nucleo de un harness agentico tipo OpenCode (lectura de ficheros, edicion de codigo, ejecucion de comandos de shell).
- Generacion aumentada por recuperacion (RAG) sobre corpus financiero local (SEC EDGAR).
- Capacidades de codigo heredadas del modelo base Qwen2.5-Coder.
- Ejecucion local-first y offline: inferencia sin red, sin clave de API y sin telemetria de proveedor.
- Idiomas: unicamente ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Asistente financiero local para analistas: el modelo puede responder preguntas sobre filings de la SEC recuperando pasajes de un indice local en RAM, sin que los documentos abandonen la maquina, lo que encaja con requisitos de confidencialidad.
- Agente de codigo en escritorio: integrado en un harness como OpenCode, puede leer ficheros, editar codigo y ejecutar comandos de shell, aprovechando los priors de codigo de Qwen2.5-Coder-7B.
- Analisis de documentos EDGAR a gran escala: con un corpus local de hasta ~7 TB en NVMe y recuperacion en RAM, el modelo puede resumir y comparar informes anuales y trimestrales sin coste por token.
- Despliegue en entornos air-gapped: en organizaciones sin acceso a internet (banca, defensa, auditoria), el modelo funciona con la red desconectada, eliminando el riesgo de exfiltracion de datos.
- Prototipado de pipelines RAG financieros: util para desarrolladores que quieran validar arquitecturas de recuperacion y tool use sobre un modelo pequeno antes de escalar a modelos mayores.
- Automatizacion de extraccion de datos estructurados: con tool calling afinado, puede invocar funciones que consulten bases de datos financieras y devuelvan resultados verificables, reduciendo citas fabricadas (el autor reporta cero citas fabricadas en la evaluacion del agente).
- Uso educativo e investigacion: como ejemplo reproducible de ajuste LoRA con evaluacion documentada y artefactos verificables para estudiar tecnicas de cuantizacion y agentes locales.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 60 preguntas congeladas de evaluacion (comparacion con el modelo base):

| Metrica | Modelo base | Dragon Finance 7B |
|---|---|---|
| Herramienta correcta | 0,750 | 1,000 |
| Argumentos correctos | 0,117 | 0,900 |
| Respuesta correcta (answer correct) | 0,133 | 0,750 |
| answer_ok (objetivo del plan 0,80) | no disponible | no alcanza el objetivo |

Evaluacion del agente completo (mismo conjunto de 60 preguntas):

| Medicion | Valor |
|---|---|
| Puntuacion via agente desplegado | 0,483 |
| Referencia del benchmark | 0,767 |
| Puntuacion en muestra regenerada (seed=11) | 0,500 |
| Citas fabricadas | 0 (toda accession citada fue devuelta por una herramienta) |

El autor corrige el 2026-11-21 que las cifras 0,483 y 0,767 se midieron sobre muestras de preguntas distintas y no reproducibles, y que una ejecucion like-for-like sobre un unico fichero congelado esta en curso. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB para el build Q4_K_M con contexto util (el autor fija el envelope en 8 GB de VRAM).
- GPU de referencia: tarjeta de 8 GB de generacion actual (~448 GB/s de ancho de banda), orientada a memoria mas que a computo.
- Cabe en GPU de consumo: si, el diseno apunta a una GPU discreta de 8 GB en formato mini-ITX.
- RAM del sistema: 32-96 GB, ya que el indice de conocimiento reside en RAM, no en VRAM.
- Almacenamiento: 8 TB NVMe (~1 TB para SO, ~7 TB para corpus local).
- Fuente de alimentacion: SFX, ~145 W para la GPU.
- Sistema operativo: Windows o Linux.
- Opciones de despliegue: llama.cpp (formato GGUF), compatible con endpoints; el autor cita OpenCode como harness agentico. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Rendimiento estimado: ~60 tok/s a Q4 con contexto de 32k, segun el autor.
- Estado de validacion: el autor indica que ninguna persona ha ejecutado aun el modelo en el hardware objetivo de 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragon Finance 7B | 7,6B (denso) | 32k (declarado) | Finanzas, tool use, RAG local | Apache 2.0 | Hugging Face (GGUF Q4_K_M) |
| Qwen2.5-Coder-7B-Instruct | 7,6B (denso) | no disponible en la informacion | Codigo y proposito general | Apache 2.0 | Hugging Face |
| Alternativas financieras de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar de forma directa con el modelo base Qwen2.5-Coder-7B-Instruct, del que Dragon Finance hereda arquitectura y licencia. No se dispone de datos de otros modelos financieros comparables en la informacion disponible.

## Limitaciones y advertencias

- El agente final no esta terminado segun el propio autor: el artefacto de despliegue esta construido y verificado, pero el producto no.
- La metrica answer_ok (0,750) no alcanza el objetivo del plan (0,80).
- Las cifras 0,483 (agente) y 0,767 (benchmark) se midieron sobre muestras de preguntas distintas y no reproducibles; el autor lo ha corregido y una ejecucion like-for-like esta pendiente.
- No se ha validado en el hardware objetivo de 8 GB por ningun humano.
- Riesgo de alucinacion: aunque el autor reporta cero citas fabricadas en la evaluacion del agente, persiste el riesgo inherente en modelos de 7B, especialmente fuera del dominio financiero cubierto.
- Idioma: solo se declara ingles; no hay soporte multilingue documentado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Dependencia de recuperacion: el conocimiento financiero reside en un indice externo, no en los pesos; sin un corpus bien construido el rendimiento puede degradarse.
- El modelo hereda las limitaciones del base Qwen2.5-Coder-7B-Instruct, incluida su ventana de contexto efectiva y posibles sesgos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonlimited/Dragon-Finance-7B
- Repositorio de estado y documentacion: https://huggingface.co/dragonlimited/dragon-state
- Guia de construccion (DEVELOPMENT.md): https://huggingface.co/dragonlimited/Dragon-Finance-7B/blob/main/DEVELOPMENT.md
- Indice de documentacion (00-START-HERE): https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/00-START-HERE.md
- Checkpoints y registro de runs (03-CHECKPOINTS): https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/03-CHECKPOINTS.md
- Trabajo abierto (05-OPEN-WORK): https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/05-OPEN-WORK.md
- Correcciones (07-CORRECTIONS): https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/07-CORRECTIONS.md
- Correccion sobre el conjunto de preguntas (2026-11-21): https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/CORRECTION-2026-11-21-question-set.md
- OpenCode (harness agentico): https://opencode.ai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
