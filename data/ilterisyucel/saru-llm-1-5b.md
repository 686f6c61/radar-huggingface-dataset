# ilterisYucel/saru-llm-1.5b

## Resumen

Saru LLM 1.5B es un ajuste fino por QLoRA/SFT del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario ilterisYucel en Hugging Face. Su proposito es muy concreto: extraer informacion estructurada en formato JSON a partir de documentos de mediacion turcos (textos convertidos desde UDF, PDF, DOCX o XLS) y volcarla en un esquema fijo de 21 campos que incluye datos como el nombre del colegio de mediacion, numero de expediente, mediador, partes implicadas, materia del conflicto, resultado, fechas, importes y un resumen del expediente.

No es un modelo conversacional de proposito general, sino un extractor de dominio restringido. Se entreno sobre un corpus sintetico de documentos de mediacion, con QLoRA de 4 bits, en una unica GPU de consumo (RTX 5050 Laptop de 8 GB) durante unos 37 minutos. El resultado es un adaptador LoRA de rango 16 sobre el modelo base, que se distribuye tambien en formato GGUF para su uso con llama.cpp.

Su relevancia practica radica en que demuestra un flujo de trabajo reproducible para digitalizar y estructurar expedientes administrativos o juridicos con recursos minimos, aunque con un alcance limitado: 1.543 millones de parametros, contexto de entrenamiento de 2048 tokens y una evaluacion sobre solo 69 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens en entrenamiento; el ejemplo de despliegue usa `-c 8192` en llama.cpp |
| Tipos de cuantizacion | QLoRA 4-bit NF4 en entrenamiento; GGUF (p. ej. `q4_0`) para inferencia; safetensors del adaptador y del modelo base |
| Idiomas soportados | Turco (dominio de entrenamiento); el modelo base soporta multilingue, pero el ajuste esta orientado al turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA en `adapter/`), GGUF, modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.543 millones de parametros, y anade un adaptador LoRA con rango r=16 y alpha=32. El entrenamiento se realizo con QLoRA en 4 bits NF4, 3 epocas, tasa de aprendizaje 2e-4 y longitud de secuencia de 2048 tokens, sobre una RTX 5050 Laptop de 8 GB durante aproximadamente 37 minutos. El corpus de entrenamiento es sintetico: documentos de mediacion generados artificialmente, con datos sinteticos en los campos identificativos, y no se publica en el repositorio.

La innovacion tecnica no esta en la arquitectura, sino en el enfoque: un ajuste fino de tarea unica (structured extraction) sobre un esquema cerrado de 21 campos, con instrucciones en turco y salida JSON validable mediante `response_format` o JSON-schema. La perdida de evaluacion paso de 0.957 en el modelo base a 0.175 tras el ajuste fino sobre 69 ejemplos, y el autor indica que la coincidencia de campos en conjuntos reales deterministas mejora respecto al base, aunque no aporta cifras detalladas.

## Capacidades

- Extraccion de JSON estructurado desde texto de documentos de mediacion turcos, con 21 campos definidos.
- Generacion de un campo de resumen (`dosya_ozeti`) junto con los campos estructurados.
- Salida compatible con JSON-schema y `response_format`, lo que permite validacion determinista.
- Uso con llama.cpp mediante `llama-server` y plantilla Jinja (`--jinja`).
- Distribucion como adaptador PEFT/LoRA sobre el modelo base, ademas de GGUF.
- Capacidades residuales del modelo base (generacion de texto, instrucciones generales) potencialmente degradadas por el ajuste de tarea unica.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de expedientes de mediacion: el modelo convierte el texto extraido de un PDF o DOCX en un JSON con los 21 campos del esquema, lo que permite poblar una base de datos o un gestor documental sin introduccion manual.
- Validacion y control de calidad documental: al devolver JSON validable contra un esquema, se puede comprobar automaticamente que un expediente contiene los campos obligatorios antes de archivarlo.
- Pipeline de ingestion con llama.cpp: desplegado con `llama-server` en un puerto local, se integra como servicio de extraccion detras de un orquestador que envia el texto del documento y recibe el JSON.
- Analisis agregado de mediaciones: una vez estructurados los campos (resultado, importe, fechas, materia), se pueden calcular estadisticas de resultados o duraciones por tipo de conflicto.
- Prototipado en hardware de consumo: al caber en una GPU de 8 GB en cuantizacion 4 bits, sirve para pilotos de extraccion documental en equipos de sobremesa o portatiles sin infraestructura dedicada.
- Investigacion sobre SFT de tarea unica: el repositorio documenta el flujo completo (QLoRA, LoRA r=16, corpus sintetico, evaluacion con 69 ejemplos) y sirve como referencia para adaptar modelos pequenos a dominios administrativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta la perdida de evaluacion:

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Loss de evaluacion (69 ejemplos) | 0.957 | 0.175 |

No se aportan cifras de exactitud por campo, F1 de extraccion ni comparaciones con otros extractores.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en cuantizacion 4 bits (GGUF `q4_0`), en torno a 3 GB en fp16 para el modelo completo.
- GPU recomendadas: cualquier GPU con 4 GB o mas para cuantizacion 4 bits; RTX 3060, RTX 4060, RTX 4090 o superiores sin problema. El autor entreno en una RTX 5050 Laptop de 8 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), y por extension cualquier runtime compatible con GGUF (Ollama, etc.). El adaptador PEFT requiere cargar el modelo base Qwen2.5-1.5B-Instruct con transformers y PEFT.
- Latencia y throughput: no disponibles. El autor solo indica un tiempo de entrenamiento de unos 37 minutos en una RTX 5050 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saru LLM 1.5B | 1.543 M | 2048 (entrenamiento) | Extraccion JSON de mediacion en turco (LoRA sobre Qwen2.5) | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen2.5-1.5B-Instruct | 1.543 M | 32.768 tokens (modelo base) | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | ~3.000 M | 32.768 tokens | Instrucciones generales, mayor capacidad | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | ~1.200 M | 128.000 tokens | Instrucciones generales, multilingue | Licencia Llama 3.2 | Hugging Face |

La comparacion es aproximada: Saru LLM es un ajuste de tarea unica, mientras que los alternativos son modelos generalistas. Para extraccion estructurada en turco, el base Qwen2.5-1.5B-Instruct es el punto de referencia directo, y el ajuste reporta mejor loss (0.175 frente a 0.957) sobre el conjunto de evaluacion del autor.

## Limitaciones y advertencias

- Contexto de entrenamiento limitado a 2048 tokens; los documentos mas largos se truncan, con perdida de informacion.
- Ajuste fino de tarea unica y estrecho: el seguimiento general de instrucciones puede degradarse respecto al modelo base.
- Puede fallar en documentos con multiples apoderados o representantes y en variantes de documento no vistas durante el entrenamiento.
- Entrenado con solo 412 ejemplos de entrenamiento y evaluado con 69, un conjunto de evaluacion muy pequeno; las cifras de rendimiento no son concluyentes.
- Corpus de entrenamiento sintetico: el comportamiento sobre documentos reales puede diferir del reportado.
- Las salidas no son anonimas; no debe usarse para tratar datos personales sin base legal y sin revision humana.
- La salida no constituye asesoramiento juridico; se exige validacion determinista y revision humana en produccion.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinacion en campos no presentes en el documento; conviene validar contra el esquema y contra el texto de origen.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud ni idoneidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilterisYucel/saru-llm-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de PEFT: https://github.com/huggingface/peft
