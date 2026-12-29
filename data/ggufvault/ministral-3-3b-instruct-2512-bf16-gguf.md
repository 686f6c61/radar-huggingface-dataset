# ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-BF16-GGUF es la conversion a formato GGUF del modelo Ministral-3-3B-Instruct-2512-BF16 de Mistral AI, realizada por ggufvault mediante llama.cpp. Se trata de un modelo multimodal de 3,85 B de parametros (segun la model card) con capacidad de entrada imagen-texto, pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de centro de datos. La arquitectura declarada es Mistral3ForConditionalGeneration, con soporte de vision mediante fichero mmproj.

Esta edicion concreta es estatica K-Quant, es decir, ofrece los cuantizados Q8_0, Q6_K, Q5_K_M y Q4_K_M, calibrados con un corpus hibrido (chat, tool calling, codigo y chain-of-thought) denominado bartowski_v6. Existe una edicion alternativa con cuantizados ponderados por iMatrix (IQ4_NL, IQ4_XS, IQ3_M, entre otros) en el repositorio ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF.

El modelo es relevante por combinar tres factores: licencia Apache 2.0, soporte multimodal y un tamano de aproximadamente 3,4-3,85 B de parametros que lo hace viable en GPU de consumo domesticas. El repositorio acumula 2.754 descargas y el fichero de pesos tiene un total de 3.429.006.336 parametros segun los metadatos del Hub. El contexto maximo, los tipos de cuantizacion de vision y los datos de benchmarks no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (propietaria de Mistral 3, familia Transformer) |
| Parametros totales | 3,85 B (model card); 3.429.006.336 segun metadatos del Hub |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estaticos K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M; edicion i1 separada con IQ4_NL, IQ4_XS, IQ3_M |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con proyector multimodal mmproj; tambien disponible en BF16 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es Mistral3ForConditionalGeneration, un modelo de lenguajes de la familia Mistral 3 con adaptador multimodal que permite procesar pares imagen-texto (pipeline image-text-to-text). El modelo base es mistralai/Ministral-3-3B-Instruct-2512-BF16, que a su vez desciende de mistralai/Ministral-3-3B-Base-2512. El chat template es el de Mistral, copiado del modelo original, con 14.528 caracteres y preparado para `--jinja` en llama.cpp.

Esta publicacion es una conversion de cuantizacion, no un entrenamiento nuevo. La calibracion emplea el corpus GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5 (chat multi-turno), openai/gsm8k (razonamiento matematico CoT) e iamtarun/python_code_instructions_18k_alpaca (codigo). No se dispone de informacion detallada sobre el numero de tokens de preentrenamiento ni sobre el proceso de alineacion del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas (en, fr, es, de, it, pt, nl, zh).
- Comprension de imagen: entrada image-text-to-text con proyector multimodal (mmproj).
- Razonamiento de cadena de pensamiento (CoT) y resolucion de problemas matematicos del tipo GSM8K.
- Generacion de codigo, con soporte de Python y tareas de programacion segun el corpus de calibracion.
- Tool calling / function calling mediante secciones [AVAILABLE_TOOLS] y [TOOL_CALLS] en el prompt.
- Soporte de agentes y razonamiento en multiples pasos, reforzado por el chat template con herramientas.
- Instruccion de sistema en el prompt con conocimiento declarado hasta 2023-10-01 y fecha actual dinamica.

## Casos de uso

- Asistente local multimodal: el modelo recibe imagenes y texto y puede usarse en escritorio mediante LM Studio u Ollama para describir capturas, facturas o documentos fotografiados sin enviar datos a la nube.
- Atencion al cliente multilingue: su ventana de idiomas (ocho lenguas) y su chat template de Mistral permiten montar agentes conversacionales en castellano, frances, aleman o portugues en una sola instancia.
- Automatizacion de agentes con tool calling: la plantilla [AVAILABLE_TOOLS]/[TOOL_CALLS] posibilita conectar el modelo a funciones externas en pipelines de automatizacion, con la fecha actual inyectada dinamicamente.
- Generacion de codigo en entornos de desarrollo: integrable en editores y asistentes locales con prompts de system tipicos de Mistral; util para autocompletado y correccion de fragmentos Python sin coste de API.
- Analisis de documentos con imagen: al ser image-text-to-text, puede extraer informacion de formularios, tickets o paneles y devolver un resumen estructurado en local.
- Razonamiento matematico asistido: calibrado con GSM8K en el corpus de CoT, sirve para problemas escolares o verificacion basica de calculos en aplicaciones educativas.
- Prototipado rapido en investigacion: al ser Apache 2.0 y GGUF, permite reproducir experimentos en un portatil con llama.cpp sin dependencias de proveedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el uso de GSM8K, OpenHermes-2.5 y python_code_instructions_18k_alpaca unicamente como corpus de calibracion, no como evaluaciones de rendimiento. Tampoco se aportan cifras de evaluacion comparativa del modelo base.

## Requisitos de hardware

- VRAM estimada: al no haber ficha de ficheros individuales, se estima a partir de los 3,4-3,85 B de parametros. Q8_0 aproximadamente 3,6-4,1 GB; Q6_K aproximadamente 2,8-3,2 GB; Q5_K_M aproximadamente 2,4-2,8 GB; Q4_K_M aproximadamente 2,0-2,4 GB. A ello se suma el proyector mmproj y la cache KV segun contexto.
- Se puede ejecutar en GPU de consumo (RTX 4070, RTX 4080, RTX 4090) e incluso en tarjetas de 6-8 GB con Q4_K_M; las versiones Q8_0 encajan comodamente en 8 GB.
- GPU de centro de datos (A100, H100) no son necesarias; el modelo esta disenado para inferencia local.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien vLLM (tags `vllm`, `mistral3`) y transformers, aunque esta publicacion es un GGUF.
- Latencia y throughput: no disponible. El repositorio ocupa 11,9 GB y soporta ejecucion CPU-only en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Multimodal |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 (este) | ~3,85 B | no disponible | Apache 2.0 | Si, Q4/Q5/Q6/Q8 | Si (mmproj) |
| Mistral-7B-Instruct (familia Mistral 7B) | ~7 B | no disponible | Apache 2.0 | Disponible en terceros | No |
| Llama 3.2 3B Instruct | ~3,2 B | no disponible | Llama 3.2 Community License | Disponible | Si (version 11B/90B) |
| Qwen2.5-VL-3B | ~3,7 B | no disponible | Apache 2.0 (segun version) | Disponible en terceros | Si |

La comparativa es indicativa: no se dispone de datos de rendimiento para la mayoria de los modelos en la informacion disponible. El principal diferencial de este Ministral 3B es la licencia Apache 2.0 combinada con multimodalidad en un tamano sub-4 B.

## Limitaciones y advertencias

- La model card declara un corte de conocimiento en 2023-10-01, lo que supone un sesgo temporal importante para preguntas factuales recientes.
- El modelo es una cuantizacion estatica K-Quant: en Q4_K_M se espera degradacion de calidad frente a BF16, especialmente en tareas de razonamiento y codigo.
- No se informa del numero de tokens de contexto maximo; usarlo con contextos largos puede producir fallos o degradacion.
- Es un modelo de 3,85 B: tiende a alucinar en preguntas muy especificas o de dominio, y su capacidad multimodal es limitada frente a modelos de mayor tamano.
- El chat template incluye una fecha dinamica (`strftime_now`) y un system prompt por defecto que advierte "your knowledge base was last updated on 2023-10-01"; si el runtime no rellena la fecha, el comportamiento puede ser inconsistente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar que el modelo base de Mistral no imponga terminos adicionales distintos al de la licencia declarada.
- Al ser un repo de terceros (ggufvault), la calidad de los cuantizados no esta avalada por Mistral AI; conviene verificar el fichero mmproj antes de integrarlo en produccion.
- El autor no publica evaluaciones de benchmarks, por lo que no se han verificado cifras de rendimiento frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Linaje base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Edicion i1 (iQuants ponderados): https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
