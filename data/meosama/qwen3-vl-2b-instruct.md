# Meosama/Qwen3-VL-2B-Instruct

## Resumen

Meosama/Qwen3-VL-2B-Instruct es un adaptador LoRA de PEFT construido sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, un modelo de lenguaje y vision (VLM) de 2.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador no es un modelo independiente: se publica como un conjunto de pesos delta (repo de 0,1 GB) que debe cargarse junto con el modelo base para funcionar. Su proposito concreto es la extraccion estructurada de informacion de documentos vietnamitas en formato JSON, combinando un esquema guiado (Part 1 Schema-Guided) con induccion de esquema hibrida basada en reglas (Part 2 Hybrid Rulebook Schema Induction).

La relevancia de esta publicacion es acotada y muy especializada: se trata de un ajuste fino orientado a OCR y parsing documental en vietnamita, un idioma con poca representacion en adaptadores publicos. El autor reporta una validacion sobre un conjunto "Golden 6" y "Unseen 120" con puntuaciones de 0,9458 y 0,9487 respectivamente, y una tasa de JSON valido de 1,0000. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y no incluye informacion sobre licencia, pipeline ni idiomas soportados en los metadatos de Hugging Face.

La tecnica de fusion empleada es KnOTS LoRA merge, que combina dos versiones del adaptador (v1_sft y v2_patch) con pesos 0,3 y 0,7. El adaptador usa rango r=32, lora_alpha=64 y aplica LoRA unicamente a los modulos de atencion y MLP del LLM, no a la torre de vision. Esto implica que las capacidades visuales del modelo base se conservan intactas y el ajuste se concentra en la generacion de texto estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer VLM Qwen3-VL (adaptador de atencion + MLP del LLM) |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base Qwen3-VL-2B-Instruct tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (objetivo del ajuste); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rango LoRA | r=32 |
| lora_alpha | 64 |
| Modulos objetivo | atencion y MLP del LLM (no vision) |
| Metodo de fusion | KnOTS LoRA merge (0,3 * v1_sft + 0,7 * v2_patch) |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-VL-2B-Instruct, un modelo de vision y lenguaje de la familia Qwen3-VL. El ajuste es un LoRA de rango 32 con alpha 64 aplicado exclusivamente a los modulos de atencion y MLP del componente de lenguaje, dejando la torre de vision sin modificar. Esta decision de diseno es coherente con el objetivo: la tarea no requiere reentrenar la percepcion visual, sino ensenar al LLM a producir JSON estructurado a partir de las representaciones visuales ya existentes.

El entrenamiento se articula en dos fases que el autor denomina Part 1 Schema-Guided y Part 2 Hybrid Rulebook Schema Induction. La primera parece un SFT clasico guiado por esquema; la segunda introduce un componente hibrido basado en reglas para inducir el esquema. Los dos adaptadores resultantes (v1_sft y v2_patch) se fusionan mediante KnOTS LoRA merge con ponderacion 0,3 y 0,7, una tecnica de merging de adaptadores que busca combinar habilidades sin reentrenar. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Extraccion de informacion estructurada de documentos vietnamitas en JSON.
- OCR y parsing de documentos con salida validada como JSON (tasa de JSON valido reportada de 1,0000).
- Induccion de esquema hibrida: combinacion de esquema guiado y reglas para determinar la estructura de salida.
- Capacidades visuales heredadas del modelo base Qwen3-VL-2B-Instruct (no reentrenadas).
- Generacion de texto y razonamiento multilingue heredados del modelo base (no verificados para este adaptador).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el adaptador convierte la imagen del documento en un JSON con campos estructurados, adecuado para pipelines contables que necesitan datos parseables en lugar de texto libre.
- Extraccion de datos de formularios administrativos: dado que el ajuste combina esquema guiado e induccion de reglas, puede aplicarse a formularios con estructura variable donde el esquema no esta completamente fijado de antemano.
- Procesamiento de contratos y documentos legales en vietnamita: la salida JSON validada facilita la integracion en sistemas de gestion documental y busqueda estructurada.
- Enriquecimiento de bases de datos a partir de PDFs escaneados: el modelo base aporta OCR y el adaptador aporta la estructura, permitiendo cargar registros directamente en una base de datos relacional.
- Automatizacion de back-office en empresas con operaciones en Vietnam: extraccion de campos clave (fechas, importes, nombres, direcciones) para reducir la introduccion manual de datos.
- Pipeline de validacion documental: la alta tasa de JSON valido reportada permite usar la salida directamente en validadores de esquema sin pasos intermedios de reparacion.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Puntuacion |
|---|---|
| Golden 6 (validacion) | 0,9458 |
| Unseen 120 (validacion) | 0,9487 |
| Tasa de JSON valido | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son metricas internas del autor sobre sus propios conjuntos de validacion y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito real lo determina el modelo base Qwen3-VL-2B-Instruct (2B parametros).
- VRAM estimada para el modelo base en precision completa (FP16): aproximadamente 4-5 GB, mas el coste de las activaciones y del procesamiento de imagenes.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1,5-2,5 GB, dependiendo de la implementacion.
- GPU consumer: un modelo de 2B en 4 bits cabe en GPUs con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070). En FP16 requiere al menos 8 GB (RTX 3070, RTX 4060 Ti).
- GPU de datacenter: A100, H100 y L40S son sobredimensionadas para 2B, pero utiles para alto throughput por batch.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre transformers; para servir en produccion se puede fusionar con el modelo base y exportar a vLLM, TGI o llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meosama/Qwen3-VL-2B-Instruct (este) | 2B (base) + LoRA | no disponible | Extraccion JSON vietnamita | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | VLM generalista | no disponible | Hugging Face (modelo base) |
| Adaptadores OCR/VLM genericos | variable | variable | OCR multilingue | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, enfoque y disponibilidad.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar Qwen/Qwen3-VL-2B-Instruct como modelo base.
- La licencia no esta declarada en los metadatos ni en la model card; no se puede confirmar el uso comercial.
- El ajuste esta orientado a vietnamita; el rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- Las metricas reportadas (0,9458 y 0,9487) proceden de conjuntos internos del autor (Golden 6 y Unseen 120) y no de benchmarks estandar; su generalizacion es incierta.
- El conjunto "Golden 6" es muy pequeno, lo que limita la significacion estadistica de esa cifra.
- Riesgo de alucinacion en campos ausentes del documento: el modelo puede inventar valores para completar el esquema JSON, un problema conocido en extraccion estructurada.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluacion de robustez ante documentos degradados o dominios no vistos.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente.
- La fusion KnOTS con pesos 0,3/0,7 es una eleccion del autor sin justificacion documentada en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Meosama/Qwen3-VL-2B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
