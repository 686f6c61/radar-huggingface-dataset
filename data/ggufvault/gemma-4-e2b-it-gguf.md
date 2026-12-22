# ggufvault/gemma-4-E2B-it-GGUF

## Resumen

`ggufvault/gemma-4-E2B-it-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `google/gemma-4-E2B-it`, publicado por el usuario ggufvault. El modelo base emplea la arquitectura `Gemma4ForConditionalGeneration` y esta disenado para tareas de imagen-texto a texto (pipeline `image-text-to-text`), con capacidad declarada `any-to-any` en las etiquetas del repositorio. El paquete GGUF esta pensado para ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El repositorio ofrece cuantizaciones estaticas K-quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con llama.cpp, junto con el proyector multimodal (`mmproj`) necesario para el procesamiento de imagenes. El modelo se distribuye bajo licencia Apache 2.0 y cuenta con plantilla de chat propia de la familia Gemma 4 (formato de turnos con soporte de tool calling y contenido de razonamiento).

Su relevancia actual radica en que permite desplegar un modelo multimodal de ~5B parametros en hardware de consumo, manteniendo soporte de vision, function calling y conversacion multi-turno, algo poco habitual en modelos de este tamano con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal) |
| Parametros totales | 5,12B segun model card; 4.647.450.147 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo `mmproj` para vision) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, de la familia Gemma 4 de Google, con arquitectura `Gemma4ForConditionalGeneration`, que combina un backbone de lenguaje con un codificador visual para tareas de imagen-texto a texto. El identificador "E2B" sugiere una variante eficiente de ~2B parametros efectivos, aunque los recuentos reportados (5,12B en la model card y 4,65B en los metadatos del Hub) no coinciden con esa nomenclatura; no se dispone de informacion adicional sobre si se trata de un modelo MoE o de pesos compartidos.

El proceso de cuantizacion fue realizado por ggufvault con llama.cpp usando cuantizacion estatica K-quant y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se ejecuto con `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia (Gemma 4 Turn Format, compatible con `--jinja`).
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`) mediante el proyector multimodal `mmproj`.
- Soporte de tool calling / function calling, segun la plantilla Jinja2 incluida que define el formateo de parametros, tipos, enums y arrays.
- Soporte de contenido de razonamiento (thinking) con ordenacion especifica de contenido en la plantilla.
- Capacidad declarada `any-to-any` en las etiquetas del repositorio (sin detalle adicional disponible).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir imagenes y preguntas en texto para describir capturas, diagramas o documentos escaneados, ejecutandose en local con llama.cpp u Ollama sin depender de APIs externas.
- Atencion al cliente automatizada con soporte visual: integrado en un chatbot que recibe capturas de pantalla o fotos de productos y responde con contexto conversacional multi-turno gracias a la plantilla de turnos de Gemma 4.
- Automatizacion de agentes con tool calling: la plantilla Jinja2 incluye formateo completo de funciones (parametros, tipos, enums, arrays), lo que permite construir agentes que invocan herramientas en bucles multi-paso.
- Generacion y revision de codigo asistida: el corpus de calibracion incluye instrucciones de codigo Python (`python_code_instructions_18k_alpaca`), lo que sugiere buen comportamiento en tareas de programacion; puede integrarse en editores o pipelines de CI/CD con function calling.
- Razonamiento matematico paso a paso: el modelo soporta contenido de razonamiento (thinking) y fue calibrado con `gsm8k`, adecuado para resolver problemas aritmeticos con traza intermedia en entornos educativos o de analisis.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU con llama.cpp o en GPUs de consumo, habilitando prototipos de vision por computador en entornos con recursos limitados.
- Procesamiento de documentos con imagenes en flujos internos: extraccion de informacion de facturas, formularios o graficos combinando entrada visual y texto, con la ventaja de que los datos no salen del entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero la model card proporcionada no contiene tablas con metricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia orientativa, un modelo de ~5B parametros en Q4_K_M ocupa aproximadamente 3-4 GB de pesos, y en Q8_0 alrededor de 5-6 GB, mas el proyector `mmproj` y la cache KV.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabria en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) en cuantizaciones Q4_K_M o Q5_K_M; para Q8_0 se recomienda 8-12 GB.
- Compatibilidad con GPU de consumo: si, en cuantizaciones bajas y con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card); el repositorio tambien declara `endpoints_compatible` y libreria `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo pertenece a la categoria de modelos multimodales de ~5B parametros con licencia Apache 2.0 y soporte GGUF, pero no se han facilitado cifras de alternativas como para completar una tabla comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan tasas de alucinacion medidas. En tareas visuales conviene validar las descripciones generadas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta indicada y los idiomas soportados figuran como no disponibles; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, al tratarse de una cuantizacion de un modelo base de Google, conviene revisar los terminos del modelo original `google/gemma-4-E2B-it`.
- Caveat de cuantizacion: las cuantizaciones K-quant introducen perdida de precision respecto al modelo original; las variantes Q4_K_M y Q5_K_M pueden degradar tareas sensibles como razonamiento matematico o vision fina.
- Discrepancia de parametros: la model card indica 5,12B y los metadatos del Hub 4,65B; conviene verificar el recuento real antes de dimensionar el despliegue.
- Repositorio con 0 likes y fecha de creacion en 2026: el autor (ggufvault) no es el desarrollador original del modelo; la calidad de la cuantizacion depende de su proceso de calibracion, documentado pero no validado con benchmarks publicados.
- El proyector `mmproj` debe descargarse junto con los pesos para habilitar la funcionalidad de vision; sin el, el modelo solo opera como modelo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E2B
- Variantes iQuant: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
