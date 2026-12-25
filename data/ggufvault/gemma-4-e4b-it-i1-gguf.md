# ggufvault/gemma-4-E4B-it-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-i1-GGUF` es una coleccion de cuantizaciones GGUF de tipo iMatrix (perfiles `IQ4_NL`, `IQ4_XS` e `IQ3_M`) del modelo multimodal `google/gemma-4-E4B-it`, generadas con llama.cpp por el usuario ggufvault. El modelo base pertenece a la familia Gemma 4 de Google, con arquitectura `Gemma4ForConditionalGeneration`, unos 8.000 millones de parametros segun la model card (7.518.069.290 en los metadatos del Hub) y soporte de entrada image-text-to-text.

La relevancia de este repositorio es practica: ofrece versiones comprimidas con calibracion ponderada por importancia de tensores (iMatrix) para ejecutar un modelo multimodal de ~8B en hardware local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, incluyendo el proyector multimodal (`mmproj`) necesario para la parte de vision. El repo ocupa 17,5 GB e incluye la plantilla de chat Jinja de Gemma 4 (formato de turnos) y los valores por defecto de muestreo del modelo original.

Se trata, por tanto, de un artefacto de despliegue y no de un modelo nuevo: no aporta entrenamiento adicional, solo cuantizacion. La licencia declarada es Apache 2.0 y el pipeline en el Hub es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal con proyector de vision) |
| Parametros totales | 8,00B segun model card (7.518.069.290 en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + `mmproj` para vision |

Otros datos tecnicos del repositorio: plantilla de chat "Gemma 4 Turn Format" copiada de `google/gemma-4-E4B-it` (18.566 caracteres, compatible con `--jinja`), tokens de parada/EOS `<turn|>` y `<eos>`, y valores por defecto de `generation_config.json`: temperature 1.0, top_p 0.95, top_k 64.

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un modelo instructivo de la familia Gemma 4 con arquitectura `Gemma4ForConditionalGeneration`, disenada para entrada multimodal de imagen y texto (pipeline `image-text-to-text`, etiqueta `any-to-any`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion en la informacion proporcionada.

El repositorio en si no entrena nada: aplica cuantizacion GGUF con llama.cpp y un perfil iMatrix denominado `sota_protect`, usando como corpus de calibracion `bartowski_v6` (mezcla de chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo). La composicion declarada del dataset de calibracion es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. Incluye un archivo `mmproj` para procesar imagenes.

## Capacidades

- Generacion de texto conversacional con plantilla de turnos de Gemma 4 (system, user, model) y soporte de tokens de parada `<turn|>` y `<eos>`.
- Comprension de imagenes y respuesta en texto (image-text-to-text), siempre que se cargue el `mmproj` correspondiente.
- Tool calling y function calling: la plantilla Jinja incluye macros de formateo de parametros y esquemas, y el corpus de calibracion contempla llamadas a herramientas.
- Soporte de contenido de razonamiento: la plantilla del modelo base gestiona el orden de contenido de tipo thinking (etiquetas think).
- Conversacion multi-turno con rol de sistema.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatible con endpoints mediante `endpoints_compatible` y con el campo `--jinja` de llama.cpp.

## Casos de uso

- Asistente local con imagenes: cargar el GGUF junto con el `mmproj` en llama.cpp u Ollama para describir capturas, extraer texto de documentos escaneados o responder preguntas sobre diagramas sin enviar datos a la nube.
- Atencion al cliente automatizada: conversaciones multi-turno con rol de sistema personalizable via plantilla de chat; el modelo base de ~8B permite ejecutarlo en una estacion de trabajo y el perfil de calibracion prioriza chat y tool calling.
- Asistente de programacion en IDE o terminal: la calibracion incluye `python_code_instructions_18k_alpaca`, y el soporte `--jinja` permite aplicar la plantilla oficial para prompts de codigo; con IQ4_NL o IQ4_XS la inferencia es viable en GPU de consumo.
- Agente con function calling: la plantilla Jinja formatea esquemas de parametros y llamadas a herramientas, adecuada para orquestar APIs internas con un runtime que soporte tool calling sobre GGUF.
- Prototipado de aplicaciones multimodales en LM Studio o Jan: estos clientes detectan archivos GGUF y `mmproj`, reduciendo el tiempo de integracion para pruebas de concepto de vision-lenguaje.
- Despliegue en Open WebUI como backend local: servir el modelo con Ollama y conectar la interfaz para uso de equipo en un servidor con GPU modesto.
- Evaluacion comparativa de cuantizaciones: disponer de IQ4_NL, IQ4_XS e IQ3_M del mismo modelo permite medir la perdida de calidad frente a los K-quants del repo hermano y elegir el punto de equilibrio memoria/calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero la model card disponible no contiene tabla de metricas (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: no disponible como cifra publicada. Como referencia por tamano del repo (17,5 GB cubriendo todas las variantes), cada archivo individual de ~8B cuantizado a 4 bits ronda habitualmente 4,5-5 GB y a 3 bits 3,5-4 GB, mas el `mmproj`; son estimaciones habituales de la comunidad y no datos verificados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Con ~8B en cuantizaciones de 3-4 bits, el modelo cabe en GPUs de consumo con 8-12 GB de VRAM; para contextos largos o mayor velocidad serian preferibles GPUs de 16-24 GB. No se cita hardware concreto por el autor.
- Cabe en consumer GPU: previsiblemente si en el rango 8-12 GB para IQ3_M e IQ4_XS/IQ4_NL, segun la estimacion anterior, siempre que haya margen para el proyector de vision y el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la propia model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-i1-GGUF (este) | 8,00B (segun card) | no disponible | sin benchmarks y etiqueta `eval-results` | Apache 2.0 | Hugging Face, 5.504 descargas, 2 likes |
| ggufvault/gemma-4-E4B-it-GGUF (K-quants) | 8,00B | no disponible | no disponible | Apache 2.0 | Hugging Face (repo hermano) |
| google/gemma-4-E4B-it | 8,00B | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| google/gemma-4-E4B | 8,00B | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base pre-instruct) |

## Limitaciones y advertencias

- Es un artefacto de cuantizacion: la calidad maxima depende del modelo base `google/gemma-4-E4B-it`, y las variantes IQ3_M e IQ4_XS introducen perdida adicional frente a cuantizaciones Q5/Q6 o Q8 (disponibles en el repo hermano).
- La cuantizacion de un modelo multimodal exige cargar tambien el archivo `mmproj`; olvidarlo desactiva la capacidad de vision.
- Riesgo de alucinacion inherente a los modelos de lenguaje de ~8B, especialmente en tareas de matematicas o codigo con cuantizacion agresiva (IQ3_M).
- Idiomas soportados no disponibles: no se puede confirmar la cobertura multilingue con los datos aportados.
- Longitud de contexto no disponible: impide planificar casos de uso con ventanas extensas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 segun la model card y los metadatos, lo que permite uso comercial; verificar no obstante la licencia del modelo base y los terminos de distribucion de Google.
- El repositorio ocupa 17,5 GB porque agrupa varias cuantizaciones; descargar solo el archivo de la variante necesaria.
- Valores de muestreo por defecto (temperature 1.0, top_p 0.95, top_k 64) pueden requerir ajuste para tareas deterministas.
- La plantilla de chat es extensa (18.566 caracteres) y necesita un runtime con soporte Jinja (`--jinja`); plantillas antiguas pueden romper el tool calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linea base pre-instruct: https://huggingface.co/google/gemma-4-E4B
- Repo hermano con K-quants: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de matematicas: https://huggingface.co/datasets/openai/gsm8k
- Dataset de codigo: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
