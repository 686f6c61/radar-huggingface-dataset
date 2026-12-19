# jonprompter/rechly-de-3b

## Resumen

Rechly-DE-3B es un modelo de generacion de texto en aleman e ingles publicado por jonprompter, orientado a contabilidad alemana, facturacion electronica (E-Rechnung) y preauditoria GoBD. Se distribuye como adaptacion con prompt de sistema extenso sobre Qwen/Qwen2.5-3B-Instruct: segun la propia model card, el archivo GGUF y la version de Ollama no estan fine-tuned, y el `model.safetensors` (MLX) solo contiene un entrenamiento de prueba de 10 pasos, insuficiente para modificar el comportamiento del modelo base.

El interes del proyecto es de dominio y despliegue: incorpora un prompt de sistema de aproximadamente 5.700 tokens con terminologia fiscal alemana y mas de 30 cuentas DATEV SKR03/SKR04 habituales, junto con gramaticas GBNF para forzar salidas JSON. El objetivo declarado es ejecutar tareas de facturacion y clasificacion contable de forma 100% local, sin salida de datos, para cumplir con el mandato E-Rechnung derivado de la Wachstumschancengesetz (seccion 14 UStG) y con los principios de privacidad del RGPD/DSGVO.

El repositorio ocupa 5,1 GB e incluye pesos en MLX, safetensors y GGUF (Q4_K_M de 1,93 GB), ademas de configuracion para Ollama. La licencia es Qwen Research, restringida a investigacion y evaluacion, sin uso comercial. El autor indica que existe un modelo mas reciente, `rechly-v6-2b`, con licencia que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (base Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (segun nombre del modelo y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k en Ollama por defecto; el prompt de sistema ocupa unos 5.700 tokens |
| Tipos de cuantizacion | 4-bit; GGUF Q4_K_M (1,93 GB); formatos MLX y safetensors |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Qwen Research (research and evaluation only, sin uso comercial) |
| Formato de pesos | safetensors (MLX), GGUF |
| Tamano del repositorio | 5,1 GB |
| Libreria | mlx |
| Descargas / likes | 614 / 0 |
| Fecha de creacion / actualizacion | 2026-10-24 / 2026-12-19 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. No se documenta en la informacion disponible ningun proceso de entrenamiento adicional relevante: la model card especifica que el GGUF y la version de Ollama no estan fine-tuned, y que `model.safetensors` (MLX) contiene una ejecucion de prueba de 10 pasos, demasiado corta para ensenar nada util al modelo.

La adaptacion al dominio se realiza mediante ingenieria de prompt: un prompt de sistema largo con terminologia fiscal alemana, reglas estatutarias y mas de 30 cuentas DATEV SKR03/SKR04 frecuentes. Ademas, el repositorio incluye gramaticas GBNF (`grammars/*.gbnf`) para restringir la generacion a esquemas JSON concretos, lo que permite obtener salidas estructuradas en tareas de clasificacion contable. No se han publicado datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en aleman e ingles con enfoque en dominio contable y fiscal aleman.
- Clasificacion contable para SKR03 y SKR04, con salida JSON estructurada (categoria, cuenta SKR03, cuenta SKR04, porcentaje deducible, tipo de IVA).
- Generacion de facturas a partir de texto en lenguaje natural ("text-to-invoice") y procesamiento de recibos orientado a OCR.
- Soporte de terminologia E-Rechnung: EN 16931, XRechnung 3.0, ZUGFeRD 2.3 y Factur-X.
- Conocimiento declarado de reglas como la deducibilidad del 70% en gastos de representacion (seccion 4 Abs. 5 Nr. 2 EStG) y avisos de exencion fiscal (seccion 19 UStG, seccion 13b UStG).
- Preauditoria GoBD y referencia a requisitos de DATEV.
- Salidas restringidas mediante gramaticas GBNF para adherencia a esquemas JSON.
- Soporte de conversacion multi-turno y despliegue local via Ollama, MLX y GGUF.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de borradores de factura a partir de descripciones: el modelo recibe una frase como "Rechnung an Kanzlei Schmidt: 10 Std. IT-Forensik a 140 EUR y 1x Anfahrt Pauschal 80 EUR, zahlbar in 14 Tagen" y produce una factura estructurada. Es adecuado porque el prompt de sistema incluye plantillas y terminologia de facturacion alemana.
- Clasificacion de gastos para contabilidad: a partir de una descripcion como "Geschaftsessen im Restaurant 140 EUR mit Kunde", devuelve categoria, cuenta SKR03, cuenta SKR04, porcentaje deducible y tipo de IVA en JSON. La gramatica GBNF garantiza que la salida sea parseable por sistemas contables.
- Preauditoria GoBD en local: el modelo puede revisar borradores de asientos y facturas para detectar campos obligatorios ausentes o incoherencias con requisitos GoBD, sin enviar datos financieros a la nube.
- Procesamiento de recibos y facturas en entornos con requisitos estrictos de privacidad: al ejecutarse 100% en local con Ollama, evita la transmision de nombres de clientes, tarifas y cuentas bancarias a terceros, lo que simplifica el cumplimiento del RGPD/DSGVO.
- Asistente interno para gestoria y pymes: conversaciones multi-turno sobre cuentas DATEV, tratamiento de IVA y categorizacion de gastos, con contexto de hasta 32k tokens en Ollama.
- Integracion en pipelines de automatizacion documental: el modelo puede recibir texto extraido por OCR de recibos y devolver JSON con campos normalizados, gracias a las gramaticas GBNF y a la API de Ollama.
- Evaluacion de cumplimiento del mandato E-Rechnung: comprobacion de que una factura contiene los elementos exigidos por EN 16931 o XRechnung 3.0 antes de su emision.

## Benchmarks y rendimiento

La model card informa de una evaluacion sintetica interna: el modelo supero 72 de 77 casos en `scripts/benchmark_comprehensive.py` el 19 de diciembre de 2026. Los cinco fallos corresponden a cuentas SKR03/SKR04 desactualizadas. No se detallan en la informacion disponible los resultados de los 20 casos restantes ni la composicion completa de la suite.

| Evaluacion | Resultado | Notas |
|---|---|---|
| Suite sintetica interna (`benchmark_comprehensive.py`) | 72/77 casos superados | 5 fallos por cuentas SKR03/SKR04 obsoletas |
| Velocidad en Apple M1 Pro | ~45 tokens/s | Medido con Ollama y contexto por defecto de 32k |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada en Ollama: aproximadamente 3,4 GB con contexto por defecto de 32k tokens; el archivo GGUF Q4_K_M ocupa 1,93 GB.
- El prompt de sistema consume unos 5.700 tokens, por lo que reducir `num_ctx` por debajo de ese valor degrada el comportamiento.
- Cabe en GPU de consumo: el autor lo ha medido en un Apple M1 Pro; por tamano de pesos (1,93 GB en Q4_K_M) es compatible con GPUs de consumo con 6 GB o mas de VRAM, aunque no se han publicado pruebas en hardware concreto.
- No probado en equipos de gama baja, VPS ni Raspberry Pi, segun la model card.
- Opciones de despliegue: Ollama (`ollama run jonprompter/rechly-de-3b`), API HTTP local de Ollama en el puerto 11434, MLX para Apple Silicon y GGUF para llama.cpp u otros runners compatibles.
- Rendimiento medido: aproximadamente 45 tokens/s en Apple M1 Pro con Ollama. No se dispone de datos de latencia o throughput en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Memoria en Ollama | Velocidad (M1 Pro) |
|---|---|---|---|---|---|---|
| rechly-de-3b | Qwen2.5-3B-Instruct | 3B | 32k por defecto | Qwen Research (no comercial) | 3,4 GB | 45 tokens/s |
| rechly-de-1.5b | Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Apache 2.0 | 2,1 GB | 73 tokens/s |
| rechly-de-0.5b | Qwen2.5-0.5B-Instruct | 0,5B | no disponible | Apache 2.0 | 0,9 GB | no medido |
| rechly-v6-2b | no disponible | 2B (segun nombre) | no disponible | permite uso comercial | no disponible | no disponible |

Los tres modelos de la familia comparten el mismo enfoque de prompt de sistema para contabilidad alemana. La diferencia principal entre rechly-de-3b y las variantes 1.5b y 0.5b es la licencia: las variantes pequenas usan Apache 2.0 y permiten uso comercial, mientras que rechly-de-3b queda restringido a investigacion y evaluacion. rechly-v6-2b se presenta como el modelo mas reciente y con licencia comercial.

## Limitaciones y advertencias

- Licencia Qwen Research: uso permitido solo para investigacion y evaluacion; no se permite uso comercial.
- El modelo no esta realmente fine-tuned: el GGUF y la version de Ollama son Qwen2.5-3B-Instruct con un prompt de sistema largo, y el safetensors MLX solo contiene un entrenamiento de prueba de 10 pasos. El comportamiento depende por completo del prompt y de las gramaticas.
- Riesgo de alucinacion en cuentas contables y referencias normativas: 5 de los 77 casos de la suite interna fallaron por cuentas SKR03/SKR04 obsoletas.
- El prompt de sistema ocupa unos 5.700 tokens, lo que reduce el contexto efectivo disponible para la tarea y encarece cada peticion en terminos de computo.
- Idiomas limitados a aleman e ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Al ser un modelo de 3B con conocimiento fiscal inyectado por prompt, no debe usarse como sustituto de asesoramiento fiscal profesional ni de validacion normativa formal.
- No se han probado escenarios de despliegue en VPS, Raspberry Pi ni equipos de gama baja.
- La model card recomienda migrar a `rechly-v6-2b` para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/jonprompter/rechly-de-3b
- Ollama: https://ollama.com/jonprompter/rechly-de-3b
- GitHub: https://github.com/myaxyo/rechly_llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Modelo mas reciente: https://huggingface.co/jonprompter/rechly-v6-2b
- Variante 1.5B: https://huggingface.co/jonprompter/rechly-de-1.5b
- Variante 0.5B: https://huggingface.co/jonprompter/rechly-de-0.5b
