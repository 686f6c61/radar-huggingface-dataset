# idopinto/Wonda-Qwen3-14B-nt-V2-gt2-e3

## Resumen

Wonda-Qwen3-14B-nt-V2-gt2-e3 es un ajuste fino completo del modelo Qwen/Qwen3-14B desarrollado por idopinto (Ido Pinto y colaboradores) en el marco del proyecto WONDA, presentado en el articulo "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026). El modelo resuelve un problema muy concreto: generar invariantes de bucle en programas C que permitan a un verificador simbolico (UAutomizer) demostrar propiedades de correccion de forma mas rapida.

No se trata de un modelo de proposito general: es un especialista entrenado para recibir un programa C instrumentado con marcadores de bucle y una propiedad objetivo (assert), y devolver un unico objeto JSON con una expresion booleana en C que actue como invariante inductivo. Su relevancia radica en que reduce el coste end-to-end de la verificacion formal: en el split "hard" de InvBench baja el tiempo medio de verificacion de 183,6 s a 162,9 s y eleva la tasa de exito del 36,3 % al 43,4 % respecto al modelo base.

Arquitectura transformer densa heredada de Qwen3-14B, con 14.768.307.200 parametros totales, ajustada mediante SFT (TRL) durante 3 epocas sobre el dataset Wonda-Training-Dataset-Full (version V2, invariantes con grado de calidad mayor o igual a 2). La longitud de contexto no se especifica en la informacion disponible, aunque al derivar de Qwen3-14B hereda la ventana nativa de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; repo de 88,6 GB) |
| Idiomas soportados | no disponible (modelo especializado en C y JSON, no orientado a conversacion general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14.768 millones de parametros, y se somete a un ajuste fino completo (full fine-tune) durante 3 epocas con TRL. Los datos provienen del dataset idopinto/Wonda-Training-Dataset-Full en su version V2, filtrado para conservar unicamente invariantes con grado de calidad mayor o igual a 2, segun la metodologia de curacion descrita en el paper. No se documentan en la informacion disponible detalles sobre volumen de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO.

La innovacion principal no esta en la arquitectura sino en el pipeline de datos: el paper sostiene que "no todos los invariantes son iguales" y que curar los datos de entrenamiento por calidad acelera la verificacion de programas con modelos de lenguaje pequenos y medianos. El modelo se entrena en modo no-thinking (la plantilla de chat se invoca con enable_thinking=False) y produce una salida estrictamente estructurada: un objeto JSON con las claves "marker" y "content", donde content es una expresion booleana valida en C. El flujo de evaluacion integra el modelo en el bucle del verificador UAutomizer, de modo que el invariante generado se comprueba y se mide su impacto real en el tiempo de prueba.

## Capacidades

- Generacion de invariantes de bucle para programas C instrumentados con marcadores INVARIANT_MARKER_k.
- Razonamiento sobre propiedades de correccion: interpreta el assert objetivo y propone una condicion que lo haga demostrable.
- Salida estructurada y determinista en formato: un unico objeto JSON con las claves marker y content.
- Generacion de expresiones booleanas validas en C, pensadas para ser consumidas por un verificador simbolico.
- Integracion en pipelines de verificacion: el invariante se pasa directamente a UAutomizer para su comprobacion.
- Capacidad multilingue: no disponible; el modelo esta especializado en la tarea descrita y no se recomienda para chat general.
- Tool calling, function calling, agentes multi-paso, vision o audio: no disponibles en la informacion proporcionada.
- Modo thinking: no soportado en el uso previsto; el modelo se entrena y evalua en modo no-thinking.

## Casos de uso

- Verificacion formal de programas C en produccion: el modelo genera el invariante de bucle que UAutomizer necesita para demostrar el assert; en el split hard de InvBench reduce el tiempo medio de verificacion de 183,6 s a 162,9 s frente al modelo base.
- Integracion en pipelines de CI/CD de software critico: dado un programa anotado con marcadores y un assert, el modelo produce el JSON que se inyecta en el verificador, automatizando la anotacion de bucles en cada commit.
- Aceleracion de tareas de docencia e investigacion en metodos formales: permite a estudiantes e investigadores obtener invariantes candidatos sin anotar manualmente cada bucle.
- Generacion de candidatos para refinamiento iterativo: el invariante propuesto puede comprobarse con el verificador y, si falla, realimentarse en el bucle de la herramienta WONDA.
- Procesamiento por lotes de benchmarks de verificacion: con salidas de 256 tokens y formato JSON fijo, encaja en pipelines de evaluacion masiva sobre InvBench u otros conjuntos de programas C.
- Base para ajustes finos especificos de dominio: al ser apache-2.0 y derivar de Qwen3-14B, puede reentrenarse con invariantes de un dominio concreto (drivers, kernels, sistemas embebidos).
- Investigacion sobre curacion de datos: sirve como referencia reproducible del efecto de filtrar por grado de calidad en el entrenamiento de modelos para verificación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split hard de InvBench, media de 3 ejecuciones, comparando el modelo base con este ajuste:

| Metrica | Base (Qwen3-14B) | Wonda-Qwen3-14B-nt-V2-gt2-e3 |
|---|---|---|
| Invariantes correctos (%) | 36,3 | 43,4 |
| Speedup rate (%) | 13,6 | 18,4 |
| VBP end-to-end (s, menor es mejor) | 183,6 | 162,9 |

Linea base solo verificador (sin modelo generando invariantes): 193 s. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 14.768 millones de parametros, en fp16 requiere aproximadamente 30 GB de VRAM, y en cuantizaciones de 8 o 4 bits se reduce a rangos de 16 y 9 GB respectivamente (estimacion por tamano, no confirmada por el autor).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para fp16; RTX 4090 (24 GB) para cuantizacion de 8 bits o inferior.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion; en fp16 completo no cabe en 24 GB.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag endpoints_compatible), y en principio vLLM o llama.cpp si se generan pesos GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput: no disponibles; la model card limita la generacion a 256 tokens nuevos por invocacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Qwen3-14B-nt-V2-gt2-e3 | 14,77 B | no disponible | Invariantes de bucle C | apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14,77 B | no disponible | Proposito general | apache-2.0 | Hugging Face |
| Verificador UAutomizer sin modelo | no aplica | no aplica | Verificacion simbolica | no disponible | Herramienta externa |

La comparacion mas directa es con el modelo base: el ajuste mejora la tasa de invariantes correctos en 7,1 puntos porcentuales y el speedup rate en 4,8 puntos. No se dispone de informacion sobre otros modelos especializados en generacion de invariantes con los que comparar.

## Limitaciones y advertencias

- Modelo especializado: la propia model card advierte que no esta pensado para chat general; usarlo fuera de la tarea produce resultados poco fiables.
- Riesgo de alucinacion: puede generar expresiones C sintacticamente validas pero no inductivas o no demostrables; el invariante debe validarse siempre con el verificador.
- Tasa de exito limitada: incluso en el mejor caso, solo el 43,4 % de los invariantes son correctos en el split hard de InvBench, por lo que se necesita un bucle de comprobacion y reintento.
- Dependencia de formato: espera programas instrumentados con marcadores INVARIANT_MARKER_k y un unico assert; entradas fuera de ese formato degradan la calidad.
- Limitaciones de contexto e idioma: no documentadas; el modelo se evalua sobre programas C y no se garantiza comportamiento en otros lenguajes.
- Sesgos: no se documentan sesgos conocidos, aunque al derivar de Qwen3-14B puede heredar los del modelo base.
- Licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de los invariantes generados en produccion.
- Advertencia de fecha: la model card referencia ICML 2026 y arXiv:2603.15510, identificadores que deben verificarse antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idopinto/Wonda-Qwen3-14B-nt-V2-gt2-e3
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Pagina del proyecto: https://idopinto.github.io/wonda-project-page/
