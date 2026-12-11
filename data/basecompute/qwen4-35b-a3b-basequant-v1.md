# basecompute/Qwen4-35B-A3B-BaseQuant-V1

## Resumen

Qwen4-35B-A3B-BaseQuant-V1 es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario basecompute bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un build de cuantizacion orientado a llama.cpp que busca preservar con mayor fidelidad la distribucion de probabilidad del modelo original en BF16 respecto a otras cuantizaciones populares del mismo tamano en disco.

El autor reporta que, sobre texto de validacion, esta cuantizacion queda un 12% mas cerca del modelo BF16 que la cuantizacion de unsloth con la misma huella de GPU. El artefacto principal, `Qwen4-35B-A3B-BaseQuant-V1-Medium.gguf`, ocupa 48,98 GB en disco y requiere 24,48 GB de VRAM, lo que lo situa en el rango de GPUs de 24 GB. El repositorio declara 56.376.690.560 parametros totales en safetensors y un tamano total de 147,7 GB.

El modelo es solo texto y esta pensado para despliegue local con llama.cpp (build b12969 o posterior) o con el runtime SuperFluid. Conserva la capa MTP (multi-token prediction) del modelo base para permitir decodificacion especulativa mediante `--spec-type draft-mtp`. La model card no detalla la arquitectura interna, los datos de entrenamiento ni los idiomas soportados del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; la model card no la describe) |
| Parametros totales | 56.376.690.560 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre sugiere un esquema MoE con 35B totales y 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso de llama.cpp (`-c 32768`); maximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF Medium (48,98 GB en disco, 24,48 GB en GPU); bundle `.base` para baseRT; no se listan otros niveles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), bundle `.base` (baseRT); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura del modelo base Qwen/Qwen4-35B-A3B: no se especifica si es un transformer denso, un mixture of experts, un modelo hibrido ni detalles de atencion. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion. BaseQuant V1 es un pipeline propio del autor que produce pesos GGUF y bundles `.base` optimizados para minimizar la divergencia KL respecto al modelo en BF16. El GGUF conserva la capa MTP del modelo original, lo que habilita decodificacion especulativa con `--spec-type draft-mtp` en llama.cpp b13005 o posterior. El autor reporta que el bundle `.base` se mide en baseRT, mientras que el resto de comparativas se miden en llama.cpp.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repo).
- Generacion de codigo: la evaluacion interna incluye una categoria Code con 2.877 tokens y una divergencia KL baja (0,01916).
- Razonamiento matematico: categoria Math evaluada con 4.608 tokens.
- Uso de herramientas: categoria Tool use evaluada con 2.685 tokens, con la KL mas baja entre las tres cuantizaciones comparadas (0,00917).
- Contexto largo: categoria Long context evaluada con 2.048 tokens; el ejemplo de despliegue usa 32.768 tokens de ventana.
- Capacidad multilingue: se evalua una categoria Multilingual, aunque no se listan los idiomas concretos.
- Decodificacion especulativa mediante la capa MTP conservada en el GGUF.
- Solo texto: la model card indica explicitamente "Text only", sin soporte de vision ni audio.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: el GGUF Medium ocupa 24,48 GB en GPU, por lo que encaja en tarjetas como la RTX 4090 o la RTX 3090 con llama.cpp y `-ngl 99`, sin necesidad de infraestructura multi-GPU.
- Asistentes conversacionales multi-turno: la categoria Chat muestra una KL de 0,03718, la mas baja de las tres cuantizaciones, lo que indica que el comportamiento conversacional se preserva bien respecto a BF16.
- Generacion de codigo en pipelines locales: la baja divergencia en la categoria Code (0,01916) y el soporte de llama-server permiten integrarlo como backend de autocompletado o revision en entornos de desarrollo sin conexion.
- Automatizacion con tool calling: la categoria Tool use obtiene la KL mas baja del conjunto (0,00917), adecuada para agentes que invocan funciones y APIs en local.
- Procesamiento de documentos largos: con 32.768 tokens de contexto configurados, sirve para resumir o extraer informacion de contratos, informes o articulos tecnicos.
- Razonamiento matematico y cientifico asistido: las categorias Math (0,01285) y Science (0,01408) mantienen divergencias bajas, utiles para tutoria o verificacion de calculos.
- Sustitucion de BF16 en produccion con restricciones de VRAM: al reducir la huella a 24,48 GB con una fidelidad cercana al original, permite servir el modelo en hardware que no admitiria los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente publica divergencia KL de la distribucion del siguiente token respecto al modelo en BF16, medida en llama.cpp sobre 29.154 tokens de texto de validacion en nueve categorias.

| Categoria | Tokens | BaseQuant `.gguf` | unsloth `UD-Q4_K_XL` | unsloth `UD-Q4_K_M` | BaseQuant `.base` |
|---|---:|---:|---:|---:|---:|
| Chat | 2.819 | **0,03718** | 0,04434 | 0,04201 | 0,03856 |
| Code | 2.877 | **0,01916** | 0,02267 | 0,02200 | 0,01723 |
| Long context | 2.048 | 0,01990 | 0,02033 | **0,01820** | 0,02134 |
| Math | 4.608 | 0,01285 | **0,01240** | 0,01347 | 0,01210 |
| Multilingual | 4.260 | **0,01293** | 0,01798 | 0,01577 | 0,01333 |
| Prose | 3.988 | **0,07123** | 0,07647 | 0,07346 | 0,06323 |
| Research | 1.844 | **0,00967** | 0,01125 | 0,01292 | 0,00952 |
| Science | 4.025 | **0,01408** | 0,01751 | 0,01683 | 0,01287 |
| Tool use | 2.685 | **0,00917** | 0,01115 | 0,01411 | 0,01419 |
| **Total** | 29.154 | **0,02395** | 0,02716 | 0,02643 | 0,02312 |

La negrita marca la KL mas baja entre las tres cuantizaciones GGUF comparadas. BaseQuant `.gguf` gana en siete de las nueve categorias; pierde en Long context frente a `UD-Q4_K_M` y en Math frente a `UD-Q4_K_XL`.

## Requisitos de hardware

- VRAM estimada: 24,48 GB para el GGUF Medium segun la model card.
- GPU recomendadas: tarjetas con al menos 24 GB de VRAM, como RTX 4090, RTX 3090, A5000 o L4; no se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con 24 GB, siempre que se reserve margen para el contexto y el runtime.
- Opciones de despliegue: llama.cpp (b12969 o posterior; probado con b13023) mediante `llama-server`, y SuperFluid 0.2.7 con runtime llamacpp. No se mencionan vLLM, TGI ni Ollama.
- Decodificacion especulativa: disponible con `--spec-type draft-mtp` en llama.cpp b13005 o posterior, gracias a la capa MTP conservada en el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella en GPU | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| BaseQuant V1 Medium | 56.376.690.560 (repo) | 32.768 (ejemplo) | 24,48 GB | Apache 2.0 | GGUF, `.base` | KL total 0,02395 |
| unsloth `UD-Q4_K_XL` | no disponible | no disponible | 24,72 GB | no disponible | GGUF | KL total 0,02716 |
| unsloth `UD-Q4_K_M` | no disponible | no disponible | no disponible | no disponible | GGUF | KL total 0,02643 |

La comparativa se limita a las cuantizaciones del mismo modelo base incluidas en la model card; no se aportan datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Solo texto: no hay soporte de vision, audio ni modalidades adicionales.
- Idiomas soportados no documentados: aunque se evalua una categoria Multilingual, no se enumeran los idiomas cubiertos.
- Requiere llama.cpp b12969 o posterior; versiones anteriores pueden no cargar el GGUF correctamente.
- La decodificacion especulativa por MTP exige llama.cpp b13005 o posterior.
- La model card no documenta sesgos, tasa de alucinacion ni comportamiento en dominios fuera de las nueve categorias evaluadas.
- La evaluacion se basa exclusivamente en divergencia KL respecto a BF16; no hay benchmarks de calidad de tarea que permitan estimar el rendimiento absoluto.
- El bundle `.base` se mide en baseRT y no es directamente comparable con las mediciones en llama.cpp del resto de columnas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, ya que la model card no las detalla.
- El repositorio ocupa 147,7 GB, por lo que la descarga y el almacenamiento requieren planificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basecompute/Qwen4-35B-A3B-BaseQuant-V1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de referencia de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release de llama.cpp b13023: https://github.com/ggml-org/llama.cpp/releases/tag/b13023
- Instalador de SuperFluid: https://superfluid.sh/install.sh
