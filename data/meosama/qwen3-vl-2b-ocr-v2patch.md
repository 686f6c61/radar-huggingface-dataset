# Meosama/qwen3-vl-2b-ocr-v2patch

## Resumen

El modelo `Meosama/qwen3-vl-2b-ocr-v2patch` es un adaptador LoRA (PEFT) sobre el modelo base multimodal `Qwen/Qwen3-VL-2B-Instruct`, desarrollado por el usuario Meosama. No se trata de un modelo completo, sino de un checkpoint de ajuste fino supervisado (SFT) orientado a la extraccion de JSON estructurado a partir de documentos vietnamitas, es decir, una tarea de OCR combinada con comprension de documentos y serializacion de la informacion extraida.

El adaptador se presenta como un "parche quirurgico" (surgical patch) del entrenamiento, preparado para pruebas A/B sobre un conjunto de evaluacion denominado `dev_quick_50`. Emplea rango LoRA `r=32` y `lora_alpha=64`, y segun la model card el ajuste afecta solo al componente de lenguaje (LLM-only), no a la torre de vision del modelo base.

Su relevancia es limitada y muy especifica: se trata de un artefacto de investigacion personal, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados. Resulta util unicamente como referencia para quien quiera reproducir o comparar tecnicas de adaptacion LoRA sobre Qwen3-VL para tareas de extraccion estructurada de documentos en vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL (vision-lenguaje) |
| Parametros totales | no disponible (adaptador LoRA de 0.1 GB; el modelo base Qwen3-VL-2B-Instruct tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (objetivo del ajuste); el modelo base es multilingue, pero no se especifica el conjunto |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 con `lora_alpha=64` aplicado sobre el modelo base `Qwen3-VL-2B-Instruct`, que combina una torre de vision con un LLM transformer. Segun la model card, el ajuste es "LLM-only", lo que implica que los modulos adaptados pertenecen unicamente al decodificador de lenguaje y la torre de vision permanece congelada. El checkpoint corresponde a un entrenamiento SFT (supervised fine-tuning) identificado como `vast_v2_patch/sft/adapter`, descrito como un parche quirurgico sobre una version previa.

No se proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio esquema LoRA. El unico detalle operativo es que el checkpoint esta preparado para pruebas A/B sobre el conjunto `dev_quick_50`, lo que sugiere una evaluacion comparativa contra una version anterior del adaptador.

## Capacidades

- Extraccion de JSON estructurado a partir de documentos vietnamitas (tarea principal del ajuste).
- OCR y comprension de documentos: al heredar la torre de vision de Qwen3-VL, procesa imagenes de documentos y extrae texto e informacion de campos.
- Generacion de texto y razonamiento multimodal heredados del modelo base Qwen3-VL-2B-Instruct.
- Capacidades multilingues del modelo base, aunque el ajuste esta orientado especificamente al vietnamita.
- Soporte de tool calling y function calling: no documentado en la model card; se desconoce si el ajuste lo preserva.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Modo thinking, vision o audio adicionales: no documentados mas alla de la vision inherente al modelo base.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el adaptador convierte la imagen del documento en un JSON con campos estructurados (importes, fechas, emisor), aprovechando la torre de vision del modelo base y el ajuste especifico para serializacion.
- Extraccion de datos de formularios administrativos: permite poblar bases de datos a partir de documentos escaneados en vietnamita sin definir plantillas manuales por tipo de documento.
- Procesamiento de documentos de identidad y contratos: util para pipelines de onboarding o KYC en los que se requiere extraer campos concretos a JSON de forma reproducible.
- Automatizacion de entrada de datos en sistemas ERP o CRM: el JSON de salida puede consumirse directamente por APIs internas, reduciendo la intervencion manual en flujos con documentacion en vietnamita.
- Conjunto de evaluacion para investigacion en adaptadores LoRA: el checkpoint sirve como referencia para comparar estrategias de ajuste (parche quirurgico frente a SFT completo) sobre tareas de extraccion documental.
- Prototipado rapido de OCR estructurado en local: al ser un adaptador de 0.1 GB sobre un modelo de 2B, puede cargarse junto al modelo base en entornos con recursos moderados para pruebas de concepto.
- A/B testing de versiones de adaptador: el propio checkpoint esta disenado para compararse sobre `dev_quick_50`, por lo que encaja en flujos de evaluacion interna de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. El adaptador LoRA anade un coste marginal sobre el modelo base Qwen3-VL-2B-Instruct; en precision FP16 el modelo base de 2B requiere del orden de 4-5 GB de VRAM, y en cuantizacion de 4 bits podria situarse en torno a 2-3 GB, aunque estas cifras no las confirma el autor.
- GPU recomendadas: no documentadas por el autor. Por tamano del modelo base, una GPU consumer con 8 GB o mas (por ejemplo, RTX 3060/4060/4070) seria suficiente en cuantizacion, y una A100 o H100 no seria necesaria.
- Compatibilidad con GPU consumer: probable por el tamano del modelo base (2B), pero no verificado en la model card.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con la libreria `peft` (Hugging Face Transformers). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meosama/qwen3-vl-2b-ocr-v2patch | LoRA sobre 2B | no disponible | Adaptador OCR vietnamita | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-VL-2B-Instruct (modelo base) | 2B | no disponible en la informacion | VLM completo | no disponible en la informacion | Hugging Face |
| Otros adaptadores OCR sobre Qwen3-VL | no disponible | no disponible | LoRA | no disponible | no disponible |

No se dispone de datos de rendimiento ni de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto de investigacion personal: cero descargas y cero likes, sin senales de validacion por parte de la comunidad.
- Licencia no declarada: no queda claro si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar `Qwen/Qwen3-VL-2B-Instruct` y la libreria `peft`, lo que anade complejidad de despliegue.
- Ajuste limitado al LLM: la torre de vision no se adapta, por lo que la calidad del OCR depende enteramente del modelo base.
- Especializado en vietnamita: su comportamiento en otros idiomas no esta documentado y probablemente degradado respecto al modelo base.
- Sin datos de entrenamiento publicados: se desconoce el volumen y la composicion del dataset, lo que impide evaluar sesgos o cobertura.
- Riesgo de alucinacion: como todo modelo generativo aplicado a extraccion de campos, puede inventar valores ausentes en el documento; conviene validar el JSON de salida.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base ni frente a versiones previas del adaptador.
- Fecha de creacion futura (2026-12-09) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meosama/qwen3-vl-2b-ocr-v2patch
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft
