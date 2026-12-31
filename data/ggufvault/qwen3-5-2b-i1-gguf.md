# ggufvault/Qwen3.5-2B-i1-GGUF

## Resumen

Qwen3.5-2B-i1-GGUF es un repositorio de cuantizaciones GGUF publicadas por ggufvault sobre el modelo Qwen/Qwen3.5-2B, un modelo multimodal de imagen y texto de 2,27B de parametros desarrollado por Qwen (Alibaba). Los archivos estan generados con llama.cpp mediante cuantizacion ponderada con iMatrix y perfiles de proteccion de tensores, pensados para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el caso de uso de despliegue local de un modelo de vision-lenguaje pequeno: recibe imagenes y texto de forma conversacional (pipeline `image-text-to-text`) y, al estar cuantizado entre IQ3_M e IQ4_XS, cabe en GPUs de consumo y en equipos con poca memoria. Incluye plantilla de chat ChatML con soporte de herramientas y de etiquetas think, lo que facilita su integracion en flujos con function calling y razonamiento encadenado.

Es relevante en este momento porque, frente a los modelos de vision de mayor tamano, ofrece una alternativa de menos de 5 GB totales en disco para tareas de reconocimiento visual, descripcion de imagenes y agentes ligeros, con licencia permisiva Apache 2.0. El repositorio se actualizo por ultima vez el 29 de diciembre de 2026 y acumula 4.432 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal vision-lenguaje) |
| Parametros totales | 1.942.653.248 en metadatos del Hub; 2,27B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1-GGUF con iMatrix) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, con archivo mmproj para el proyector multimodal |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla del identificador `Qwen3_5ForConditionalGeneration`, que corresponde al modelo base Qwen/Qwen3.5-2B (linea ascendente: Qwen/Qwen3.5-2B-Base). Se trata, por los metadatos disponibles, de un modelo multimodal de imagen y texto con un proyector visual separado que se distribuye como archivo `mmproj` junto a los pesos cuantizados en GGUF. La plantilla de chat incrustada en el GGUF es ChatML con soporte de imagenes, videos y etiquetas think, y ocupa 7.755 caracteres en el campo `tokenizer.chat_template`.

Lo especifico de este repositorio es el proceso de cuantizacion, no el entrenamiento original. La cuantizacion se hizo con llama.cpp y una mezcla de calibracion denominada `bartowski_v6` (GGUFVault v6 Hybrid, con chat, herramientas, codigo y cadena de pensamiento), compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se aplico el perfil de proteccion de tensores `sota_protect` y 40 fragmentos de 512 tokens, es decir, aproximadamente 20.480 tokens de calibracion. No hay informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion de su dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Procesamiento de imagenes junto con texto (pipeline `image-text-to-text`), mediante el archivo `mmproj`.
- Soporte de entrada de video en la plantilla de chat (tokens `<|vision_start|><|video_pad|><|vision_end|>`), aunque las capacidades reales de video no estan documentadas.
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con parametros con nombre.
- Modo de razonamiento con etiquetas think, heredado del base Thinking-Ready.
- Compatibilidad con endpoints y bibliotecas de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede recibir una imagen y generar texto descriptivo en un equipo sin GPU dedicada si se usa IQ3_M, lo que resulta adecuado para catalogar fotos o productos sin enviar datos a la nube.
- Asistente visual en escritorio: con IQ4_XS y el archivo mmproj se puede montar un asistente que responda preguntas sobre capturas de pantalla o diagramas, usando Ollama o LM Studio como runtime.
- Extraccion de informacion de documentos escaneados: combinando la entrada de imagen con el soporte conversacional, se puede pedir al modelo que extraiga campos concretos de facturas o formularios en un flujo por lotes.
- Agente ligero con function calling: la plantilla incluye el bloque `<tools>` y `<tool_call>`, por lo que se pueden definir funciones en JSON y dejar que el modelo decida cuando invocarlas, por ejemplo para consultar una base de datos tras identificar un elemento en una imagen.
- Razonamiento encadenado con etiquetas think: en tareas de matematicas o logica de corta extension, el modo de razonamiento del base permite obtener trazas intermedias antes de la respuesta final.
- Prototipado rapido de pipelines multimodales: al tener pesos GGUF y plantilla Jinja embebida, se puede integrar en aplicaciones Python con llama-cpp-python o servidores compatibles con endpoints sin reajustar el formato.
- Educacion y accesibilidad: generar explicaciones habladas o escritas de figuras cientificas en un entorno sin conexion, usando el modelo en un portatil con cuantizacion IQ3_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 4,1 GB; los archivos IQ3_M e IQ4_XS deberian situarse en torno a 1,5-2 GB de pesos para el modelo de 2,27B, a lo que se suman los pesos del proyector `mmproj` (no se detalla su tamano).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores; tambien funciona en CPU con llama.cpp.
- Cabe en GPU consumer: si, en tarjetas con 4-6 GB de VRAM usando IQ3_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la model card indica compatibilidad con endpoints. Transformers aparece como libreria en los metadatos, pero los pesos son GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-i1-GGUF (este) | 2,27B | no disponible | Si (imagen y texto) | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B | 2,27B | no disponible | Si (imagen y texto) | apache-2.0 | Pesos originales en Hugging Face |
| ggufvault/Qwen3.5-2B-GGUF (K-Quants estaticos) | 2,27B | no disponible | Si | apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Otros modelos locales de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser una cuantizacion, la perdida de precision puede afectar a tareas sensibles, como matematicas con muchos digitos o extraccion de texto fino en imagenes; conviene validar antes de produccion.
- La model card no documenta sesgos, idiomas soportados ni evaluaciones de seguridad.
- No hay datos sobre longitud de contexto maxima ni sobre calidad del modo de razonamiento tras cuantizacion.
- La cuantizacion se calibro con un corpus de chat, herramientas, codigo y CoT, por lo que no hay garantia de calidad en dominios muy alejados de esos datos.
- No se especifica el comportamiento del proyector visual `mmproj` al cuantizarse; es posible que las imagenes tengan mas degradacion que el texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B por si existieran terminos adicionales.
- No se han publicado resultados de benchmarks en este repositorio, asi que las decisiones de despliegue deben basarse en pruebas propias.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base (linea ascendente): https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio de K-Quants estaticos del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de instrucciones de codigo Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
