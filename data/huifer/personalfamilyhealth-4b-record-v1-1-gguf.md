# huifer/PersonalFamilyHealth-4B-record-v1.1-GGUF

## Resumen

PersonalFamilyHealth-4B-record-v1.1-GGUF es una version cuantizada en formato GGUF de un adaptador LoRA fusionado sobre MedGemma 4B, desarrollada por el usuario huifer. El modelo esta disenado especificamente para la gestion de historiales medicos personales y familiares: recibe texto procedente de OCR de analiticas, recetas o informes de alta y genera propuestas en JSON estricto acompanadas de citas textuales como evidencia, orientadas a un archivo medico local con enfoque de privacidad.

La relevancia practica del modelo reside en su enfoque local-first: al estar distribuido como GGUF Q4_K_M de 2,38 GB, puede ejecutarse con llama.cpp u Ollama en hardware de consumo sin enviar datos clinicos a servicios en la nube. El modelo es solo de texto (la torre de vision de MedGemma no se incluye en este build) y maneja ingles y chino.

El autor lo presenta explicitamente como un artefacto de investigacion y no como un dispositivo medico: no realiza diagnosticos ni propone pautas de dosificacion, y no se usaron datos reales de pacientes en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de MedGemma 4B (transformer) con adaptador LoRA fusionado; build solo texto, sin torre de vision |
| Parametros totales | No disponible (el autor indica "4B" en el identificador; el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles, chino |
| Licencia | Other: hai-def-terms-pass-through (terminos HAI-DEF de Google, con marcado de fichero modificado) |
| Formato de pesos | GGUF (texto plano, sin vision) |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-4b-it`, un modelo medico de Google publicado bajo terminos HAI-DEF con acceso restringido en Hugging Face. Sobre esa base se entreno un adaptador LoRA especifico para la tarea de gestion de registros medicos (`huifer/PersonalFamilyHealth-Record-MedGemma-4B-LoRA`, version v1.1-runtime), que posteriormente se fusiono con el modelo base en precision fp16 mediante `merge_and_unload`. El resultado se convirtio a GGUF con `convert_hf_to_gguf.py` de llama.cpp y se cuantizo con `llama-quantize` a Q4_K_M, generando un fichero de 2,38 GB con SHA256 `3def5f979c9c22bd55ea26dd1af710dd4c15266bcd1010ae9dfcc287f1cb8a09`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se indica que no se emplearon datos de pacientes en el entrenamiento y que el desglose de evaluacion completo (304 ejemplos de entrenamiento, 23 de validacion y 50 de red-team, con comprobaciones de contrato) esta disponible en la model card del adaptador. El comportamiento de rechazo entrenado se conserva en el build cuantizado: ante unidades o dosis ausentes plantea preguntas de aclaracion, distingue entre medicacion mencionada en un informe y medicacion tomada actualmente, escala sintomas de alarma a recomendacion de atencion inmediata y desambigua entre miembros de la familia.

## Capacidades

- Extraccion estructurada: convierte texto OCR de analiticas, recetas e informes de alta en propuestas JSON estrictas con citas de evidencia textual.
- Gestion de registros medicos personales y familiares, con desambiguacion entre familiares.
- Comportamiento de rechazo y aclaracion ante informacion incompleta (unidades, dosis).
- Deteccion de sintomas de alarma con escalado a atencion medica inmediata.
- Generacion de texto conversacional en ingles y chino.
- Compatible con endpoints estandar de inferencia (tag `endpoints_compatible`).
- No incluye capacidades de vision en este build, pese a que el modelo base MedGemma las tiene.
- No se documentan tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de analiticas en el hogar: el usuario fotografia una analitica, pasa el OCR por el modelo y obtiene un JSON con los valores extraidos y sus citas textuales para incorporarlos a un archivo local. El tamano Q4_K_M permite ejecutarlo en un portatil sin subir datos clinicos a la nube.
- Gestion de recetas y medicacion familiar: el modelo extrae farmacos y pautas de recetas escaneadas, y su comportamiento entrenado le lleva a preguntar cuando faltan dosis o unidades en lugar de inventarlas.
- Archivo de informes de alta: conversion de informes hospitalarios a registros estructurados con evidencia, util para mantener un historial familiar coherente y auditable.
- Asistente local de aclaraciones: ante un registro ambiguo, el modelo formula preguntas de desambiguacion entre miembros de la familia antes de proponer la entrada.
- Triage basico en aplicaciones de salud personal: gracias al comportamiento de escalado ante sintomas de alarma, puede marcar registros que requieren atencion inmediata para revision humana.
- Investigacion sobre extraccion de informacion clinica: el desglose de evaluacion publicado (incluido red-team) lo convierte en una base para estudiar comportamiento de rechazo y contratos de salida JSON en modelos medicos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un desglose de evaluacion cualitativo o de contrato (304 train / 23 val / 50 red-team, comprobaciones de contrato) en la model card del adaptador, sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9-3,2 GB con el fichero Q4_K_M de 2,38 GB, mas una ventana KV dependiente del contexto (no disponible).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; tambien funciona en CPU via llama.cpp.
- Cabe en GPU consumer: si, practicamente todas las GPU modernas con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp (`llama-cli` con `-cnv`), Ollama (`ollama create` a partir de un Modelfile con `FROM`), y potencialmente cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PersonalFamilyHealth-4B-record-v1.1-GGUF | No verificado (4B declarados) | No disponible | No | HAI-DEF pass-through | GGUF publico en HF |
| google/medgemma-4b-it | No disponible | No disponible | Si | HAI-DEF | Gated en HF |
| Adapter LoRA original (PersonalFamilyHealth-Record-MedGemma-4B-LoRA) | Adaptador sobre base | No disponible | No (hereda del base) | HAI-DEF pass-through | HF |

Comparativa de rendimiento: no disponible, sin datos de benchmarks publicados. Otras alternativas de la misma categoria (modelos medicos locales de ~4B en GGUF) no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion, NO un dispositivo medico: no debe usarse para diagnostico ni para calcular o proponer dosis.
- Solo texto: este build no incorpora la torre de vision de MedGemma, por lo que no puede procesar imagenes directamente.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- Licencia HAI-DEF con marcado de fichero modificado: es imprescindible revisar los terminos de Google (enlace en la seccion de enlaces) antes de cualquier uso, especialmente comercial.
- Riesgo de alucinacion inherente a un modelo de 4B: aunque el entrenamiento incluye contratos JSON y citas de evidencia, la salida requiere validacion humana.
- Longitud de contexto no documentada: no se conoce la ventana maxima para informes largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- El fichero GGUF no incluye informacion sobre parametros totales verificados; el recuento de parametros no esta validado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huifer/PersonalFamilyHealth-4B-record-v1.1-GGUF
- Modelo base del adaptador: https://huggingface.co/huifer/PersonalFamilyHealth-Record-MedGemma-4B-LoRA
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo base MedGemma: `google/medgemma-4b-it` (gated en Hugging Face)
