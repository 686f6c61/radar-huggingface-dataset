# ggufvault/gemma-4-E2B-it-GGUF

## Resumen

`ggufvault/gemma-4-E2B-it-GGUF` es una cuantización estática en formato GGUF del modelo multimodal `google/gemma-4-E2B-it`, publicada por el usuario ggufvault el 14 de diciembre de 2026. El modelo original es un modelo de Google de la familia Gemma 4, orientado a tareas de image-text-to-text (y "any-to-any" según los tags del Hub) con arquitectura `Gemma4ForConditionalGeneration`, pensado para ejecución local en entornos de consumidor mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo multimodal de Gemma 4 en hardware modesto: los archivos GGUF incluyen proyector multimodal (`mmproj`) y cuantizaciones K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), calibradas con un corpus híbrido de chat, tool calling, código y razonamiento matemático (GGUFVault v6, `bartowski_v6`). El repo ocupa 17,9 GB y suma 2.014 descargas en sus primeras dos semanas.

Los metadatos del Hub declaran 4.647.450.147 parámetros de pesos completos, mientras que la model card indica 5,12B parámetros; la discrepancia no se aclara en la información disponible. La licencia es Apache 2.0 y el pipeline declarado es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformers); multimodal imagen-texto |
| Parametros totales | 5,12B según model card; 4.647.450.147 según metadatos del Hub (discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas, K-Quants); IQ4_NL, IQ4_XS, IQ3_M en repo separado `gemma-4-E2B-it-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google, con clase de arquitectura `Gemma4ForConditionalGeneration`, lo que indica un modelo condicional multimodal con torre de visión y capacidad de procesar imagen y texto. Los tags del Hub añaden `any-to-any`, aunque la información disponible no detalla qué modalidades de salida adicionales soporta. No se dispone de datos sobre número de capas, dimensión oculta, atención (full, lineal o híbrida) ni estrategia de decodificación especulativa.

El proceso de cuantización sí está documentado: ggufvault utilizó llama.cpp con cuantizaciones estáticas K-Quants y un proyector `mmproj`. La calibración se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), con los parámetros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). La plantilla de chat es "Gemma 4 Turn Format" copiada de `google/gemma-4-E2B-it` (18.566 caracteres, compatible con `--jinja`), con tokens de parada `<turn|>` y `<eos>`. Los valores por defecto de muestreo del `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`. No se informa de detalles de entrenamiento del modelo base (tokens, RLHF/DPO, composición del dataset).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Gemma 4 Turn Format.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, tags `vision` y `mmproj`).
- Tool calling / function calling: la plantilla Jinja2 incluida documenta formateo de parámetros de herramientas, enum, arrays y propiedades requeridas, con correcciones explícitas para bucles de llamada a herramientas.
- Contenido de razonamiento tipado: la plantilla incluye ordenación de contenido de pensamiento (etiquetas think), por lo que el modelo soporta modo de razonamiento visible.
- Capacidad "any-to-any" según los tags del Hub, sin detalle de modalidades concretas.
- Compatibilidad con los endpoints del Hub (`endpoints_compatible`) y con el ecosistema llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas: no disponible.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo acepta imágenes y texto en el mismo hilo conversacional, de modo que un usuario puede enviar una captura de un error o una foto de un producto y recibir una respuesta con contexto conversacional, desplegado en local con Ollama o llama.cpp.
- Automatización de extracción de datos de documentos: con la torre de visión integrada, el modelo puede procesar tickets, facturas o formularios en imagen y devolver campos estructurados, usando tool calling para emitir el resultado en un formato consumible por un pipeline posterior.
- Asistente de código en local: la calibración incluyó código Python y tool calling; el formato de chat con soporte de herramientas permite integrarlo en un IDE conectado a llama.cpp para autocompletado conversacional, explicación de fragmentos y sugerencias de parches.
- Razonamiento matemático paso a paso: la inclusión de `openai/gsm8k` en el corpus de calibración apunta a preservar el modo de cadena de pensamiento; es adecuado para tutoría de problemas de aritmética con traza de razonamiento visible mediante las etiquetas think.
- Clasificación y moderación de imagen en entornos sin conexión: por su tamaño moderado (5,12B en Q4_K_M), puede ejecutarse en estaciones de trabajo locales para etiquetar imágenes o detectar contenido no deseado sin enviar datos a la nube.
- Prototipado de agentes multimodales con herramientas: la plantilla Jinja2 presenta correcciones para bucles de tool calling, lo que lo hace apto para experimentar con agentes que inspeccionan una imagen, invocan una API y devuelven una respuesta encadenando pasos.
- Base para pruebas de cuantización: investigadores interesados en evaluar el impacto de Q8_0 frente a Q4_K_M sobre un modelo multimodal pueden comparar las cuatro variantes ofrecidas con el mismo corpus calibrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tabla de resultados de MMLU, HumanEval, GSM8K ni similares; únicamente describe el corpus de calibración (`bartowski_v6`) y los parámetros de cuantización. Los tags del Hub incluyen `eval-results`, pero no se aportan métricas concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. A partir del tamaño de los archivos GGUF (repo de 17,9 GB con cuatro cuantizaciones) y de 5,12B parámetros, Q4_K_M debería situarse aproximadamente entre 3 y 4 GB de pesos, Q5_K_M entre 3,5 y 4,5 GB, Q6_K entre 4 y 5 GB y Q8_0 entre 5 y 6 GB, más el margen de contexto y el proyector mmproj. Son estimaciones derivadas, no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin necesidad de paralelismo.
- Consumer GPU: presumiblemente sí en tarjetas con 8 GB o más para cuantizaciones Q4_K_M y Q5_K_M, incluyendo la torre de visión; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (runtime de construcción), Ollama, LM Studio, Jan, Open WebUI; la librería declarada es `transformers` y el repo está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-it-GGUF | 5,12B (card) / 4,65B (Hub) | no disponible | apache-2.0 | GGUF en HF, cuantizaciones K-Quants | Cuantización de google/gemma-4-E2B-it; incluye mmproj |
| ggufvault/gemma-4-E2B-it-i1-GGUF | no disponible | no disponible | apache-2.0 | GGUF en HF, IQ4_NL, IQ4_XS, IQ3_M | Mismo modelo base; cuantizaciones ponderadas iMatrix, repo separado |
| google/gemma-4-E2B-it | 5,12B según card | no disponible | apache-2.0 | Peso completo en HF | Modelo base sin cuantizar |
| google/gemma-4-E2B | no disponible | no disponible | apache-2.0 | HF | Modelo base previo al ajuste de instrucciones |

No se dispone de información sobre modelos comparables de otros fabricantes (tamaño similar y capacidades multimodales) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. La model card no incluye sección de sesgos ni evaluaciones de seguridad.
- Riesgo de alucinación: no se han publicado métricas de fidelidad ni tasas de alucinación; la naturaleza multimodal y el modo de razonamiento amplían el riesgo en tareas de extracción de datos de imágenes, por lo que conviene validar las salidas estructuradas.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas soportados no están documentadas en la información disponible.
- Discrepancia de parámetros: la model card declara 5,12B y los metadatos del Hub 4.647.450.147; no se aclara si uno de los dos valores incluye el proyector de visión u otros pesos.
- Restricciones de licencia: Apache 2.0 según los metadatos, sin cláusulas adicionales descritas; conviene verificar la licencia del modelo base `google/gemma-4-E2B-it`, ya que las licencias de cuantizaciones suelen heredar las restricciones del original y aquí no se detallan.
- Cuantización estática: las K-Quants ofrecidas no usan cuantización ponderada por importancia, que el propio autor publica aparte en `gemma-4-E2B-it-i1-GGUF`; para usos sensibles a precisión, el repositorio iMatrix puede ser preferible.
- Compatibilidad de plantilla: la plantilla Jinja2 requiere un runtime con soporte Jinja (`--jinja` en llama.cpp); sin él, el formateo de tool calling y de las etiquetas think puede no funcionar correctamente.
- Lenguaje de la model card: está redactada en inglés; la documentación en castellano es escasa fuera de la propia plantilla de chat.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Repositorio iMatrix: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo pre-entrenado: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
