# ggufvault/gemma-4-12B-it-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo multimodal `google/gemma-4-12B-it`, publicada por el usuario ggufvault. El modelo base es un modelo de 11.907.350.576 parametros (11,96B) con arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), disenado para tareas de imagen-texto-a-texto y etiquetado por el autor como "any-to-any". Esta version elimina la necesidad de GPU de gama alta para ejecutar el modelo, ya que los ficheros GGUF permiten inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) generadas con llama.cpp, calibradas con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, cadenas de razonamiento matematico y codigo). El repositorio ocupa 33,0 GB e incluye ficheros `mmproj` para el procesamiento de imagenes, lo que permite conservar la capacidad de vision del modelo original en despliegues locales.

Con 3.083 descargas y actualizacion el 29 de diciembre de 2026, el repositorio esta pensado para desarrolladores que quieren evaluar el modelo Google Gemma 4 12B en entorno local sin depender de infraestructura cloud. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`) |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (se menciona evaluacion MRCR v2 con 128k en los benchmarks del modelo base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (cuantizacion estatica K-Quant); versiones iQuant con iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); incluye ficheros `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` (lineage `google/gemma-4-12B`) emplea la arquitectura `gemma4_unified` bajo la clase `Gemma4UnifiedForConditionalGeneration`, orientada a entrada multimodal imagen-texto y generacion de texto. Los ficheros GGUF se generaron mediante cuantizacion estatica K-Quant con llama.cpp a partir de los pesos oficiales. No se dispone de informacion sobre la composicion del dataset de preentrenamiento, numero de tokens, procesos de RLHF/DPO ni innovaciones tecnicas internas (atencion lineal, decodificacion especulativa) en la informacion proporcionada.

La calibracion de las cuantizaciones utilizo el corpus `bartowski_v6` (GGUFVault v6 Hybrid, combinacion de chat, tool y codigo), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se especifica el metodo de cuantizacion para el modulo de vision (`mmproj`).

## Capacidades

- Generacion de texto en formato conversacional con plantilla de chat `Gemma 4 Turn Format` (embebida en `tokenizer.chat_template`, lista para `--jinja`).
- Procesamiento de imagenes mediante ficheros `mmproj`, con pipeline `image-text-to-text`.
- Tool calling y function calling: la plantilla de chat incluye macros dedicadas a formatear parametros y esquemas de herramientas.
- Capacidad multimodal declarada por el autor como "any-to-any", segun los tags del repositorio.
- Razonamiento matematico y de codigo (el modelo base reporta resultados en AIME 2026, LiveCodeBench v6, Codeforces ELO, GPQA Diamond).
- Soporte de contexto largo segun las evaluaciones del modelo base (MRCR v2 con 128k).
- Capacidades de audio referenciadas en los benchmarks del modelo base (CoVoST, FLEURS), aunque el repositorio no aporta ficheros de audio.
- Modo thinking: la plantilla de chat del modelo base menciona contenido de razonamiento; el repositorio usa las etiquetas think para delimitar el contenido de pensamiento.
- Runtimes compatibles: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- **Asistente local con vision para analisis de documentos**: el modelo puede recibir imagenes (capturas, fotografias de documentos) mediante `mmproj` y responder con texto, lo que permite montar un OCR asistido o un sistema de preguntas sobre imagenes en una maquina personal.
- **Desarrollo con tool calling en agentes locales**: la plantilla de chat incluye soporte de function calling, adecuado para orquestar agentes que invocan herramientas desde un entorno local sin exponer datos a APIs externas.
- **Generacion de codigo asistida**: los benchmarks del modelo base reportan 72,0% en LiveCodeBench v6 y ELO 1659 en Codeforces, asi que puede usarse como asistente de programacion en un IDE conectado a Ollama o LM Studio.
- **Prototipado rapido en Ollama**: al estar empaquetado en GGUF, se puede ejecutar con `ollama run` para pruebas de concepto en cuentas de desarrollo, evaluando calidad antes de decidir un despliegue mayor.
- **Evaluacion de cuantizaciones para investigacion**: el repositorio ofrece Q8_0 y Q6_K para comparar perdida de precision frente a los pesos originales en BF16/FP16, util en estudios sobre el efecto de la cuantizacion en modelos multimodales.
- **Despliegue en servidores de bajo coste**: los ficheros GGUF se integran con llama.cpp y Open WebUI, permitiendo un backend conversacional en un servidor con GPU de consumo o incluso CPU.
- **Razonamiento matematico y tareas STEM locales**: los resultados del modelo base en GSM8K (a traves de la calibracion) y AIME 2026 (77,5%) sugieren aplicaciones en resolucion de problemas matematicos contenidos.
- **Integracion de chatbot multiusuario en Open WebUI**: la plantilla de chat y los stop tokens (`<turn|>`, `<eos>`) estan documentados, lo que facilita el despliegue en interfaces web conversacionales.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base `google/gemma-4-12B-it` antes de la cuantizacion, copiados del repositorio oficial:

| Benchmark | Gemma 4 12B Unified | Gemma 4 31B | Gemma 4 26B A4B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 85,2% | 82,6% | 67,6% |
| AIME 2026 (sin herramientas) | 77,5% | 89,2% | 88,3% | 20,8% |
| LiveCodeBench v6 | 72,0% | 80,0% | 77,1% | 29,1% |
| Codeforces ELO | 1659 | 2150 | 1718 | 110 |
| GPQA Diamond | 78,8% | 84,3% | 82,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 76,9% | 68,2% | 16,2% |
| HLE sin herramientas | 5,2% | 19,5% | 8,7% | no disponible |
| BigBench Extra Hard | 53,0% | 74,4% | 64,8% | 19,3% |
| MMMLU | 83,4% | 88,4% | 86,3% | 70,7% |
| MMMU Pro (vision) | 69,1% | 76,9% | 73,8% | 49,7% |
| OmniDocBench 1.5 (distancia, menor mejor) | 0,164 | 0,131 | 0,149 | 0,365 |
| MATH-Vision | 79,7% | 85,6% | 82,4% | 46,0% |
| MedXPertQA MM | 48,7% | 61,3% | 58,1% | no disponible |
| CoVoST | 38,5* | no disponible | no disponible | no disponible |
| FLEURS (menor mejor) | 0,069* | no disponible | no disponible | no disponible |
| MRCR v2 8 needle 128k (media) | 43,4% | 66,4% | 44,1% | 13,5% |

(*) Marcados en el modelo base como valores con nota al pie. No se han publicado resultados de benchmarks de las cuantizaciones GGUF concretas en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para Q8_0**: aproximadamente 12-13 GB para pesos (11,96B * 1 byte/parametro) mas overhead de activaciones y KV cache; con contexto de 128k la KV cache puede requerir decenas de GB adicionales.
- **Q4_K_M**: aproximadamente 7-8 GB de pesos, adecuado para RTX 4090 (24 GB), RTX 4080 (16 GB) y similares; Q4_K_M puede caber en GPU de 8-12 GB de forma justa.
- **Q6_K**: aproximadamente 9-10 GB de pesos, apto para RTX 4090, RTX 3090 o GPUs profesionales de 24 GB.
- **Q8_0**: recomendado para A100 40GB, H100 80GB o GPUs de 24 GB solo si el contexto es moderado.
- **GPU de consumo**: si cabe en RTX 4090, RTX 3090, RTX 4080 y otras de gama alta con al menos 16 GB; en GPU de 8 GB solo Q4_K_M con contexto corto.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio declara compatibilidad con endpoints.
- **Modulo de vision**: los ficheros `mmproj` anaden requisitos menores de VRAM, aunque no se especifica el tamano exacto en la informacion proporcionada.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU Pro | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (GGUF, este) | 11,96B | no disponible (benchmark a 128k) | 77,2% | Apache 2.0 | GGUF cuantizado |
| Gemma 4 26B A4B | 26B (A4B MoE) | no disponible | 82,6% | Apache 2.0 | safetensors |
| Gemma 4 31B | 31B | no disponible | 85,2% | Apache 2.0 | safetensors |
| Gemma 3 27B (no think) | 27B | no disponible | 67,6% | Gemma Terms | safetensors |

Las cuantizaciones de este repositorio permiten ejecutar el 12B Unified en hardware de consumo, mientras que los modelos 26B y 31B exigen GPUs de mayor capacidad (26B MoE A4B reduce la memoria activa pero no el almacenamiento). No se dispone de comparativa con otros repositorios GGUF del mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la informacion proporcionada; al tratarse de un modelo multimodal de uso general, hay que asumir sesgos inherentes al corpus de preentrenamiento.
- **Alucinacion**: no se dispone de tasas de alucinacion medidas; como todo LLM, puede generar contenido plausible pero incorrecto, y las cuantizaciones Q4/Q5 pueden aumentar la tasa.
- **Idiomas**: el repositorio no declara idiomas soportados; la plantilla de chat y los ejemplos estan en ingles.
- **Limitaciones de contexto**: los benchmarks MRCR v2 (43,4% en 12B Unified) indican un rendimiento inferior al 31B en contextos largos de 128k; el contexto efectivo puede variar segun runtime y cuantizacion.
- **Licencia**: apache-2.0 declarada por el cuantizador; el modelo base `google/gemma-4-12B-it` figura con license apache-2.0 en el repositorio, aunque conviene verificar el cumplimiento en produccion por si aplican condiciones de Google Gemma adicionales.
- **Calidad de cuantizacion**: los ficheros Q4_K_M y Q5_K_M no son equivalentes a BF16; para tareas sensibles (codigo, matematicas, vision) se recomienda evaluar Q6_K o Q8_0 frente a la referencia.
- **Modulo de vision**: el fichero `mmproj` es necesario para imagen; si no se carga, el modelo se comporta solo como texto.
- **Plantilla de chat**: se requiere `--jinja` en llama.cpp para aplicar correctamente la plantilla `Gemma 4 Turn Format` y los stop tokens `<turn|>` y `<eos>`; algunos runtimes antiguos no la soportan.
- **Etiquetas think**: el modelo base usa contenido de pensamiento delimitado por etiquetas think; la cuantizacion puede degradar el razonamiento en cadenas largas.
- **Repositorio sin likes y con descargas moderadas**: 3.083 descargas en la fecha de consulta; conviene validar los ficheros antes de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-GGUF
- Modelo base instruct: https://huggingface.co/google/gemma-4-12B-it
- Lineage base: https://huggingface.co/google/gemma-4-12B
- Version iQuant (iMatrix, IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (en Hugging Face)
- Repositorio de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets
