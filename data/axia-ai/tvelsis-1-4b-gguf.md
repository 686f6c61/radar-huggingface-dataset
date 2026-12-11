# axia-ai/Tvelsis-1-4B-GGUF

## Resumen

Tvelsis-1-4B-GGUF es la version cuantizada en formato GGUF del modelo Tvelsis-1-4B, desarrollado por axia-ai bajo la iniciativa "forever-ai". Se trata de un ajuste fino (QLoRA) del modelo base Nanbeige4.2-3B, orientado especificamente a tareas de agente, tool calling y generacion de codigo, con soporte bilingue ingles-ruso. El modelo cuenta con aproximadamente 4.170 millones de parametros totales y se distribuye unicamente en formato GGUF para inferencia local.

El modelo resuelve el problema de disponer de un asistente compacto capaz de ejecutar llamadas a herramientas y razonamiento multi-paso en entornos con recursos limitados, manteniendo un tamano que permite su despliegue en hardware de consumo. Su relevancia radica en la combinacion de un modelo base pequeno con un ajuste especifico para agentes, empaquetado en GGUF para facilitar su uso con llama.cpp y derivados.

La ficha se elabora a partir de la informacion disponible en Hugging Face. No se han publicado detalles sobre la composicion del dataset de entrenamiento, hiperparametros de QLoRA ni resultados de benchmarks, por lo que esos apartados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nanbeige4.2-3B); detalles no disponibles |
| Parametros totales | 4.169.800.704 (~4,17 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Mixta, ver model card ("mixed-see-model-card", "other") |
| Formato de pesos | GGUF |
| Modelo base | Nanbeige/Nanbeige4.2-3B |
| Metodo de ajuste | QLoRA |
| Dataset de entrenamiento | SysTeam/Tvelsis-Dataset-v2 |
| Tamano del repositorio | 2,6 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo se basa en Nanbeige4.2-3B, un transformer de aproximadamente 3.000 millones de parametros, sobre el que se aplico un ajuste fino mediante QLoRA, lo que eleva el recuento total reportado a unos 4,17 mil millones de parametros (cifra que puede incluir componentes adicionales del empaquetado o del tokenizer; la informacion disponible no detalla el desglose). El ajuste se realizo sobre el dataset SysTeam/Tvelsis-Dataset-v2, cuya composicion, numero de tokens y proceso de curado no se han publicado en la informacion disponible.

No se especifican en la informacion proporcionada detalles sobre el uso de RLHF, DPO u otras fases de alineamiento posteriores al ajuste supervisado, ni innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion alternativa. El resultado del ajuste se distribuye exclusivamente en formato GGUF, lo que implica que los pesos originales en safetensors no estan disponibles en este repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y ruso.
- Tool calling / function calling, segun los tags del modelo ("tool-calling").
- Orientacion a agentes y razonamiento multi-paso ("agent" en los tags).
- Generacion y asistencia en codigo ("coding" en los tags).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues limitadas a ingles y ruso.
- No se ha documentado soporte de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Agentes autonomos ligeros: el modelo puede integrarse como nucleo de decision en pipelines de agentes que invocan herramientas externas (APIs, busquedas, calculadoras) gracias a su soporte de tool calling y su tamano reducido, que permite ejecutarlo en local.
- Asistencia de codigo en el editor: puede emplearse para autocompletado, generacion de fragmentos y explicacion de codigo en flujos de desarrollo, con la ventaja de desplegarse en estaciones de trabajo sin GPU de datacenter.
- Automatizacion de tareas de desarrollo: integrado en scripts de CI/CD o herramientas CLI para generar parches, resumir diffs o producir pruebas unitarias a partir de descripciones.
- Atencion al cliente en ruso e ingles: adecuado para entornos donde se requiere un asistente bilingue con despliegue on-premise y bajo coste, aunque la longitud de contexto no documentada limita la planificacion de conversaciones muy largas.
- Procesamiento de texto en local con privacidad: al distribuirse en GGUF, puede ejecutarse en equipos sin conexion, lo que resulta util para clasificar, resumir o reescribir documentos sensibles sin enviarlos a la nube.
- Prototipado rapido de aplicaciones de IA: su formato GGUF y su compatibilidad con endpoints facilitan la experimentacion con llama.cpp, Ollama u otros runners antes de escalar a modelos mayores.
- Evaluacion de agentes en investigacion: sirve como modelo de referencia pequeno para estudiar el comportamiento de tool calling y razonamiento multi-paso en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~4,17 B parametros, una cuantizacion Q4_K_M ocuparia en torno a 2,5-3 GB de VRAM; Q8_0 alrededor de 4,5 GB; FP16 en torno a 8,5 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para cuantizaciones de 4-8 bits; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas segun cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el tag "endpoints_compatible" sugiere integracion con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tvelsis-1-4B-GGUF | ~4,17 B | No disponible | Mixta (ver model card) | GGUF | Ajuste QLoRA para agentes y codigo, en/ru |
| Nanbeige4.2-3B (base) | ~3 B | No disponible | No disponible | No disponible | Modelo base del ajuste |
| Qwen2.5-3B-Instruct | ~3 B | 32 K (segun documentacion publica del modelo) | Apache 2.0 (segun documentacion publica) | Safetensors, GGUF | Alternativa generalista multilingue |
| Llama-3.2-3B-Instruct | ~3 B | 128 K (segun documentacion publica) | Llama 3.2 Community License | Safetensors, GGUF | Alternativa generalista con tool calling |

Nota: los datos de los modelos comparativos provienen de su documentacion publica habitual y pueden variar; no se dispone de comparaciones de rendimiento directas con Tvelsis-1-4B en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia mixta y no estandar: la licencia "other"/"mixed-see-model-card" obliga a revisar la model card y las condiciones del modelo base antes de cualquier uso comercial.
- Idiomas limitados a ingles y ruso; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de codigo y tool calling con argumentos complejos.
- No se han publicado evaluaciones de sesgo, seguridad ni benchmarks, lo que impide validar su calidad frente a alternativas.
- El ajuste QLoRA sobre un modelo base pequeno puede degradar capacidades generales del modelo original; no hay datos que lo confirmen o descarten.
- El recuento de parametros reportado (~4,17 B) difiere del tamano del modelo base (~3 B); la informacion disponible no explica esa diferencia.
- Escasa traccion en la comunidad (5 descargas, 1 like en el momento de la consulta), lo que reduce la probabilidad de soporte o correcciones.

## Enlaces

- Hugging Face: https://huggingface.co/axia-ai/Tvelsis-1-4B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/SysTeam/Tvelsis-Dataset-v2
