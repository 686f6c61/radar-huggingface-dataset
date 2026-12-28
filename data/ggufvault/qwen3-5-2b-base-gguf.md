# ggufvault/Qwen3.5-2B-Base-GGUF

## Resumen

ggufvault/Qwen3.5-2B-Base-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3.5-2B-Base, publicada por el usuario ggufvault el 21 de diciembre de 2026. Se trata de un modelo multimodal de tipo imagen-texto a texto, con alrededor de 2.270 millones de parametros segun la model card (los metadatos del Hub registran 1.942.653.248 parametros en los pesos completos) y arquitectura Qwen3_5ForConditionalGeneration. El repositorio incluye cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar un modelo multimodal de Qwen en hardware de consumo, ofreciendo ficheros GGUF con un archivo de proyector visual (mmproj) que habilita la entrada de imagenes y videos junto con texto. Al estar bajo licencia Apache 2.0 y tener solo 2.270 millones de parametros, es adecuado para entornos con VRAM limitada y para integraciones en aplicaciones de escritorio o servidores modestos.

Su relevancia actual radica en que permite probar la familia Qwen 3.5 en local con cuantizaciones de 4 a 8 bits, con plantilla de chat ChatML preparada para razonamiento (etiquetas think) y soporte de llamadas a herramientas mediante el formato tool_call. El tamano del repositorio es de 5,1 GB y acumula 1.899 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, imagen-texto a texto) |
| Parametros totales | 2,27B (model card); 1.942.653.248 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y archivo mmproj para vision; libreria transformers declarada |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta entradas de texto, imagen y video mediante tokens especiales de vision (vision_start, image_pad, video_pad y vision_end). La plantilla Jinja2 embebida en el GGUF gestiona mensajes con contenido multimodal, contando imagenes y videos, y define el formato de llamadas a herramientas con tool_call y parametros tipados. El modelo base es Qwen/Qwen3.5-2B-Base; esta publicacion solo aplica cuantizacion, no reentrenamiento.

La cuantizacion se realiza con llama.cpp en modo K-Quant estatico. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid, con mezcla de chat, herramientas, codigo y cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML (Qwen / Thinking-Ready), con 7.755 caracteres y lista para --jinja. Los tokens de parada son <|im_end|> y <|im_start|>. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Comprension de imagenes y videos mediante el proyector visual (mmproj) y tokens de vision.
- Soporte de llamadas a herramientas y function calling con el formato tool_call y parametros estructurados.
- Plantilla preparada para modo de razonamiento con etiquetas think.
- Compatibilidad con flujos de agentes multi-paso a traves de llamadas a herramientas encadenadas.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidad de audio: no disponible.

## Casos de uso

- Asistente local multimodal en escritorio: el modelo puede procesar capturas de pantalla o fotos junto con preguntas de texto gracias al proyector visual incluido, y ejecutarse en LM Studio u Ollama sin conexion a la nube.
- Atencion al cliente con imagenes: permite que el usuario envie una foto de un producto o error y el modelo responda en conversacion multi-turno con contexto ChatML.
- Automatizacion de agentes con herramientas: el soporte de tool_call y el formato de parametros permite invocar funciones externas (busquedas, calculos, APIs) en flujos multi-paso.
- Analisis de documentos con imagenes incrustadas: al aceptar contenido mixto, puede describir o extraer informacion de figuras y diagramas en informes.
- Generacion y revision de codigo asistida localmente: el corpus de calibracion incluye codigo Python, y el modelo puede integrarse en editores mediante un servidor local compatible con la API de Ollama.
- Prototipado de aplicaciones de vision por computador: investigadores pueden usar el GGUF como linea base ligera para tareas imagen-texto sin necesidad de GPU de datacenter.
- Educacion y tutorizacion: el modo de razonamiento con etiquetas think permite explicar pasos intermedios en problemas matematicos (el calibrado incluye gsm8k).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion (bartowski_v6) y no reporta metricas de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,5 GB para Q4_K_M, 1,5-1,8 GB para Q5_K_M y 1,8-2,2 GB para Q6_K, mas el proyector visual (mmproj) que anade unos cientos de MB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en datacenter, A100, H100 o L40 funcionan sobradamente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio es compatible con endpoints y la libreria transformers.
- Latencia y throughput estimados: no disponible (no se publican datos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-2B-Base-GGUF | 2,27B | no disponible | Apache 2.0 | GGUF (llama.cpp, Ollama, LM Studio) | Multimodal imagen/video, cuantizaciones K-Quant |
| ggufvault/Qwen3.5-2B-Base-i1-GGUF | 2,27B | no disponible | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Variante iQuant del mismo modelo base |
| Qwen/Qwen3.5-2B-Base | 2,27B | no disponible | Apache 2.0 | Pesos originales en Hugging Face | Modelo base sin cuantizar |

No se han encontrado en la informacion proporcionada otros modelos comparables de terceros; los datos de rendimiento no estan disponibles.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de 2,27B parametros; conviene validar salidas en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no especificados; no se garantiza cobertura multilingue.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta.
- La cuantizacion introduce perdida de precision frente a los pesos originales, especialmente en Q4_K_M.
- El modo de razonamiento emplea etiquetas think que deben gestionarse en el parseo de la respuesta.
- Licencia Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda revisar los terminos del modelo base Qwen.
- El proyector visual (mmproj) es obligatorio para tareas de imagen y video; sin el solo funciona texto.
- No se han publicado benchmarks que avalen el rendimiento de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-GGUF
- Repositorio iQuant: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: bartowski calibration_datav5.txt (referenciado en la model card)
- Dataset: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Dataset: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
