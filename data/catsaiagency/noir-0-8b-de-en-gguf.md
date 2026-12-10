# catsaiagency/Noir-0.8B-de-en-GGUF

## Resumen

Noir 0.8B (German) es un modelo de lenguaje de pequeno tamano especializado en la deteccion de fragmentos de texto que deben ser enmascarados en documentos en aleman, es decir, identificacion de informacion personal (PII) y anonimizacion. Lo desarrolla CatsAI Agency como fine-tune del modelo base Qwen3.5-0.8B (Apache-2.0) y se distribuye en formato GGUF cuantizado para ejecucion local con llama.cpp. Es la version alemana de la familia Noir, contraparte del modelo Noir-0.8B-ja-en-GGUF, y es el modelo que la aplicacion Noir Desk utiliza para documentos en aleman.

El modelo resuelve un problema muy concreto: dada una frase o un documento en aleman, senalar que partes deberian ocultarse antes de compartir o procesar el texto (nombres, direcciones, identificadores y similares). Frente a soluciones basadas en expresiones regulares o modelos grandes en la nube, apuesta por una huella minima: 1.006.672.704 parametros reales y un fichero Q4_K_M de 0,67 GB que cabe en cualquier equipo modesto y se ejecuta sin conexion.

Su relevancia actual esta en la combinacion de tres factores: licencia de uso gratuito para pruebas pero con pago por maquina para uso productivo, despliegue puramente local (lo que evita enviar documentos sensibles a terceros) y un rendimiento medido y publicado sobre el conjunto de prueba en aleman, con un 9,60 % de elementos no detectados y un 9,68 % de sobremascarado. Es, por tanto, una pieza de infraestructura para pipelines de anonimizacion, no un asistente conversacional generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 1.006.672.704 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado: `noir-0.8b-de-en-Q4_K_M.gguf`, 0,67 GB) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | CatsAI Model License (gratuita para probar; pago por maquina para uso productivo) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-0.8B, un transformer decoder-only de aproximadamente mil millones de parametros. La model card no detalla la composicion del dataset de ajuste, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. La unica indicacion sobre el proceso es que se trata de un fine-tune orientado a una tarea de etiquetado de fragmentos (deteccion de PII y propuesta de enmascarado) sobre documentos en aleman, con el ingles presente como segundo idioma declarado.

La innovacion tecnica destacable no esta en la arquitectura sino en el empaquetado y el objetivo: un modelo de 1B ajustado para una unica tarea de anonimizacion, cuantizado a Q4_K_M y pensado para ejecutarse con llama.cpp (release b11829 o superior) en la maquina del usuario. El autor publica metricas de error sobre un conjunto de prueba en aleman medidas con ese mismo fichero cuantizado, lo que permite evaluar el comportamiento real del artefacto distribuido y no solo del modelo en precision completa.

## Capacidades

- Deteccion de fragmentos a enmascarar en documentos en aleman: identifica las partes del texto que corresponden a informacion sensible y que deberian ocultarse.
- Anonimizacion y masking como tarea principal, con etiquetas de PII y masking en el repositorio.
- Generacion de texto conversacional como capacidad heredada del modelo base, aunque no es el objetivo declarado.
- Soporte de aleman e ingles como idiomas de trabajo.
- Ejecucion local mediante llama.cpp, sin dependencia de servicios en la nube.
- Integracion con la aplicacion Noir Desk para el procesado de documentos en aleman.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Anonimizacion previa a compartir documentos: el modelo senala los fragmentos que deben ocultarse en un texto aleman antes de enviarlo a un tercero, un cliente o un repositorio publico, y el usuario revisa y aplica el enmascarado.
- Cumplimiento de proteccion de datos en oficinas: integrado en un flujo local, permite procesar expedientes con datos personales sin que el documento salga del equipo, lo que simplifica el cumplimiento del RGPD en entornos con datos sensibles.
- Preprocesado para entrenamiento de modelos: filtrar y enmascarar PII en corpus alemanes antes de usarlos en pipelines de machine learning, reduciendo el riesgo de memorizar datos personales.
- Redaccion de documentos legales y medicos: detectar nombres, direcciones y identificadores en informes que deben publicarse en version anonimizada, con revision humana del resultado dada la tasa de error publicada.
- Integracion en aplicaciones de escritorio: la aplicacion Noir Desk ya lo utiliza para documentos en aleman, de modo que sirve como referencia para construir herramientas locales de privacidad con llama.cpp.
- Procesamiento por lotes en equipos modestos: al ocupar 0,67 GB en Q4_K_M, permite anonimizar grandes volumenes de documentos en portatiles sin GPU dedicada, priorizando el coste por documento frente a la precision maxima.
- Filtrado en pipelines de atencion al cliente: enmascarar datos personales en transcripciones o tickets en aleman antes de almacenarlos o analizarlos.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| Elementos no detectados (missed) | test-B (aleman) | 9,60 % |
| Elementos sobremascarados (over-masked) | test-B (aleman) | 9,68 % |

Las puntuaciones se midieron con el fichero Q4_K_M. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB con el fichero Q4_K_M de 0,67 GB, mas el overhead de contexto de llama.cpp; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (serie RTX 30/40, GPUs integradas con suficiente memoria compartida) es sobrada para este tamano. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en CPU.
- Opciones de despliegue: llama.cpp (release b11829 o superior, requisito explicito del autor); otros runners compatibles con GGUF no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noir 0.8B (German) | 1.006.672.704 | no disponible | PII/masking en aleman, fine-tune de Qwen3.5-0.8B | CatsAI Model License (pago por maquina en produccion) | GGUF en Hugging Face |
| Noir-0.8B-ja-en-GGUF | no disponible | no disponible | PII/masking en japones e ingles, mismo autor | CatsAI Model License | GGUF en Hugging Face |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | Modelo generalista | Apache-2.0 | Pesos abiertos |

La comparativa con alternativas de terceros especializadas en anonimizacion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede pasar por alto elementos: con un 9,60 % de no detectados en test-B, el resultado debe revisarse siempre antes de darlo por valido.
- El sobremascarado del 9,68 % implica que ocultara en ocasiones fragmentos que no deberian ocultarse, lo que puede degradar la utilidad del texto procesado.
- La licencia CatsAI Model License es gratuita para probar pero exige pago por maquina para uso productivo; es imprescindible revisar sus terminos antes de desplegarlo comercialmente.
- El soporte linguistico se limita a aleman e ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide garantizar el procesado de documentos largos de una sola pasada.
- No se detalla la composicion del dataset de entrenamiento, por lo que no puede evaluarse el sesgo ni la cobertura de tipos de PII.
- Al ser un fine-tune de un modelo de 1B, la capacidad de razonamiento general y de generacion de texto es limitada; no debe emplearse como asistente generalista.
- Riesgo de alucinacion en la generacion de texto libre: al estar ajustado para etiquetado, las respuestas conversacionales pueden ser poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/catsaiagency/Noir-0.8B-de-en-GGUF
- Modelo hermano (japones/ingles): https://huggingface.co/catsaiagency/Noir-0.8B-ja-en-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Web del producto: https://catsai.agency/en/noir
- Licencia: https://huggingface.co/catsaiagency/Noir-0.8B-de-en-GGUF/blob/main/MODEL-LICENSE.md
- Fichero de pesos: `models/noir-0.8b-de-en-Q4_K_M.gguf` (0,67 GB)
