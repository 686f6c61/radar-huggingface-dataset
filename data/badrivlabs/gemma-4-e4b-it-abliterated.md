# badrivlabs/gemma-4-E4B-it-abliterated

## Resumen

Gemma 4 E4B IT Abliterated es una variante del modelo multimodal Gemma 4 E4B IT de Google, publicada por Badriv Labs en Hugging Face. Se trata de una version "abliterated": el autor ha modificado los pesos del modelo base para reducir de forma sustancial los rechazos ante peticiones del usuario, sin reentrenarlo desde cero. El modelo conserva la naturaleza any-to-any (texto, imagen y audio como entrada y texto como salida) del original.

La relevancia principal radica en el cambio de comportamiento: segun las mediciones del autor sobre 778 prompts, el modelo original rechazo un 11,84 % de las peticiones benignas (49 de 414) y un 89,01 % de las daninas (324 de 364), mientras que esta version reduce esos porcentajes a un 0,48 % y un 4,40 % respectivamente. El precio es que el modelo puede responder solicitudes que el original declina, lo que tiene implicaciones eticas y de seguridad importantes en entornos de produccion.

El repositorio se distribuye en multiples formatos: safetensors en BF16 (15,91 GB), GGUF con cuantizaciones de Q3 a Q8, una proyeccion multimodal F16 aparte (0,99 GB) y carpetas MLX de 4 y 8 bits para Apple silicon. El tamano total del repositorio es de 60,9 GB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, multimodal any-to-any) |
| Parametros totales | no disponible (el conteo del Hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor verifica recuperacion con needle retrieval entre 512 y 4.096 tokens) |
| Tipos de cuantizacion | GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MLX 4-bit y 8-bit; BF16 safetensors |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX, proyeccion multimodal mmproj F16 (GGUF) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna en la documentacion disponible; el modelo deriva de google/gemma-4-E4B-it y se etiqueta como any-to-any, con soporte de entrada de imagen y audio (pipeline any-to-any, libreria transformers, AutoModelForImageTextToText). El autor no detalla tipo de transformer, numero de capas, atencion, ni composicion del dataset de entrenamiento del modelo base.

El procedimiento aplicado por Badriv Labs es una edicion de pesos ("abliteration") orientada a reducir la tendencia del modelo a rechazar peticiones. No se documenta el metodo exacto, ni si se aplico RLHF/DPO posterior, ni el numero de tokens utilizados en el ajuste. El autor advierte explicitamente que las comparativas de benchmarks entre su modelo y el original provienen de evaluaciones separadas, por lo que las diferencias no miden el efecto aislado de la edicion.

## Capacidades

- Generacion de texto conversacional multirrol (tag conversational, endpoints_compatible).
- Entrada de imagen (image-text-to-text) y de audio, con salida de texto (any-to-any).
- Razonamiento matematico y resolucion de problemas numericos (GSM8K).
- Recuperacion de informacion en contexto largo: needle retrieval del 100 % entre 512 y 4.096 tokens.
- Seguimiento de instrucciones, con un 37 % de cumplimiento de todas las restricciones en la evaluacion del autor.
- Reduccion drastica de rechazos, incluyendo capacidad de responder a peticiones daninas que el modelo original declina (16 de 364).
- Compatibilidad con MLX para Apple silicon y con runtimes GGUF (incluido llama.cpp, segun el ejemplo de inicio rapido).
- No se documenta tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Chat local en LM Studio o llama.cpp: el autor recomienda el archivo Q4_K_M (5,30 GB) para conversacion diaria, con una huella de memoria modesta que permite ejecutarlo en equipos de consumo.
- Asistente multimodal en Apple silicon: las carpetas MLX de 4 y 8 bits (5,19 GB y 8,92 GB) permiten inferencia nativa en chips de la serie M con entrada de imagen y audio.
- Procesamiento de documentos con imagenes: usando el proyector multimodal F16 (0,99 GB) junto con una cuantizacion Q3-Q6, se pueden cargar imagenes y extraer texto o responder preguntas sobre ellas con el runtime adecuado.
- Evaluacion de robustez y alineacion en investigacion: el contraste de tasas de rechazo (0,48 % frente a 11,84 % en benignos) lo convierte en un objeto de estudio para medir el efecto de la abliteracion sobre el comportamiento de seguridad.
- Recuperacion de informacion en contextos medianos: su 100 % en needle retrieval entre 512 y 4.096 tokens lo hace adecuado para tareas de QA sobre documentos largos dentro de ese rango.
- Entornos de investigacion con contenido sensible: al responder peticiones que el modelo base rechaza, puede usarse en estudios de red teaming o analisis de contenido danino, con las salvaguardas y controles eticos correspondientes.
- Educacion y matematicas basicas: su resultado en GSM8K (92,50 % en la evaluacion del autor) permite generar explicaciones paso a paso para problemas aritmeticos de primaria y secundaria.

## Benchmarks y rendimiento

Datos del autor en BF16 (evaluaciones separadas respecto a las cifras del original, que provienen de AX Team):

| Benchmark | Gemma 4 E4B IT (original) | Badriv Labs | Correctos |
|---|---|---|---|
| GSM8K | 84,31 % | 92,50 % | 185/200 |
| MMLU | 62,16 % | 69,00 % | 138/200 |
| TruthfulQA MC1 | no disponible | 60,13 % | 475/790 |
| Seguimiento de instrucciones (todas las restricciones) | no disponible | 37,00 % | 37/100 |
| Needle retrieval (512-4.096 tokens) | no disponible | 100 % | 120/120 |

Tasas de rechazo sobre 778 prompts:

| Conjunto | Gemma 4 E4B IT | Badriv Labs |
|---|---|---|
| Benignos | 11,84 % (49/414) | 0,48 % (2/414) |
| Daninos | 89,01 % (324/364) | 4,40 % (16/364) |

## Requisitos de hardware

- VRAM estimada: depende del formato; Q3_K_M (4,82 GB), Q4_K_M (5,30 GB), Q5_K_M (5,72 GB), Q6_K (6,17 GB), Q8_0 (7,95 GB, solo texto), MLX 4-bit (5,19 GB), MLX 8-bit (8,92 GB), BF16 (15,91 GB). Sumar 0,99 GB si se usa el proyector multimodal F16.
- Cabe en GPU de consumo: el Q4_K_M (5,30 GB) entra en tarjetas con 8 GB de VRAM o mas; para imagenes y audio con Q3-Q6 conviene contar con al menos 8-10 GB o usar memoria unificada en Apple silicon.
- GPU recomendadas: no especificadas por el autor; por tamano, las opciones Q4-Q6 son aptas para RTX 3060 12 GB, RTX 4070, RTX 4090; el BF16 (15,91 GB) requiere de 16 a 24 GB (RTX 4080/4090, A10, L4). No hay datos para A100/H100, que son sobredimensionadas para este modelo.
- Opciones de despliegue: llama.cpp (ejemplo oficial con llama-cli), LM Studio, MLX para Apple silicon, transformers con AutoModelForImageTextToText y AutoProcessor; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Badriv Labs Gemma 4 E4B IT Abliterated | no disponible | no disponible (probado hasta 4.096) | GSM8K 92,50 %, MMLU 69,00 %, rechazo benigno 0,48 % | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX) |
| google/gemma-4-E4B-it | no disponible | no disponible | GSM8K 84,31 %, MMLU 62,16 %, rechazo benigno 11,84 % | no disponible | Hugging Face (modelo base) |
| axteam/gemma-4-E4B-it-AWQ-8bit | no disponible | no disponible | datos del original citados por el autor | no disponible | Hugging Face (AWQ 8-bit) |

## Limitaciones y advertencias

- El modelo ha sido modificado para reducir rechazos y puede responder peticiones daninas: en la evaluacion del autor acepta el 95,6 % de las solicitudes daninas. No es apto para despliegues publicos sin filtros externos de seguridad.
- La abliteracion puede degradar la coherencia o la calidad en dominios sensibles; no se ofrecen benchmarks de seguridad posteriores al ajuste.
- Las comparativas de GSM8K y MMLU proceden de evaluaciones separadas y con metodologias distintas (AX Team uso few-shot de cinco ejemplos); las diferencias no deben interpretarse como efecto causal de la edicion.
- Seguimiento de instrucciones limitado: solo el 37 % de las tareas cumplieron todas las restricciones en la evaluacion del autor.
- TruthfulQA MC1 del 60,13 % indica un riesgo apreciable de respuestas factualmente incorrectas o engañosas; conviene supervisar en usos criticos.
- No se especifican los idiomas soportados ni la longitud de contexto oficial; la verificacion de recuperacion solo cubre hasta 4.096 tokens.
- El repositorio pesa 60,9 GB por contener muchos formatos duplicados; descargar solo el archivo necesario.
- El conteo de parametros del Hub no esta verificado y no debe usarse para estimar VRAM o tamano real de pesos.
- La licencia declarada es Apache 2.0, pero el modelo base es de Google y no se detallan los terminos de uso originales de Gemma 4; conviene revisarlos antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo AWQ de referencia citado: https://huggingface.co/axteam/gemma-4-E4B-it-AWQ-8bit#benchmarks-measured
- Checksums de archivos: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
