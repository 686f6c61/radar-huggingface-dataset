# dhirajpatra/Llama-32-COBOL-to-Python-Financial-Modernization-Adapter

## Resumen

`dhirajpatra/Llama-32-COBOL-to-Python-Financial-Modernization-Adapter` es un repositorio de Hugging Face que documenta una arquitectura de referencia y un plan de entrenamiento reproducible para un sistema de modernizacion de codigo COBOL de mainframe AS/400 a Python, orientado a rutinas de pagos internacionales SWIFT en banca de inversion. El autor, dhirajpatra, lo presenta como el resultado de un proyecto de modernizacion legacy para un banco de inversion global de primer nivel, aunque **los pesos del adaptador no se distribuyen publicamente**: permanecen en una VPC aislada del cliente por politicas de gobernanza de datos y propiedad intelectual. Lo que si se publica es la especificacion arquitectonica, el esquema de prompts, los hiperparametros de QLoRA y un notebook de fine-tuning.

El modelo base es `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.210 millones de parametros con 128.000 tokens de contexto, sobre el que se aplica un adaptador LoRA entrenado con cuantizacion 4-bit NormalFloat (nf4) y doble cuantizacion. El repositorio es relevante ahora porque documenta un patron concreto de especializacion vertical: en lugar de un modelo generalista, se propone un adaptador pequeno que resuelve cuatro modos de fallo especificos de la banca (precision decimal fija, inyeccion de contexto de copybooks, integridad de mensajes SWIFT y cumplimiento de estandares de codigo institucionales) mediante datos curados y enmascaramiento de perdida solo en el asistente.

Conviene subrayar desde el principio que este artefacto es fundamentalmente **documental**: no contiene pesos descargables, por lo que no puede ejecutarse tal cual. Su valor es metodologico y de referencia para equipos que quieran replicar el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre el modelo base |
| Parametros totales | 3.210 millones (modelo base); adaptador LoRA con rango r=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NormalFloat (nf4) con doble cuantizacion y `bfloat16` como dtype de computo (`bitsandbytes`); pesos del adaptador en safetensors (no publicados) |
| Idiomas soportados | Ingles (`en` segun la model card); el codigo COBOL y Python generado es independiente del idioma natural |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador `adapter_model.safetensors`, no distribuido publicamente); el modelo base usa safetensors/GGUF segun el repositorio de Meta |

## Arquitectura y entrenamiento

El sistema parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion causal estandar, y le aplica un adaptador LoRA con rango `r = 16`, `lora_alpha = 32` y `lora_dropout = 0.05` sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realiza con QLoRA en 4-bit NormalFloat con doble cuantizacion, usando `bfloat16` como dtype de computo, optimizador Paged AdamW de 8 bits y un scheduler coseno con warmup y tasa de aprendizaje `2e-5`.

La ingenieria de datos es la parte mas detallada de la model card. Se armonizan dos fuentes: un corpus abierto de COBOL a Python de Hugging Face (cobertura sintactica general) y patrones bancarios curados de AS/400 y SWIFT (anonimizados y sinteticos). El proceso incluye normalizacion a la plantilla de chat de Llama 3.2 (`system`, `user`, `assistant`), enriquecimiento sintetico de las muestras abiertas extrayendo declaraciones de variables a bloques `COPYBOOK` estructurados, y sanitizacion de los objetivos Python mediante analisis estatico AST para eliminar anti-patrones como aritmetica de moneda en coma flotante. El loss se calcula exclusivamente sobre los tokens del asistente (enmascaramiento assistant-only) y las ultimas fases de entrenamiento ponderan al alza los pares de transacciones financieras de alta precision.

Las innovaciones tecnicas destacables son tres: el mapeo de campos COBOL de decimal empaquetado (`PIC 9(13)V99 COMP-3`) a `decimal.Decimal` con reglas de redondeo explicitas en lugar de `float` IEEE 754; la inyeccion de contexto de `WORKING-STORAGE` y `COPYBOOK` junto a la logica de `PROCEDURE DIVISION`; y la preservacion de la logica de parseo, validacion y enrutado a nivel de campo de mensajes SWIFT MT103 y MT202.

## Capacidades

- Traduccion de codigo COBOL de mainframe AS/400 a Python tipado e idiomatico.
- Mapeo de aritmetica financiera de precision fija a `decimal.Decimal` con reglas de redondeo explicitas.
- Parseo de contexto de copybooks y `WORKING-STORAGE` para desambiguar estructuras de registro.
- Preservacion de logica de mensajeria SWIFT (MT103, MT202) a nivel de campo.
- Generacion de codigo con anotaciones de tipado estricto, manejo de excepciones y estructura modular.
- Capacidad de generacion de texto generica heredada del modelo base Llama 3.2 3B Instruct.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso especifico para este adaptador.
- No se documenta capacidad multimodal (vision, audio) ni modo de pensamiento.

## Casos de uso

- Migracion de rutinas de pago SWIFT: el adaptador traduce modulos COBOL de procesamiento de transacciones internacionales a Python, manteniendo la logica de parseo y validacion de campos MT103/MT202, lo que permite sustituir componentes del mainframe sin reescribir la logica de negocio a mano.
- Refactorizacion de calculo financiero con precision decimal: al mapear campos `COMP-3` a `decimal.Decimal`, el modelo evita la perdida de precision de IEEE 754 en calculos de tipos de cambio y redondeos, un requisito regulatorio en banca.
- Generacion de codigo con contexto de copybooks: en pipelines de modernizacion, se inyectan los layouts de `COPYBOOK` y `WORKING-STORAGE` en el prompt para que el Python generado respete exactamente la estructura de registros del sistema legado.
- Validacion automatica en CI/CD: el codigo generado se puede pasar por `mypy` y `ruff` como puerta de calidad en un pipeline, y el framework de evaluacion descrito verifica equivalencia funcional con las rutinas COBOL originales mediante payloads SWIFT sinteticos.
- Formacion de equipos de modernizacion: el repositorio sirve como blueprint reproducible (notebook de fine-tuning incluido) para que otros equipos de ingenieria financiera entrenen sus propios adaptadores con datos propietarios.
- Auditoria de conformidad numerica: la verificacion de que el 100% de los campos de moneda y tipo de cambio usan `decimal.Decimal` (cero fuga de `float`) se puede integrar como test automatizado en el proceso de aceptacion de codigo migrado.
- Prototipado de asistentes de codigo internos: el esquema de prompts y la plantilla de chat normalizada sirven de base para desplegar un asistente de traduccion COBOL-Python dentro de una VPC aislada.

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Describe un framework de evaluacion en tres capas sobre un conjunto retenido de transacciones financieras: validacion sintactica y analisis estatico con AST, `mypy` y `ruff`; cumplimiento de tipos numericos con verificacion del 100% de conversion a `decimal.Decimal`; y pruebas de equivalencia funcional ejecutando payloads SWIFT sinteticos a traves de las rutinas COBOL legacy y de los modulos Python generados para verificar paridad bit a bit en redondeos y casos limite. No se proporcionan cifras concretas de esas pruebas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en 4-bit: aproximadamente 2,5-3 GB de pesos mas overhead de contexto; en `bfloat16` completo, alrededor de 6,5-7 GB.
- El adaptador LoRA en si es pequeno (rango 16 sobre siete modulos), del orden de decenas de MB, pero **no esta disponible para descarga**.
- GPU recomendadas para el modelo base: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para inferencia cuantizada; A100 o H100 para entrenamiento QLoRA a mayor escala.
- Cabe en GPU consumer: si, el modelo base de 3B en 4-bit cabe en GPUs de 6-8 GB.
- Opciones de despliegue del modelo base: vLLM, llama.cpp, Ollama, TGI y transformers; el adaptador, al no publicarse, no es desplegable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Este adaptador (Llama 3.2 3B + LoRA COBOL-Python) | 3.210 M (base) + LoRA r=16 | 128.000 | Traduccion COBOL a Python financiero | MIT | No (solo blueprint) |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M | 128.000 | Instrucciones generales | Llama 3.2 Community License | Si |
| Qwen2.5-Coder-3B-Instruct | 3.090 M | 32.768 | Generacion de codigo general | Apache 2.0 | Si |
| CodeLlama-7B-Instruct | 6.740 M | 16.384 | Generacion de codigo | Llama 2 Community License | Si |

La comparativa es aproximada: no hay benchmarks publicados de este adaptador que permitan contrastar su rendimiento frente a los modelos generalistas de codigo. La diferencia principal no es de tamano sino de especializacion: los alternativos son modelos generalistas de codigo, mientras que este adaptador esta orientado a un dominio muy concreto (COBOL financiero AS/400 y SWIFT) y no es descargable.

## Limitaciones y advertencias

- **Los pesos del adaptador no estan publicados**: el repositorio es una especificacion arquitectonica y un blueprint de entrenamiento, no un modelo ejecutable. No se puede descargar ni inferir con el.
- La model card justifica la no distribucion por politicas de gobernanza de datos y propiedad intelectual del cliente; cualquier reutilizacion requiere reentrenar con datos propios.
- Riesgo de alucinacion en codigo generado: como todo LLM, puede producir APIs inexistentes o logica incorrecta; por eso el propio autor recomienda validacion AST, `mypy`, `ruff` y pruebas de equivalencia funcional.
- Sesgos heredados del modelo base Llama 3.2 3B Instruct y de los corpus de entrenamiento; no se documenta analisis de sesgo.
- Cobertura limitada al dominio financiero COBOL/SWIFT; el rendimiento fuera de ese ambito no esta evaluado.
- Idioma natural documentado solo en ingles; el codigo generado es independiente del idioma, pero los prompts y la documentacion estan en ingles.
- La licencia MIT del repositorio aplica al artefacto publicado (documentacion y notebook), pero el modelo base tiene su propia licencia (Llama 3.2 Community License) con restricciones de uso comercial que deben respetarse al reentrenar.
- No hay datos de benchmarks estandar ni de latencia/throughput, lo que impide comparar objetivamente con alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dhirajpatra/Llama-32-COBOL-to-Python-Financial-Modernization-Adapter
- Notebook de fine-tuning reproducible: https://github.com/dhirajpatra/jupyter_notebooks/blob/badddee811390023fb64752bba6d21b2444616a5/LLM/fine-tune-llama3-2.ipynb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria bitsandbytes (cuantizacion 4-bit): https://github.com/TimDettmers/bitsandbytes
