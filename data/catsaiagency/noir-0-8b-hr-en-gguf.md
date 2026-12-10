# catsaiagency/Noir-0.8B-hr-en-GGUF

## Resumen

Noir-0.8B-hr-en-GGUF es un modelo de lenguaje pequeno especializado en la deteccion de datos personales identificables (PII) y en la propuesta de enmascaramiento en documentos redactados en croata e ingles. Lo desarrolla la agencia CatsAI y se distribuye como fine-tune del modelo base Qwen3.5-0.8B (licencia Apache-2.0), empaquetado en formato GGUF para su ejecucion local con llama.cpp.

El modelo no es un asistente conversacional generalista: su tarea es identificar los fragmentos de un documento que deberian anonimizarse antes de compartirlo o procesarlo. Es la variante croata del Noir-0.8B-ja-en, y constituye el motor que la aplicacion Noir Desk emplea para documentos en croata. Con aproximadamente 1.006 millones de parametros y un peso de 0,67 GB en cuantizacion Q4_K_M, esta disenado para ejecutarse en hardware de consumo sin conexion a servicios externos, lo que encaja con requisitos de privacidad en el tratamiento de datos sensibles.

Su relevancia actual radica en la combinacion de tres factores: un tamano reducido que permite inferencia local, una especializacion concreta en anonimizacion (frente a modelos generalistas que rinden de forma irregular en esta tarea) y un enfoque de licencia dual que separa el uso de prueba del uso productivo. La model card reporta una tasa de omision del 7,05 % y de sobremascarado del 13,34 % en su conjunto de prueba en croata, medido con el fichero Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B), ajustado para deteccion de PII |
| Parametros totales | 1.006.672.704 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado: `noir-0.8b-hr-en-Q4_K_M.gguf`, 0,67 GB) |
| Idiomas soportados | Croata (hr), ingles (en) |
| Licencia | CatsAI Model License (etiquetada como `other`); uso de prueba gratuito, pago por maquina para uso productivo |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp b11829 o superior) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de aproximadamente mil millones de parametros bajo licencia Apache-2.0, y se ha sometido a un fine-tune supervisado orientado a una unica tarea: localizar los tramos de texto que contienen PII y que deberian enmascararse. La model card no detalla la composicion del dataset de ajuste, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible.

La innovacion principal no es arquitectonica sino de producto: un modelo de menos de 1.100 millones de parametros, cuantizado a 4 bits y con un peso de 0,67 GB, que cubre una tarea de cumplimiento normativo (anonimizacion de documentos) ejecutandose integramente en local. La model card no menciona tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Deteccion de PII en texto: identifica nombres, identificadores y otros datos personales que deben enmascararse en documentos en croata e ingles.
- Enmascaramiento (masking): propone los tramos concretos a sustituir u ocultar, no solo los detecta.
- Anonimizacion orientada a flujos de trabajo documentales: pensado para integrarse en una aplicacion de escritorio (Noir Desk) que procesa documentos antes de compartirlos.
- Generacion de texto conversacional basica, heredada del modelo base Qwen3.5-0.8B.
- Soporte multilingue limitado a dos idiomas: croata e ingles.
- Compatibilidad con endpoints HTTP (`endpoints_compatible`) para servir el modelo mediante herramientas de inferencia estandar.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Anonimizacion de documentos de RR. HH.: el modelo localiza nombres, numeros de identificacion y datos de contacto en expedientes de empleados en croata antes de compartirlos con terceros, ejecutandose en local para no exponer los datos a APIs externas.
- Cumplimiento del RGPD en la UE: como Croacia es Estado miembro, el modelo cubre la deteccion de PII en un idioma oficial de la Union, lo que facilita flujos de minimizacion de datos previos al tratamiento.
- Preparacion de datasets para entrenamiento: se puede usar como paso previo de anonimizacion en corpus croatas o bilingues antes de publicarlos o reutilizarlos en investigacion.
- Redaccion de contratos y documentacion legal: identificacion de partes y datos personales en borradores antes de enviarlos a clientes o registros publicos.
- Integracion en aplicaciones de escritorio: al pesar 0,67 GB y requerir solo llama.cpp, puede empaquetarse dentro de una app de escritorio sin dependencia de servidores, como hace Noir Desk.
- Triaje de correos y tickets de soporte: deteccion de PII en mensajes entrantes antes de reenviarlos a sistemas de ticketing o a equipos distribuidos.
- Preprocesado en pipelines de datos: paso de enmascaramiento previo a tareas de analitica o busqueda sobre documentacion interna en croata.

## Benchmarks y rendimiento

La model card solo publica dos metricas de error sobre su conjunto de prueba en croata, medidas con el fichero Q4_K_M:

| Metrica (test-B, croata) | Resultado |
|---|---|
| Tramos omitidos (missed) | 7,05 % |
| Tramos sobremascarados (over-masked) | 13,34 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB con la cuantizacion Q4_K_M (fichero de 0,67 GB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna (GTX 1050 Ti o superior, RTX 20/30/40, integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp (version b11829 o superior, requisito explicito del autor); al ser GGUF tambien es compatible con Ollama y otros runners basados en llama.cpp. vLLM y TGI no soportan GGUF de forma nativa en su configuracion habitual.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Noir-0.8B-hr-en | ~1,0 B | No disponible | Deteccion de PII en croata e ingles | CatsAI Model License (pago por maquina en produccion) | GGUF |
| Noir-0.8B-ja-en | No disponible | No disponible | Deteccion de PII en japones e ingles | CatsAI Model License | GGUF |
| Qwen3.5-0.8B (base) | ~1,0 B | No disponible | Modelo generalista | Apache-2.0 | Safetensors, GGUF |
| Modelos NER clasicos (p. ej. spaCy/XLM-R) | 0,1-0,5 B | No aplica | Reconocimiento de entidades | MIT/Apache en su mayoria | Distintos |

La comparativa de rendimiento frente a alternativas no esta disponible: no hay benchmarks publicados que permitan contrastar la precision de Noir-0.8B-hr-en con otros detectores de PII en croata.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede omitir elementos: la tasa de omision medida es del 7,05 %, por lo que siempre debe revisarse el resultado antes de dar un documento por anonimizado.
- El sobremascarado del 13,34 % implica que parte del texto inocuo se ocultara, lo que puede degradar la utilidad del documento resultante.
- Idiomas limitados a croata e ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No hay informacion publicada sobre sesgos, composicion del dataset de entrenamiento ni evaluacion fuera del conjunto test-B en croata.
- Riesgo de alucinacion inherente a un modelo generativo de este tamano: puede inventar tramos a enmascarar o justificaciones incorrectas.
- La licencia CatsAI Model License no es de codigo abierto: el uso de prueba es gratuito, pero el uso productivo exige pago por maquina. Es imprescindible revisar el fichero MODEL-LICENSE.md antes de integrarlo en un producto comercial.
- El unico fichero publicado es Q4_K_M; no hay variantes de mayor precision para evaluar el impacto de la cuantizacion en la calidad de deteccion.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesado de documentos largos sin trocearlos.
- El modelo tiene cero descargas y cero likes en el momento de redactar esta ficha, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/catsaiagency/Noir-0.8B-hr-en-GGUF
- Fichero de licencia: https://huggingface.co/catsaiagency/Noir-0.8B-hr-en-GGUF/blob/main/MODEL-LICENSE.md
- Pagina del producto Noir: https://catsai.agency/en/noir
- Modelo hermano (japones-ingles): https://huggingface.co/catsaiagency/Noir-0.8B-ja-en-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp (runtime requerido, b11829 o superior): https://github.com/ggml-org/llama.cpp
