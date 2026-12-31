# ggufvault/Shieldstral-1.0-3B-i1-GGUF

## Resumen

Shieldstral-1.0-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo Shieldstral-1.0-3B de Mistral AI, preparada por ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base pertenece a la familia Ministral 3 de Mistral (linaje `mistralai/Ministral-3-3B-Base-2512`) y utiliza la arquitectura `Mistral3ForConditionalGeneration`, con aproximadamente 3,4 mil millones de parametros segun los metadatos del Hub (la model card indica 3,85B).

La relevancia de esta publicacion reside en que ofrece cuantizaciones no lineales de tipo `IQ*` (IQ4_NL, IQ4_XS, IQ3_M) generadas con imatrix y una matriz de calibracion hibrida multidisciplinar (chat, tool calling, codigo y razonamiento), lo que permite ejecutar un modelo de 3B en hardware consumer manteniendo calidad en tareas conversacionales y de llamada a herramientas. El repositorio incluye la plantilla de chat de Mistral lista para `--jinja`, con soporte explicito de `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`.

Con licencia Apache 2.0 y soporte para ocho idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino), el modelo es una opcion practica para prototipado de agentes y asistentes locales con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer, familia Mistral 3) |
| Parametros totales | 3.429.006.336 segun metadatos del Hub (la model card indica 3,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (no lineales con imatrix y proteccion de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Mistral 3 bajo la clase `Mistral3ForConditionalGeneration`, es decir, un transformer denso de aproximadamente 3,4-3,85B de parametros. La model card del repositorio cuantizado no detalla datos del entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO); esta informacion no esta disponible en la documentacion proporcionada.

Lo que si se documenta es el proceso de cuantizacion: ggufvault emplea cuantizaciones no lineales `IQ*` generadas con llama.cpp y una matriz de importancia (imatrix) calibrada sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantizacion aplica proteccion de tensores (`sota_protect`) con tensores de entrada/salida y embedding en Q8_0. La plantilla de chat de Mistral se incluye embebida en el GGUF y soporta el formato de herramientas via `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Mistral.
- Soporte de tool calling / function calling mediante el formato `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`.
- Razonamiento de multiples pasos orientado a agentes, con el corpus de calibracion incluyendo cadenas de pensamiento.
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Capacidad matematica: el corpus de calibracion incorpora GSM8K.
- Multilingue en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- La plantilla Jinja contempla bloques de tipo `thinking` y bloques de imagen, si bien la model card no confirma capacidades de vision efectivas en el modelo cuantizado.

## Casos de uso

- Asistentes locales de atencion al cliente: el formato de chat Mistral y el soporte de tool calling permiten integrar el modelo en un backend privado (Ollama o llama.cpp) que gestione conversaciones multi-turno sin enviar datos a la nube.
- Agentes de automatizacion de tareas: el modelo puede emitir llamadas a funciones en formato `[TOOL_CALLS]`, lo que facilita encadenar herramientas (busqueda, calendario, CRUD en bases de datos) en pipelines locales.
- Generacion de codigo en el editor: con una cuantizacion IQ4_XS o IQ4_NL cabe en GPUs consumer y puede servir como autocompletado o asistente en IDEs mediante LM Studio u Open WebUI.
- Prototipado de asistentes multilingues: el soporte de ocho idiomas permite desplegar un mismo modelo en productos con usuarios en espanol, frances, aleman, italiano, portugues, neerlandes, ingles y chino.
- Traduccion y reescritura local: ejecutado en llama.cpp con cuantizacion IQ4_NL, sirve para tareas de transformacion de texto en entornos sin conexion.
- Educacion y tutoria de matematicas basicas: el modelo se calibro con GSM8K y puede resolver problemas de aritmetica de varios pasos en un entorno controlado.
- Evaluacion rapida de agentes en CI: la compatibilidad con vLLM y llama.cpp permite montar un endpoint local para pruebas de regresion de prompts y herramientas sin coste de API.
- Despliegue en dispositivos con recursos limitados: la cuantizacion IQ3_M reduce el peso del modelo a un tamano manejable para portatiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 6,1 GB en total, pero cada archivo GGUF individual es menor. IQ4_NL e IQ4_XS de un modelo de ~3,4-3,85B suelen situarse en el rango de 2-2,5 GB, e IQ3_M en torno a 1,5-2 GB; los valores exactos por archivo no estan disponibles.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM para IQ4, como RTX 3060, RTX 4060, RTX 4070 o superiores; A100 y H100 no son necesarias.
- Cabe en GPU consumer: si, en tarjetas con 3-4 GB de VRAM o mas para cuantizaciones IQ4, y en CPU con RAM suficiente en IQ3_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (etiqueta del repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shieldstral-1.0-3B-i1-GGUF (este repo) | 3,43B (metadatos) / 3,85B (card) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| mistralai/Shieldstral-1.0-3B | Mismo modelo base | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| ggufvault/Shieldstral-1.0-3B-GGUF | Mismo modelo base | No disponible | Apache 2.0 | Cuantizaciones K-quant estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| mistralai/Ministral-3-3B-Base-2512 | ~3B | No disponible | No disponible | Modelo base del linaje |

La principal diferencia frente a otras cuantizaciones es el perfil IQ con imatrix y proteccion de tensores (`sota_protect`) calibrada sobre el corpus hibrido v6. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- El modelo base es de 3B, por lo que la fidelidad en tareas complejas de razonamiento, matematicas avanzadas y codigo de gran extension sera menor que en modelos de mayor tamano.
- Riesgo de alucinacion inherente a modelos de esta escala; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- La longitud de contexto no esta documentada en la model card; conviene verificar la configuracion del modelo base antes de usarlo en produccion con ventanas largas.
- Las cuantizaciones IQ3_M introducen perdida de calidad adicional frente a IQ4; para tareas sensibles se recomienda IQ4_NL o IQ4_XS, o las K-quants estandar del repo hermano.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base `mistralai/Shieldstral-1.0-3B` por si anaden condiciones adicionales.
- Aunque la plantilla Jinja contempla bloques `thinking` e imagenes, la model card no confirma que el modelo cuantizado soporte vision; no asumir estas capacidades sin validacion.
- Las etiquetas `mistral-common` y `vllm` sugieren compatibilidad con esos runtimes, pero no hay pruebas publicadas de rendimiento en vLLM en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Linaje base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repo hermano con K-quants: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
