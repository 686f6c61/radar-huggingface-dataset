# ggufvault/Shieldstral-1.0-3B-GGUF

## Resumen

Shieldstral-1.0-3B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal mistralai/Shieldstral-1.0-3B, realizada por el usuario ggufvault. El modelo base pertenece a Mistral AI y desciende de la linea Ministral-3-3B-Base-2512, lo que lo situa en la categoria de modelos pequenos de vision-lenguaje de ~3.4B de parametros con arquitectura Mistral3ForConditionalGeneration.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Incluye proyector multimodal (mmproj), plantilla de chat Mistral embebida en el tokenizer y soporte declarado de tool calling via el formato [AVAILABLE_TOOLS] del template.

Es relevante porque permite ejecutar un modelo multimodal de 8 idiomas con vision en hardware de consumo, algo poco comun en la franja de 3B, y porque el modelo base se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal, vision + lenguaje) |
| Parametros totales | 3.429.006.336 (metadatos del Hub); la model card indica 3.85B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); familia iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para la parte visual) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral3ForConditionalGeneration, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje y un proyector multimodal (mmproj en GGUF). La model card identifica el linaje upstream mistralai/Ministral-3-3B-Base-2512, aunque no se detalla la composicion del dataset de vision ni el numero de pares imagen-texto utilizados en el preentrenamiento del modelo base.

El repositorio no documenta el proceso de entrenamiento del modelo original (no se indica si hubo RLHF, DPO o SFT, ni el volumen de tokens). Lo que si se documenta es el corpus de calibracion usado para las cuantizaciones: bartowski_v6 Hybrid (GGUFVault v6), una mezcla de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientada a chat multi-turno, tool calling, razonamiento matematico y codigo. La plantilla de chat Mistral se copia del modelo base con 13.222 caracteres y soporta formato de thinking ([THINK]/[/THINK]) y bloques de imagen en el template Jinja2.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Mistral ([INST], [SYSTEM_PROMPT]).
- Comprension de imagenes: pipeline image-text-to-text con soporte de bloques de imagen e (image, image_url) en el template.
- Tool calling / function calling: bloque [AVAILABLE_TOOLS] y salida [TOOL_CALLS] con nombre y argumentos JSON.
- Capacidad de razonamiento explicito mediante etiquetas think integradas en la plantilla.
- Soporte multilingue en 8 idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Aplicaciones de agentes: la estructura de prompt y las etiquetas de tool permiten flujos de varios pasos si el cliente (Ollama, Open WebUI) orquesta las llamadas.
- Compatibilidad declarada con vLLM (tag vllm), mistral-common y endpoints compatibles.
- Generacion de codigo y resolucion de problemas matematicos: el corpus de calibracion incluye OpenHermes, GSM8K y Python Code Instructions, aunque no se publican metricas.

## Casos de uso

- Asistente local con voz e imagen: usar la parte visual del GGUF junto con un STT para procesar capturas o fotos en un asistente de escritorio con LM Studio u Ollama.
- Atencion al cliente con verificacion visual: agente que ejecuta tool calling contra un backend CRM y analiza capturas que envia el usuario como prueba de incidencia.
- Analisis de documentos escaneados en local: extraer campos de facturas o recibos con un modelo 3B ejecutable en una RTX 3060, evitando envio de datos a la nube.
- Automatizacion de flujos multi-paso: agente que invoca herramientas (calendario, busqueda) usando el bloque [AVAILABLE_TOOLS] y decide en funcion de la respuesta.
- Generacion de codigo asistida en el editor: integracion en extensiones que consuman el endpoint de llama.cpp u Ollama para autocompletado con explicacion en espanol.
- Soporte multilingue en aplicaciones europeas: atencion en en/fr/es/de/it/pt/nl sin cambiar de modelo, util en SaaS con clientes en varios paises.
- Clasificacion de imagenes y moderacion de contenido: descripcion y etiquetado de imagenes subidas por usuarios en entornos con requisitos de soberania de datos.
- Prototipado de investigacion: evaluar la capacidades multimodales y de tool calling en un modelo de 3B antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona el corpus de calibracion de las cuantizaciones pero no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de vision. Tampoco se indica cuantizacion de referencia ni datos de throughput.

## Requisitos de hardware

- VRAM estimada (inferencia con modelo multimodal, incluye contexto corto):
  - Q8_0: ~4-4,5 GB solo de pesos mas ~0,5-1 GB de KV cache y mmproj.
  - Q6_K: ~3,2-3,6 GB mas KV cache y mmproj.
  - Q5_K_M: ~2,8-3,2 GB mas KV cache y mmproj.
  - Q4_K_M: ~2,4-2,8 GB mas KV cache y mmproj.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090 (todo el modelo con margen amplio).
  - Entorno GPU pequena: RTX 3050 8 GB o cualquier GPU con 6-8 GB usando Q4_K_M.
  - Datacenter: A100 40/80 GB, H100, L40S (situacion de baja ocupacion; el modelo es pequeno para estas tarjetas).
- Cabe en consumer GPU: si, en cualquier GPU con >=6 GB para Q4_K_M y >=8 GB para Q8_0; tambien en Apple Silicon con Metal (llama.cpp/Ollama).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; vLLM aparece en los tags del repo pero las cuantizaciones GGUF no son el formato nativo de vLLM (requiere flags de GGUF o usar el modelo base en safetensors).
- Latencia y throughput: no disponibles; dependera de la GPU y de la cuantizacion, pero un 3B en Q4_K_M suele superar varias decenas de tokens por segundo en portatiles con RTX 4060 y puede caer a 8-15 tok/s en CPU moderna.
- Nota: el tamano total del repo (11.9 GB) incluye todas las cuantizaciones y el mmproj, no es la huella de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Shieldstral-1.0-3B-GGUF | 3.4B (GGUF Q4_K_M ~2,5 GB) | no disponible | Si (vision) | Apache 2.0 | Repo GGUF + Ollama/LM Studio |
| mistralai/Shieldstral-1.0-3B | 3.4B | no disponible | Si | Apache 2.0 | safetensors en HF |
| mistralai/Ministral-3-3B-Base-2512 | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | HF |
| Llama 3.2 Vision 11B (referencia) | 11B | no disponible en esta ficha | Si | Llama Community License | pesos en HF, cuantizaciones GGUF de terceros |
| Qwen2.5-VL-3B (referencia) | 3.7B | no disponible en esta ficha | Si | Apache 2.0 | HF + cuantizaciones GGUF |

La comparativa con Llama 3.2 Vision y Qwen2.5-VL es orientativa por tamano y capacidad multimodal; no se han aportado benchmarks que permitan afirmar superioridad de ninguno en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser descendiente de un modelo base de Mistral, puede heredar sesgos de su dataset de preentrenamiento (no detallado).
- Riesgo de alucinacion: al ser 3B y con calibracion centrada en chat y codigo, es previsible una mayor tasa de alucinacion en matematicas complejas o tareas de vision detalladas; no hay metricas para cuantificarlo.
- Contexto de idioma: el template y el modelo usan plantilla Mistral con instrucciones en [INST]/[/INST]; casos en idiomas distintos al ingles pueden comportarse peor aunque se declaren 8 idiomas.
- La cuantizacion esta calibrada sobre un corpus especifico (bartowski_v6 Hybrid); el degrade en tareas fuera de chat, tool calling y codigo no se ha medido. Los quants Q4_K_M son los mas agresivos y pueden perder calidad en razonamiento visual.
- La licencia es Apache 2.0, lo que permite uso comercial sin restricciones, pero conviene revisar la licencia del modelo base mistralai/Shieldstral-1.0-3B por si incluye condiciones adicionales.
- El repo declara libreria transformers, pero los archivos GGUF no se cargan directamente con AutoModel; hay que usar llama.cpp, Ollama u otro runtime compatible. Para vLLM se recomienda el modelo base en safetensors.
- La fecha de creacion (2026-12-21) es reciente: no hay historial de versiones de calidad ni validaciones de terceros publicadas.
- El repositorio mezcla todas las cuantizaciones (11.9 GB total); al descargar, seleccionar unicamente el archivo de la cuantizacion deseada y el mmproj correspondiente para vision.
- La model card corta el template Jinja2 en la informacion proporcionada; no es posible verificar todas las reglas del prompt en esta ficha, por lo que conviene revisar el archivo tokenizer_config.json del repo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- Repositorio iQuant (separado): https://huggingface.co/ggufvault/Shieldstral-1.0-3B-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Linea upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets
